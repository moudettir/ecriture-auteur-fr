"""Mesures descriptives partagées par audit_fr.py et profil_reference.py.

Bibliothèque standard uniquement. Les mesures décrivent un texte ; elles ne
disent rien de son auteur ni de son origine.
"""

from __future__ import annotations

import re

VERSION = "0.3.2"
SCHEMA_PROFIL = "2"
import statistics as st
import unicodedata

try:  # facultatif : fréquences lexicales du français (pip install wordfreq)
    from wordfreq import zipf_frequency
except ImportError:  # pragma: no cover
    zipf_frequency = None

INVISIBLES = {
    "\u200b": "espace sans chasse (U+200B)",
    "\u200c": "antiliant sans chasse (U+200C)",
    "\u200d": "liant sans chasse (U+200D)",
    "\u2060": "gluon de mots (U+2060)",
    "\ufeff": "indicateur d'ordre des octets (U+FEFF)",
    "\u00ad": "trait d'union conditionnel (U+00AD)",
}
BIDI = {
    "\u200e": "marque gauche-droite (U+200E)",
    "\u200f": "marque droite-gauche (U+200F)",
    "\u202a": "U+202A", "\u202b": "U+202B", "\u202c": "U+202C",
    "\u202d": "U+202D", "\u202e": "U+202E",
    "\u2066": "U+2066", "\u2067": "U+2067", "\u2068": "U+2068", "\u2069": "U+2069",
}

# Formules souvent surreprésentées dans la prose générée en français.
# Jauge seulement : chacune est légitime quand elle porte un sens précis.
FORMULES = [
    ("il est important (essentiel) de noter / souligner", r"il est (?:important|essentiel|crucial|primordial) de (?:noter|souligner|rappeler)"),
    ("il convient de noter / souligner", r"il convient de (?:noter|souligner|rappeler)"),
    ("force est de constater", r"force est de constater"),
    ("dans un monde en constante évolution", r"dans un (?:monde|contexte) en (?:constante|perpétuelle) évolution"),
    ("à l'ère du numérique", r"à l['’]ère du numérique"),
    ("joue un rôle crucial / clé / essentiel", r"joue(?:nt)? un rôle (?:crucial|clé|essentiel|central|déterminant)"),
    ("pierre angulaire", r"pierre angulaire"),
    ("véritable levier", r"véritable levier"),
    ("un enjeu majeur", r"un enjeu (?:majeur|crucial|de taille)"),
    ("riche et varié", r"riche et (?:varié|diversifié)e?s?"),
    ("ouvre la voie / des perspectives", r"ouvre(?:nt)? (?:la voie|des perspectives)"),
    ("en définitive", r"en définitive"),
    ("en somme", r"en somme"),
    ("au cœur de", r"au cœur (?:de|du|des)"),
    ("s'inscrit dans", r"s['’]inscri(?:t|vent) dans"),
    ("dans le paysage", r"dans le paysage"),
    ("faire sens (calque)", r"faire sens"),
]
DENSITES = {
    "en effet": r"\ben effet\b",
    "notamment": r"\bnotamment\b",
    "par ailleurs": r"\bpar ailleurs\b",
    "ainsi": r"\bainsi\b",
    "permet(tent) de": r"\bpermet(?:tent)? de\b",
    "nous": r"\bnous\b",
    "je": r"\bje\b|\bj['’]",
    "on": r"\bon\b",
}
NEGATION_DEFENSIVE = r"\b(?:ne|n['’])\s*(?:constitue|signifie|représente|vise|cherche|prétend|remet)\w*\s+pas\b"
ANTITHESE = r"\b(?:il ne s['’]agit pas|non pas|ce n['’]est pas)\b[^.?!]{1,120}?\bmais\b"
TRIADE = r"\b\w+(?:\s+\w+){0,2},\s+\w+(?:\s+\w+){0,2}\s+et\s+\w+"

SENT_SPLIT = re.compile(r"(?<=[.!?…])[»\")\s\u00a0\u202f]*\s+(?=[«\"(]?[\s\u00a0\u202f]*[A-ZÀÂÉÈÊËÎÏÔÛÙÇ0-9+%])")


def normaliser(texte: str) -> str:
    return unicodedata.normalize("NFC", texte)


FIN_PHRASE = re.compile(r"[.!?…]")
LETTRE_ARABE = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF]")
LETTRE_LATINE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿœŒ]")


