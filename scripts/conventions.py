#!/usr/bin/env python3
"""Contrôle d'un texte français contre des conventions configurables (couche 2 ou 3).

Usage :
    python3 conventions.py texte.txt --conventions conventions/exemple-laboratoire-fictif.json [--json]

Le fichier de conventions décrit des règles d'une institution, d'une revue, d'un
encadrement ou d'un auteur. Le dépôt ne contient que des exemples fictifs ; les
règles réelles d'une personne ou d'un laboratoire restent hors du dépôt (dossier
prive/, ignoré par git) et ne sont chargées que sur demande.

Chaque constat est un signalement à examiner, jamais une correction automatique.
Format : voir conventions/schema.md.

Limites : contrôles par expressions régulières, sans analyse syntaxique ni repérage des
sections ; ils peuvent manquer des écarts et en signaler à tort. Une absence de
signalement ne prouve ni la conformité ni la qualité du texte.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fr_metrics import SENT_SPLIT, mots, normaliser, paragraphes, phrases, prose  # noqa: E402

TYPES = {"terme_exclu", "caractere_exclu", "phrase_ouverte_par_nombre", "longueur_max_phrase",
         "abreviation_developpee", "statistique_appariee", "motif_a_preciser", "separateur_decimal"}

MOTIFS_STAT = {
    "F": r"\bF\s*\(\s*\d+\s*[,;]\s*\d+(?:[.,]\d+)?\s*\)\s*=",
    "t": r"\bt\s*\(\s*\d+(?:[.,]\d+)?\s*\)\s*=",
    "chi2": r"(?:χ²|χ2|chi2)\s*\(",
    "p": r"\bp\s*[<=>≤≥]",
    "eta2p": r"η²p|η2p|ηp²|η²_p|eta2p",
    "eta2": r"η²|η2",
    "d": r"\bd\s*=",
    "ic": r"(?:IC|CI)\s*(?:à\s*)?95\s*%|\[\s*-?\d+(?:[.,]\d+)?\s*[,;]\s*-?\d+(?:[.,]\d+)?\s*\]",
    "V": r"\bV\s*=",
}
SIGLE = re.compile(r"\b[A-ZÉÈ]{2,7}s?\b")


class ConventionsInvalides(ValueError):
    pass


def charger(chemin: Path) -> dict:
    conf = json.loads(chemin.read_text(encoding="utf-8"))
    if not isinstance(conf, dict) or not isinstance(conf.get("regles"), list):
        raise ConventionsInvalides("objet JSON avec une liste « regles » attendu")
    if conf.get("portee") not in {"institution", "revue", "encadrement", "auteur"}:
        raise ConventionsInvalides("« portee » doit valoir institution, revue, encadrement ou auteur")
    for i, r in enumerate(conf["regles"]):
        if not isinstance(r, dict) or r.get("type") not in TYPES or not r.get("id"):
            raise ConventionsInvalides(f"règle {i} : « id » et « type » parmi {sorted(TYPES)} requis")
        portee = r.get("portee_texte", "texte" if r["type"] in ("terme_exclu", "caractere_exclu") else "prose")
        if portee not in ("texte", "prose"):
            raise ConventionsInvalides(f"règle {r['id']} : portee_texte doit valoir « texte » ou « prose »")
        if r["type"] == "motif_a_preciser":
            if not isinstance(r.get("motif"), str) or not r["motif"]:
                raise ConventionsInvalides(f"règle {r['id']} : « motif » textuel requis")
            try:
                re.compile(r["motif"])
            except re.error as exc:
                raise ConventionsInvalides(f"règle {r['id']} : expression régulière invalide ({exc})") from None
        if r["type"] == "terme_exclu" and (not isinstance(r.get("termes"), list) or not all(isinstance(t, str) and t for t in r["termes"])):
            raise ConventionsInvalides(f"règle {r['id']} : « termes » doit être une liste de textes non vides")
        if r["type"] == "caractere_exclu" and (not isinstance(r.get("caractere"), str) or not r["caractere"]):
            raise ConventionsInvalides(f"règle {r['id']} : « caractere » requis")
        if r["type"] == "longueur_max_phrase" and (not isinstance(r.get("max"), int) or isinstance(r.get("max"), bool) or r["max"] < 5):
            raise ConventionsInvalides(f"règle {r['id']} : « max » entier d'au moins 5 requis")
        if r["type"] == "separateur_decimal" and r.get("attendu", "virgule") not in ("virgule", "point"):
            raise ConventionsInvalides(f"règle {r['id']} : « attendu » doit valoir virgule ou point")
        if r["type"] == "statistique_appariee":
            for k in [r.get("test"), *r.get("exige", [])]:
                if k not in MOTIFS_STAT:
                    raise ConventionsInvalides(f"règle {r['id']} : statistique « {k} » inconnue ({sorted(MOTIFS_STAT)})")
    return conf


def _extrait(s: str, n: int = 90) -> str:
    s = " ".join(s.split())
    return s if len(s) <= n else s[:n - 1] + "…"


def verifier(texte: str, conf: dict) -> list[dict]:
    t = normaliser(texte)
    p = prose(t)
    sents = phrases(p)
    # portée « texte » : toutes les lignes, titres compris, découpées en phrases
    unites_texte = [u.strip() for b in paragraphes(t) for u in SENT_SPLIT.split(b) if u.strip()]
    out: list[dict] = []

    def unites(r):
        return unites_texte if r.get("portee_texte", "texte" if r["type"] in ("terme_exclu", "caractere_exclu") else "prose") == "texte" else sents

    def ajoute(r, extrait, detail=""):
        out.append({"regle": r["id"], "message": r.get("message", r["type"]) + (f" ({detail})" if detail else ""),
                    "extrait": _extrait(extrait)})

    for r in conf["regles"]:
        ty = r["type"]
        if ty == "terme_exclu":
            for terme in r.get("termes", []):
                for s in unites(r):
                    if re.search(r"(?<!\w)" + re.escape(terme) + r"(?!\w)", s, flags=re.IGNORECASE):
                        ajoute(r, s, terme)
        elif ty == "caractere_exclu":
            for s in unites(r):
                if r.get("caractere") and r["caractere"] in s:
                    ajoute(r, s, r["caractere"])
        elif ty == "phrase_ouverte_par_nombre":
            for s in sents:
                if re.match(r"^[«\"(]?\s*[0-9+%−-]", s):
                    ajoute(r, s)
        elif ty == "longueur_max_phrase":
            mx = int(r.get("max", 45))
            for s in sents:
                n = len(mots(s))
                if n > mx:
                    ajoute(r, s, f"{n} mots")
        elif ty == "abreviation_developpee":
            vus, exceptions = set(), set(r.get("exceptions", []))
            for m in SIGLE.finditer(p):
                sig = m.group(0).rstrip("s") if m.group(0).endswith("s") and len(m.group(0)) > 2 else m.group(0)
                if sig in vus or sig in exceptions:
                    continue
                vus.add(sig)
                avant, apres = p[max(0, m.start() - 2):m.start()], p[m.end():m.end() + 3]
                if re.match(r"\s*\(", apres):
                    continue  # sigle suivi d'une parenthèse : développement probable
                if avant.endswith("("):
                    # sigle entre parenthèses : simple indice ; vérifier que les initiales des mots précédents le forment
                    prec = re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿœŒ]+", p[max(0, m.start() - 160):m.start()])
                    initiales = "".join(unicodedata.normalize("NFD", w[0]).encode("ascii", "ignore").decode().upper()
                                        for w in prec if len(w) > 2)
                    it = iter(initiales[-3 * len(sig):])
                    if all(c in it for c in sig):
                        continue
                    ajoute(r, p[max(0, m.start() - 60):m.end() + 5], sig + " entre parenthèses, mais les mots précédents ne le développent pas manifestement")
                    continue
                ajoute(r, p[max(0, m.start() - 40):m.end() + 40], sig)
        elif ty == "statistique_appariee":
            for s in sents:
                if re.search(MOTIFS_STAT[r["test"]], s):
                    manque = [k for k in r.get("exige", []) if not re.search(MOTIFS_STAT[k], s)]
                    if manque:
                        ajoute(r, s, "absent de la phrase : " + ", ".join(manque))
        elif ty == "motif_a_preciser":
            for s in sents:
                if re.search(r.get("motif", "$^"), s, flags=re.IGNORECASE):
                    ajoute(r, s)
        elif ty == "separateur_decimal":
            attendu = r.get("attendu", "virgule")
            fautif = r"\b\d+\.\d+\b" if attendu == "virgule" else r"\b\d+,\d+\b"
            for s in sents:
                propre = s
                if r.get("sauf_statistiques", True):
                    for k in ("F", "t", "p", "eta2p", "eta2", "d", "ic", "V", "chi2"):
                        propre = re.sub(MOTIFS_STAT[k] + r"[^;)\]]*", " ", propre)
                if re.search(fautif, propre):
                    ajoute(r, s, f"séparateur décimal attendu : {attendu}")
    return out


def conflits(configs: list[dict]) -> list[str]:
    """Signale les paramètres contradictoires entre plusieurs fichiers de conventions chargés ensemble."""
    vus: dict[tuple, tuple] = {}
    out = []
    for c in configs:
        for r in c["regles"]:
            cle = None
            if r["type"] == "longueur_max_phrase":
                cle, val = ("longueur_max_phrase",), r.get("max")
            elif r["type"] == "separateur_decimal":
                cle, val = ("separateur_decimal",), r.get("attendu", "virgule")
            if cle is None:
                continue
            if cle in vus and vus[cle][0] != val:
                out.append(f"{cle[0]} : {vus[cle][0]} ({vus[cle][1]}) contre {val} ({c.get('nom')}) ; à trancher par l'auteur")
            vus.setdefault(cle, (val, c.get("nom")))
    return out


def rapport(constats: list[dict], conf: dict) -> str:
    L = [f"Conventions « {conf.get('nom', 'sans nom')} » (portée : {conf['portee']}) : {len(constats)} signalement(s)."]
    for c in constats:
        L.append(f"  · [{c['regle']}] {c['message']} : {c['extrait']}")
    L.append("Signalements à examiner selon le genre et le mandat ; aucune correction automatique. "
             "L'absence de signalement ne prouve ni la conformité ni la qualité.")
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("fichier", type=Path)
    ap.add_argument("--conventions", type=Path, action="append", required=True, help="répétable")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    confs = []
    for chemin in args.conventions:
        try:
            confs.append(charger(chemin))
        except (ConventionsInvalides, json.JSONDecodeError, OSError) as exc:
            print(f"Conventions invalides ({chemin}) : {exc}", file=sys.stderr)
            return 2
    texte = args.fichier.read_text(encoding="utf-8-sig", errors="replace")
    resultats = [{"conventions": c.get("nom"), "constats": verifier(texte, c)} for c in confs]
    if args.json:
        print(json.dumps({"resultats": resultats, "conflits": conflits(confs)}, ensure_ascii=False, indent=2))
    else:
        for c, r in zip(confs, resultats):
            print(rapport(r["constats"], c))
        for x in conflits(confs):
            print("Conflit entre conventions : " + x)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
