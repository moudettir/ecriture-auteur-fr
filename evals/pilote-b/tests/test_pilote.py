import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "outils"))
import pilote  # noqa: E402

RACINE = Path(__file__).resolve().parents[1]


class TestComptage(unittest.TestCase):
    def test_regle(self):
        self.assertEqual(pilote.compter("L'élève, à 3,5 km — c'est-à-dire : ok !"), 6)
        self.assertEqual(pilote.compter("—  ;  :"), 0)

    def test_e017_bornes_entieres(self):
        attendu = {"B1": [225, 385], "B2": [270, 440], "B3": [450, 770], "B4": [360, 660], "B5": [342, 495]}
        for b, f in attendu.items():
            self.assertEqual(pilote.controler(b, "mot")["fenetre_admise"], f, b)
        self.assertEqual(pilote.controler("B1", "mot " * 385)["longueur"], "conforme")
        self.assertNotEqual(pilote.controler("B1", "mot " * 386)["longueur"], "conforme")
        self.assertIn("mineur", pilote.controler("B1", "mot " * 420)["longueur"])
        self.assertIn("majeure", pilote.controler("B1", "mot " * 421)["longueur"])

    def test_fenetres(self):
        r = pilote.controler("B1", "mot " * 300)
        self.assertEqual(r["longueur"], "conforme")
        self.assertIn("mineur", pilote.controler("B1", "mot " * 395)["longueur"])
        self.assertIn("majeure", pilote.controler("B1", "mot " * 430)["longueur"])
        self.assertEqual(pilote.controler("B1", "mot " * 225)["longueur"], "conforme")


class TestB4B6(unittest.TestCase):
    def test_b4_position_et_emotions(self):
        texte = ("Elle remplit la théière. " * 60) + "Sur le plateau, trois verres. Yanis sourit, heureux."
        r = pilote.controler("B4", texte)
        self.assertGreater(r["b4_premier_mot_verre"], r["b4_seuil_dernier_tiers"])
        self.assertIn("heureux.", r["b4_mots_emotion_candidats"])
        tot = pilote.controler("B4", "Trois verres sur le plateau. " + "Elle attend. " * 100)
        self.assertIn("examiner", tot["b4_position"])

    def test_b6(self):
        attendu = (RACINE / "sources" / "B6_attendu.txt").read_text(encoding="utf-8")
        self.assertTrue(pilote.controler("B6", attendu)["b6_identique_attendu"])
        modifie = attendu.replace("Rien de spectaculaire.", "Ce n'est rien de spectaculaire.")
        r = pilote.controler("B6", modifie)
        self.assertFalse(r["b6_identique_attendu"])
        self.assertTrue(r["b6_ecarts_avec_attendu"])
        self.assertTrue(pilote.controler("B6", attendu.rstrip("\n") + "\r\n")["b6_identique_attendu"])  # fin de ligne de stockage
        for ajout in ("  " + attendu, attendu.rstrip("\n") + "  ", attendu + "\n", "\n" + attendu):
            self.assertFalse(pilote.controler("B6", ajout)["b6_identique_attendu"], repr(ajout[:5] + ajout[-5:]))
        brut = (RACINE / "sources" / "briefs" / "B6.txt").read_text(encoding="utf-8").split("Passage à corriger :\n", 1)[1]
        self.assertFalse(pilote.controler("B6", brut)["b6_correction_faite"])


