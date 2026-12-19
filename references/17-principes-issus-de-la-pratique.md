# 17. Principes issus de la pratique

Ces principes ont été tirés d'un travail réel d'accompagnement (premiers écrits universitaires corrigés par un encadrant, thèse en cours, soutenances, relectures critiques). Seuls les enseignements transférables figurent ici. Aucun document, aucune règle nominative, aucun échange de jury n'est reproduit ; les règles d'une personne ou d'un laboratoire se configurent dans une couche privée (`conventions/schema.md`).

## 1. Le diagnostic précède la correction, et l'accord précède la modification

Sur le texte d'un auteur en formation, présenter d'abord le diagnostic, puis des options (garder, ajuster, reformuler), et attendre un accord explicite avant de modifier. L'objectif n'est pas seulement un meilleur texte : c'est un auteur qui reste maître de sa voix et comprend ses choix.

## 2. Les erreurs d'un premier écrit forment des familles stables

La comparaison d'un premier mémoire et de sa version corrigée par un encadrant fait apparaître des familles récurrentes : accords et conjugaison, modalité mal réglée (affirmation trop forte ou trop faible), phrases sans verbe principal, sigles non développés ou mal ponctués, ponctuation, mots imprécis, généralisation abusive, redondance. Ces familles alimentent le registre d'erreurs (`09-registre-erreurs.md`, famille A).

Leçon inverse, tout aussi utile : le correcteur humain introduit parfois lui-même une formule convenue. Une correction n'est pas une amélioration par définition ; elle se juge comme le reste.

## 3. Les règles de présentation des résultats sont des conventions, à configurer

Règles fréquentes dans les sciences de l'éducation et du sport, à vérifier selon la revue ou l'institution :

- la section Résultats rapporte les données, sans interprétation ;
- chaque test est accompagné des éléments que la norme du plan exige (valeur, degrés de liberté, p, taille d'effet, intervalle), dans la même phrase quand c'est l'usage ;
- l'intervention est nommée, jamais réduite à « l'intervention » ;
- un sigle est développé à sa première occurrence ;
- aucune généralisation à une population plus large que l'échantillon ;
- la discussion compare étude par étude (accord, puis contraste, puis explication) ;
- l'ancrage dans le contexte local passe par des données, des politiques et des références situées, pas par la répétition du nom du pays.

Ces règles se déclarent dans un fichier de conventions (`conventions/`), contrôlable par `scripts/conventions.py`. Elles ne sont pas universelles : une phrase ouverte par un nombre est fautive pour certains laboratoires, acceptable pour d'autres revues.

## 4. Un seuil dépend de la langue et du genre

Une même personne peut avoir raison d'exiger des phrases de 45 mots au plus dans une thèse en français et de 30 mots au plus dans un article en anglais. Un seuil se déclare par langue et par genre, jamais une fois pour toutes.

## 5. Une préférence lexicale de lecteur est une règle de genre

Un encadrant peut attendre un mot qu'il associe à l'auteur, ou en refuser un autre. Ces préférences relèvent de la couche auteur ou de la couche institutionnelle, pour un genre précis. Elles ne deviennent jamais une fréquence imposée ailleurs, et ne justifient pas d'introduire un mot là où il n'a pas de fonction.

## 6. Les écrits antérieurs d'un auteur sont une référence privée

Les textes qu'un auteur a écrits avant l'usage des modèles (mémoire, rapport, articles) sont la meilleure référence de sa voix. Ils restent privés, ne s'utilisent qu'avec son accord explicite pour chaque usage, et ne figurent ni dans le dépôt, ni dans une archive, ni dans un profil diffusé. Une partie d'un texte ancien peut ne pas être de l'auteur (citations, définitions, passages co-écrits) : la délimiter avant toute mesure.

## 7. La soutenance est un genre à part

Remerciements, formule d'ouverture, accroche, annonce de plan, réponses aux questions : chaque moment a ses usages (`15-oral-implicite-et-moment.md`). Les leçons tirées d'une préparation réelle sont formalisées en cas fictifs (`evals/cas-fictifs.md`).

## 8. La relecture critique simulée aide, à condition de ne pas se prendre pour un jury

Simuler un rapporteur exigeant, une série de questions de jury ou une soutenance permet d'anticiper les objections. Ces exercices restent des outils de préparation (`16-revue-contradictoire.md`) ; leurs notes ne valent pas validation.