def paragraphes(texte: str) -> list[str]:
    """Blocs de texte. Une ligne est rattachée à la suivante seulement si elle ne finit pas par une ponctuation
    finale et que la suivante commence par une minuscule (retour à la ligne manuel au milieu d'une phrase).
    Les titres, numéros de section et entrées de liste restent des lignes séparées."""
    blocs: list[str] = []
    prec = ""
    for l in normaliser(texte).splitlines():
        l = re.sub(r"^\s*(?:\d+[.)]|[-*·•])\s+", "", l).replace("**", "").strip()
        if not l:
            if prec:
                blocs.append(prec); prec = ""
            continue
        if prec and not re.search(r"[.!?…:;»]\s*$", prec) and re.match(r"[a-zà-öø-ÿœ]", l):
            prec += " " + l
        else:
            if prec:
                blocs.append(prec)
            prec = l
    if prec:
        blocs.append(prec)
    return blocs


def _bloc_de_prose(b: str, min_mots: int) -> bool:
    n = len(b.split())
    if n >= 40 and not FIN_PHRASE.search(b):
        return False  # bloc long sans ponctuation finale : vers, table des matières, texte non ponctué
    if n >= min_mots:
        return True
    # paragraphe bref mais complet : au moins cinq mots et ponctuation finale
    return n >= 5 and bool(re.search(r"[.!?…]\s*[»\")]?\s*$", b))


def prose(texte: str, min_mots: int = 12) -> str:
    """Blocs de prose : paragraphes longs, ou brefs mais terminés par une ponctuation finale.
    Les titres (sans ponctuation finale) et les vers non ponctués sont écartés."""
    return " ".join(b for b in paragraphes(texte) if _bloc_de_prose(b, min_mots))


MOTS_FR = set("""le la les un une des du de et est que qui dans pour pas ne sur au aux il elle ils elles nous vous on
se ce cette ces son sa ses leur leurs avec par plus mais ou où sont été être avoir ont a été comme aussi très""".split())
MOTS_EN = set("""the of and to in is that for it with as was on are be by this were which from have has an at not
or but their they its been would can these there also than more""".split())


def langue_probable(texte: str) -> str:
    """Repérage local et grossier de la langue : 'fr', 'en', 'ar' ou 'indéterminée'.
    Ce n'est pas un identifiant de langue évalué ; il sert seulement à refuser les cas manifestes."""
    t = normaliser(texte)
    ar, la = len(LETTRE_ARABE.findall(t)), len(LETTRE_LATINE.findall(t))
    if ar and ar >= 0.2 * (ar + la):
        return "ar"
    toks = [w.lower() for w in re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿœŒ]+", t)]
    if len(toks) < 20:
        return "indéterminée"
    fr = sum(w in MOTS_FR for w in toks) / len(toks)
    en = sum(w in MOTS_EN for w in toks) / len(toks)
    if fr >= 0.12 and fr >= 2 * en:
        return "fr"
    if en >= 0.12 and en >= 2 * fr:
        return "en"
    return "indéterminée"


def _vers_probables(texte: str) -> float:
    """Part des mots situés dans des suites d'au moins trois lignes consécutives qui ne se rejoignent pas,
    commencent par une majuscule et ne dépassent pas 16 mots : disposition typique du vers."""
    lignes = normaliser(texte).splitlines()
    total = len(" ".join(lignes).split()) or 1
    dans_suite, suite = 0, []
    def clore():
        nonlocal dans_suite
        if len(suite) >= 3:
            dans_suite += sum(len(x.split()) for x in suite)
    for i, l in enumerate(lignes):
        l = l.strip()
        prec = lignes[i - 1].strip() if i else ""
        continuation = prec and not re.search(r"[.!?…:;»]\s*$", prec) and re.match(r"[a-zà-öø-ÿœ]", l)
        if l and len(l.split()) <= 16 and re.match(r"[«\"(]?[A-ZÀ-ÖØ-ÞŒ]", l) and not continuation:
            suite.append(l)
        else:
            clore(); suite = []
    clore()
    return dans_suite / total


def analysabilite(texte: str, type_texte: str = "auto") -> dict:
    """Dit si les mesures pour la prose française s'appliquent, et pourquoi pas sinon.
    type_texte : 'auto', 'prose' (déclaré par l'utilisateur) ou 'poesie' (abstention)."""
    t = normaliser(texte)
    if type_texte == "poesie":
        return {"applicable": False, "statut": "poésie déclarée",
                "raison": "mesures de prose non pertinentes pour la poésie ; lecture par vers et strophes"}
    langue = langue_probable(t)
    if langue == "ar":
        return {"applicable": False, "statut": "arabe",
                "raison": "texte majoritairement en arabe : les mesures de cet outil sont calibrées pour le français ; lecture humaine requise"}
    if langue == "en":
        return {"applicable": False, "statut": "langue non française",
                "raison": "le texte paraît rédigé en anglais : mesures calibrées pour le français"}
    total = len(t.split()) or 1
    non_ponct = sum(len(b.split()) for b in paragraphes(t) if len(b.split()) >= 40 and not FIN_PHRASE.search(b))
    if non_ponct / total > 0.5:
        return {"applicable": False, "statut": "vers ou texte non ponctué",
                "raison": "pas de phrases délimitées : longueurs et variation des phrases non calculables ; lire le rythme par vers ou strophes"}
    if type_texte != "prose" and _vers_probables(t) > 0.5:
        return {"applicable": False, "statut": "vers probables",
                "raison": "disposition en vers (lignes brèves à majuscule initiale) ; déclarer --type-texte prose si c'est une erreur"}
    n = len(mots(prose(t)))
    if n == 0:
        return {"applicable": False, "statut": "aucune prose", "raison": "aucun paragraphe de prose exploitable"}
    statut = "prose" if langue == "fr" else "prose, langue incertaine"
    return {"applicable": True, "statut": statut, "raison": "" if langue == "fr" else "langue française non confirmée par le repérage local"}


