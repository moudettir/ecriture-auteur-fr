#!/usr/bin/env python3
"""Audit descriptif d'un texte français (diagnostic sans réécriture).

Usage :
    python3 audit_fr.py texte.txt [--profil profil.json --genre GENRE] [--max-mots 45] [--discours ecrit|oral]
        [--type-texte auto|prose|poesie] [--conventions regles.json] [--json]

Le rapport signale des faits mesurables (typographie, caractères invisibles,
longueur des phrases, formules convenues, figures) et, si un profil de
référence humaine est fourni, les écarts à ce profil. Il ne produit aucun
score d'origine du texte et n'a pas vocation à tromper un détecteur.

Codes de sortie : 0 rapport produit ; 2 texte trop court ou profil incompatible ;
3 mesures non applicables (texte arabe ou non français, poésie, vers probables, texte non ponctué).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fr_metrics import INDICATEURS_PROFIL, SCHEMA_PROFIL, VERSION, mesures, typographie, version_wordfreq  # noqa: E402
import conventions as conv  # noqa: E402


def compatibilite(profil: dict, max_mots: int, n_mots: int, discours: str = "ecrit",
                  genre: str | None = None) -> tuple[list[str], list[str]]:
    """Renvoie (refus, avertissements). Un refus bloque toute comparaison chiffrée.
    Aucune valeur ancienne n'est supposée : un paramètre absent du profil est un refus."""
    refus, avert = [], []
    par = profil.get("parametres")
    if not isinstance(par, dict):
        return ["profil sans paramètres enregistrés : à recalculer"], avert
    if par.get("schema_profil") != SCHEMA_PROFIL or par.get("version_outil") != VERSION:
        refus.append(f"profil de version {par.get('version_outil')} (schéma {par.get('schema_profil')}), "
                     f"audit en {VERSION} (schéma {SCHEMA_PROFIL}) : aucune migration documentée, profil à recalculer")
    for cle in ("langue", "situation", "type_texte", "decoupage", "max_mots", "taille_segment", "frequences_lexicales"):
        if cle not in par:
            refus.append(f"paramètre « {cle} » absent du profil")
    if par.get("langue", "fr") != "fr":
        refus.append(f"profil de langue {par.get('langue')}")
    if "situation" in par and par["situation"] != discours:
        refus.append(f"situation différente (profil {par['situation']}, texte {discours}) : écarts chiffrés non interprétables")
    if "type_texte" in par and par["type_texte"] != "prose":
        refus.append(f"profil de type {par['type_texte']}")
    if "max_mots" in par and par["max_mots"] != max_mots:
        refus.append(f"seuil de phrase longue différent (profil {par['max_mots']}, audit {max_mots})")
    if genre is None:
        refus.append("genre du texte non déclaré (--genre) : comparaison au profil impossible")
    elif profil.get("genre") != genre:
        refus.append(f"genre différent (profil {profil.get('genre')}, texte {genre})")
    taille = par.get("taille_segment", 1000)
    if n_mots < taille // 2:
        refus.append(f"texte de {n_mots} mots contre des segments de référence d'environ {taille} : longueurs non comparables")
    if "frequences_lexicales" in par and par["frequences_lexicales"] != version_wordfreq():
        avert.append(f"fréquences lexicales différentes (profil : {par['frequences_lexicales']} ; ici : {version_wordfreq()}) : surprise lexicale écartée")
    if profil.get("statut") == "exploratoire":
        avert.append("profil exploratoire : il ne représente pas le genre")
    avert += profil.get("avertissements", []) + ([profil["limite"]] if profil.get("limite") else [])
    return refus, avert


def ecarts(m: dict, profil: dict, seuil: float = 2.0) -> list[dict]:
    sorties = []
    for k in INDICATEURS_PROFIL:
        ref = profil.get("indicateurs", {}).get(k)
        if not ref or k not in m:
            continue
        if k in ("surprise_lexicale", "variation_surprise") and profil.get("_sans_surprise"):
            continue
        v, moy, et = float(m[k]), ref["moyenne"], ref["ecart_type"]
        if et == 0:
            if v != moy:
                sorties.append({"indicateur": k, "valeur": v, "reference": moy, "ecarts_types": None,
                                "note": "valeur constante dans la référence"})
            continue
        z = (v - moy) / et
        if abs(z) >= seuil:
            sorties.append({"indicateur": k, "valeur": v, "reference": moy, "ecarts_types": round(z, 1)})
    return sorties


def virgule(texte: str) -> str:
    """Virgule décimale française dans le rapport lisible (pas dans la sortie JSON)."""
    import re
    return re.sub(r"(?<=\d)\.(?=\d)", ",", texte)


NOTE_ORALE = ("Discours oral (soutenance, allocution, remerciements) : la reprise d'une formule, d'un nom ou d'un "
              "remerciement peut marquer l'implication et l'adresse au public. Les formules convenues, les répétitions "
              "et les séries de trois se jugent ici moment par moment (affectif, intellectuel, rituel), pas au compte.")


