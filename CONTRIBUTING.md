# Faire évoluer le skill

Le skill s'améliore par l'usage et les retours. Toute contribution respecte trois règles : intégrité (rien d'inventé, sources vérifiables), confidentialité (aucune donnée personnelle, aucun manuscrit, aucune règle nominative d'une personne réelle) et retenue (ne pas alourdir le noyau pour chaque défaut imaginable).

## Où ajouter quoi

| Apport | Emplacement | Format |
| --- | --- | --- |
| Une dimension ou une fonction d'écriture | `references/fiches/` | plan commun des fiches (voir `references/fiches/README.md`) |
| Une famille de mots, une tournure | `references/repertoire-lexical-fr.md` | intention, expression, registre, nuance, constructions, exemple original, contre-exemple, source, statut |
| Un procédé venu d'une autre littérature | `references/apports-litterature-arabe.md` ou un fichier du même type | procédé, exemple original ou citation brève dont les droits et l’édition sont documentés, fonction, piste en français |
| Une règle d'institution ou de revue | `conventions/` (exemple illustratif, sans attribution) ou hors dépôt | `conventions/schema.md` |
| Une préférence personnelle | couche auteur privée, hors dépôt | `conventions/schema.md`, `"portee": "auteur"` |
| Un texte de référence | `docs/microcorpus.md` | référence et édition seulement, jamais le texte |
| Un cas d'essai | `evals/` | dossier fictif, invariants, bonne et mauvaise réponse |
| Une source scientifique | `docs/sources.md` | référence complète, statut de preuve, limite |

## Droits des œuvres

Respecter [la politique de consultation et de citation](docs/droits-et-sources.md). Le statut d’une œuvre n’autorise pas automatiquement la copie de ses éditions, traductions ou commentaires. Si le droit ou la provenance est incertain, proposer un lien ou un exemple original fictif. Ne jamais importer de corpus ni de passage non autorisé.

## Niveau de preuve

Distinguer : étude empirique (préciser langue, genre, échantillon), théorie, tradition rhétorique, guide institutionnel, observation d'usage. Une étude en anglais ne vaut pas preuve pour le français. Un témoignage public est un signal, pas une preuve.

## Tests

`python3 -m unittest discover tests` (scripts d'audit) et `cd evals/pilote-b && python3 -m unittest discover tests` (outils du pilote). Les scripts de la base technique 0.3.2 sont gelés : on ne les modifie que pour un défaut d'intégrité, de confidentialité ou une régression démontrée, avec test à l'appui.

## Ce qui n'entre jamais

Score d'humanité, contournement de détecteurs, fautes introduites pour paraître humain, imitation d'une voix individuelle vivante, textes protégés recopiés, données personnelles.
