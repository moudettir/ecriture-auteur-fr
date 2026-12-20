# D00 · Diversité stylistique, prévisibilité et surprise pertinente (transversal)

**Définition.** La capacité à choisir une forme propre au contenu plutôt qu'un gabarit, et à surprendre quand la surprise sert le sens.

**Statut de preuve.** Les textes de modèles récents convergent entre eux (Zanotto et Aroyehun, 2025) ; l'assistance rend les textes d'un groupe plus semblables (Doshi et Hauser, 2024) ; les textes humains étudiés ont des longueurs de phrase plus dispersées et un vocabulaire plus varié (Muñoz-Ortiz et al., 2024). Résultats descriptifs, surtout en anglais, sans dose optimale.

**Le risque propre à une charte.** Remplacer un gabarit par un autre : la chute sur un objet concret, la phrase brève isolée, la révélation tardive, le ton retenu deviendraient les nouveaux tics.

**Règles.**
1. Pas de forme par défaut.
2. La forme vient du contenu : on choisit la structure après la carte, pas avant.
3. Plusieurs réussites sont possibles ; aucune n'est la norme.
4. La sobriété est une option de plein droit.
5. Entre plusieurs productions (versions, textes d'un même auteur), comparer attaques, structures, chutes, figures et ton : une ressemblance est un signal à examiner ; elle n’est un défaut que si des choix non requis se répètent au détriment du contenu, du genre ou de la voix.

**Quatre réussites différentes pour un même dossier (fictif).** Faits : une bibliothécaire retrouve un carnet égaré depuis trois semaines ; elle le rend à son propriétaire le lundi ; ce dernier lui dit qu’il est soulagé. Aucun autre fait.

- Information sobre : « Le lundi, la bibliothécaire a rendu à son propriétaire le carnet disparu depuis trois semaines. Il lui a dit son soulagement. »
- Récit, affect direct : « Il lui a dit qu’il était soulagé, ce lundi où la bibliothécaire lui a enfin rendu son carnet, après trois semaines. »
- Essai : « S’il a dit son soulagement, c’est bien que, dans cette histoire de carnet retrouvé, l’objet comptait pour lui. Le dossier ne nous dit pas pourquoi. »
- Oral : « Trois semaines après sa disparition, le carnet a été retrouvé. La bibliothécaire l’a rendu le lundi à son propriétaire, qui lui a dit qu’il était soulagé. »

Ces variantes privilégient des fonctions différentes ; elles ne doivent pas être traitées comme des modèles à répliquer. L’essai propose une inférence explicitée et limitée ; si le mandat interdit toute inférence, garder une version factuelle. Pour une comparaison stricte de fidélité, aucune invention de scène ni d’affect nouveau.

**Contre-exemple.** Varier pour varier : changer un terme technique, casser une série qui fonctionne, ajouter une surprise sans fonction.

**Outil.** `scripts/audit_fr.py` décrit la variation (longueurs, attaques, trigrammes, surprise lexicale) et la compare à des profils humains du même genre. Indices seulement, jamais une cible ; aucun lien avec les détecteurs (`references/14-variation-et-surprise.md`).
