# Parcours du projet

Le skill est né d'un travail contradictoire entre un auteur, ChatGPT et Claude, avec des revues méthodologiques successives.

| Étape | Date | Contenu |
| --- | --- | --- |
| Charte initiale | 17 décembre 2026 | Charte V1.0 rédigée par ChatGPT : hiérarchie des contraintes, branches scientifique et littéraire, refus des scores de détecteurs |
| Contre-expertise | 17 décembre 2026 | Contre-expertise de Claude : hiérarchie en six rangs, couche auteur, diagnostic avant réécriture, protection des références culturelles, contrôle de reporting et de fidélité |
| Revue méthodologique | 18 décembre 2026 | Revue de ChatGPT : l'intégrité n'est pas un rang mais une condition ; couche auteur par genre ; rectification des inférences trop fortes ; sources arabes |
| Prototype | 18 décembre 2026 | Prototype modulaire V1.1-M et protocole pilote sur matériaux neutres |
| Revue du pilote | 18 décembre 2026 | Revue de Claude : contamination par les préférences du compte, asymétrie entre conditions, cas de retenue, triades, règle de décision ; architecture à double référence ; références de voix antérieures à l’assistance IA ; cas Meirieu |
| Dépôt | 18 décembre 2026 | Première version du skill (0.1.0) |

La V1.0.0 clôt le développement initial public après les extensions langue partagée, cohésion, synthèse et paratexte/adresse. Le dépôt démarre avec un historique neuf en V0.4.0 ; les versions décrites dans le CHANGELOG antérieures à ce dépôt ne sont pas des tags GitHub. Les assistants ont contribué à la conception et aux revues ; la responsabilité éditoriale reste humaine.

## Choix structurants

1. Comparer à des textes humains du même genre, pas à une liste de défauts.
2. Juger une figure par sa fonction et sa fréquence.
3. Distinguer erreurs de rédaction et erreurs d'assistance.
4. Diagnostic avant réécriture pour les textes où la voix compte.
5. Évaluation humaine à l'aveugle, règle de décision fixée d'avance.
6. Aucune visée anti-détecteur.

## Désaccords encore ouverts

- Avantage réel d'une architecture en modules par rapport à un prompt unique : hypothèse à tester.
- Place des tirets et des points de suspension dans l'essai : choix de l'auteur, hors des écrits académiques.
- Transposition au français et à l'arabe des résultats obtenus surtout sur l'anglais.
