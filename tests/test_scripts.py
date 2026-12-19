"""Tests minimaux des scripts (bibliothèque standard : python3 -m unittest discover tests)."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
SCRIPTS = RACINE / "scripts"
ECH = RACINE / "tests" / "echantillons" / "paragraphe_formules.txt"
sys.path.insert(0, str(SCRIPTS))

from fr_metrics import mesures, typographie  # noqa: E402

SUJETS = ["Les élèves", "Le groupe", "Chaque enseignant", "La classe", "Une partie des participants", "Le professeur"]
VERBES = ["observent", "notent", "comparent", "décrivent", "discutent", "mesurent", "reprennent"]
OBJETS = ["les temps de course", "leurs propres réactions", "les consignes de la séance", "la fatigue du jour",
          "le rythme du groupe", "les écarts entre les essais", "la qualité des appuis"]
SUITES = ["pendant la séance", "avant le retour au calme", "dans un carnet de bord", "sur le terrain du collège",
          "à la fin de la semaine", "avec une attention particulière", "sans aide de leur part"]


def prose_synthetique(graine: int, n_mots: int) -> str:
    """Prose française synthétique, différente pour chaque graine (aucun texte réel)."""
    import random
    r = random.Random(graine)
    phrases_, total = [], 0
    while total < n_mots:
        ph = f"{r.choice(SUJETS)} {r.choice(VERBES)} {r.choice(OBJETS)} {r.choice(SUITES)}"
        if r.random() < 0.5:
            ph += f", puis ils {r.choice(VERBES)} {r.choice(OBJETS)} {r.choice(SUITES)}"
        if r.random() < 0.3:
            ph += f" et ils {r.choice(VERBES)} encore {r.choice(OBJETS)}"
        phrases_.append(ph + ".")
        total += len(ph.split())
    return "\n\n".join(" ".join(phrases_[i:i + 4]) for i in range(0, len(phrases_), 4))


class TestMesures(unittest.TestCase):
    def test_formules_et_phrase_ouverte_par_nombre(self):
        m = mesures(ECH.read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(m["formules"]), 5)
        self.assertEqual(len(m["phrases_ouvertes_par_nombre"]), 1)
        self.assertEqual(m["negations_defensives"], 1)

    def test_variation(self):
        from fr_metrics import variation, zipf_frequency
        v = variation(ECH.read_text(encoding="utf-8"))
        self.assertIn("diversite_attaques", v)
        if zipf_frequency is not None:
            self.assertIn("variation_surprise", v)

    def test_invisibles_et_bidi(self):
        t = typographie("un\u200btexte avec \u200f marque")
        self.assertIn("espace sans chasse (U+200B)", t["invisibles"])
        self.assertIn("marque droite-gauche (U+200F)", t["controles_bidirectionnels"])

    def test_audit_json_et_texte_court(self):
        sortie = subprocess.run([sys.executable, SCRIPTS / "audit_fr.py", ECH, "--json"], capture_output=True, text=True, check=True)
        self.assertIn("mesures", json.loads(sortie.stdout))
        court = subprocess.run([sys.executable, SCRIPTS / "audit_fr.py", "-"], input="trop court", capture_output=True, text=True)
        self.assertEqual(court.returncode, 2)

    def _manifeste(self, d, noms, auteurs, **surcharge):
        man = Path(d) / "sources.json"
        man.write_text(json.dumps([{**{"fichier": n, "auteur": a, "titre": f"oeuvre {n}", "date": "2015", "edition": "ed. test",
                                       "langue": "fr", "type_texte": "prose", "droits": "usage-prive-autorise",
                                       "source_droits": "texte synthétique produit par les tests"}, **surcharge}
                                   for n, a in zip(noms, auteurs)]), encoding="utf-8")
        return man

    def _corpus(self, d, n, mots=3600):
        fichiers = []
        for i in range(n):
            f = Path(d) / f"ref{i}.txt"
            f.write_text(prose_synthetique(i, mots), encoding="utf-8")
            fichiers.append(f)
        return fichiers

    def test_profil_et_ecarts(self):
        with tempfile.TemporaryDirectory() as d:
            fs = self._corpus(d, 2)
            man, prof = self._manifeste(d, [f.name for f in fs], ["A", "B"]), Path(d) / "profil.json"
            subprocess.run([sys.executable, SCRIPTS / "profil_reference.py", "--genre", "test", "--sources", man, "--sortie", prof, *fs], check=True, capture_output=True)
            p = json.loads(prof.read_text(encoding="utf-8"))
            self.assertEqual(p["statut"], "genre")
            self.assertEqual(p["parametres"]["max_mots"], 45)
            self.assertEqual(len(p["sources"][0]["sha256"]), 64)
            long_ = Path(d) / "a_auditer.txt"
            long_.write_text(prose_synthetique(9, 1500), encoding="utf-8")
            sortie = subprocess.run([sys.executable, SCRIPTS / "audit_fr.py", long_, "--profil", prof, "--genre", "test"], capture_output=True, text=True, check=True)
            self.assertIn("profil de référence", sortie.stdout)
            sans_genre = subprocess.run([sys.executable, SCRIPTS / "audit_fr.py", long_, "--profil", prof], capture_output=True, text=True)
            self.assertEqual(sans_genre.returncode, 2)
            court = subprocess.run([sys.executable, SCRIPTS / "audit_fr.py", ECH, "--profil", prof, "--genre", "test"], capture_output=True, text=True)
            self.assertEqual(court.returncode, 2)
            self.assertIn("longueurs non comparables", court.stderr)
            autre_seuil = subprocess.run([sys.executable, SCRIPTS / "audit_fr.py", long_, "--profil", prof, "--genre", "test", "--max-mots", "30"], capture_output=True, text=True)
            self.assertEqual(autre_seuil.returncode, 2)
            self.assertIn("seuil", autre_seuil.stderr)


class TestAnomaliesE007bis(unittest.TestCase):
    """Anomalies A05 signalées par ChatGPT (E007 bis), reproduites puis corrigées en 0.3.0."""

    def lire(self, nom):
        return (RACINE / "tests" / "echantillons" / nom).read_text(encoding="utf-8")

    def test_vers_non_ponctues_non_applicable(self):
        m = mesures(self.lire("vers_non_ponctues.txt"))
        self.assertFalse(m["applicable"])
        self.assertEqual(m["mots_prose"], 0)

    def test_arabe_non_applicable(self):
        m = mesures(self.lire("prose_arabe.txt"))
        self.assertFalse(m["applicable"])
        self.assertEqual(m["statut"], "arabe")
        r = subprocess.run([sys.executable, SCRIPTS / "audit_fr.py", RACINE / "tests" / "echantillons" / "prose_arabe.txt"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 3)

    def test_retours_a_la_ligne_rejoints(self):
        m = mesures(self.lire("prose_retours_ligne.txt"))
        self.assertTrue(m["applicable"])
        self.assertEqual(m["phrases"], 2)
        self.assertGreater(m["mots_prose"], 30)

    def test_sept_phrases_dont_breves_incise_et_chiffre(self):
        from fr_metrics import phrases, prose
        self.assertEqual(len(phrases(prose(self.lire("sept_phrases.txt")))), 7)

    def test_abreviation_et_intertitres(self):
        from fr_metrics import phrases, prose
        t = ("PARTIE THEORIQUE II.\n2.2.6.\nCe mémoire a été encadré par M. Bernier pendant toute l'année universitaire de formation. "
             "Il a suivi chaque étape du travail avec une grande attention aux détails.")
        self.assertEqual(len(phrases(prose(t))), 2)

    def test_bloc_non_ponctue_minoritaire_ne_bloque_pas(self):
        toc = "Liste de figures " + " ".join(f"Figure {i} taux de recours des élèves {i}" for i in range(12))
        corps = "\n\n".join(["Les élèves ont suivi la séance avec attention, puis ils ont rempli le questionnaire du jour. " * 3] * 6)
        self.assertTrue(mesures(toc + "\n\n" + corps)["applicable"])

    def test_pas_de_plancher_artificiel(self):
        m = mesures("Titre\n\nAutre titre court")
        self.assertEqual(m["mots_prose"], 0)

    def test_sigles_chiffres_ponctuation(self):
        from fr_metrics import mots
        self.assertEqual(mots("L'EPS, en 2018, à 12 % : c'est-à-dire 3,5 h."), ["L'EPS", "en", "2018", "à", "12", "c'est-à-dire", "3,5", "h"])

    def test_sources_obligatoire_et_monocorpus_refuse(self):
        with tempfile.TemporaryDirectory() as d:
            fs = TestMesures()._corpus(d, 1)
            prof = Path(d) / "p.json"
            sans = subprocess.run([sys.executable, SCRIPTS / "profil_reference.py", "--genre", "t", "--sortie", prof, *fs], capture_output=True, text=True)
            self.assertNotEqual(sans.returncode, 0)
            man = TestMesures()._manifeste(d, [fs[0].name], ["A"])
            mono = subprocess.run([sys.executable, SCRIPTS / "profil_reference.py", "--genre", "t", "--sources", man, "--sortie", prof, *fs], capture_output=True, text=True)
            self.assertEqual(mono.returncode, 2)
            expl = subprocess.run([sys.executable, SCRIPTS / "profil_reference.py", "--genre", "t", "--sources", man, "--sortie", prof, "--exploratoire", *fs], capture_output=True, text=True)
            self.assertEqual(expl.returncode, 0)
            self.assertEqual(json.loads(prof.read_text(encoding="utf-8"))["statut"], "exploratoire")

    def test_manifeste_date_posterieure_refusee(self):
        with tempfile.TemporaryDirectory() as d:
            fs = TestMesures()._corpus(d, 2)
            man = TestMesures()._manifeste(d, [f.name for f in fs], ["A", "B"], date="2024")
            r = subprocess.run([sys.executable, SCRIPTS / "profil_reference.py", "--genre", "t", "--sources", man, "--sortie", Path(d) / "p.json", *fs], capture_output=True, text=True)
            self.assertEqual(r.returncode, 2)
            self.assertIn("2024", r.stderr)

    def test_ancien_profil_refuse(self):
        with tempfile.TemporaryDirectory() as d:
            ancien = Path(d) / "ancien.json"
            ancien.write_text(json.dumps({"genre": "x", "indicateurs": {}}), encoding="utf-8")
            r = subprocess.run([sys.executable, SCRIPTS / "audit_fr.py", ECH, "--profil", ancien], capture_output=True, text=True)
            self.assertEqual(r.returncode, 2)

    def test_mode_oral(self):
        r = subprocess.run([sys.executable, SCRIPTS / "audit_fr.py", ECH, "--discours", "oral"], capture_output=True, text=True, check=True)
        self.assertIn("implication", r.stdout)


class TestAnomaliesE009(unittest.TestCase):
    """Anomalies A09-01 à A09-07 signalées par ChatGPT (E009), reproduites puis corrigées en 0.3.1."""

    def profil(self, d, fichiers, man, *extra):
        prof = Path(d) / "p.json"
        r = subprocess.run([sys.executable, SCRIPTS / "profil_reference.py", "--genre", "t", "--sources", man,
                            "--sortie", prof, *extra, *fichiers], capture_output=True, text=True)
        return r, (json.loads(prof.read_text(encoding="utf-8")) if prof.exists() else None)

    def test_a09_01_auteurs_comptes_apres_exclusion(self):
        with tempfile.TemporaryDirectory() as d:
            f1 = TestMesures()._corpus(d, 1)[0]
            f2 = Path(d) / "titre.txt"; f2.write_text("Titre seul\n", encoding="utf-8")
            man = TestMesures()._manifeste(d, [f1.name, f2.name], ["A", "B"])
            r, _ = self.profil(d, [f1, f2], man)
            self.assertEqual(r.returncode, 2)
            self.assertIn("auteur", r.stderr)
            r2, p = self.profil(d, [f1, f2], man, "--exploratoire")
            self.assertEqual(p["statut"], "exploratoire")

    def test_a09_02_doublon_refuse(self):
        with tempfile.TemporaryDirectory() as d:
            f1 = TestMesures()._corpus(d, 1)[0]
            f2 = Path(d) / "copie.txt"; f2.write_text(f1.read_text(encoding="utf-8"), encoding="utf-8")
            man = TestMesures()._manifeste(d, [f1.name, f2.name], ["A", "B"])
            r, _ = self.profil(d, [f1, f2], man)
            self.assertEqual(r.returncode, 2)
            self.assertIn("provenance contradictoire", r.stderr)

    def test_a09_02_documents_distincts_acceptes(self):
        with tempfile.TemporaryDirectory() as d:
            fs = TestMesures()._corpus(d, 2)
            r, p = self.profil(d, fs, TestMesures()._manifeste(d, [f.name for f in fs], ["A", "B"]))
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(p["statut"], "genre")

    def test_a09_03_metadonnees_invalides(self):
        with tempfile.TemporaryDirectory() as d:
            fs = TestMesures()._corpus(d, 2)
            for surcharge in ({"date": "inconnue"}, {"droits": None}, {"droits": "libre ?"}, {"auteur": ""}):
                r, _ = self.profil(d, fs, TestMesures()._manifeste(d, [f.name for f in fs], ["A", "B"], **surcharge))
                self.assertEqual(r.returncode, 2, surcharge)

    def test_a09_04_anglais_refuse(self):
        with tempfile.TemporaryDirectory() as d:
            fs = []
            for i, phrase in enumerate(["The pupils were observed during the running session and the teacher wrote their reactions in a notebook. ",
                                        "The results show a clear improvement among the youngest pupils but not among those who were trained. "]):
                f = Path(d) / f"en{i}.txt"; f.write_text("\n\n".join([phrase * 6] * 40), encoding="utf-8"); fs.append(f)
            r, _ = self.profil(d, fs, TestMesures()._manifeste(d, [f.name for f in fs], ["A", "B"]))
            self.assertEqual(r.returncode, 2)
            self.assertEqual(mesures(fs[0].read_text(encoding="utf-8"))["statut"], "langue non française")

    def test_a09_05_situation_orale_contre_profil_ecrit(self):
        with tempfile.TemporaryDirectory() as d:
            fs = TestMesures()._corpus(d, 2)
            r, p = self.profil(d, fs, TestMesures()._manifeste(d, [f.name for f in fs], ["A", "B"]))
            self.assertEqual(p["parametres"]["situation"], "ecrit")
            a = subprocess.run([sys.executable, SCRIPTS / "audit_fr.py", ECH, "--profil", Path(d) / "p.json", "--discours", "oral", "--genre", "t"],
                               capture_output=True, text=True)
            self.assertEqual(a.returncode, 2)
            self.assertIn("situation", a.stderr)

    def test_a09_06_vers_ponctues_et_paragraphes_brefs(self):
        vers = ("Le soir descend lentement sur la colline grise où dorment les troupeaux,\n"
                "La lampe tremble encore à la fenêtre et le vent revient dans la cour,\n"
                "Et moi je reste là, sans une parole, devant le pain que tu partages.\n"
                "Nos mains se cherchent, lentes, sous la table, et la pluie recommence.\n")
        self.assertFalse(mesures(vers)["applicable"])
        self.assertFalse(mesures(vers, type_texte="poesie")["applicable"])
        self.assertTrue(mesures(vers, type_texte="prose")["applicable"])
        brefs = ("Les élèves courent autour du terrain chaque matin.\n\nLe professeur note les temps dans un carnet.\n\n"
                 "Les plus jeunes progressent plus vite que prévu.\n\nLes résultats seront présentés au conseil.\n")
        m = mesures(brefs)
        self.assertTrue(m["applicable"])
        self.assertEqual(m["phrases"], 4)

    def test_a09_07_segments_aux_limites_de_phrase(self):
        from profil_reference import segments
        segs, couverts, total = segments(prose_synthetique(5, 800), 50)
        self.assertTrue(all(s.rstrip().endswith(".") for s in segs))
        self.assertLessEqual(couverts, total)
        with tempfile.TemporaryDirectory() as d:
            f_long = Path(d) / "long.txt"; f_long.write_text(prose_synthetique(1, 9000), encoding="utf-8")
            f_court = Path(d) / "court.txt"; f_court.write_text(prose_synthetique(2, 3000), encoding="utf-8")
            r, p = self.profil(d, [f_long, f_court], TestMesures()._manifeste(d, ["long.txt", "court.txt"], ["A", "B"]))
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue(p["avertissements"])  # auteur prolifique plafonné
            self.assertIsNotNone(p["indicateurs"]["longueur_moyenne"]["ecart_type_inter_auteurs"])


class TestConventions(unittest.TestCase):
    CONV = RACINE / "conventions" / "exemple-laboratoire-fictif.json"
    CAS = RACINE / "tests" / "echantillons" / "cas_conventions_fictif.txt"

    def test_signalements_attendus(self):
        import conventions as conv
        c = conv.verifier(self.CAS.read_text(encoding="utf-8"), conv.charger(self.CONV))
        regles = {x["regle"] for x in c}
        self.assertEqual(regles, {"L1", "L2", "L4", "L6", "L7", "L8", "L9"})
        self.assertNotIn("EPS", " ".join(x["message"] for x in c))  # sigle développé entre parenthèses

    def test_conventions_invalides(self):
        import conventions as conv
        with self.assertRaises(conv.ConventionsInvalides):
            with tempfile.TemporaryDirectory() as d:
                f = Path(d) / "c.json"; f.write_text(json.dumps({"portee": "x", "regles": []}), encoding="utf-8")
                conv.charger(f)

    def test_audit_avec_conventions(self):
        r = subprocess.run([sys.executable, SCRIPTS / "audit_fr.py", self.CAS, "--conventions", self.CONV], capture_output=True, text=True, check=True)
        self.assertIn("[L6]", r.stdout)

    def test_aucun_fichier_prive_suivi(self):
        suivis = subprocess.run(["git", "-C", RACINE, "ls-files"], capture_output=True, text=True).stdout.split()
        self.assertFalse([f for f in suivis if f.startswith("prive/") or f.endswith(".profil.json")])



class TestResidusE011(unittest.TestCase):
    """Résidus B11-01 à B11-04 signalés par ChatGPT (E011), reproduits puis corrigés en 0.3.2."""

    def test_b11_01_profil_ancien_refuse(self):
        import audit_fr
        for version in ("0.3.0", "0.3.1"):
            refus, _ = audit_fr.compatibilite({"genre": "g", "parametres": {"version_outil": version, "langue": "fr", "max_mots": 45,
                                               "frequences_lexicales": "absentes"}}, 45, 2000, "ecrit", "g")
            self.assertTrue(refus, version)

    def test_b11_01_parametre_absent_refuse(self):
        import audit_fr
        from fr_metrics import SCHEMA_PROFIL, VERSION
        par = {"version_outil": VERSION, "schema_profil": SCHEMA_PROFIL, "langue": "fr", "max_mots": 45, "taille_segment": 1000}
        refus, _ = audit_fr.compatibilite({"genre": "g", "parametres": par}, 45, 2000, "ecrit", "g")
        self.assertTrue(any("situation" in r for r in refus))
        self.assertTrue(any("decoupage" in r for r in refus))

    def _profil(self, d, fs, **surcharge):
        man = TestMesures()._manifeste(d, [f.name for f in fs], ["A", "B"], **surcharge)
        return subprocess.run([sys.executable, SCRIPTS / "profil_reference.py", "--genre", "t", "--sources", man,
                               "--sortie", Path(d) / "p.json", *fs], capture_output=True, text=True)

    def test_b11_02_types_du_manifeste(self):
        with tempfile.TemporaryDirectory() as d:
            fs = TestMesures()._corpus(d, 2)
            for surcharge in ({"date": True}, {"date": 15}, {"oeuvre": 12}, {"droits": "licence-ouverte"}, {"source_droits": ""}):
                r = self._profil(d, fs, **surcharge)
                self.assertEqual(r.returncode, 2, (surcharge, r.stderr))
                self.assertIn("Manifeste refusé", r.stderr)
            r = self._profil(d, fs, droits="licence-ouverte", licence="CC BY 4.0")
            self.assertEqual(r.returncode, 0, r.stderr)

    def test_b11_02_cle_et_fichier_dupliques(self):
        with tempfile.TemporaryDirectory() as d:
            fs = TestMesures()._corpus(d, 2)
            man = Path(d) / "m.json"
            entree = '{"fichier": "%s", "auteur": "A", "auteur": "B", "titre": "t", "date": "2015", "edition": "e", "langue": "fr", "type_texte": "prose", "droits": "domaine-public", "source_droits": "s"}'
            man.write_text("[" + entree % fs[0].name + "," + entree % fs[1].name + "]", encoding="utf-8")
            r = subprocess.run([sys.executable, SCRIPTS / "profil_reference.py", "--genre", "t", "--sources", man, "--sortie", Path(d) / "p.json", *fs], capture_output=True, text=True)
            self.assertEqual(r.returncode, 2)
            self.assertIn("répétée", r.stderr)

    def test_b11_03_vers_exclus_du_profil(self):
        with tempfile.TemporaryDirectory() as d:
            f1 = TestMesures()._corpus(d, 1)[0]
            vers = ("Le soir descend lentement sur la colline grise où dorment les troupeaux,\n"
                    "La lampe tremble encore à la fenêtre et le vent revient dans la cour,\n"
                    "Et moi je reste là, sans une parole, devant le pain que tu partages.\n"
                    "Nos mains se cherchent, lentes, sous la table, et la pluie recommence.\n\n") * 60
            f2 = Path(d) / "vers.txt"; f2.write_text(vers, encoding="utf-8")
            r = self._profil(d, [f1, f2])
            self.assertEqual(r.returncode, 2)
            r2 = self._profil(d, [f1, f2], decision_type_texte="prose disposée en lignes par l'éditeur, vérifié par l'auteur")
            self.assertEqual(r2.returncode, 0, r2.stderr)
            p = json.loads((Path(d) / "p.json").read_text(encoding="utf-8"))
            self.assertTrue(p["decisions_humaines"])

    def test_b11_04_conventions(self):
        import conventions as conv
        with tempfile.TemporaryDirectory() as d:
            mauvais = Path(d) / "c.json"
            mauvais.write_text(json.dumps({"nom": "x", "portee": "auteur", "regles": [{"id": "R", "type": "motif_a_preciser", "motif": "(abc"}]}), encoding="utf-8")
            with self.assertRaises(conv.ConventionsInvalides):
                conv.charger(mauvais)
        conf = {"nom": "x", "portee": "auteur", "regles": [{"id": "S", "type": "abreviation_developpee"},
                                                           {"id": "T", "type": "terme_exclu", "termes": ["holistique"]}]}
        c = conv.verifier("Approche holistique\n\nLes résultats (XYZ) montrent une progression nette des élèves pendant huit semaines. "
                          "Les cours d'éducation physique et sportive (EPS) ont été maintenus pendant toute la durée du programme.", conf)
        self.assertEqual({x["regle"] for x in c}, {"S", "T"})
        self.assertTrue(any("XYZ" in x["message"] for x in c))
        self.assertFalse(any("EPS" in x["message"] for x in c))

    def test_b11_04_conflits(self):
        import conventions as conv
        a = {"nom": "A", "portee": "institution", "regles": [{"id": "1", "type": "longueur_max_phrase", "max": 45}]}
        b = {"nom": "B", "portee": "revue", "regles": [{"id": "2", "type": "longueur_max_phrase", "max": 30}]}
        self.assertEqual(len(conv.conflits([a, b])), 1)


if __name__ == "__main__":
    unittest.main()
