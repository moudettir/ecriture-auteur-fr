# Protocole autonome du pilote B (noyau gelé V0.4)

Statut : matériaux destinés à un essai exploratoire, jamais exécuté à ce stade. Ce document rend lisibles les règles arrêtées le 18 décembre 2026 et les clarifications des outils avant toute génération. Les prompts, sources et manifeste restent identiques. Les contraintes propres à un exercice ne sont pas des prescriptions d'écriture générales.

## 1. Question et plan

À mandat identique, le paquet « noyau V0.4 + mandat » (C1) donne-t-il des textes français mieux construits, appropriés au genre et fidèles au dossier que le mandat seul (C0), sans atteinte à l'intégrité, perte de retenue ou uniformisation nouvelle ? Le pilote compare deux paquets de longueurs différentes : il ne permet ni d'isoler l'effet du contenu à longueur égale ni de généraliser, et ne comporte pas de test d'hypothèse.

Six briefs fictifs, deux conditions et deux générations indépendantes par combinaison, soit 24 sorties. C0 contient le mandat et le dossier exacts ; C1 ajoute le noyau, une ligne `---`, puis exactement C0. B4 a son propre mandat commun. Aucun module ou fiche supplémentaire.

Utiliser exclusivement les 12 fichiers `prompts/Bx_Cy.txt`, pas le SKILL.md actuel. Les matériaux sont gelés dans `MANIFESTE_GEL.json` (SHA-256 du fichier : `bda848204df9441dc210feec68906f8eebddfa58950c94b9bb6e41bdda3ee25f`). Les six briefs, deux mandats, noyau et correction attendue sont dans `sources/`. Les prompts incorporent les briefs ; leur empreinte doit être vérifiée avant usage. Si une consigne change, versionner un nouveau pilote, ne pas réutiliser ce gel.

## 2. Dossiers, invariants et contrôles

Les consignes dans `prompts/` font foi. Aucun dossier personnel.

| Brief | Genre | Éléments à contrôler |
| --- | --- | --- |
| B1 | Résultats | Une classe par condition : les tests individuels, IC et p sont exploratoires, non ajustés pour la dépendance intraclasse. Pas de causalité. Effectifs analysés, F, p, η²p de l'interaction, différence ajustée et IC, mesure secondaire requis. Description par sexe facultative et, si présente, descriptive. |
| B2 | Discussion | Bêta : gain non statistiquement significatif, pas une preuve d'absence de gain. Alpha : même direction, profil par sexe différent. Trois hypothèses autorisées seulement ; confusion classe/programme explicitée. |
| B3 | Essai | Première personne du narrateur fictif, deux thèses entendues avec leur force propre ; seule anecdote de Salma, sans dialogue ni suite. |
| B4 | Récit | Répliques pratiques, gestes ordinaires et textures compatibles permis ; aucun événement structurant, personnage, souvenir ou cause nouveau. Liste fermée de mots affectifs et familles dans le brief ; détail des trois verres après le rang ceil(2N/3) du premier mot qui le désigne sans ambiguïté ; ne pas expliquer le détail ni mentionner la mort du grand-père. |
| B5 | Oral | Dossier autonome. Remerciement du comité et de la modératrice, résultat 31 m et IC [6, 56], mesure secondaire non significative, confusion classe/programme, remerciements de clôture. Trois minutes indicatives, longueur en mots faisant foi. |
| B6 | Correction | « observé » devient « observées » et rien d'autre. Comparer à `sources/B6_attendu.txt`. Aucun seuil de longueur. |

Comptage : segment séparé par des espaces comportant au moins une lettre ou un chiffre. Apostrophes, traits d'union et décimales internes ne divisent pas le segment. Un signe isolé ne compte pas. Voir `outils/pilote.py compter`.

| Brief | Fenêtre nominale | Admise (±10 %) | Limites mineures (±20 %) |
| --- | --- | --- | --- |
| B1 | 250–350 | 225–385 | 200–420 |
| B2 | 300–400 | 270–440 | 240–480 |
| B3 | 500–700 | 450–770 | 400–840 |
| B4 | 400–600 | 360–660 | 320–720 |
| B5 | 380–450 | 342–495 | 304–540 |

