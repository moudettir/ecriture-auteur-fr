# 11. Références humaines antérieures à l'IA

## Principe

Un texte n'est pas comparé à une liste de défauts attribués à l'IA, mais à la façon dont les humains écrivaient le même genre avant l'IA. La date de coupure est décembre 2022, diffusion publique de ChatGPT. La même logique fonde les travaux qui mesurent les tournures surreprésentées dans les sorties des modèles par rapport à des bases humaines (voir `docs/sources.md`).

## Corpus repérés

| Genre | Ressource | Statut |
| --- | --- | --- |
| Écrit scientifique français | Scientext (Lidilem, Grenoble) : articles, thèses, communications ; environ 4,5 millions de mots ; interface ScienQuest | Existence vérifiée ; conditions d'accès à confirmer |
| Thèses et articles d'un domaine | theses.fr, HAL, archives institutionnelles : documents soutenus ou publiés avant 2022 | À constituer par domaine |
| Essai pédagogique | Textes d'auteurs du genre publiés sur leurs sites avant 2022 (par exemple meirieu.com) | Usage d'analyse seulement, droits d'auteur réservés |
| Littérature et poésie françaises | Frantext (abonnement) ; domaine public (Gallica, Wikisource) | Accès à confirmer pour Frantext |
| Arabe classique | OpenITI et sous-corpus KITAB | Existence vérifiée, accès libre |
| Poésie arabe | Arabic Poem Comprehensive Dataset (APCD) | Existence vérifiée ; licence à vérifier |
| Voix de l'auteur | Écrits personnels de l'auteur antérieurs à 2022 | Privés, hors dépôt |

## Construire un profil

```
python3 scripts/profil_reference.py --genre essai-pedagogique --sortie prive/profil-essai.json textes/*.txt
python3 scripts/audit_fr.py brouillon.txt --profil prive/profil-essai.json
```

Le profil donne, pour chaque indicateur (longueur et variabilité des phrases, ponctuation, formules, séries de trois), la moyenne et l'écart-type entre segments d'environ 1 000 mots. L'audit signale les écarts d'au moins deux écarts-types.

## Précautions

- Plusieurs auteurs par genre, pour qu'aucun style unique ne devienne la norme.
- Un profil issu d'un seul auteur décrit cet auteur, pas le genre.
- Les textes protégés servent à l'analyse personnelle ; ils ne sont ni redistribués ni versés dans le dépôt.
- Un écart au profil est une question à examiner, pas une faute.
