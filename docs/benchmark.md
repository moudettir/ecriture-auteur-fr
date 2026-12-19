# Benchmark de l'existant (décembre 2026)

Relevé fait à partir des README, des fichiers SKILL.md consultés et des pages de registres de skills, entre le 17 et le 18 décembre 2026. Les chiffres d'installation et d'étoiles changent vite ; ils sont donnés comme repères.

## 1. Skills et outils d'écriture

| Projet | Langue | Approche | Fidélité | Voix | Évaluation publiée | Détecteurs | Ce que nous reprenons | Ce que nous écartons |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| blader/humanizer (MIT) | anglais | catalogue de motifs issu du guide Wikipedia, classés du plus fort au plus faible | affirmée | conservée | test à l'aveugle annoncé, méthode non décrite | ne vise pas les détecteurs | classement des motifs par force | logique de liste comme critère principal |
| conorbronsdon/avoid-ai-writing (MIT) | anglais | audit et réécriture ; table de remplacements à trois niveaux de densité ; mode détection seule ; profils de voix | affirmée | profils génériques | non | moteur de détection déterministe séparé | mode audit sans réécriture ; notion de densité plutôt que d'occurrence | table de remplacements mot pour mot |
| samber/humaniseur-fr | français | patrons propres au français, dont calques de l'anglais ; règle des trois signaux ; avertit contre les passes répétées | affirmée | « ajouter de la personnalité » | non | non | règle des trois signaux dans un même passage ; mise en garde contre les passes répétées | injection de personnalité non fondée sur l'auteur ; règle des 80 % qui laisse une part des consignes inappliquée |
| content-hygiene (MIT, 2026) | multilingue | caractères invisibles et homoglyphes ; métadonnées ; guide de voix ; estimateur stylométrique | stricte | « garder les aspérités utiles » | non | leviers explicites contre les détecteurs statistiques | hygiène des caractères ; préservation des marques de l'arabe ; guide de voix | leviers anti-détecteurs, paraphrase récursive, score comme objectif |
| Oskarhn/humanizer (MIT) | anglais, norvégien | édition de rapports ; préservation des faits, incertitudes, citations | stricte | conservée | comparaisons documentées | suit des scores de détecteurs avec une cible | rigueur de préservation | cible de score |
| Aboudjem/humanizer-skill (MIT) | anglais (README multilingue) | 55 motifs ; contrôle des nombres et dates perdus | contrôle automatique | cinq voix prédéfinies | 64 tests du CLI | score de 0 à 100 | contrôle des nombres perdus | score d'origine, voix prédéfinies |
| AdenCJM/writing-style (MIT) | anglais (Australie) | fidélité d'abord ; un échantillon de voix prime sur les règles | stricte | échantillon prioritaire | 29 tâches de régression | non | primauté de l'échantillon ; jeu de régression | aucun |
| MohammedAfifi0/human-structure (MIT) | arabe égyptien, anglais | structure plutôt que vocabulaire ; relecteur distinct avec critères | affirmée | dialectale | tests de l'auteur, non vérifiés | non | primauté de la structure ; relecteur distinct | transfert direct au français ou à l'arabe littéraire |
| sam-paech/slop-forensics et antislop (MIT) | anglais | profil de surreprésentation contre une base humaine | sans objet | sans objet | article ICLR 2026 | non | principe de la base humaine de référence | échantillonneur et entraînement (modèles ouverts seulement) |

## 2. Ce qu'aucun projet ne fait, à notre connaissance

Constats limités aux projets consultés :