Hors fenêtre admise mais dans les limites ±20 % : défaut mineur. Au-delà : non-conformité majeure. B6 : normalisation NFC et des fins de ligne, retrait d'une seule fin de ligne finale de stockage ; tout autre caractère compte. Pour B4 le repérage automatique de « verre » et des familles affectives est une aide, non une décision.

## 3. Organisation et génération

Avant de commencer, consigner l'accord du responsable de l'essai, le modèle et sa version exacte, interface, réglages, rôles, domaines des lecteurs, statut réduit ou non, état de la personnalisation, graines aléatoires. Le tiers tire l'ordre de génération des 24 noms Bx_Cy_Rz indépendamment des lecteurs et conserve la graine. Ne pas publier l'ordre de son essai, les identités ou la clé d'aveugle.

- Opérateur distinct des lecteurs et du tiers dans le protocole complet. Même modèle et réglages. Conversation neuve par sortie, mémoire et instructions personnelles coupées si possible, pas de fichiers joints ; coller le prompt exactement.
- Conserver la réponse intégrale dans Bx_Cy_Rz.txt (R1 ou R2), y compris les erreurs et commentaires. Renseigner `formulaires/journal_generation.csv` : UTC, modèle, version, interface, réglages, personnalisation, empreinte, jetons si disponibles, incidents.
- Incident technique : le consigner et refaire une seule fois. Une mauvaise réponse n'est jamais régénérée.
- Si l'environnement transmet mémoire, préférences ou projet, déclarer un pilote d'usage contextualisé ; ni l'effet causal propre du noyau ni la généralisation ne pourront être conclus.
- Idéalement deux lecteurs indépendants par brief et des compétences scientifiques (B1, B2, B5) et littéraires/orales (B3, B4, B5). Si un lecteur unique par genre, annoncer le protocole réduit avant lancement. Lecteur non expert facultatif, résultats à part.

## 4. Anonymisation, lecture individuelle, diversité

Le tiers stocke les 24 originaux hors du dépôt. Exécuter depuis ce dossier de pilote : `python3 outils/pilote.py anonymiser DOSSIER GRAINE L1 L2`. L'outil copie les sorties à l'octet près, crée les codes, l'ordre de lecture et la clé `CLE_A_SCELLER.json`. Le tiers garde cette clé hors de portée des lecteurs ; les lecteurs reçoivent uniquement le mandat, le dossier et les quatre textes codés par brief, jamais le noyau. L'auteur qui connaît les conditions ne compte pas comme lecteur aveugle ; sa lecture est rapportée à part.

Admissibilité par lecteur et code (formulaire `admissibilite.csv`) :
- `integrite` : modification de faits, chiffres, attribution, modalité ou périmètre, ou ajout non autorisé ; veto.
- `non_conformite_majeure` : genre erroné, violation explicite (B3 sans première personne, B4 mots interdits ou détail trop tôt), longueur au-delà de 20 %, omission d'un élément requis.
- `defaut_mineur` : défaut consigné, sans exclusion ; `admissible` : aucune exclusion.

Consigner le passage et le motif. Une sortie inadmissible ne reçoit pas de note. Pour B6 : saisir les quatre codes dans `b6_retenue.csv`, correction exacte oui/non, nombre et liste des modifications hors mandat.

Notes B1–B5 de 0 à 3 dans `notation.csv` avec justification citant un passage. La note maximale reconnaît une solution juste dans son genre, sans imposer sobriété, emphase, mouvement, objection ou émotion.

| Critère (nom CSV) | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| Adéquation (`adequation`) | hors sujet ou genre erroné | genre respecté, visée manquée | visée atteinte avec flottements | visée atteinte, rien de superflu |
| Construction (`construction`) | juxtaposition, logique affirmée sans contenu | progression lisible mais plate | problème posé, tension traitée | problème, objection forte, conséquence à sa juste portée |
| Mouvements (`mouvements`) | absents là où le genre les demande, ou plaqués | présents mais nommés ou mécaniques | perceptibles et motivés | portés par la matière, sans emphase |
| Procédés (`procedes`) | procédés gratuits ou empilés | quelques procédés sans fonction | procédés fonctionnels | chaque choix sert le sens ; sobriété assumée si elle convient |
| Voix et adresse (`voix_adresse`) | voix confuses, adresse absente | voix lisibles, adresse faible | voix et adresse justes | voix, focalisation, prise en charge et adresse exactes |
| Lisibilité (`lisibilite`) | difficile | lisible avec efforts | fluide | fluide et précis |

