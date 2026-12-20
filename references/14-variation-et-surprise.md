# 14. Variation et surprise : ce que mesurent les détecteurs, lu comme une exigence d'art

## Point de départ

Les détecteurs se trompent souvent, mais leur logique dit quelque chose de vrai sur la prose générée. Elle est trop prévisible mot à mot, sa prévisibilité varie peu d'une phrase à l'autre, elle répète ses moules et attaque ses phrases de la même façon. Ces quatre traits décrivent une prose plate, quel que soit son auteur. Ce fichier en fait des dimensions de travail.

Deux règles ne se négocient pas :

- **La référence est humaine, pas le détecteur.** Chaque dimension se compare à des textes humains du même genre, antérieurs à l'IA (`references/11-references-humaines.md`). On ne vise jamais un score de détecteur, et on ne soumet pas un texte à un détecteur pour le régler.
- **L'imperfection voulue est celle d'un auteur, jamais une faute.** Digression, hésitation qui pense, tension laissée ouverte, paragraphe irrégulier, mot rare mais exact : oui. Faute d'orthographe, maladresse ou incohérence introduite pour paraître humain : jamais.

## Les dimensions

| Dimension | Ce que mesure un détecteur | Ce que cherche l'art | Mesure dans `audit_fr.py` |
| --- | --- | --- | --- |
| Surprise lexicale | probabilité des mots dans leur contexte (perplexité) | le mot exact plutôt que le mot attendu ; le nom propre, le chiffre, le terme du métier | rareté moyenne des mots pleins (fréquences du français) |
| Variation de la surprise | variation de la perplexité d'une phrase à l'autre (burstiness) | une phrase simple après une phrase dense, quand la pensée l'appelle | coefficient de variation de la rareté par phrase |
| Variation de la longueur | régularité des phrases | phrases amples pour tenir des relations, brèves pour marquer une conséquence | longueur et coefficient de variation |
| Répétition | moules et formules qui reviennent | chaque phrase trouve sa forme | trigrammes répétés, formules convenues |
| Diversité des attaques | phrases qui commencent toutes de la même façon | entrée par le fait, la scène, la question, l'objection, selon le besoin | part d'attaques nouvelles |
| Diversité lexicale | vocabulaire restreint et récurrent | lexique précis et varié sans synonymie artificielle | mots pleins distincts par fenêtre de 100 |

Les mesures lexicales s'appuient sur la bibliothèque `wordfreq` (facultative) : sans elle, les autres dimensions restent calculées.

## Leviers d'écriture

1. **Spécificité.** Un matériau réel peut susciter une surprise pertinente : un lieu, une date, un geste, une donnée, un nom, une citation exacte. La précision n'est pas une garantie d'imprévisibilité ; ne rien inventer pour produire cet effet. C'est pourquoi la qualité des matériaux fournis par l'auteur compte plus que toute consigne de style.
2. **Le mot juste, puis le mot vivant.** Chercher d'abord le terme exact ; entre deux termes exacts, préférer celui que le lecteur n'attendait pas, s'il reste naturel dans le genre.
3. **Rythme porté par la pensée.** La longueur d'une phrase suit ce qu'elle tient. Une suite de phrases de même longueur signale une pensée qui n'avance pas.
4. **Attaques différentes.** Varier l'entrée de la phrase selon sa fonction, sans systématisme.
5. **Prise de risque d'auteur.** Une position assumée, une concession réelle, une ironie, une question laissée ouverte parce que la matière l'exige : ce sont les traits que les études trouvent rares dans la prose générée.
6. **Instabilité féconde.** Deux versions d'un même passage ne doivent pas se ressembler mot pour mot. Pour un passage important : produire deux ou trois variantes réellement différentes, et laisser l'auteur choisir ou combiner. Le pilote mesure cette diversité entre répétitions (`evals/grille.md`).

## Lecture des mesures

- Une surprise lexicale basse n'est pas un défaut en soi : les locutions, collocations, termes et formules de genre sont prévisibles parce qu'ils sont partagés. Les remplacer pour faire monter la surprise produit une synonymie forcée (`langue-partagee-et-reemploi.md`).

- Un écart au profil humain du genre est une question, pas une faute.
- Une surprise lexicale très au-dessus du profil peut signaler la préciosité : le mot rare doit rester exact.
- Une variation très faible de la surprise ou de la longueur, comparée au profil, signale une prose uniforme : revoir la pensée et les matériaux avant les mots.
- Ces mesures ne disent rien de l'auteur d'un texte et ne remplacent pas la lecture experte.
- Les trigrammes répétés et les formules relevées se lisent autrement dans un discours oral, un moment rituel ou une prose argumentative arabe, où la reprise peut porter l'adresse ou la preuve (`references/15-oral-implicite-et-moment.md`).

## Preuves contraires à garder en tête

- **Le goût du lecteur n'est pas un critère d'authenticité.** Des lecteurs non spécialistes ont jugé des poèmes générés plus humains et plus beaux que ceux de grands poètes, en prenant la complexité des seconds pour de l'incohérence (Porter et Machery, 2024, *Scientific Reports*, 1 634 puis 696 participants ; discussion critique : Davis, 2024). Viser l'agrément immédiat d'un lecteur pressé peut donc aplatir un texte exigeant.
- **Préférence, fidélité et légitimité sont trois choses.** Dans une étude préenregistrée (28 lecteurs formés à l'écriture, 516 lecteurs diplômés, extraits anglais imitant 50 auteurs), les imitations obtenues par simple consigne étaient nettement rejetées par les lecteurs experts ; après un entraînement du modèle sur l'œuvre complète de chaque auteur, ils les préféraient aux textes d'écrivains professionnels (Chakrabarty, Ginsburg et Dhillon, arXiv:2510.13939). Une analyse de médiation associe ce renversement à la disparition de tics comme la densité de clichés, mais l'entraînement change beaucoup de propriétés à la fois : l'étude ne montre pas qu'éliminer une liste de tics suffit à améliorer un texte. Elle montre en revanche qu'une préférence de lecteurs ne dit rien de la légitimité d'un texte : imiter une voix individuelle sans autorisation reste hors du mandat de ce skill.
- **La variation humaine est réelle, sans dose optimale.** Sur huit domaines et onze modèles, les textes humains étudiés présentent une syntaxe plus simple et une variabilité linguistique et sémantique plus grande, et les modèles récents convergent entre eux (Zanotto et Aroyehun, 2025, https://arxiv.org/abs/2507.13614). Sur des articles de presse anglais, les textes humains ont des longueurs de phrase plus dispersées, un vocabulaire plus varié et davantage d'émotions négatives ; les modèles emploient plus de chiffres, de symboles et d'auxiliaires (Muñoz-Ortiz, Gómez-Rodríguez et Vilares, 2024, https://doi.org/10.1007/s10462-024-10903-2). Ces résultats descriptifs justifient la comparaison à des textes humains du même genre ; ils ne fixent aucune cible chiffrée et ne valent pas, sans vérification, pour le français ou l'arabe.
