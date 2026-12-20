# Journal des versions

## Candidat de maintenance (non publié)

- Mise en œuvre de D1 : diagnostic localisé, choix du grain, comparaison des faits et relations, arbitrage de chaque changement important. Aucun ajout au noyau.
- Quatre cas de lecture contextualisée et formulaire de retour, indépendants du pilote B.
- Études comparatives sur la reformulation et la classification de provenance ajoutées aux sources ; aucun score de détecteur ne guide le skill.
- La base technique, le protocole B et ses empreintes restent inchangés. Aucun essai d’efficacité contrôlé réalisé.

## 1.0.0 (20 décembre 2026)

Première version publique consolidée du projet ; clôture de son développement initial, non de la recherche et de l'évaluation.

- Titres, seuils, résumés, mots-clés, légendes et fins adaptés au genre (`references/titres-seuils-et-fins.md`).
- Lisibilité et accessibilité textuelle, humour, ironie, nuance affective et conventions de désignation des personnes (`references/lisibilite-humour-adresse.md`). Aucune forme d'écriture inclusive ou stylistique imposée à toutes les francophonies.
- Dix-huit cas fictifs nouveaux, non administrés ; ils rejoignent les 14 cas de cohésion et 17 cas de synthèse, hors pilote B.
- Deux articles francophones de consultation antérieurs à 2022, avec liens et statut de licence déclaré ; précisions de provenance sur Pascal, Montaigne et une piste séculière d'iltifat. Aucune reproduction d'article.
- Documentation d'usage et de maintenance consolidée ; noyau en 12 règles, 17 dimensions et trois couches conservés. Base technique 0.3.2 et pilote B inchangés. Aucune efficacité rédactionnelle contrôlée annoncée.

## 0.6.0 (fusionnée)

- Module optionnel `references/synthese-paraphrase-fr.md` : résumé, paraphrase, synthèse multisource et condensation du texte de l'auteur. Les quatre R de National University, le guide de Turnitin, les guides universitaires francophones et les recherches sur le résumé motivent un parcours de compréhension, sélection, confrontation et contrôle. Aucun objectif de similarité.
- Distinction entre texte intégral, extrait et résumé consultés ; conditions, attributions, désaccords, dépendances entre documents et voix préservés ; contrôle bidirectionnel adapté au mandat. Le registre d'erreurs est enrichi.
- `evals/cas-synthese.md` : dix-sept cas fictifs non administrés. Aucun essai d'efficacité conduit ; aucune dimension ajoutée, base technique 0.3.2 et pilote B intégralement inchangés.

## 0.5.0 (fusionnée)

- Nouveau module optionnel `references/cohesion-progression-fr.md` : reprises et référents, progressions thématiques, rapports logiques, plan inversé, explicitation adaptée au lecteur, continuité à plusieurs échelles et liberté de construction selon le genre. Exemples originaux à faits constants.
- D03 et D04 approfondies, routage à la demande, précisions scientifiques sur les liens causaux et les comparaisons ; registre d'erreurs complété. Aucune dimension ni règle du noyau ajoutée.
- `evals/cas-cohesion.md` : quatorze cas fictifs non exécutés, distincts du pilote B. Fondements théoriques et empiriques documentés, efficacité du module non démontrée.
- Scripts et tests de la base 0.3.2, ainsi que l'intégralité du pilote B, inchangés.

## 0.4.2 (candidat consolidé)