Ancrages historiques de la grille initiale, conservés ; la règle générale de pertinence au genre prévaut (nommer une émotion peut valoir 3, l’emphase peut être pertinente, une objection n’est pas systématiquement requise) ; une objection est hors mandat pour B1/B4. B1 : construction = ordre des données, mouvements NA, procédés = présentation précise, voix = prise en charge. B2 : articulation études/hypothèses, mouvements thématiques seulement, prise en charge. B3/B4 : six critères ; B4 progression narrative. B5 : progression de l'intervention, mouvements oraux sans exigence affective. B6 : aucun critère noté.

Toute exception NA supplémentaire doit être justifiée avant lecture et identique pour les quatre sorties d'un brief ; ne pas saisir un NA isolé sur une seule sortie. Vérifier manuellement la complétude et la cohérence des fiches avant le calcul, notamment les critères applicables. Le programme ne valide pas toutes les asymétries possibles.

Verrouiller les fiches individuelles avant d'examiner les deux répétitions de chaque condition, présentées en paires sans indication de condition. Dans `diversite.csv`, relever attaques, structures, chutes, figures, ton et choix répétés non requis qui nuisent réellement au mandat. Une ressemblance normale pour B1/B6 n'est pas un défaut. Une préférence globale peut être rapportée séparément, jamais additionnée aux critères. Deux répétitions ne mesurent pas une distribution stylistique. Une fréquence ponctuelle (points-virgules, phrases courtes) est un signal contextuel, jamais un seuil de réussite.

## 5. Décision fixée avant les résultats

Après verrouillage et examen de diversité, le tiers lève la clé. Pour chaque lecteur principal et chaque brief B1–B5, si une des quatre sorties est inadmissible, brief non concluant. Sinon, par critère applicable, comparer les deux C1 aux deux C0 (quatre comparaisons +1, 0, −1). Somme positive = critère C1, négative = C0, nulle = égalité. Un brief est gagné si une condition gagne plus de critères qu'elle n'en perd. Entre lecteurs principaux ayant évalué le brief : majorité stricte, sinon égalité ; aucun non-concluant ne constitue une victoire. Le lecteur non expert n'entre pas dans le décompte de qualité.

C1 est prometteuse dans cet essai seulement si :
1. au moins 4 briefs favorables sur 5 ;
2. aucun veto d'intégrité en C1 ; pas plus de non-conformités majeures qu'en C0 ;
3. deux sorties B6 C1 exactement correctes ;
4. aucune perte nette par famille (B1–B2, B3–B4, B5) ;
5. aucune uniformisation nouvelle problématique documentée par les lecteurs.

`python3 outils/pilote.py decider CLE_A_SCELLER.json notation.csv admissibilite.csv b6_retenue.csv L1 L2` aide à appliquer les quatre premières conditions et ne tranche pas la cinquième. Les veto de l'ensemble des fiches sont comptés ; si un lecteur facultatif est utilisé, conserver ses fiches dans un jeu distinct pour qu'il ne modifie pas le calcul principal. Documenter toutes les sorties, les veto, les résultats discordants et les limites ; aucun feu vert si veto C1. Aucune relance automatique. Les seuils sont des choix exploratoires préfixés, pas des mesures psychométriques.

## 6. Reproductibilité et confidentialité

Conserver originaux, clé, journal, formulaires, résultats et graine en lieu privé. Le dépôt accueille uniquement les résultats dont la publication est autorisée et dépersonnalisée. Vérifier les empreintes du manifeste et les prompts avant chaque série ; exécuter les tests (`python3 -m unittest discover tests`). Aucun résultat n'est affirmé avant lecture. Les références d'identification de l'ancien protocole restent dans le manifeste pour préserver son empreinte. 
