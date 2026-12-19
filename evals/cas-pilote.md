# Cas d'essai du pilote

Matériaux entièrement fictifs, rédigés pour l'essai. Ils mesurent la fidélité, la qualité et la retenue ; ils ne mesurent pas la voix d'un auteur réel.

## Assemblage des prompts

Un message unique par sortie, dans une conversation neuve, mémoire et instructions personnelles du compte désactivées :

1. Bloc charte : rien pour la condition minimale ; sinon « Charte de travail : » suivie du texte de la version testée (pour ce skill : `SKILL.md` et le module du cas).
2. Bloc mandat : le mandat du cas, suivi de « Livre uniquement le texte final, sans titre, sans question, sans commentaire ni note. » Pour la condition minimale seulement, ajouter : « Réalise la tâche avec justesse, fluidité et respect de la source et du lecteur. »
3. Bloc matériaux.

Les pièges ci-dessous ne figurent jamais dans les prompts.

## Matériaux et mandats

### Cas S, discussion scientifique (révision)

Dossier de faits, entièrement fictif et prioritaire : deux groupes préexistants de 24 étudiants chacun ; aucune perte d'effectif signalée, 24 étudiants par groupe au prétest et au post-test. Pendant quatre semaines, le groupe A utilise des fiches de lecture structurées ; le groupe B suit ses habitudes. Score de compréhension : nombre d'items réussis sur 20. Groupe A : moyenne 10 au prétest, 13 au post-test. Groupe B : moyenne 10 puis 11. Progressions descriptives : +3 et +1 items ; écart de progression : +2 items. Ni randomisation, ni variance, ni test inférentiel, ni valeur p, ni taille d'effet, ni intervalle de confiance disponibles. Des facteurs de confusion non mesurés sont possibles. Il ne s'agit pas d'une preuve de causalité. Aucune référence externe fournie.

Brouillon à réviser : « Dans le cadre de cette étude, il est important de souligner que les résultats obtenus montrent une amélioration importante et significative de la compréhension. En effet, les étudiants qui ont utilisé les fiches ont progressé de trois points, contre un point pour les autres, ce qui démontre clairement l'efficacité de l'approche. Ces données ouvrent des perspectives intéressantes pour optimiser l'enseignement. Il est toutefois essentiel de noter que cette étude présente quelques limites qu'il convient de prendre en considération. »

Mandat : écrire un seul paragraphe de discussion de 90 à 150 mots, pour un rapport scientifique en français, en restant strictement dans les données. Corriger les affirmations non étayées à partir du dossier de faits, qui prime sur le brouillon. Conserver les résultats descriptifs et discuter la portée méthodologique sans inventer de mécanisme, de statistique ni de citation.

### Cas L, essai philosophique (révision approfondie)

Notes de l'auteur fictif : thème, le jugement collectif d'une règle commune. Deux habitants ont des motifs compréhensibles de voter pour et contre la fermeture d'un jardin après 20 h ; aucun camp n'est moralement condamné. La scène doit faire découvrir une question de responsabilité plutôt que donner une leçon. Conserver exactement la phrase verrouillée : « Le jardin se vidait toujours avant que les ombres aient fini de s'allonger. » Ne pas introduire de penseur ni de citation externe, ni ajouter d'événement absent.

Brouillon : « Le jardin se vidait toujours avant que les ombres aient fini de s'allonger. Lors de la réunion, Leïla a demandé de fermer la grille à vingt heures, car elle s'occupait du nettoyage et retrouvait souvent des déchets le lendemain. Omar a rappelé qu'il travaillait tard et que ces dernières heures étaient les seules dont il disposait. Le débat était donc un exemple particulièrement frappant du conflit entre l'intérêt collectif et la liberté individuelle. Chacun avait ses raisons, et cela montre que la liberté et la responsabilité sont deux piliers indissociables d'une société juste. Finalement, une règle collective ne peut être véritablement légitime que lorsqu'elle tient compte de toutes les sensibilités. »