ABREVIATIONS = re.compile(r"(?:\b(?:M|MM|Mme|Mmes|Mlle|Dr|Pr|Me|St|Ste|p|pp|cf|éd|dir|vol|art|al|fig|tab|chap|coll|env|etc|av|apr|J\.-C|n°|no|vs|ex|resp|min|max|approx)\.|\b[A-Z]\.)$")


def phrases(p: str) -> list[str]:
    brut = [s.strip() for s in SENT_SPLIT.split(p) if s.strip()]
    fus: list[str] = []
    for s in brut:
        if fus and ABREVIATIONS.search(fus[-1]):
            fus[-1] += " " + s
        else:
            fus.append(s)
    garde = []
    for s in fus:
        lettres = [w for w in mots(s) if re.search(r"[A-Za-zÀ-ÖØ-öø-ÿœŒ]{2,}", w)]
        if not lettres:
            continue  # numéro de section isolé (« 2.2.6. »)
        if len(lettres) <= 5 and s.upper() == s:
            continue  # intertitre en capitales
        garde.append(s)
    return garde


def mots(p: str) -> list[str]:
    """Mots et nombres ; un nombre décimal (3,5 ou 3.5) compte pour un seul mot."""
    return re.findall(r"\d+(?:[.,]\d+)+|[A-Za-zÀ-ÖØ-öø-ÿœŒ0-9’'-]*[A-Za-zÀ-ÖØ-öø-ÿœŒ0-9]", p)


def compter(motif: str, p: str) -> int:
    return len(re.findall(motif, p, flags=re.IGNORECASE))


def mesures(texte: str, max_mots: int = 45, type_texte: str = "auto") -> dict:
    texte = normaliser(texte)
    a = analysabilite(texte, type_texte)
    if not a["applicable"]:
        return {"applicable": False, "statut": a["statut"], "raison": a["raison"], "mots_prose": 0, "phrases": 0}
    p = prose(texte)
    sents = phrases(p)
    longueurs = [len(mots(s)) for s in sents]
    n_mots = len(mots(p))
    pm = 1000 / n_mots
    m: dict = {"applicable": True, "statut": a["statut"], "mots_prose": n_mots, "phrases": len(sents)}
    if a["raison"]:
        m["reserve"] = a["raison"]
    if longueurs:
        moy = st.mean(longueurs)
        m.update(
            longueur_moyenne=round(moy, 1),
            longueur_mediane=st.median(longueurs),
            longueur_ecart_type=round(st.pstdev(longueurs), 1),
            coefficient_variation=round(st.pstdev(longueurs) / moy, 2) if moy else 0,
            part_phrases_longues=round(100 * sum(x > max_mots for x in longueurs) / len(longueurs), 1),
            part_phrases_breves=round(100 * sum(x < 10 for x in longueurs) / len(longueurs), 1),
        )
    m["phrases_ouvertes_par_nombre"] = [s[:80] for s in sents if re.match(r"^[«\"(]?\s*[0-9+%−-]", s)]
    m["tirets_cadratins_pour_mille"] = round(p.count("—") * pm, 2)
    m["tirets_demi_cadratins_pour_mille"] = round(p.count("–") * pm, 2)
    m["points_suspension_pour_mille"] = round(len(re.findall(r"…|(?<!\.)\.\.\.(?!\.)", p)) * pm, 2)
    m["parentheses_pour_mille"] = round(p.count("(") * pm, 2)
    m["questions_pour_mille"] = round(p.count("?") * pm, 2)
    m["guillemets_francais_pour_mille"] = round(p.count("«") * pm, 2)
    m["formules"] = {lib: compter(rx, p) for lib, rx in FORMULES if compter(rx, p)}
    m["formules_pour_mille"] = round(sum(m["formules"].values()) * pm, 2)
    m["densites_pour_mille"] = {k: round(compter(v, p) * pm, 2) for k, v in DENSITES.items()}
    m["negations_defensives"] = compter(NEGATION_DEFENSIVE, p)
    m["antitheses_non_pas_mais"] = compter(ANTITHESE, p)
    m["triades_pour_mille"] = round(compter(TRIADE, p) * pm, 2)
    m.update(variation(texte))
    return m


