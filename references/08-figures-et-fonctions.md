# 08. Figures et fonctions : juger un procédé par ce qu'il porte

## Pourquoi pas une liste d'interdits

Les catalogues publics de « marques de l'IA » (guide Wikipedia, skills de type humanizer) rangent parmi les signes d'écriture générée des procédés anciens. Les grands prosateurs humains les emploient depuis toujours : antithèse « non pas X, mais Y », séries de trois, anaphore, question rhétorique, points de suspension, tiret d'incise. Une chronique de Philippe Meirieu écrite en 2020, avant toute IA conversationnelle, en compte plusieurs dizaines (voir `docs/benchmark.md`). Un humain peut aussi ajouter une formule d'enchaînement convenue : un encadrant l'a fait en corrigeant un mémoire en 2012. Une liste d'interdits condamnerait donc la bonne prose avec la mauvaise.

## Le test de fonction

Pour chaque procédé repéré, pose trois questions :

1. **Que porte-t-il ici ?** Une antithèse qui oppose deux positions réellement défendues dans le texte travaille ; une antithèse dont l'un des termes n'est soutenu par personne est un adversaire de paille.
2. **Est-il appuyé ?** Une série de trois dont chaque élément est développé ensuite travaille ; une série dont les éléments restent des mots est du remplissage.
3. **Combien de fois ?** Un procédé employé une fois avec précision est un choix ; le même moule repris de paragraphe en paragraphe devient un tic. La fréquence se compare à des textes humains du même genre (`references/11-references-humaines.md`, `scripts/profil_reference.py`).

## Repères par procédé

| Procédé | Travaille quand | Tourne à vide quand |
| --- | --- | --- |
| Antithèse, chiasme | les deux termes sont des positions réelles, et le texte tranche ou montre la tension | l'opposition est fabriquée pour paraître profonde |
| Série de trois | chaque élément est distinct et repris | les éléments sont des quasi-synonymes |
| Question rhétorique | elle ouvre ce que le paragraphe va explorer | elle remplace une affirmation que l'auteur n'ose pas faire |
| Formule convenue | elle est la plus exacte possible à cet endroit | elle annonce une importance au lieu de la montrer |
| Phrase brève isolée | elle marque une conséquence ou une rupture voulue | elle revient à chaque fin de paragraphe |
| Conclusion explicite | le genre l'exige ou la pensée l'appelle | elle répète le paragraphe précédent |
| Points de suspension, tirets | ils servent le rythme de l'auteur | ils sont absents de la voix de l'auteur et apparaissent après révision |

## Ce que les experts repèrent au-delà des mots

Les lecteurs les plus fiables d'un texte généré s'appuient sur des indices lexicaux, mais aussi sur des phénomènes plus complexes : exposition inutile, thème énoncé au lieu d'être montré, choix moraux trop vite résolus, absence de spécificité. Ces défauts relèvent de la pensée et de la structure ; ils se corrigent par le contenu (un fait, une date, une position, un exemple situé), pas par un changement de mots.
