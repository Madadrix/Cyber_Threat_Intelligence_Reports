# Méthodologie CTI

## 1. Périmètre

Un rapport doit porter sur un acteur, une campagne ou une famille de techniques dont le lien avec la France est démontré. Ce lien peut être une victime, une infrastructure, un secteur ciblé, une langue ou une intention explicitement documentée. Un simple lien géographique supposé ne suffit pas.

Les contenus sont défensifs. Sont exclus les données personnelles non pertinentes, les identifiants, les secrets, les instructions opérationnelles d’attaque et toute information soumise à une diffusion restreinte.

## 2. Recherche et traçabilité

1. Commencer par les publications officielles et les rapports techniques primaires.
2. Recouper avec au moins une source indépendante lorsque l’affirmation est sensible.
3. Enregistrer le titre, l’éditeur, les dates de publication et de consultation, l’URL et la fiabilité de chaque source.
4. Associer une référence à chaque affirmation importante.
5. Conserver les citations courtes et rédiger une synthèse originale.
6. Signaler les sources inaccessibles ou contradictoires plutôt que de les ignorer.

## 3. Évaluation des sources

- **A — Primaire/officielle** : publication de l’organisme concerné, avis gouvernemental ou donnée technique directement observée.
- **B — Secondaire spécialisée** : éditeur de sécurité ou équipe de recherche reconnue, avec méthodologie identifiable.
- **C — Secondaire générale** : média, agrégateur ou commentaire nécessitant un recoupement.
- **D — Non vérifiée** : réseau social, forum ou rumeur ; utilisable uniquement comme piste, jamais comme preuve autonome.

La fiabilité de la source ne garantit pas la crédibilité de chaque information. Les deux évaluations doivent être distinguées dans la note de recherche.

## 4. Niveaux de confiance

- **low** : éléments fragmentaires, sources contradictoires ou attribution principalement circumstantielle.
- **medium** : plusieurs sources convergentes, mais avec des lacunes ou une interprétation encore discutable.
- **high** : preuves techniques ou documents primaires convergents, avec peu d’incertitude restante.

Le niveau global du rapport ne dispense pas de qualifier séparément les affirmations les plus incertaines.

## 5. Attribution

Décrire les éléments qui relient l’activité à un acteur : infrastructures, outils, procédures, victimes, calendrier et erreurs opérationnelles. Expliquer leur poids respectif et présenter les explications alternatives. Aucun de ces éléments — similitude de code malveillant, adresse IP ou revendication publique — ne suffit à lui seul.

Utiliser les alias avec prudence et indiquer la source qui établit chaque rapprochement.

## 6. Techniques et indicateurs

Cartographier une technique MITRE ATT&CK uniquement lorsqu’une procédure observée la justifie. Donner l’identifiant et le nom de la technique, puis citer la source.

Pour chaque indicateur, enregistrer si possible son type, sa valeur, ses dates de première et dernière observation, son contexte et sa source. Les indicateurs sont des éléments datés, pas des vérités permanentes. Dans les versions publiques, privilégier une représentation non cliquable des URL et domaines lorsque cela réduit le risque de manipulation accidentelle.

## 7. Diffusion TLP 2.0

- `TLP:CLEAR` : diffusion sans restriction ; seul niveau accepté dans ce dépôt public.
- `TLP:GREEN` : diffusion limitée à une communauté.
- `TLP:AMBER` et `TLP:AMBER+STRICT` : diffusion restreinte selon les règles TLP.
- `TLP:RED` : diffusion limitée aux destinataires nommément autorisés.

Un rapport destiné à ce dépôt doit être révisé pour ne contenir que des informations TLP:CLEAR, même si ses sources initiales étaient plus restreintes.

## 8. Workflow de publication

1. Créer une issue de proposition avec le lien français et les sources initiales.
2. Ouvrir une pull request depuis une branche dédiée avec le statut `draft` ou `in_review`.
3. Exécuter les tests et le validateur.
4. Faire relire séparément les sources, l’attribution et les recommandations.
5. Corriger les commentaires et conserver la traçabilité des changements.
6. Passer à `published` uniquement après accord du mainteneur.
7. Réévaluer le rapport lors de nouvelles découvertes ou lorsqu’un indicateur devient obsolète.

## 9. Corrections

Toute correction significative après publication doit ajouter une ligne dans l’historique des révisions. Les erreurs d’attribution ou les recommandations dangereuses doivent être signalées clairement dans le rapport concerné et dans une issue de suivi.