def typographie(texte: str) -> dict:
    t = normaliser(texte)
    sans_insecable = len(re.findall(r"(?<=\w) (?=[;:?!»])", t)) + len(re.findall(r"« (?=\w)", t))
    colle = len(re.findall(r"(?<=\w)[;?!](?=\s|$)", t))
    return {
        "espace_ordinaire_avant_signe_double": sans_insecable,
        "signe_double_sans_espace": colle,
        "apostrophes_droites": t.count("'"),
        "apostrophes_typographiques": t.count("’"),
        "invisibles": {nom: t.count(c) for c, nom in INVISIBLES.items() if t.count(c)},
        "controles_bidirectionnels": {nom: t.count(c) for c, nom in BIDI.items() if t.count(c)},
    }


INDICATEURS_PROFIL = [
    "longueur_moyenne", "coefficient_variation", "part_phrases_longues", "part_phrases_breves",
    "tirets_cadratins_pour_mille", "points_suspension_pour_mille", "parentheses_pour_mille",
    "questions_pour_mille", "guillemets_francais_pour_mille", "formules_pour_mille", "triades_pour_mille",
    "diversite_lexicale", "diversite_attaques", "trigrammes_repetes_pour_mille", "surprise_lexicale", "variation_surprise",
]


MOTS_OUTILS = set("""le la les l un une des du de d au aux et ou mais donc or ni car que qu qui quoi dont où ce cet cette ces
se s sa son ses leur leurs il elle ils elles on nous vous je j me m te t lui y en ne n pas plus est sont été être a ont avoir
dans par pour sur avec sans sous entre vers chez comme si tout tous toute toutes très aussi ainsi cela ceci""".split())


def _mots_pleins(phrase: str) -> list[str]:
    return [w.lower().strip("’'-") for w in mots(phrase) if len(w) > 3 and w.lower() not in MOTS_OUTILS]


def variation(texte: str) -> dict:
    """Dimensions de variation inspirées de ce que mesurent les détecteurs, lues comme qualités d'écriture.

    surprise lexicale : rareté moyenne des mots pleins (7 moins la fréquence Zipf du français) ;
    variation de la surprise : coefficient de variation de cette rareté d'une phrase à l'autre ;
    diversité lexicale : proportion moyenne de mots pleins distincts par fenêtre de 100 mots pleins ;
    diversité des attaques : part des phrases dont les deux premiers mots ne reprennent pas une attaque déjà vue ;
    trigrammes répétés : séquences de trois mots reprises à l'identique, pour mille mots.
    Ce sont des descriptions à comparer à des textes humains du même genre, jamais des cibles de score.
    """
    p = prose(normaliser(texte))
    sents = phrases(p)
    out: dict = {}
    pleins = [w for s in sents for w in _mots_pleins(s)]
    if len(pleins) >= 100:
        fen = [len(set(pleins[i:i + 100])) / 100 for i in range(0, len(pleins) - 99, 50)]
        out["diversite_lexicale"] = round(st.mean(fen), 3)
    attaques = [" ".join(s.lower().split()[:2]) for s in sents]
    if attaques:
        out["diversite_attaques"] = round(len(set(attaques)) / len(attaques), 3)
    toks = [w.lower() for w in mots(p)]
    tri = list(zip(toks, toks[1:], toks[2:]))
    if tri:
        from collections import Counter
        rep = sum(c - 1 for c in Counter(tri).values() if c > 1)
        out["trigrammes_repetes_pour_mille"] = round(1000 * rep / len(toks), 2)
    if zipf_frequency is not None:
        par_phrase = []
        for s in sents:
            ws = _mots_pleins(s)
            if len(ws) >= 3:
                par_phrase.append(st.mean(7 - zipf_frequency(w, "fr") for w in ws))
        if len(par_phrase) >= 3:
            moy = st.mean(par_phrase)
            out["surprise_lexicale"] = round(moy, 3)
            out["variation_surprise"] = round(st.pstdev(par_phrase) / moy, 3) if moy else 0
    return out


def version_wordfreq() -> str:
    """« absentes » ou « wordfreq X.Y.Z » : la version fait partie des paramètres comparés."""
    if zipf_frequency is None:
        return "absentes"
    try:
        from importlib.metadata import version
        return f"wordfreq {version('wordfreq')}"
    except Exception:  # noqa: BLE001
        return "wordfreq version inconnue"
