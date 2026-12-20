# Conventions configurables : format et usage

Le skill distingue trois couches.

1. **Noyau public** (`SKILL.md`, `references/`) : principes généraux, valables pour tout auteur.
2. **Conventions institutionnelles** (ce dossier) : règles d'une revue, d'une école doctorale, d'un laboratoire ou d'un encadrement. Elles se chargent sur demande, pour un genre donné.
3. **Couche auteur privée** : règles et préférences propres à une personne. Même format que les conventions, avec `"portee": "auteur"`. Elle se range dans `prive/` (ignoré par git) ou hors du dépôt, et n'entre jamais dans une archive ou une publication.

Le dépôt contient des jeux de règles illustratifs pour institutions fictives. Ils peuvent recouper des pratiques réelles généralisées, ne constituent pas des règlements officiels et ne sont attribués à aucune personne nommée. Aucun extrait de manuscrit ni échange de jury.

## Format

```json
{
  "nom": "texte libre",
  "portee": "institution | revue | encadrement | auteur",
  "langue": "fr",
  "genres": ["these", "article"],
  "provenance": "d'où viennent ces règles (document, date) ; provenance et statut illustratif dans le dépôt",
  "regles": [ { "id": "...", "type": "...", "message": "...", ... } ]
}
```

| type | paramètres | ce qui est signalé |
| --- | --- | --- |
| `caractere_exclu` | `caractere` | phrase contenant ce caractère |
| `terme_exclu` | `termes` (liste) | phrase contenant un terme, mot entier, sans casse |
| `phrase_ouverte_par_nombre` | aucun | phrase commençant par un chiffre, un signe ou un pourcentage |
| `longueur_max_phrase` | `max` | phrase de plus de `max` mots |
| `abreviation_developpee` | `exceptions` | première occurrence d'un sigle ni entre parenthèses ni suivie d'une parenthèse |
| `statistique_appariee` | `test`, `exige` | phrase où figure le test sans les éléments exigés ; clés : F, t, chi2, p, eta2p, eta2, d, ic, V |
| `motif_a_preciser` | `motif` (expression régulière) | phrase où figure le motif (ex. une formule à préciser) |
| `separateur_decimal` | `attendu` (virgule ou point), `sauf_statistiques` | nombre décimal avec l'autre séparateur |

## Portée et limites

- Champ facultatif `portee_texte` : `texte` (toutes les lignes, titres compris) ou `prose` (paragraphes de prose seulement). Par défaut, `texte` pour `terme_exclu` et `caractere_exclu`, `prose` pour les autres types.
- Les expressions régulières et les paramètres sont validés au chargement ; une configuration invalide est refusée en entier.
- Un sigle suivi d'une parenthèse est présumé développé ; un sigle entre parenthèses n'est accepté que si les initiales des mots qui précèdent le forment. Ce n'est qu'un indice.
- Plusieurs fichiers peuvent être chargés ensemble (`--conventions` répété) ; les paramètres contradictoires (longueur maximale, séparateur décimal) sont signalés comme conflits à trancher par l'auteur.
- Contrôles par expressions régulières, sans analyse syntaxique ni repérage des sections : ils peuvent manquer des écarts et en signaler à tort. Une absence de signalement ne prouve ni la conformité ni la qualité.

## Principes d'usage

- **Une convention n'est pas une vérité.** « Pas de phrase ouverte par un nombre » est une règle de certains laboratoires, pas une erreur universelle. Elle ne vaut que pour le genre et l'institution déclarés.
- **Les normes de reporting priment.** Pour les exigences statistiques, consulter la norme du plan d'étude (CONSORT, PRISMA, STROBE, etc., réseau EQUATOR) et la revue visée. Une règle « F avec η²p » ne s'applique pas mécaniquement à toutes les analyses ; ne jamais inventer une valeur manquante : signaler son absence.
- **Les préférences lexicales d'un lecteur institutionnel** (un mot qu'un encadrant attend, un mot qu'il refuse) se déclarent pour un genre précis, jamais comme fréquence imposée ailleurs.
- **Désignation des personnes.** Une revue, une institution ou un auteur peut déclarer ses usages (féminisation, termes collectifs, doublets, ponctuation) dans le mandat ou un document de conventions. Les vérifications linguistiques de fond restent manuelles ; ne pas inventer un type JSON que le script ne prend pas en charge. Voir `../references/lisibilite-humour-adresse.md`.
- **Ordre de préséance** : intégrité, puis mandat, puis conventions obligatoires (revue, institution), puis couche auteur, puis usages du genre. Un conflit entre deux couches se signale ; il ne se tranche pas en silence.

## Commandes

```
python3 scripts/conventions.py texte.txt --conventions conventions/exemple-laboratoire-fictif.json
python3 scripts/audit_fr.py texte.txt --conventions prive/mes-regles.json
```
