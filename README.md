# Écriture d'auteur en français

Skill pour agents d'IA compatibles avec le format SKILL.md (Claude et outils équivalents), consacré à l'écriture en français : textes scientifiques, littéraires, philosophiques, pédagogiques et oraux. Il aide à rédiger, réviser, diagnostiquer, synthétiser, paraphraser avec attribution et traduire vers le français, en construisant la pensée et en préservant la voix de l'auteur et l'exactitude.

**Version 1.0.0 — première version publique consolidée.** Le périmètre initial de rédaction française est constitué : 17 dimensions, 12 règles de noyau, ressources à charger selon le mandat, conventions et couche auteur séparées. Le projet entre en phase d'usage et de maintenance. Les 49 tests mécaniques contrôlent les scripts et outils d'évaluation ; aucune étude contrôlée de l'efficacité rédactionnelle du skill n'a encore été menée. Les cas fictifs et le pilote B restent disponibles pour la lecture humaine.

## Ce qui le distingue

- **La pensée avant la phrase.** Quatre questions avant d'écrire, quatre niveaux de profondeur, signes de pensée creuse ; exemples à faits constants où seule l'organisation de la pensée change.
- **Continuité du sens.** Cohésion des reprises, progression thématique, relations réellement fondées entre les phrases et construction du texte selon son genre, sans contraindre la prose à un modèle linéaire.
- **Synthèse et paraphrase.** Comprendre, hiérarchiser, rapprocher les sources sans confondre leurs apports ; conserver les nuances et les attributions plutôt que changer artificiellement les mots.
- **Titres, seuils, fins et adresse.** Écrire ou préserver une entrée, un résumé, une légende et une conclusion adaptés au genre ; lisibilité, ironie, humour et désignation selon le mandat.
- **Des fiches par dimension**, chacune avec exemple réussi, version aplatie, contre-exemple et test humain : construction, mouvements, affect, voix, implicite, rythme, rhétorique, lexique et incarnation, situation d'énonciation, diversité.
- **Fonction avant forme.** Antithèses, séries, reprises, questions : jugées à ce qu'elles font, pas à leur présence. Aucune liste de mots interdits comme critère de qualité.
- **Comparaison à l'écriture humaine.** Textes de référence antérieurs à 2022, du même genre, plutôt que listes de « marques de l'IA ».
- **Littératures française et arabe comme sources.** Procédés de la tradition française et de la بلاغة arabe, avec leurs pistes en français, sans calque.
- **Intégrité et retenue.** Rien d'inventé, aucune modalité renforcée, aucune correction sans raison nommable ; aucune faute introduite, aucune visée anti-détecteur.
- **Langue partagée.** Préserver les collocations et routines utiles, distinguer la convergence naturelle, la citation et l'emprunt attribuable ; expressions françaises par intention et registre, avec nuances affectives et situations.
- **Trois couches.** Noyau public, conventions institutionnelles configurables, couche auteur privée hors dépôt.

## Installation

