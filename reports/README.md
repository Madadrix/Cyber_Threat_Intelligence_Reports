# Index des rapports

Ce point d’entrée constitue le MVP consultable du projet. Les rapports sont classés par année de publication de leur synthèse, puis par identifiant `report_id`.

| Année | Rapport | Période analysée | Secteurs principaux | Confiance | Statut |
| --- | --- | --- | --- | --- | --- |
| 2026 | [APT28 : ciblage d’entités françaises entre 2021 et 2024](2026/apt28-france-2021-2024.md) | 2021-2024 | Gouvernement, diplomatie, recherche, défense, aérospatial, économie et finance | Élevée sur le socle factuel | En revue |

## Statut du MVP

Le premier rapport pilote est rédigé et sourcé, mais reste en `in_review`. Conformément à la méthodologie, il ne passera à `published` qu’après relecture humaine indépendante des sources, de l’attribution, des correspondances ATT&CK et des recommandations.

## Ajouter un rapport

1. Copier `templates/report-template.md` vers `reports/<AAAA>/<report_id>.md`.
2. Utiliser un identifiant en kebab-case identique au nom du fichier.
3. Renseigner toutes les sections et les sources selon `docs/methodology.md`.
4. Ajouter une ligne à ce tableau avec un lien relatif vers le rapport.
5. Exécuter `python3 scripts/validate_reports.py` et ouvrir une pull request.

Les statuts utilisés sont `draft` pour la rédaction, `in_review` pour la relecture et `published` après acceptation par un mainteneur.
