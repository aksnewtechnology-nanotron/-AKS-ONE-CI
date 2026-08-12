# CLAUDE.md

## Commandes de lancement
- Lancement de l'application : `python3 -m app.core.main` ou `python3 app/core/main.py`
- Lancement en mode debug / verbeux : `python3 app/core/main.py --debug`

## Commandes de tests
- Exécuter tous les tests : `pytest`
- Exécuter les tests unitaires : `pytest tests/unit`
- Exécuter les tests d'intégration : `pytest tests/integration`
- Exécuter les tests avec couverture : `pytest --cov=app`

## Conventions de code & Architecture
- **Paradigme d'architecture** : Clean Architecture + MVVM.
  - Les **Views** (`app/presentation/views/`) ne gèrent aucune logique métier et n'exécutent pas de commandes OS directement. Elles affichent et réagissent aux actions utilisateur via les ViewModels.
  - Les **ViewModels** (`app/presentation/viewmodels/`) lient l'interface aux services applicatifs et exécutent les tâches longues en tâche de fond (`QThread`, `QThreadPool`).
  - Les **Services** (`app/application/services/`) contiennent la logique applicative.
  - L'**Infrastructure** (`app/infrastructure/`) s'occupe de la base de données SQLite, de la cryptographie, de la sécurité (`SecurityPolicy`), du réseau, de l'exécution de processus (`CommandRunner`) et des adaptateurs de routeurs/modems.
- **Entêtes obligatoires** : Tous les fichiers Python créés doivent contenir l'entête de copyright officiel :
  ```python
  # -*- coding: utf-8 -*-
  # Copyright © 2026 AKS ONE CI. All rights reserved.
  # Licensed under the Apache License 2.0.
  ```
- **Sécurité et RGPD** : Interdiction d'enregistrer des secrets, tokens ou mots de passe en clair dans les fichiers de configuration, base de données ou dans les logs.
- **Opérations longues** : Toute tâche potentiellement bloquante (diagnostics système, scan réseau, appels réseau) doit s'exécuter de manière asynchrone pour préserver la fluidité de l'interface graphique.

## Procédure de validation
1. Écrire le code de la fonctionnalité dans le module approprié.
2. Écrire des tests unitaires et s'assurer qu'ils passent sans régression sous Linux/Windows (mocketage des composants système).
3. Mettre à jour la matrice de traçabilité dans `docs/TRACEABILITY.md`.
4. Mettre à jour les documentations et manuels utilisateur correspondants si nécessaire.