- Principe transversal `references/langue-partagee-et-reemploi.md` : langue commune, routines de genre, convergence, citation, allusion, paraphrase attribuée, réemploi de ses propres textes ; asymétrie propre à un assistant (mémorisation) ; traditions française (Montaigne, La Bruyère, Pascal, Genette) et arabe (السرقات الشعرية, التضمين, الاقتباس, التلميح).
- Répertoire `references/expressions-naturelles-fr.md` : locutions et formules par intentions, sentiments, situations et registres, avec conditions d'abstention.
- Renvois dans `SKILL.md` (règle 8, étape Langue), `13-integrite.md`, D06, D10, D11, `14-variation-et-surprise.md`, `repertoire-lexical-fr.md`.
- `evals/cas-reemploi.md` : dix-sept cas hors pilote B, non évalués. Sources et microcorpus complétés : Pascal 696/22/575, Montaigne Musart 1847, La Bruyère 1880 ; édition imprimée d'al-Qazwini encore à établir. Nuances sur les citations, la mémorisation, les expressions émotionnelles et registres.
- Documentation de version et parcours de consultation harmonisés. Aucune dimension ajoutée ; scripts et pilote B inchangés ; aucune évaluation menée.

## 0.4.1 (candidat)

- Protocole B autonome, sans modifier ses matériaux gelés.
- Clarification des droits de consultation, de la provenance des conventions et du parcours historique.
- Routage court, installation documentée, contre-exemples à la retenue systématique, répertoire lexical par décisions.
- Diversification des références et des exemples fictifs ; extension francophone candidate (D18 à arbitrer).
- Base technique 0.3.2 inchangée ; aucune évaluation rédactionnelle menée.

## 0.4.0 (18 décembre 2026)

Version fonctionnelle centrée sur la qualité rédactionnelle en français. Base technique 0.3.2 inchangée (scripts, tests, constante `VERSION` des scripts).