def rapport(m: dict, t: dict, e: list[dict] | None, max_mots: int, discours: str = "ecrit", avert: list[str] | None = None) -> str:
    L = []
    if m.get("reserve"):
        L.append("Réserve : " + m["reserve"] + ".")
    if discours == "oral":
        L.append(NOTE_ORALE)
    L.append(f"Prose analysée : {m['mots_prose']} mots, {m['phrases']} phrases.")
    if m["phrases"]:
        L.append(
            f"Phrases : moyenne {m['longueur_moyenne']} mots, médiane {m['longueur_mediane']}, "
            f"variabilité {m['coefficient_variation']} ; plus de {max_mots} mots : {m['part_phrases_longues']} % ; "
            f"moins de 10 mots : {m['part_phrases_breves']} %."
        )
    if m["phrases_ouvertes_par_nombre"]:
        L.append(f"Phrases ouvertes par un nombre ou un signe : {len(m['phrases_ouvertes_par_nombre'])}")
        L += [f"  · {s}" for s in m["phrases_ouvertes_par_nombre"][:10]]
    L.append(
        "Ponctuation pour mille mots : "
        f"tiret cadratin {m['tirets_cadratins_pour_mille']}, tiret demi-cadratin {m['tirets_demi_cadratins_pour_mille']}, "
        f"points de suspension {m['points_suspension_pour_mille']}, parenthèses {m['parentheses_pour_mille']}, "
        f"questions {m['questions_pour_mille']}, guillemets français {m['guillemets_francais_pour_mille']}."
    )
    if m["formules"]:
        L.append("Formules convenues relevées (à juger selon leur fonction, pas à supprimer d'office) :")
        L += [f"  · {k} : {v}" for k, v in m["formules"].items()]
    L.append(f"Négations défensives : {m['negations_defensives']} ; antithèses « non pas… mais » : {m['antitheses_non_pas_mais']} ; "
             f"séries de trois (repérage approximatif) pour mille mots : {m['triades_pour_mille']}.")
    L.append("Densités pour mille mots : " + ", ".join(f"{k} {v}" for k, v in m["densites_pour_mille"].items()) + ".")
    L.append(
        f"Typographie : espace ordinaire avant ; : ? ! » ou après « : {t['espace_ordinaire_avant_signe_double']} ; "
        f"signe double collé au mot : {t['signe_double_sans_espace']} ; apostrophes droites {t['apostrophes_droites']}, "
        f"typographiques {t['apostrophes_typographiques']}."
    )
    if t["invisibles"]:
        L.append("Caractères invisibles : " + ", ".join(f"{k} × {v}" for k, v in t["invisibles"].items()))
    if t["controles_bidirectionnels"]:
        L.append("Contrôles bidirectionnels (légitimes dans un texte arabe, à vérifier ailleurs) : "
                 + ", ".join(f"{k} × {v}" for k, v in t["controles_bidirectionnels"].items()))
    for a in avert or []:
        L.append("Avertissement : " + a)
    if e is not None:
        if e:
            L.append("Écarts d'au moins deux écarts-types au profil de référence :")
            for x in e:
                if x["ecarts_types"] is None:
                    L.append(f"  · {x['indicateur']} : {x['valeur']} (référence {x['reference']}, {x['note']})")
                else:
                    L.append(f"  · {x['indicateur']} : {x['valeur']} (référence {x['reference']}, {x['ecarts_types']} écarts-types)")
        else:
            L.append("Aucun écart d'au moins deux écarts-types au profil de référence.")
    L.append("Ces mesures décrivent le texte ; elles ne disent rien de son auteur.")
    return virgule("\n".join(L))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("fichier", type=Path, help="texte UTF-8, ou - pour l'entrée standard")
    ap.add_argument("--profil", type=Path)
    ap.add_argument("--max-mots", type=int, default=45)
    ap.add_argument("--discours", choices=["ecrit", "oral"], default="ecrit")
    ap.add_argument("--type-texte", choices=["auto", "prose", "poesie"], default="auto")
    ap.add_argument("--genre", help="genre du texte, obligatoire pour une comparaison à un profil")
    ap.add_argument("--conventions", type=Path, action="append", default=[], help="règles institutionnelles ou couche auteur (JSON) ; répétable")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    texte = sys.stdin.read() if str(args.fichier) == "-" else args.fichier.read_text(encoding="utf-8-sig", errors="replace")
    if len(texte.split()) < 30:
        print("Texte trop court (moins de 30 mots) : audit non pertinent.", file=sys.stderr)
        return 2
    regles, constats = [], []
    for chemin in args.conventions:
        try:
            regles.append(conv.charger(chemin))
        except (conv.ConventionsInvalides, json.JSONDecodeError, OSError) as exc:
            print(f"Conventions invalides ({chemin}) : {exc}", file=sys.stderr)
            return 2
    m = mesures(texte, args.max_mots, args.type_texte)
    if not m["applicable"]:
        print(f"Mesures non applicables ({m['statut']}) : {m['raison']}.", file=sys.stderr)
        return 3
    conflits = conv.conflits(regles)
    for r in regles:
        constats.append({"conventions": r.get("nom"), "constats": conv.verifier(texte, r)})
    t = typographie(texte)
    e, avert = None, []
    if args.profil:
        profil = json.loads(args.profil.read_text(encoding="utf-8"))
        refus, avert = compatibilite(profil, args.max_mots, m["mots_prose"], args.discours, args.genre)
        if refus:
            print("Comparaison au profil refusée : " + " ; ".join(refus) + ".", file=sys.stderr)
            return 2
        profil["_sans_surprise"] = any("surprise" in a for a in avert)
        e = ecarts(m, profil)
    if args.json:
        print(json.dumps({"version": VERSION, "discours": args.discours, "mesures": m, "typographie": t,
                          "avertissements": avert, "ecarts_profil": e, "conventions": constats, "conflits_conventions": conflits}, ensure_ascii=False, indent=2))
    else:
        print(rapport(m, t, e, args.max_mots, args.discours, avert))
        for r, c in zip(regles, constats):
            print(conv.rapport(c["constats"], r))
        for c in conflits:
            print("Conflit entre conventions : " + c)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
