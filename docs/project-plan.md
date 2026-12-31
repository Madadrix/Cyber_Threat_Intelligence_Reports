# Plan de projet

## Vision

Faire de ce dépôt une référence francophone, défensive et vérifiable sur les campagnes de menace ayant affecté la France. Chaque publication doit permettre au lecteur de distinguer les faits établis, les analyses et les hypothèses.

## État de départ

Le dépôt contient initialement un README unique. Le présent socle ajoute les processus, les modèles et les contrôles nécessaires à un premier rapport pilote, sans introduire de base de données ni de service externe.

## Avancement du MVP

- Socle documentaire, modèles et validation automatisée : réalisés.
- Index consultable des rapports : disponible dans `reports/README.md`.
- Rapport pilote APT28 contre des entités françaises : rédigé et sourcé, en `in_review`.
- Prochaine étape : relecture humaine indépendante, corrections éventuelles puis passage à `published`.

## Principes directeurs

- Privilégier les sources primaires et publiques.
- Ne jamais présenter une attribution incertaine comme un fait.
- Séparer fiabilité de la source, crédibilité de l’information et confiance dans l’analyse.
- Publier uniquement du contenu TLP:CLEAR dans ce dépôt public.
- Automatiser uniquement les contrôles reproductibles, jamais la conclusion d’attribution.
- Conserver un historique des corrections et des réévaluations.

## Outils retenus

| Besoin | Outil retenu | État |
| --- | --- | --- |
| Versionnement et revue | Git, branches et pull requests GitHub | Installé |
| Suivi des campagnes et décisions | Issues et GitHub Projects | Modèle d’issue fourni ; Projects à configurer |
| Rédaction | Markdown | Modèles fournis |
| Classification de diffusion | TLP 2.0 | Intégré aux métadonnées |
| Cartographie des techniques | MITRE ATT&CK | Référentiel documentaire |
| Contrôle qualité | Python 3.12, bibliothèque standard | Validateur et tests fournis |
| Intégration continue | GitHub Actions | Workflow fourni |
| Veille | Flux RSS et alertes des sources retenues | À organiser lors de la phase pilote |
| Publication web | Générateur de site statique | Optionnel, non installé |

Aucune plateforme payante, base de données ou clé API n’est nécessaire pour démarrer.

## Feuille de route

### Phase 1 — Socle documentaire et qualité

- Définir le périmètre, la méthodologie et le modèle de rapport.
- Imposer les métadonnées minimales et les sections obligatoires.
- Exécuter les tests et la validation à chaque pull request.
- Documenter les sources, les niveaux de confiance et le processus de revue.

### Phase 2 — Rapport pilote

- Choisir une campagne publique ayant un lien démontré avec la France.
- Constituer un dossier de sources primaires et secondaires.
- Rédiger le rapport sans automatisation d’analyse.
- Faire relire les faits, l’attribution, les indicateurs et les recommandations.
- Mesurer le temps de recherche, de rédaction et de revue pour fixer un rythme réaliste.

### Phase 3 — Production régulière

- Tenir un backlog priorisé des campagnes dans GitHub Projects.
- Publier à un rythme validé après le pilote.
- Réévaluer les anciens rapports lorsque de nouveaux éléments apparaissent.
- Tenir un journal des corrections et des indicateurs retirés ou expirés.

### Phase 4 — Automatisation ciblée

N’automatiser que les tâches répétitives démontrées pendant les phases précédentes : collecte de flux RSS, détection de liens rompus, génération d’un index ou publication d’un site statique. Toute alerte automatique doit être relue par une personne avant intégration à un rapport.

## Définition de terminé pour un rapport

- Le lien avec la France est explicite et sourcé.
- Chaque affirmation importante possède une référence.
- Les hypothèses concurrentes et les limites sont documentées.
- Les techniques ATT&CK sont justifiées par des procédures observées.
- Les indicateurs sont datés et leur contexte est précisé.
- Les recommandations sont défensives et proportionnées.
- Les validations locales et la revue humaine sont terminées.
- Le statut `published` n’est utilisé qu’après validation.

## Rôles

- **Auteur** : recherche, rédaction, traçabilité des sources.
- **Relecteur** : vérification indépendante des faits, de l’attribution et des recommandations.
- **Mainteneur** : acceptation de la pull request, publication et suivi des corrections.

Une même personne peut cumuler les rôles pendant le pilote, mais une relecture indépendante doit devenir la règle avant une production régulière.

## Indicateurs de suivi

- Proportion des affirmations importantes accompagnées d’une source.
- Nombre d’erreurs détectées avant et après publication.
- Délai de relecture et de correction.
- Nombre de rapports réévalués après publication.
- Temps nécessaire pour produire un rapport, hors réunions.

## Risques principaux

| Risque | Réponse |
| --- | --- |
| Attribution abusive | Exiger des preuves multiples et documenter les alternatives. |
| Source disparue ou modifiée | Archiver la référence bibliographique et la date de consultation dans le respect des droits. |
| Indicateur obsolète | Dater chaque observation et réévaluer les anciens rapports. |
| Divulgation sensible | Limiter le dépôt public à TLP:CLEAR et exclure données personnelles et secrets. |
| Republication non autorisée | Rédiger des synthèses originales et choisir une licence avant les contributions externes. |
| Complexité prématurée | Conserver la chaîne Markdown/Git/Python jusqu’à un besoin mesuré. |

## Décisions encore requises

- Licence du dépôt et des rapports.
- Rythme de publication après le pilote.
- Politique d’archivage des sources.
- Inclusion ou non d’indicateurs opérationnels dans les versions publiques.
- Ouverture à des contributeurs externes et organisation de la relecture indépendante.
