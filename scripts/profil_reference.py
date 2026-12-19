#!/usr/bin/env python3
"""Construit un profil de référence à partir de textes humains d'un même genre et d'une même situation.

Usage :
    python3 profil_reference.py --genre essai-pedagogique --situation ecrit \
        --sources manifeste.json --sortie profil.json texte1.txt texte2.txt ...

Manifeste --sources (JSON, obligatoire) : une entrée par fichier avec
    fichier, auteur, titre, oeuvre (facultatif, regroupe les éditions d'une même œuvre),
    date (année entière sur quatre chiffres, antérieure à 2023), edition, langue ("fr"),
    type_texte ("prose"), droits (l'un de : domaine-public, licence-ouverte,
    autorisation-ecrite, usage-prive-autorise), source_droits (où le statut a été vérifié) ;
    avec licence-ouverte, le champ licence (ex. « CC BY 4.0 ») est exigé.
    Facultatif : decision_type_texte, justification écrite d'une décision humaine de traiter
    comme prose un texte que l'outil repère comme vers.
Toute valeur vide, nulle, booléenne ou « inconnue » bloque le profil. Les droits déclarés
ne valent pas preuve documentaire.

Segments : suites de phrases entières d'environ --taille-segment mots (jamais coupées
au milieu d'une phrase). Contrôles faits APRÈS exclusion des fichiers inexploitables :
au moins deux œuvres et deux auteurs distincts, pas de doublon de contenu, langue
française repérée. Aucun auteur ne fournit plus de la moitié des segments (plafond).
Sinon, le profil n'est produit qu'avec --exploratoire et porte cette mention.

Le profil décrit un corpus déclaré ; il ne certifie ni l'authenticité des métadonnées
ni l'origine humaine des textes.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import statistics as st
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fr_metrics import (INDICATEURS_PROFIL, SCHEMA_PROFIL, VERSION, analysabilite,  # noqa: E402
                        langue_probable, mesures, mots, normaliser, phrases, prose, version_wordfreq)

CHAMPS = ("fichier", "auteur", "titre", "date", "edition", "langue", "type_texte", "droits", "source_droits")
DROITS = {"domaine-public", "licence-ouverte", "autorisation-ecrite", "usage-prive-autorise"}
INCONNU = {"", "inconnu", "inconnue", "?", "n/a", "na", "none", "null", "nc", "non connu"}


def segments(texte: str, taille: int = 1000) -> tuple[list[str], int, int]:
    """Renvoie (segments, mots couverts, mots de prose). Coupe aux limites de phrase."""
    sents = phrases(prose(texte))
    segs, cour, n = [], [], 0
    for s in sents:
        cour.append(s)
        n += len(mots(s))
        if n >= taille:
            segs.append(" ".join(cour)); cour, n = [], 0
    if cour and n >= taille // 2:
        segs.append(" ".join(cour))
    couverts = sum(len(mots(x)) for x in segs)
    return segs, couverts, sum(len(mots(s)) for s in sents)


def _sans_doublon_de_cle(paires):
    d = {}
    for k, v in paires:
        if k in d:
            raise ValueError(f"clé « {k} » répétée dans une entrée du manifeste")
        d[k] = v
    return d


def valider_manifeste(chemin: Path, fichiers: list[Path]) -> dict:
    """Valide le manifeste ; lève ValueError avec la liste complète des erreurs."""
    brut = json.loads(chemin.read_text(encoding="utf-8"), object_pairs_hook=_sans_doublon_de_cle)
    entrees = brut.get("textes", []) if isinstance(brut, dict) else brut
    if not isinstance(entrees, list):
        raise ValueError("Manifeste : liste d'entrées attendue")
    par_nom, erreurs = {}, []
    for i, e in enumerate(entrees):
        if not isinstance(e, dict) or not isinstance(e.get("fichier"), str):
            erreurs.append(f"entrée {i} : objet avec un champ « fichier » textuel attendu"); continue
        if e["fichier"] in par_nom:
            erreurs.append(f"{e['fichier']} décrit deux fois dans le manifeste"); continue
        par_nom[e["fichier"]] = e
    for f in fichiers:
        e = par_nom.get(f.name)
        if e is None:
            erreurs.append(f"{f.name} absent du manifeste"); continue
        for c in CHAMPS:
            if c == "date":
                continue
            v = e.get(c)
            if not isinstance(v, str) or v.strip().lower() in INCONNU:
                erreurs.append(f"{f.name} : champ « {c} » manquant, non textuel ou inconnu")
        for c in ("oeuvre", "licence", "decision_type_texte", "uri"):
            if c in e and (not isinstance(e[c], str) or not e[c].strip()):
                erreurs.append(f"{f.name} : champ « {c} » présent mais non textuel ou vide")
        d = e.get("date")
        an = None
        if isinstance(d, int) and not isinstance(d, bool) and 1000 <= d <= 9999:
            an = d
        elif isinstance(d, str) and re.fullmatch(r"\d{4}", d.strip()):
            an = int(d)
        if an is None:
            erreurs.append(f"{f.name} : date « {d} » invalide (année entière sur quatre chiffres attendue)")
        elif an >= 2023:
            erreurs.append(f"{f.name} : date {an} postérieure à 2022, référence humaine non garantie")
        if isinstance(e.get("langue"), str) and e["langue"].strip().lower() != "fr":
            erreurs.append(f"{f.name} : langue déclarée « {e['langue']} », profil réservé au français")
        if isinstance(e.get("type_texte"), str) and e["type_texte"].strip().lower() != "prose":
            erreurs.append(f"{f.name} : type « {e['type_texte']} » ; seuls les textes en prose sont mesurés")
        dr = e.get("droits")
        if isinstance(dr, str) and dr.strip().lower() not in DROITS | INCONNU:
            erreurs.append(f"{f.name} : statut de droits « {dr} » hors liste ({', '.join(sorted(DROITS))})")
        if dr == "licence-ouverte" and not isinstance(e.get("licence"), str):
            erreurs.append(f"{f.name} : licence-ouverte sans champ « licence » exact")
    if erreurs:
        raise ValueError("Manifeste refusé :\n  " + "\n  ".join(erreurs))
    return par_nom


def empreinte_contenu(texte: str) -> str:
    return hashlib.sha256(" ".join(normaliser(texte).lower().split()).encode("utf-8")).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("fichiers", nargs="+", type=Path)
    ap.add_argument("--genre", required=True)
    ap.add_argument("--situation", choices=["ecrit", "oral"], default="ecrit")
    ap.add_argument("--sources", type=Path, required=True, help="manifeste JSON de provenance et de droits")
    ap.add_argument("--sortie", type=Path, required=True)
    ap.add_argument("--taille-segment", type=int, default=1000)
    ap.add_argument("--max-mots", type=int, default=45)
    ap.add_argument("--exploratoire", action="store_true", help="autorise un profil incomplet, étiqueté comme tel")
    args = ap.parse_args()

    try:
        manifeste = valider_manifeste(args.sources, args.fichiers)
    except (ValueError, json.JSONDecodeError, OSError) as exc:
        print(exc, file=sys.stderr)
        return 2

    retenus, exclus, empreintes, problemes, decisions = [], [], {}, [], []
    for f in args.fichiers:
        texte = f.read_text(encoding="utf-8-sig", errors="replace")
        a = analysabilite(texte, "auto")
        decision = manifeste[f.name].get("decision_type_texte")
        if not a["applicable"] and a["statut"] == "vers probables" and decision:
            a = analysabilite(texte, "prose")
            decisions.append({"fichier": f.name, "decision_type_texte": decision})
        if not a["applicable"]:
            exclus.append({"fichier": f.name, "raison": a["raison"]}); continue
        h = empreinte_contenu(texte)
        if h in empreintes:
            autre = empreintes[h]
            msg = f"{f.name} a le même contenu que {autre}"
            if manifeste[f.name]["auteur"] != manifeste[autre]["auteur"]:
                msg += " mais un auteur différent : provenance contradictoire"
            problemes.append(msg)
            exclus.append({"fichier": f.name, "raison": "doublon de contenu"}); continue
        empreintes[h] = f.name
        segs, couverts, total = segments(texte, args.taille_segment)
        if not segs:
            exclus.append({"fichier": f.name, "raison": "aucun segment de taille suffisante"}); continue
        lang = langue_probable(texte)
        retenus.append({"f": f, "segs": segs, "couverture": round(couverts / total, 3) if total else 0, "langue_reperee": lang})

    auteurs = {manifeste[r["f"].name]["auteur"].strip().lower() for r in retenus}
    oeuvres = {(manifeste[r["f"].name].get("oeuvre") or manifeste[r["f"].name]["titre"]).strip().lower()
               + "|" + manifeste[r["f"].name]["auteur"].strip().lower() for r in retenus}
    if len(auteurs) < 2:
        problemes.append(f"{len(auteurs)} auteur(s) distinct(s) après exclusions")
    if len(oeuvres) < 2:
        problemes.append(f"{len(oeuvres)} œuvre(s) distincte(s) après exclusions")
    non_fr = [r["f"].name for r in retenus if r["langue_reperee"] != "fr"]
    if non_fr:
        problemes.append("langue française non confirmée pour : " + ", ".join(non_fr))

    # plafond : aucun auteur au-delà de la moitié des segments
    par_auteur: dict[str, list] = defaultdict(list)
    for r in retenus:
        par_auteur[manifeste[r["f"].name]["auteur"].strip().lower()].extend((r["f"].name, s) for s in r["segs"])
    avant_plafond = {a: len(v) for a, v in par_auteur.items()}
    plafonnes = {}
    if len(par_auteur) >= 2:
        for aut, lst in par_auteur.items():
            autres = sum(len(v) for k, v in par_auteur.items() if k != aut)
            if len(lst) > autres:
                plafonnes[aut] = (len(lst), autres)
                par_auteur[aut] = lst[:autres]
    tous = [x for lst in par_auteur.values() for x in lst]
    if len(tous) < 3:
        print("Moins de trois segments exploitables : profil non calculé.", file=sys.stderr)
        for e in exclus:
            print(f"  exclu : {e['fichier']} ({e['raison']})", file=sys.stderr)
        return 2
    if problemes and not args.exploratoire:
        print("Profil de genre refusé :\n  " + "\n  ".join(problemes)
              + "\nCorrigez le corpus, ou relancez avec --exploratoire.", file=sys.stderr)
        return 2

    valeurs: dict[str, list[float]] = {k: [] for k in INDICATEURS_PROFIL}
    par_aut_val: dict[str, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))
    longueurs = []
    detail_auteurs: dict[str, dict] = {}
    for aut, lst in par_auteur.items():
        detail_auteurs[aut] = {"segments_disponibles": avant_plafond[aut], "segments_retenus": len(lst),
                               "selection": "premiers segments dans l'ordre des fichiers" if aut in plafonnes else "tous",
                               "mots": 0}
        for _, seg in lst:
            m = mesures(seg, args.max_mots, "prose")
            longueurs.append(m["mots_prose"])
            detail_auteurs[aut]["mots"] += m["mots_prose"]
            for k in INDICATEURS_PROFIL:
                if k in m:
                    valeurs[k].append(float(m[k]))
                    par_aut_val[k][aut].append(float(m[k]))

    def inter_auteurs(k):
        moy = [st.mean(v) for v in par_aut_val[k].values() if v]
        return round(st.pstdev(moy), 3) if len(moy) >= 2 else None

    profil = {
        "genre": args.genre,
        "statut": "exploratoire" if problemes else "genre",
        "problemes": problemes,
        "avertissements": [f"auteur plafonné : {n} segments ramenés à {k}" for n, k in plafonnes.values()],
        "parametres": {
            "version_outil": VERSION,
            "schema_profil": SCHEMA_PROFIL,
            "langue": "fr",
            "situation": args.situation,
            "type_texte": "prose",
            "taille_segment": args.taille_segment,
            "decoupage": "phrases entières",
            "max_mots": args.max_mots,
            "min_mots_paragraphe": 12,
            "frequences_lexicales": version_wordfreq(),
        },
        "cree_le": dt.date.today().isoformat(),
        "segments": len(tous),
        "longueur_segments": {"min": min(longueurs), "max": max(longueurs), "moyenne": round(st.mean(longueurs), 1)},
        "auteurs": len(par_auteur),
        "detail_auteurs": detail_auteurs,
        "decisions_humaines": decisions,
        "limite": "Deux auteurs sont un minimum de faisabilité, pas un échantillon représentatif du genre.",
        "fichiers_retenus": [{"fichier": r["f"].name, "segments": len(r["segs"]), "couverture": r["couverture"],
                              "langue_reperee": r["langue_reperee"]} for r in retenus],
        "fichiers_exclus": exclus,
        "sources": [{**{c: manifeste[f.name].get(c) for c in CHAMPS + ("oeuvre",)},
                     "sha256": hashlib.sha256(f.read_bytes()).hexdigest()} for f in args.fichiers],
        "indicateurs": {
            k: {"moyenne": round(st.mean(v), 3), "ecart_type": round(st.pstdev(v), 3), "n": len(v),
                "n_par_auteur": {a: len(x) for a, x in par_aut_val[k].items()},
                "ecart_type_inter_auteurs": inter_auteurs(k)}
            for k, v in valeurs.items() if len(v) >= 3
        },
        "note": "Description d'un corpus déclaré ; les écarts-types sont descriptifs, pas des tests de significativité.",
    }
    args.sortie.write_text(json.dumps(profil, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Profil « {args.genre} » ({profil['statut']}, {args.situation}) : {len(tous)} segments, {len(par_auteur)} auteurs, écrit dans {args.sortie}")
    for p in problemes + profil["avertissements"]:
        print("Avertissement : " + p, file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
