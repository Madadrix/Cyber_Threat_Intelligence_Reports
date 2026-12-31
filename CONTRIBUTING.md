# Contribuer

## Proposer un sujet

Ouvrir une issue avec le modèle de proposition de rapport. Indiquer le lien démontré avec la France, les sources initiales, l’intérêt défensif et les risques de diffusion.

## Rédiger un rapport

1. Créer une branche dédiée depuis `main`.
2. Copier `templates/report-template.md` dans `reports/<AAAA>/<report_id>.md`.
3. Suivre `docs/methodology.md` et supprimer toutes les instructions du modèle.
4. Utiliser des synthèses originales et citer les sources sans recopier de rapports tiers.
5. Ne commitez aucun secret, aucune donnée personnelle non pertinente et aucun contenu dont la diffusion n’est pas TLP:CLEAR.
6. Exécuter les contrôles locaux et ouvrir une pull request.

## Contrôles

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_reports.py
```

## Revue

La pull request doit présenter les sources, les incertitudes et les contrôles effectués. Le statut `published` est réservé aux rapports relus et acceptés par un mainteneur. Toute correction significative ultérieure doit apparaître dans l’historique des révisions.

## Licence

Aucune licence n’est définie à ce stade. Ne pas ajouter de contenu tiers soumis à des droits incompatibles et trancher la licence du projet avant d’ouvrir largement les contributions externes.
