# Pilote B : matériaux et outils

Dossier distinct du skill (la base 0.3.2 n'est pas modifiée). Rien n'a été généré.

- `sources/` : noyau V0.4 (C1), mandats communs, six briefs fictifs, correction attendue de B6.
- `prompts/` : consignes exactes assemblées, `Bx_C0.txt` et `Bx_C1.txt` ; C1 = noyau, séparateur `---`, puis exactement le texte de C0.
- `MANIFESTE_GEL.json` : empreintes SHA-256 et longueurs. Toute modification d'une source ou d'une consigne change l'empreinte et annule le gel.
- `outils/pilote.py` : assembler, compter (règle G15-04), contrôler une sortie (longueur, B4, B6), anonymiser (tiers), décider (règle G15-05). Aide au lecteur, jamais juge de qualité.
- `formulaires/` : journal de génération, admissibilité, notation, retenue B6, diversité.
- `tests/` : `python3 -m unittest discover tests`.

Protocole autonome : [PROTOCOLE.md](PROTOCOLE.md). Il contient les règles, la grille, le déroulement et la décision ; les prompts exacts sont dans ce dossier.

## Correctifs des outils (avant lancement)

Les consignes, le noyau, les sources et `MANIFESTE_GEL.json` sont inchangés (empreintes revérifiées). Seuls `outils/pilote.py`, les tests et trois formulaires changent.

1. `decider` prend la clé du tiers (`CLE_A_SCELLER.json`) : brief et condition viennent de la clé, jamais des fiches. Contrôles bloquants : code inconnu, fiche d'admissibilité manquante ou dupliquée pour un brief lu, note manquante, dupliquée, vide ou hors échelle, sortie inadmissible notée, fiche B6 dupliquée ou manquante. Une sortie inadmissible rend le brief non concluant pour ce lecteur, qu'elle soit notée ou non. Usage : `python3 outils/pilote.py decider CLE_A_SCELLER.json notation.csv admissibilite.csv b6_retenue.csv L1 L2`.
2. Convention B6, fixée avant lecture : normalisation Unicode NFC et des fins de ligne, retrait d'une seule fin de ligne finale (celle du stockage) ; tout autre écart compte, y compris des espaces ou une ligne vide ajoutés au début ou à la fin.
3. Bornes de longueur en arithmétique entière : 225-385, 270-440, 450-770, 360-660, 342-495 ; seuil de 20 % : 200-420, 240-480, 400-840, 320-720, 304-540. Rang du dernier tiers en B4 : ceil(2N/3) en entiers.

Formulaires : les lecteurs ne saisissent plus le brief ni la condition (`notation.csv` : lecteur, code, critère, note, justification ; `admissibilite.csv` : lecteur, code, statut, motif ; `b6_retenue.csv` : code, exacte, modifications hors mandat, liste). Statuts admis : admissible, defaut_mineur, integrite, non_conformite_majeure.

Les contrôles de B4 restent des aides : lire les sorties. La décision automatique reste subordonnée à l'examen humain de la diversité.

## Statut dans le skill 0.4.0

Matériaux gelés (manifeste bda848204df9441dc210feec68906f8eebddfa58950c94b9bb6e41bdda3ee25f). Le noyau testé (`sources/noyau.txt`) correspond aux douze règles de `references/01-noyau.md`, dans une formulation figée pour l'essai. Limite méthodologique : un lot exécuté dans un environnement qui transmet mémoire et contexte est un pilote exploratoire d'usage contextualisé, distinct d'une validation générique contrôlée ; ses différences entre C1 et C0 ne démontrent ni effet causal isolé ni supériorité généralisable. L'expérimentation éclaire le développement ; elle ne le bloque pas.