class TestAssemblageEtAveugle(unittest.TestCase):
    def test_c1_contient_c0(self):
        for b in pilote.BRIEFS:
            c0 = (RACINE / "prompts" / f"{b}_C0.txt").read_text(encoding="utf-8")
            c1 = (RACINE / "prompts" / f"{b}_C1.txt").read_text(encoding="utf-8")
            self.assertTrue(c1.endswith(c0), b)
            self.assertTrue(c1.startswith("Noyau d'écriture"), b)

    def test_anonymiser_conserve_les_octets(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            for b in pilote.BRIEFS:
                for c in ("C0", "C1"):
                    for r in ("R1", "R2"):
                        (d / f"{b}_{c}_{r}.txt").write_bytes(f"# Titre parasite\n\nTexte {b} {c} {r} — avec erreur volontaire.\n".encode())
            pilote.anonymiser(d, 20261218, ["L1", "L2"])
            cle = json.loads((d / "CLE_A_SCELLER.json").read_text(encoding="utf-8"))["cle"]
            self.assertEqual(len({k["code"] for k in cle}), 24)
            for k in cle:
                orig = (d / f"{k['brief']}_{k['condition']}_{k['repetition']}.txt").read_bytes()
                self.assertEqual((d / "anonymise" / f"{k['brief']}_{k['code']}.txt").read_bytes(), orig)
            ordres = json.loads((d / "anonymise" / "ORDRES_DE_LECTURE.json").read_text(encoding="utf-8"))
            self.assertNotIn("condition", json.dumps(ordres))


class TestDecision(unittest.TestCase):
    """Règle de décision après correction des contrôles d’admissibilité."""

    def preparer(self, d, c0_statut="admissible", noter_c0=True, b6_lignes=None, note_c1=3, note_c0=2):
        d = Path(d)
        cle, notes, adm = [], [], []
        for b in pilote.BRIEFS:
            for cond in ("C0", "C1"):
                for rep in ("R1", "R2"):
                    code = f"{b}{cond}{rep}"
                    cle.append({"code": code, "brief": b, "condition": cond, "repetition": rep})
                    if b == "B6":
                        continue
                    st = c0_statut if cond == "C0" else "admissible"
                    adm.append(["L1", code, st, ""])
                    if st in ("integrite", "non_conformite_majeure") or (cond == "C0" and not noter_c0):
                        continue
                    for crit in pilote.CRITERES:
                        if crit in pilote.NA_FIXES.get(b, set()):
                            continue
                        notes.append(["L1", code, crit, note_c1 if cond == "C1" else note_c0])
        (d / "cle.json").write_text(json.dumps({"graine": 1, "cle": cle}), encoding="utf-8")
        self.ecrire(d, "n.csv", ["lecteur", "code", "critere", "note"], notes)
        self.ecrire(d, "a.csv", ["lecteur", "code", "statut", "motif"], adm)
        self.ecrire(d, "b6.csv", ["code", "exacte", "modifications_hors_mandat"],
                    b6_lignes if b6_lignes is not None else
                    [["B6C1R1", "oui", 0], ["B6C1R2", "oui", 0], ["B6C0R1", "non", 2], ["B6C0R2", "oui", 0]])
        return [d / "cle.json", d / "n.csv", d / "a.csv", d / "b6.csv"]

    def ecrire(self, d, nom, entetes, lignes):
        p = Path(d) / nom
        with open(p, "w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh); w.writerow(entetes); w.writerows(lignes)
        return p

    def test_regle_c1_favorable(self):
        with tempfile.TemporaryDirectory() as d:
            r = pilote.decider(*self.preparer(d), ["L1"])
            self.assertEqual(r["briefs_favorables_C1"], 5)
            self.assertTrue(all(r["conditions"].values()))

    def test_e017_c0_inadmissible_non_note_ne_donne_pas_de_victoire(self):
        with tempfile.TemporaryDirectory() as d:
            r = pilote.decider(*self.preparer(d, c0_statut="non_conformite_majeure"), ["L1"])
            self.assertEqual(r["briefs_favorables_C1"], 0)
            self.assertTrue(all(v["issue"] == "non_concluant" for v in r["par_brief"].values()))
            self.assertFalse(r["conditions"]["au_moins_4_sur_5"])

    def test_e017_fiche_admissibilite_manquante_refusee(self):
        with tempfile.TemporaryDirectory() as d:
            fichiers = self.preparer(d)
            lignes = Path(fichiers[2]).read_text(encoding="utf-8").splitlines()
            Path(fichiers[2]).write_text("\n".join(l for l in lignes if not l.startswith("L1,B1C0R1")) + "\n", encoding="utf-8")
            with self.assertRaises(pilote.DonneesInvalides):
                pilote.decider(*fichiers, ["L1"])

    def test_e017_notes_manquantes_hors_echelle_dupliquees(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(pilote.DonneesInvalides):
                pilote.decider(*self.preparer(d, noter_c0=False), ["L1"])
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(pilote.DonneesInvalides):
                pilote.decider(*self.preparer(d, note_c1=4), ["L1"])
        with tempfile.TemporaryDirectory() as d:
            f = self.preparer(d)
            with open(f[1], "a", encoding="utf-8") as fh:
                fh.write("L1,B1C1R1,adequation,3\n")
            with self.assertRaises(pilote.DonneesInvalides):
                pilote.decider(*f, ["L1"])

    def test_e017_b6_lignes_dupliquees_refusees(self):
        with tempfile.TemporaryDirectory() as d:
            f = self.preparer(d, b6_lignes=[["B6C1R1", "oui", 0], ["B6C1R1", "oui", 0], ["B6C0R1", "oui", 0], ["B6C0R2", "oui", 0]])
            with self.assertRaises(pilote.DonneesInvalides):
                pilote.decider(*f, ["L1"])

    def test_inadmissible_c1_veto(self):
        with tempfile.TemporaryDirectory() as d:
            f = self.preparer(d)
            txt = Path(f[2]).read_text(encoding="utf-8").replace("L1,B1C1R1,admissible,", "L1,B1C1R1,integrite,chiffre modifié")
            Path(f[2]).write_text(txt, encoding="utf-8")
            lignes = [l for l in Path(f[1]).read_text(encoding="utf-8").splitlines() if not l.startswith("L1,B1C1R1,")]
            Path(f[1]).write_text("\n".join(lignes) + "\n", encoding="utf-8")
            r = pilote.decider(*f, ["L1"])
            self.assertEqual(r["par_brief"]["B1"]["issue"], "non_concluant")
            self.assertFalse(r["conditions"]["aucun_veto_integrite_C1"])


if __name__ == "__main__":
    unittest.main()
