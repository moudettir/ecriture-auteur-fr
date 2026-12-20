# Architecture

```
SKILL.md                     noyau en douze règles, priorités, trois couches, déroulement
references/
  01-noyau.md                règles détaillées, démarche récursive, modes, profondeur
  02-mandat.md               opérations et éléments verrouillés
  03 à 06                    modules : scientifique, littéraire et philosophique,
                             traduction vers le français, professionnel et pédagogique
  07-langue-francaise.md     typographie, phraséologie, calques
  08-figures-et-fonctions.md figures jugées à leur fonction
  09-registre-erreurs.md     erreurs de rédaction (A) et d'assistance (B)
  10-couche-auteur-modele.md modèle de couche auteur (sans données réelles)
  11 à 17                    références humaines, évaluation, intégrité, variation,
                             oral et implicite, revue contradictoire, principes de pratique
  repertoire-lexical-fr.md   répertoire lexical par intentions
  expressions-naturelles-fr.md   locutions, registres et situations
  langue-partagee-et-reemploi.md  langue commune, sources et citation
  variation-francophone.md       langue seconde et variétés
  cohesion-progression-fr.md     reprises, relations, progression selon le genre
  synthese-paraphrase-fr.md      condensation, confrontation et attribution
  titres-seuils-et-fins.md        titre, introduction, résumé, légende et clôture
  lisibilite-humour-adresse.md    lectorat, ironie et conventions de désignation
  apports-litterature-arabe.md  procédés arabes et leurs pistes en français
  fiches/                    dix fiches opérationnelles ; carte des 17 dimensions dans docs/
conventions/                 format des règles configurables, exemple fictif
scripts/                     audit_fr, profil_reference, conventions, fr_metrics (base 0.3.2 gelée)
tests/                       tests des scripts
evals/                       cas pilotes, cas fictifs, cas-cohesion.md, cas-synthese.md, cas-seuils-et-adresse.md, pilote-b/ (consignes gelées, outils, tests)
docs/                        dimensions, microcorpus, sources, benchmark, parcours
```

## Trois couches

| Couche | Contenu | Où | Public |
| --- | --- | --- | --- |
| Noyau | principes généraux, fiches, répertoire | `SKILL.md`, `references/` | oui |
| Conventions | règles d'une revue, d'une institution, d'un encadrement | fichier JSON chargé par `--conventions` | exemple fictif seulement |
| Couche auteur | préférences d'une personne | `prive/` (ignoré par git) ou hors dépôt | jamais |

## Chargement progressif

Le modèle lit `SKILL.md`, puis seulement les fichiers utiles au mandat : un module de genre, quelques fiches, éventuellement le répertoire. Rien ne se charge en bloc. Les scripts sont facultatifs et descriptifs.

## Versions

La base technique (scripts, tests) est figée à 0.3.2 : la constante `VERSION` des scripts reste `0.3.2`, car elle sert à vérifier la compatibilité des profils. Le contenu rédactionnel du skill porte la version 1.0.0.
