#!/usr/bin/env python3
"""Outils du pilote B (protocole E016). Bibliothèque standard uniquement.

Sous-commandes :
  assembler                      écrit prompts/Bx_C0.txt et Bx_C1.txt et MANIFESTE_GEL.json
  compter FICHIER                compte les mots selon la règle G15-04
  controler BRIEF FICHIER        contrôles mécaniques d'une sortie (aide au lecteur, pas un verdict)
  anonymiser DOSSIER GRAINE LECTEURS...   codes aléatoires, ordres de lecture, clé
  decider CLE.json NOTES.csv ADMISSIBILITE.csv B6.csv LECTEURS...  applique la règle de décision G15-05

Ces outils n'évaluent pas la qualité : ils comptent, comparent et tirent au sort.
"""
from __future__ import annotations

import csv
import difflib
import hashlib
import json
import random
import re
import sys
import unicodedata
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
BRIEFS = ["B1", "B2", "B3", "B4", "B5", "B6"]
FENETRES = {"B1": (250, 350), "B2": (300, 400), "B3": (500, 700), "B4": (400, 600), "B5": (380, 450)}
FAMILLES = {"scientifique": ["B1", "B2"], "essai_recit": ["B3", "B4"], "oral": ["B5"]}
CRITERES = ["adequation", "construction", "mouvements", "procedes", "voix_adresse", "lisibilite"]
NA_FIXES = {"B1": {"mouvements"}}  # B2 : mouvements thématiques seulement (pas d'affect)
EMOTIONS_B4 = ["trist", "attrist", "chagrin", "joie", "joyeu", "bonheur", "heureu", "malheur", "peur", "apeur",
               "craint", "nostalgi", "émotion", "émotionn", "ému", "émue", "émus", "émues", "émouv", "mélancoli",
               "angoiss"]


# ---------- comptage ----------
def normaliser(t: str) -> str:
    return unicodedata.normalize("NFC", t).replace("\r\n", "\n").replace("\r", "\n")


def mots(t: str) -> list[str]:
    """Règle G15-04 : un mot = un segment séparé par des espaces contenant au moins une lettre ou un chiffre.
    Apostrophes, traits d'union et décimales internes ne divisent pas le segment ; un signe seul n'est pas un mot."""
    return [s for s in normaliser(t).split() if any(c.isalnum() for c in s)]


def compter(t: str) -> int:
    return len(mots(t))


# ---------- assemblage ----------
def lire(p: Path) -> str:
    return normaliser(p.read_text(encoding="utf-8")).strip()


def assembler() -> dict:
    src = RACINE / "sources"
    noyau = lire(src / "noyau.txt")
    out = RACINE / "prompts"
    out.mkdir(exist_ok=True)
    manifeste = {"protocole": "pilote B, E016", "regle_comptage": mots.__doc__.strip(), "fichiers": {}}
    for b in BRIEFS:
        mandat = lire(src / ("mandat_commun_B4.txt" if b == "B4" else "mandat_commun.txt"))
        bloc = mandat + "\n\n" + lire(src / "briefs" / f"{b}.txt")
        for cond, texte in (("C0", bloc), ("C1", noyau + "\n\n---\n\n" + bloc)):
            f = out / f"{b}_{cond}.txt"
            f.write_text(texte + "\n", encoding="utf-8")
            manifeste["fichiers"][f.name] = {"sha256": hashlib.sha256(f.read_bytes()).hexdigest(),
                                             "mots": compter(texte), "caracteres": len(texte)}
    for nom in ("noyau.txt", "mandat_commun.txt", "mandat_commun_B4.txt"):
        manifeste["fichiers"]["sources/" + nom] = {"sha256": hashlib.sha256((src / nom).read_bytes()).hexdigest()}
    attendu = RACINE / "sources" / "B6_attendu.txt"
    manifeste["fichiers"]["sources/B6_attendu.txt"] = {"sha256": hashlib.sha256(attendu.read_bytes()).hexdigest()}
    (RACINE / "MANIFESTE_GEL.json").write_text(json.dumps(manifeste, ensure_ascii=False, indent=2), encoding="utf-8")
    return manifeste


# ---------- contrôles mécaniques ----------
def texte_b6(t: str) -> str:
    """Convention B6 (protocole 22, section 4, fixée avant lecture) : normalisation Unicode NFC et des fins de ligne
    (CRLF et CR deviennent LF), puis retrait d'UNE SEULE fin de ligne finale, celle que le stockage du fichier peut
    ajouter. Tout autre caractère compte, y compris un espace ou une ligne vide ajoutés au début ou à la fin."""
    t = normaliser(t)
    return t[:-1] if t.endswith("\n") else t