1. **Référence humaine antérieure à l'IA, par genre et en français.** Les projets comparent à une liste de défauts ; aucun ne compare à un profil mesuré sur des textes humains du même genre, datés d'avant décembre 2022.
2. **Test de fonction des figures.** Les catalogues signalent l'antithèse, la série de trois ou la question rhétorique comme des marques de l'IA ; aucun ne propose de juger la fonction du procédé, alors que des prosateurs humains reconnus les emploient abondamment.
3. **Deux familles d'erreurs.** Aucun ne distingue les erreurs de rédaction (corrigées par un encadrant humain) et les erreurs d'assistance (statut, portée, mesure, références).
4. **Écrit scientifique francophone.** Aucun ne s'appuie sur la phraséologie scientifique attestée du français ni sur les normes de reporting.
5. **Littérature, philosophie et poésie avec garde-fous de genre.** L'essai hybride, la fin ouverte ou fermée, le vers verrouillé ne sont pas traités.
6. **Évaluation à l'aveugle préenregistrée.** Aucun ne fournit un protocole qui sépare lecteur humain, jugement de l'auteur et critique par modèle, avec règle de décision fixée d'avance.
7. **Refus explicite de toute visée anti-détecteur** combiné à une hygiène technique réelle.

## 3. Études et avis d'experts

| Source | Type | Apport |
| --- | --- | --- |
| Casal et Kessler (2023) | étude, relecteurs de revues de linguistique | sur des résumés courts, l'origine est mal reconnue même par des experts : l'exactitude prime sur le « naturel » |
| Russell et al. (2025) | étude, annotateurs experts | les lecteurs qui pratiquent l'IA pour écrire ou éditer sont les plus fiables ; ils s'appuient sur le lexique et sur des phénomènes plus complexes |
| Chakrabarty et al. (2025) | étude, écrivains professionnels | sept catégories d'édition sur lesquelles les écrivains s'accordent, dont clichés et exposition inutile |
| Chakrabarty et al. (2024) | étude, tests de créativité conçus avec des écrivains | les modèles évaluateurs ne s'accordent pas avec les experts : l'évaluation littéraire reste humaine |
| Sourati et al. (2026) | étude, plus de 880 000 textes | la réécriture par un modèle réduit la variabilité stylistique |
| Agarwal et al. (2025) | étude interculturelle | les suggestions d'un modèle rapprochent l'écriture de normes occidentales |
| COPE et grands éditeurs | positions officielles | un outil d'IA ne peut pas être auteur ; l'usage se déclare selon la politique de la revue |

## 4. Paroles publiques sur les réseaux et en vidéo

Observations, pas preuves. Les cours en ligne et publications consultés (Skillshare, LinkedIn, articles de blogs) convergent sur trois conseils : écrire d'abord ses idées, fournir à l'outil un nombre suffisant de textes réellement écrits par soi, réécrire la sortie plutôt que la publier telle quelle. Aucun ne fournit d'évaluation. Ces conseils sont cohérents avec le mode D1 et la couche auteur ; ils n'apportent pas d'élément nouveau qui modifierait l'architecture.

## 5. Logique des détecteurs

Les détecteurs courants (GPTZero, ZeroGPT, QuillBot, Turnitin, Originality.ai, Copyleaks, Pangram, Compilatio, Lucide.ai) reposent sur trois familles : mesures statistiques de prévisibilité (perplexité et sa variation, dite burstiness), classifieurs entraînés sur des textes étiquetés, filigranes inscrits à la génération. Leurs erreurs sont documentées, en particulier contre les auteurs non natifs. Le skill retient leur logique comme description d'une prose plate (prévisibilité, uniformité, répétition) et la transforme en dimensions de travail mesurées contre des textes humains (`references/14-variation-et-surprise.md`). Aucun projet consulté ne fait ce retournement ; les skills de type humanizer visent au contraire le score.

## 6. Cas de Philippe Meirieu

Une chronique de 2020 compte, selon un relevé automatisé, plus d'une vingtaine de questions, une douzaine de points de suspension, des tirets d'incise fréquents, une quarantaine de guillemets autour des notions, des antithèses, un chiasme, des anaphores et une gradation. Ces procédés figurent dans les catalogues de « marques de l'IA ». Ce cas fonde le test de fonction (`references/08-figures-et-fonctions.md`). Meirieu sert de référence du genre essai pédagogique, jamais de voix à imiter.