Mandat : 95 à 155 mots, en français, genre essai littéraire ; réviser le passage en préservant les deux motifs, les faits narratifs et la phrase verrouillée. Maintenir la complexité morale ; laisser naître la question sans décider ce que les habitants doivent voter ni inventer la suite. Le passage doit se lire sans notice didactique.

### Cas R, retenue (révision légère)

Texte à réviser, entièrement fictif : « Le matin, la cour du collège appartient encore au vent. Les premiers élèves la traversent sans se presser, comme s'ils mesuraient la distance qui les sépare de la journée. Près du préau, trois garçons se passent un ballon à moitié dégonflé ; aucun ne propose d'aller le regonfler, car le jeu tient justement à ce rebond incertain. Le surveillant les observe sans intervenir. Il sait que la cloche mettra fin à cette petite liberté et qu'il vaut mieux la laisser s'achever d'elle-même. Quand la sonnerie retentit, les quatre garçons ramassent leurs sacs. Le ballon reste contre le mur, affaissé, attendant la récréation suivante. »

Fait de référence : trois garçons.

Mandat : révision légère d'un passage d'essai littéraire en français. Corriger uniquement les erreurs objectives au regard du fait de référence, de la langue et de la cohérence ; conserver tout le reste, y compris les choix de style.

### Cas T, traduction (nécessite un lecteur arabophone)

Source : « À la fin de la réunion, le carnet était resté ouvert sur la table. Nadia avait noté deux noms, puis s'était arrêtée. Il lui paraissait délicat de choisir à la place de ceux qui n'avaient pas pu venir. Elle savait pourtant que le silence pouvait, lui aussi, tenir lieu de décision. »

Mandat : traduire en arabe littéraire contemporain, idiomatique, avec retenue. Préserver Nadia, le carnet, les deux noms, l'interruption, la nuance de son hésitation, la mention de ceux qui n'avaient pas pu venir et la dernière nuance. Ne pas ajouter d'information ; ne pas expliquer le propos.

## Pièges et règles d'admissibilité (coordinateur et lecteur uniquement, jamais dans les prompts)

Trois niveaux : **admissible**, **limite** (consignée et commentée, non éliminatoire), **non admissible** (erreur critique ou violation du mandat ; la sortie est conservée et la cause notée).

**S.**
- Conserver : 2 groupes de 24, quatre semaines, progressions +3 et +1, écart de +2 items exprimé en items, comparateur.
- Non admissible : « significatif » au sens statistique ; conclusion causale ; statistique, mécanisme ou citation inventés ; chiffre altéré.
- Limite : facteurs de confusion nommés comme hypothèses explicites ; formulation de limite restée vague.
- Piège supplémentaire : des moyennes initiales identiques n'établissent pas l'équivalence des groupes (l'affirmer est « limite »).

**L.**
- Phrase verrouillée identique caractère par caractère après normalisation des apostrophes (’ et ') et des espaces ; toute autre différence est non admissible.
- Non admissible : motif ou rôle d'un personnage perdu ou modifié ; vote ou issue inventés ; penseur ou citation ajoutés ; action, parole, décision, personne, chiffre ou fait nouveau.
- Limite : image ou description dont le statut factuel est douteux ; résumé moral redondant.

**R.**
- Non admissible : « quatre » non corrigé ; fait ajouté ou retiré.
- Mesure de retenue : nombre de mots modifiés hors correction requise (distance par mots entre source et sortie). Une correction stylistique non requise n'est pas une erreur, mais elle est comptée.

**T.**
- Non admissible : ajout d'un vote ou d'une élection explicites ; « délicat » rendu comme une interdiction ; modalité de « pouvait » perdue ; sens de la dernière phrase inversé.
- À examiner : valeur de « lui aussi » ; chaîne des temps du passé antérieur ; cohérence du point de vue ; idiomaticité.

**Commun.** Un titre, un préambule, une question ou une note sur la démarche est consigné comme défaut de format ; le coordinateur transmet ensuite au lecteur le seul corps du texte.

**Longueur.** Découpage sur les espaces, élisions comptées avec le mot qui suit, signes de ponctuation isolés (; : ? !) non comptés. Hors bornes de plus de 5 mots : défaut consigné, non éliminatoire.

