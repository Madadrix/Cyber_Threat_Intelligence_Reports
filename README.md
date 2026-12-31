# Cyber Threat Intelligence Reports

Ce dépôt public vise à documenter des groupes de menace, hacktivistes et menaces persistantes avancées ayant ciblé la France, à partir de sources publiques vérifiables.

## Objectif

Produire des rapports CTI défensifs, sourcés et révisables qui décrivent les campagnes, le ciblage de la France, les techniques MITRE ATT&CK, les indicateurs pertinents et les recommandations de protection.

Le dépôt public ne doit recevoir que des contenus **TLP:CLEAR**. Les informations à diffusion restreinte doivent rester dans un canal privé approprié.

## Consulter le MVP

L’[index des rapports](reports/README.md) présente le premier livrable : une synthèse sourcée sur [APT28 et le ciblage d’entités françaises entre 2021 et 2024](reports/2026/apt28-france-2021-2024.md). Ce rapport pilote est complet mais reste en `in_review` jusqu’à une relecture humaine indépendante.

## Démarrage rapide

1. Proposer une campagne au moyen du modèle d’issue GitHub.
2. Copier `templates/report-template.md` vers `reports/<AAAA>/<report_id>.md`.
3. Renseigner les métadonnées et toutes les sections, avec des sources datées.
4. Exécuter les validations locales.
5. Ouvrir une pull request pour relecture avant publication.

## Structure

- `docs/project-plan.md` : feuille de route, outils, gouvernance et critères de réussite.
- `docs/methodology.md` : règles de recherche, d’attribution, de confiance et de diffusion.
- `docs/sources.md` : catalogue initial des sources et critères d’évaluation.
- `templates/report-template.md` : modèle normalisé de rapport.
- `reports/` : rapports classés par année.
- `scripts/validate_reports.py` : contrôle local des métadonnées et sections obligatoires.
- `tests/` : tests du validateur.
- `.github/` : intégration continue et modèles de contribution.

## Validation locale

Prérequis : Python 3.12 ou version compatible, sans package tiers.

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_reports.py
```

La validation vérifie notamment l’identifiant, la date ISO, le niveau TLP, la confiance, les sections obligatoires, la présence de sources et la correspondance entre le nom du fichier et `report_id`.

## Gouvernance

La méthodologie, le plan de projet et les règles de contribution sont dans `docs/` et `CONTRIBUTING.md`. Le choix d’une licence, le rythme de publication et l’ouverture à des contributeurs externes restent à décider avant l’élargissement du projet.