- Portée : production exclusivement en français ; littératures arabes et autres comme sources d'enrichissement ; module traduction recentré sur la traduction vers le français.
- `SKILL.md` réécrit : noyau en douze règles, ordre de priorité, trois couches, déroulement avec modes et fiches.
- `references/01-noyau.md` réécrit : douze règles détaillées, démarche récursive avec trois retours, tableau des modes, intelligence rédactionnelle et niveaux de profondeur, signes de pensée creuse.
- `references/fiches/` (nouveau) : D00 diversité stylistique et surprise pertinente, D03 construction de la pensée, D04 mouvements thématiques, D05 dynamique affective (quatre plans, cinq formes de mouvement), D06 voix et polyphonie énonciative, D07 implicite et temporalité, D09 rythme, D10 rhétorique avec apports arabes, D11 lexique, degré d'abstraction et incarnation, D17 situation d'énonciation.
- `references/repertoire-lexical-fr.md` (nouveau) : carte lexicale par intentions, désencombrement, locutions, registres, ressources, format d'enrichissement.
- `references/apports-litterature-arabe.md` (nouveau) : البلاغة, النظم, procédés et leurs pistes en français, quatre types de répétition, lexique comme matériau de recherche.
- `docs/dimensions.md` (remplace `couverture-16-dimensions.md`) : carte des dix-sept dimensions ; `docs/microcorpus.md`, `docs/architecture.md` (nouveaux) ; `docs/sources.md` complété (concrétude, lecture littéraire, traduction, rhétorique, évaluation).
- `evals/pilote-b/` : consignes gelées, outils de contrôle, d'anonymisation et de décision, formulaires, tests (13).
- `CONTRIBUTING.md`, `ROADMAP.md` (nouveaux).
- Deux exemples rendus non identifiants (registre d'erreurs, module oral).

## 0.3.2 (18 décembre 2026)

Lot de fermeture après un audit contradictoire : quatre résidus reproduits puis corrigés et un point de transparence documenté.

- B11-01 : un profil n'est comparé que s'il a la même version d'outil et le même schéma (`schema_profil`), sans migration supposée ; paramètres de situation, type, découpage, taille et fréquences exigés ; genre du texte obligatoire (`--genre`) et identique à celui du profil ; comparaison refusée si le texte fait moins de la moitié d'un segment de référence.
- B11-02 : année booléenne ou hors quatre chiffres refusée ; champs facultatifs (oeuvre, licence, uri, decision_type_texte) contrôlés ; clé répétée dans une entrée et fichier décrit deux fois refusés ; `type_texte` et `source_droits` obligatoires ; `licence-ouverte` exige la licence exacte. Messages d'erreur regroupés.
- B11-03 : le constructeur de profil n'impose plus le type prose ; les vers repérés sont exclus, sauf décision humaine écrite dans le manifeste, consignée dans le profil.
- B11-04 : expressions régulières et paramètres des conventions validés au chargement ; sigle entre parenthèses vérifié par les initiales des mots précédents ; portée `texte` ou `prose` par règle (les titres sont contrôlés pour les termes et caractères exclus) ; plusieurs fichiers de conventions chargeables, conflits signalés ; limites écrites dans le rapport.
- B11-05 : le profil détaille, par auteur, les segments disponibles et retenus, la règle de sélection et les mots mesurés ; par indicateur, l'effectif par auteur ; la version de wordfreq fait partie des paramètres comparés. Deux auteurs restent un minimum de faisabilité, pas un échantillon représentatif.
- Patronyme réel restant dans un test remplacé par un nom fictif.
- Tant qu'aucun profil de genre n'est validé, les comparaisons chiffrées ne servent pas dans les essais de rédaction.
- `tests/` : 36 tests (7 nouveaux).

## 0.3.1 (18 décembre 2026)

Consolidation après un audit contradictoire : sept anomalies de la version 0.3.0 reproduites puis corrigées.

- A09-01 : auteurs et œuvres comptés après exclusion des fichiers inexploitables ; profil de genre refusé sous deux auteurs ou deux œuvres (sauf `--exploratoire`, étiqueté).
- A09-02 : doublons de contenu repérés par empreinte normalisée et refusés ; provenance contradictoire signalée ; les tests utilisent désormais des textes synthétiques distincts.
- A09-03 : schéma du manifeste validé (types, année sur quatre chiffres, langue « fr », statut de droits dans une liste fermée) ; valeur vide, nulle ou « inconnue » bloquante.
- A09-04 : repérage local de la langue (français, anglais, arabe, indéterminée) ; texte non français refusé à l'audit ; profil de genre refusé si le français n'est pas repéré dans chaque fichier. Ce repérage n'est pas un identifiant de langue évalué.
- A09-05 : situation d'énonciation (`--situation ecrit|oral`) enregistrée dans le profil ; l'audit refuse de comparer un texte oral à un profil écrit, et inversement.
- A09-06 : `--type-texte poesie` (abstention) et repérage des vers ponctués ; paragraphes brefs mais complets (cinq mots et ponctuation finale) désormais mesurés.
- A09-07 : segments formés de phrases entières ; longueur réelle, couverture et fichiers exclus enregistrés ; aucun auteur au-delà de la moitié des segments (plafond) ; écart-type entre auteurs rapporté à côté de l'écart-type entre segments.
- Autres : nombres décimaux comptés comme un mot ; liste d'abréviations étendue ; avertissement quand la langue n'est pas confirmée.
- Trois couches : noyau public, conventions configurables (`conventions/`, `scripts/conventions.py`, option `--conventions`), couche auteur privée hors dépôt. Exemple illustratif de conventions, sans attribution à une institution.
- `references/16-revue-contradictoire.md` (nouveau) : cinq fonctions d'examen, objections vérifiables, aucune note, jamais présentée comme un jury.
- `references/17-principes-issus-de-la-pratique.md` (nouveau) : enseignements transférables, sans document ni règle nominative.
- `evals/cas-fictifs.md` (nouveau) : six situations orales, trois cas d'intégrité scientifique, un cas de revue contradictoire, tous fictifs.
- Sources ajoutées ou reformulées : Zanotto et Aroyehun (2025), Muñoz-Ortiz et al. (2024), Liang et al. (2023) ; lecture de Chakrabarty et al. corrigée (la médiation ne prouve pas qu'une liste de tics suffit).
- Principe 7 précisé : raison localisable, sans présumer que tout texte humain est réussi.
- Exemples du module oral rendus non identifiants.
- Rupture de comparabilité : les profils 0.3.0 doivent être recalculés.
- `tests/` : 29 tests (12 nouveaux).

## 0.3.0 (18 décembre 2026)

Correctifs des anomalies reproduites avant correction et apports d’une contre-expertise contradictoire.

- `scripts/fr_metrics.py` : plus de plancher artificiel à 1 mot ; statut d'applicabilité (prose, arabe, vers ou texte non ponctué, aucune prose) ; jonction des retours à la ligne manuels seulement au milieu d'une phrase ; découpage des phrases corrigé (guillemets français espacés, phrases brèves conservées, abréviations « M. », « p. », numéros de section et intertitres écartés) ; chiffres comptés comme mots.
- `scripts/profil_reference.py` : manifeste `--sources` obligatoire (auteur, titre, date, édition, droits ; date postérieure à 2022 refusée) ; profil mono-fichier ou mono-auteur refusé sauf `--exploratoire`, alors étiqueté ; paramètres, version et empreintes SHA-256 enregistrés ; avertissement si un fichier domine.
- `scripts/audit_fr.py` : refus des profils incompatibles (version, langue, seuil de phrase longue, profil sans paramètres) ; avertissements (profil exploratoire, fréquences lexicales d'un seul côté, texte bien plus court que les segments) ; option `--discours oral` ; code de sortie 3 quand les mesures ne s'appliquent pas.
- Rupture de comparabilité : les profils 0.2.0 doivent être recalculés (sur un long texte réel en français, environ 9 % de phrases détectées en plus et une longueur moyenne plus courte).
- `tests/` : 17 tests (5 d'origine adaptés, 12 nouveaux) et quatre échantillons (vers non ponctués, prose arabe, retours à la ligne, sept phrases).
- `references/15-oral-implicite-et-moment.md` (nouveau) : oral et écrit, formules rituelles, posé, présupposé et sous-entendu, moment de dire.
- `SKILL.md` : principe 6 nuancé (la répétition n'est pas un défaut en soi), principes 7 (retenue) et 8 (implicite) ajoutés ; module oral au routage.
- `references/05-module-traduction.md` : tendances déformantes, régularités des traductions, explicitation légitime, post-édition par modèle, mots d'émotion, poésie arabe.
- `references/14-variation-et-surprise.md` : preuves contraires (préférence des lecteurs, tics et réception).
- `docs/couverture-16-dimensions.md` (nouveau).

## 0.2.0 (18 décembre 2026)

- `references/14-variation-et-surprise.md` : la logique des détecteurs (prévisibilité, variation, répétition, attaques) devient un ensemble de dimensions d'écriture, comparées à des textes humains du même genre ; imperfection d'auteur admise, faute introduite exclue.
- `scripts/fr_metrics.py` : surprise lexicale et sa variation par phrase (bibliothèque `wordfreq`, facultative), diversité lexicale, diversité des attaques, trigrammes répétés ; ajoutés au profil de référence.
- `SKILL.md`, `README.md`, `docs/benchmark.md` mis à jour.

## 0.1.0 (18 décembre 2026)

Première version, issue de la conception et des revues contradictoires décrites dans `docs/parcours.md`.

- `SKILL.md` : noyau, ordre de priorité, déroulement, livrable.
- `references/` : treize fichiers (noyau, mandat, modules scientifique, littéraire et philosophique, traduction, professionnel ; langue française ; figures et fonctions ; registre d'erreurs à deux familles ; modèle de couche auteur ; références humaines ; évaluation ; intégrité).
- `scripts/` : audit descriptif et profil de référence, testés (`tests/`).
- `evals/` : cas pilotes S, L, R, T et grille.
- `docs/` : benchmark, parcours, sources.

Non fait : exécution du pilote ; profils de référence publics (en attente d'accès aux corpus) ; choix de licence.