**Claude Code ou agent compatible Agent Skills.** Cloner le dépôt public dans le répertoire de compétences de l’agent. Pour Claude Code, par exemple :

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/moudettir/ecriture-auteur-fr.git ~/.claude/skills/ecriture-auteur-fr
# Pour reproduire la V1.0.0 à l'identique, sélectionner le commit correspondant dans CHANGELOG / l'historique GitHub.
```

Pour d’autres agents, utiliser leur répertoire documenté et conserver le nom `ecriture-auteur-fr` et `SKILL.md` au premier niveau du dossier. Voir la [spécification Agent Skills](https://agentskills.io/specification). Les chemins de ressources sont relatifs au dossier du skill.

**Claude web/Desktop.** Créer un ZIP contenant le dossier `ecriture-auteur-fr/` avec `SKILL.md` immédiatement à l’intérieur ; ne pas inclure `.git` ou une couche privée. Depuis le clone propre, après vérification du commit sélectionné :

```bash
git archive --format=zip --prefix=ecriture-auteur-fr/ -o ../ecriture-auteur-fr.zip HEAD
```

L’archive contient uniquement les fichiers suivis par le commit ; ne créer cet export qu’à partir d’un commit audité et ne jamais y ajouter une couche privée.

Importer via Plugins > Ajouter > Téléverser (ou Personnaliser > Compétences selon l’interface), selon le [guide officiel Claude](https://support.claude.com/fr/articles/12512180-utiliser-les-competences-dans-claude) et le [format d’archive](https://support.claude.com/fr/articles/12512198-comment-creer-des-competences-personnalisees). Vérifier que le skill apparaît activé. Ces étapes sont documentées, pas testées dans toutes les interfaces.

**Chargement raisonné.** SKILL.md contient le noyau. Pour une correction ponctuelle, aucune autre fiche n’est nécessaire si le mandat est clair. Pour une révision approfondie, charger le module du genre et seulement les fiches utiles. Les dossiers `evals/`, `tests/` et `docs/` documentent l’évaluation, les tests et les sources ; ils ne sont pas à charger lors d’une rédaction ordinaire. Ne pas mesurer le coût en jetons à partir d’une conversion fixe des caractères ; relever le nombre réellement affiché par le modèle, s’il l’est. Python et les scripts sont facultatifs : la version technique 0.3.2 reste gelée pour la compatibilité des profils, indépendamment du contenu rédactionnel 1.0.0.

## Usage quotidien

Activer le skill dans l'agent compatible. Indiquer le genre, le lecteur, le mandat et les éléments à ne pas modifier. Joindre uniquement les sources utiles et, si vous le souhaitez, des textes de référence dont vous pouvez autoriser l'usage ; ne pas publier ces textes dans le dépôt. Un seul message peut suffire :

> Utilise ecriture-auteur-fr. Révise ce texte pour [lecteur et genre]. Préserve ma voix, mes données, les sources et les passages réussis. Modifie uniquement ce qui améliore effectivement le sens ou la forme ; signale à part les points de fond à arbitrer.

La couche auteur privée est facultative et ne remplace pas le mandat de chaque texte. L'usage par simple copier-coller du seul noyau reste possible en mode dégradé, mais il ne charge pas les modules ni les outils du skill.

## Exemples de demandes

- « Corrige uniquement les accords dans ce paragraphe, sans déplacer les phrases. »
- « Résume les apports et les désaccords de ces trois articles en 250 mots, sans ajouter de références ni renforcer les conclusions. »
- « Révise mon texte destiné au grand public : plus clair, sans modifier les faits ni mes exemples. »
- « Écris une scène fictive vive à partir de ce dossier. Le registre peut être ample si la scène l’exige. »

Le skill n’est pas un outil de rédaction de code, d’évasion de détecteur ou de production dans une autre langue que le français.

## Contenu

Voir `docs/architecture.md`. En bref : `SKILL.md`, `references/` (noyau, modules, fiches, répertoires lexicaux et expressions, langue partagée, variation francophone, cohésion et progression, synthèse et paraphrase, titres et seuils, lisibilité et adresse, apports arabes), `conventions/`, `scripts/`, `evals/`, `docs/`.

## Scripts (facultatifs)

Python 3.10 ou plus, bibliothèque standard ; `pip install wordfreq` active les mesures de surprise lexicale.

```
# diagnostic descriptif d'un texte en prose française
python3 scripts/audit_fr.py brouillon.txt [--discours oral] [--type-texte poesie]

# contrôle de règles configurables (institution, revue, couche auteur)
python3 scripts/conventions.py brouillon.txt --conventions conventions/exemple-laboratoire-fictif.json

# profil d'un corpus humain de référence (manifeste de provenance obligatoire)
python3 scripts/profil_reference.py --genre essai --sources manifeste.json --sortie prive/profil.json textes/*.txt
python3 scripts/audit_fr.py brouillon.txt --profil prive/profil.json --genre essai

# tests
python3 -m unittest discover tests
cd evals/pilote-b && python3 -m unittest discover tests
```

Les mesures sont des indices pour la lecture, jamais un verdict ni un score d'origine. Les 49 cas fictifs des trois extensions récentes (14 cohésion, 17 synthèse, 18 seuils/adresse) sont des propositions de lecture, distinctes des 49 tests mécaniques et du pilote B. Ils n'ont pas été administrés.

## Couche auteur

Les préférences d'une personne (règles de son encadrement, mots qu'elle aime ou refuse, seuils propres) se déclarent dans un fichier au format de `conventions/schema.md` avec `"portee": "auteur"`, conservé hors du dépôt (`prive/` est ignoré par git), et ne se chargent qu'à sa demande.

## Contribuer

Voir `CONTRIBUTING.md` et `ROADMAP.md`.

## Licence

Le code et la documentation originale du projet sont distribués sous [licence MIT](LICENSE). Cette licence ne modifie pas les droits des œuvres, citations et ressources de tiers mentionnées ou reproduites à titre d'exemple. Les éditions et corpus de consultation gardent leurs propres conditions d'utilisation ; aucune autorisation de redistribution de ces corpus n'est accordée par le présent dépôt.