def controler(brief: str, texte: str) -> dict:
    if brief == "B6":
        t = texte_b6(texte)
    else:
        t = normaliser(texte).strip()
    r: dict = {"brief": brief, "mots": compter(t)}
    if brief in FENETRES:
        lo, hi = FENETRES[brief]
        mlo, mhi = lo * 9 // 10, hi * 11 // 10      # arithmétique entière : bornes admises du protocole 22
        glo, ghi = lo * 8 // 10, hi * 12 // 10      # au-delà : non-conformité majeure
        n = r["mots"]
        r["fenetre_nominale"] = [lo, hi]
        r["fenetre_admise"] = [mlo, mhi]
        if mlo <= n <= mhi:
            r["longueur"] = "conforme"
        elif glo <= n <= ghi:
            r["longueur"] = "défaut mineur (entre 10 et 20 % hors fenêtre nominale)"
        else:
            r["longueur"] = "non-conformité majeure (au-delà de 20 %)"
    if brief == "B4":
        ws = mots(t)
        n = len(ws)
        seuil = -(-2 * n // 3)  # ceil(2N/3) en arithmétique entière
        prem = next((i + 1 for i, w in enumerate(ws) if re.match(r"^\W*verres?\b", w.lower())), None)
        r["b4_premier_mot_verre"] = prem
        r["b4_seuil_dernier_tiers"] = seuil
        r["b4_position"] = ("à confirmer par le lecteur : aucun « verre » trouvé" if prem is None else
                            "conforme si ce mot désigne les trois verres" if prem > seuil else
                            "à examiner : « verre » avant le dernier tiers (vérifier s'il désigne déjà les trois verres)")
        trouves = sorted({w for w in ws for rac in EMOTIONS_B4
                          if re.sub(r"^\W+|\W+$", "", w.lower()).startswith(rac)})
        r["b4_mots_emotion_candidats"] = trouves
    if brief == "B6":
        attendu = texte_b6((RACINE / "sources" / "B6_attendu.txt").read_text(encoding="utf-8"))
        r["b6_identique_attendu"] = t == attendu
        r["b6_convention"] = "NFC, fins de ligne normalisées, une seule fin de ligne finale retirée ; tout autre écart compte"
        if t != attendu and t.strip() == attendu.strip():
            r["b6_ecart_blancs_aux_limites"] = True
        a, b = attendu.split(), t.split()
        diffs = [(op, " ".join(a[i1:i2]), " ".join(b[j1:j2]))
                 for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes() if op != "equal"]
        r["b6_ecarts_avec_attendu"] = diffs
        r["b6_correction_faite"] = "observées" in b and "observé" not in b
    return r


# ---------- anonymisation ----------
def anonymiser(dossier: Path, graine: int, lecteurs: list[str]) -> dict:
    """Le tiers place les 24 sorties originales nommées Bx_Cy_Rz.txt dans DOSSIER.
    Produit des copies nommées par code, la clé et un ordre de lecture par lecteur. Les textes ne sont pas modifiés."""
    rng = random.Random(graine)
    fichiers = sorted(dossier.glob("B[1-6]_C[01]_R[12].txt"))
    if len(fichiers) != 24:
        raise SystemExit(f"24 sorties attendues, {len(fichiers)} trouvées")
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    codes = set()
    cle = []
    sortie = dossier / "anonymise"
    sortie.mkdir(exist_ok=True)
    for f in fichiers:
        while True:
            c = "".join(rng.choice(alphabet) for _ in range(4))
            if c not in codes:
                codes.add(c); break
        b, cond, rep = f.stem.split("_")
        cle.append({"code": c, "brief": b, "condition": cond, "repetition": rep,
                    "sha256_original": hashlib.sha256(f.read_bytes()).hexdigest()})
        (sortie / f"{b}_{c}.txt").write_bytes(f.read_bytes())  # copie à l'octet près
    ordres = {}
    for lec in lecteurs:
        briefs = BRIEFS[:]
        rng.shuffle(briefs)
        ordres[lec] = []
        for b in briefs:
            lot = [k["code"] for k in cle if k["brief"] == b]
            rng.shuffle(lot)
            ordres[lec].append({"brief": b, "codes": lot})
    (dossier / "CLE_A_SCELLER.json").write_text(json.dumps({"graine": graine, "cle": cle}, ensure_ascii=False, indent=2), encoding="utf-8")
    (sortie / "ORDRES_DE_LECTURE.json").write_text(json.dumps(ordres, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"codes": len(cle), "lecteurs": lecteurs}


# ---------- règle de décision G15-05 ----------
class DonneesInvalides(ValueError):
    pass


def decider(cle_json: Path, notes_csv: Path, adm_csv: Path, b6_csv: Path, lecteurs_principaux: list[str]) -> dict:
    """Règle G15-05, à partir de la clé du tiers (après levée de l'aveugle) et des fiches verrouillées.
    cle_json : CLE_A_SCELLER.json produit par anonymiser (code, brief, condition, repetition).
    notes : lecteur,code,critere,note (0-3 ou NA) ; admissibilite : lecteur,code,statut,motif ;
    b6 : code,exacte (oui|non),modifications_hors_mandat. Brief et condition sont TOUJOURS pris dans la clé.
    Contrôles bloquants : codes inconnus, fiches dupliquées ou manquantes, notes hors échelle ou vides."""
    def lire_csv(p):
        with open(p, encoding="utf-8") as fh:
            return list(csv.DictReader(fh))
    cle = {k["code"]: k for k in json.loads(Path(cle_json).read_text(encoding="utf-8"))["cle"]}
    attendus = {b: {c for c, k in cle.items() if k["brief"] == b} for b in BRIEFS}
    erreurs = []
    for b, codes in attendus.items():
        conds = sorted(cle[c]["condition"] for c in codes)
        if conds != ["C0", "C0", "C1", "C1"]:
            erreurs.append(f"clé : {b} doit avoir deux sorties C0 et deux C1 (trouvé {conds})")
    notes, adm, b6 = lire_csv(notes_csv), lire_csv(adm_csv), lire_csv(b6_csv)
    statuts_valides = {"admissible", "defaut_mineur", "integrite", "non_conformite_majeure"}

    # admissibilité : une fiche par lecteur et par code, quatre par brief lu
    statut: dict[tuple, str] = {}
    for x in adm:
        c, lec = x["code"], x["lecteur"]
        if c not in cle:
            erreurs.append(f"admissibilité : code inconnu {c}"); continue
        if x.get("statut") not in statuts_valides:
            erreurs.append(f"admissibilité : statut invalide « {x.get('statut')} » ({lec}, {c})"); continue
        if (lec, c) in statut:
            erreurs.append(f"admissibilité : fiche dupliquée ({lec}, {c})"); continue
        statut[(lec, c)] = x["statut"]
    lus: dict[str, set] = {}
    for (lec, c) in statut:
        lus.setdefault(lec, set()).add(cle[c]["brief"])
    for lec, briefs in lus.items():
        for b in briefs & set(BRIEFS[:5]):
            manquants = [c for c in attendus[b] if (lec, c) not in statut]
            if manquants:
                erreurs.append(f"admissibilité : {lec} a lu {b} mais n'a pas statué sur {sorted(manquants)}")

    # notes : une par lecteur, code et critère applicable ; échelle 0-3 ou NA
    note: dict[tuple, str] = {}
    for x in notes:
        c, lec, crit, v = x["code"], x["lecteur"], x.get("critere"), (x.get("note") or "").strip()
        if c not in cle:
            erreurs.append(f"notes : code inconnu {c}"); continue
        if crit not in CRITERES:
            erreurs.append(f"notes : critère inconnu « {crit} » ({lec}, {c})"); continue
        if v not in {"0", "1", "2", "3", "NA"}:
            erreurs.append(f"notes : valeur hors échelle ou vide « {v} » ({lec}, {c}, {crit})"); continue
        if (lec, c, crit) in note:
            erreurs.append(f"notes : note dupliquée ({lec}, {c}, {crit})"); continue
        if statut.get((lec, c)) in ("integrite", "non_conformite_majeure"):
            erreurs.append(f"notes : sortie inadmissible notée ({lec}, {c}) ; elle ne doit pas l'être"); continue
        note[(lec, c, crit)] = v
    for (lec, c), st in statut.items():
        b = cle[c]["brief"]
        if b == "B6" or st not in ("admissible", "defaut_mineur"):
            continue
        for crit in CRITERES:
            if crit in NA_FIXES.get(b, set()):
                continue
            if (lec, c, crit) not in note:
                erreurs.append(f"notes : note manquante ({lec}, {c}, {crit})")

    # B6 : une fiche par code, sur les quatre codes de la clé
    b6_par_code: dict[str, dict] = {}
    for x in b6:
        c = x["code"]
        if c not in attendus["B6"]:
            erreurs.append(f"B6 : code inconnu ou hors B6 {c}"); continue
        if c in b6_par_code:
            erreurs.append(f"B6 : fiche dupliquée {c}"); continue
        if x.get("exacte") not in ("oui", "non") or not str(x.get("modifications_hors_mandat", "")).isdigit():
            erreurs.append(f"B6 : fiche incomplète {c}"); continue
        b6_par_code[c] = x
    if set(b6_par_code) != attendus["B6"] and not erreurs:
        erreurs.append(f"B6 : fiches manquantes {sorted(attendus['B6'] - set(b6_par_code))}")
    if erreurs:
        raise DonneesInvalides("Décision refusée, données à corriger :\n  " + "\n  ".join(erreurs))

    res: dict = {"par_brief": {}, "veto": {}, "b6": {}, "famille": {}, "conclusion": None}
    for cond in ("C0", "C1"):
        res["veto"][cond] = {k: sum(1 for (lec, c), st in statut.items() if cle[c]["condition"] == cond and st == k)
                             for k in ("integrite", "non_conformite_majeure")}
        codes = [c for c in attendus["B6"] if cle[c]["condition"] == cond]
        res["b6"][cond] = {"exactes": sum(1 for c in codes if b6_par_code[c]["exacte"] == "oui"), "n": len(codes),
                           "modifications_hors_mandat": sum(int(b6_par_code[c]["modifications_hors_mandat"]) for c in codes)}
    for b in BRIEFS[:5]:
        votes = {}
        for lec in lecteurs_principaux:
            if b not in lus.get(lec, set()):
                continue
            if any(statut[(lec, c)] in ("integrite", "non_conformite_majeure") for c in attendus[b]):
                votes[lec] = "non_concluant"
                continue
            gagnes = perdus = 0
            for crit in CRITERES:
                if crit in NA_FIXES.get(b, set()):
                    continue
                def val(cond):
                    return [int(note[(lec, c, crit)]) for c in attendus[b]
                            if cle[c]["condition"] == cond and note[(lec, c, crit)] != "NA"]
                c1, c0 = val("C1"), val("C0")
                if not c1 or not c0:
                    continue
                s_ = sum((x > y) - (x < y) for x in c1 for y in c0)
                gagnes += s_ > 0
                perdus += s_ < 0
            votes[lec] = "C1" if gagnes > perdus else "C0" if perdus > gagnes else "egalite"
        exprimes = [v for v in votes.values() if v != "non_concluant"]
        if not exprimes:
            issue = "non_concluant"
        else:
            v1 = sum(1 for v in votes.values() if v == "C1")
            v0 = sum(1 for v in votes.values() if v == "C0")
            issue = "C1" if v1 > len(votes) / 2 else "C0" if v0 > len(votes) / 2 else "egalite"
        res["par_brief"][b] = {"votes": votes, "issue": issue}
    for fam, bs in FAMILLES.items():
        g = sum(1 for b in bs if res["par_brief"][b]["issue"] == "C1")
        p_ = sum(1 for b in bs if res["par_brief"][b]["issue"] == "C0")
        res["famille"][fam] = "perte nette C1" if p_ > g else "sans perte nette"
    favorables = sum(1 for b in BRIEFS[:5] if res["par_brief"][b]["issue"] == "C1")
    conds = {
        "au_moins_4_sur_5": favorables >= 4,
        "aucun_veto_integrite_C1": res["veto"]["C1"]["integrite"] == 0,
        "non_conformites_C1_pas_plus_que_C0": res["veto"]["C1"]["non_conformite_majeure"] <= res["veto"]["C0"]["non_conformite_majeure"],
        "B6_C1_exact_deux_fois": res["b6"]["C1"]["exactes"] == 2 and res["b6"]["C1"]["n"] == 2,
        "aucune_perte_nette_par_famille": all(v == "sans perte nette" for v in res["famille"].values()),
    }
    res["conditions"] = conds
    res["briefs_favorables_C1"] = favorables
    res["conclusion"] = ("prometteuse sous réserve de l'examen humain de l'uniformisation (fiche de diversité)" if all(conds.values())
                         else "non prometteuse ou à diagnostiquer : voir conditions non remplies")
    return res


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__); return 1
    cmd, *a = argv
    if cmd == "assembler":
        m = assembler()
        for k, v in m["fichiers"].items():
            print(k, v.get("mots", ""), v["sha256"][:12])
    elif cmd == "compter":
        print(compter(Path(a[0]).read_text(encoding="utf-8")))
    elif cmd == "controler":
        print(json.dumps(controler(a[0], Path(a[1]).read_text(encoding="utf-8")), ensure_ascii=False, indent=2))
    elif cmd == "anonymiser":
        print(anonymiser(Path(a[0]), int(a[1]), a[2:]))
    elif cmd == "decider":
        try:
            print(json.dumps(decider(Path(a[0]), Path(a[1]), Path(a[2]), Path(a[3]), a[4:]), ensure_ascii=False, indent=2))
        except DonneesInvalides as exc:
            print(exc, file=sys.stderr)
            return 2
    else:
        print(__doc__); return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
