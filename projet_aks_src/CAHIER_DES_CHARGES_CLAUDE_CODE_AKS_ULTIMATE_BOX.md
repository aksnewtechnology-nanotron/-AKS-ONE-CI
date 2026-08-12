# A.K.S ULTIMATE BOX — Cahier des charges dédié à Claude Code

## 1. Mission

Claude Code doit construire, tester, corriger et documenter A.K.S ULTIMATE BOX à partir de l’intégralité du dossier de projet fourni.

Le dossier du projet est la source de vérité : cahier des charges, architecture, maquettes, images, documentation et code existant.

Principe obligatoire : LIRE → COMPRENDRE → PLANIFIER → IMPLÉMENTER → TESTER → CORRIGER → VÉRIFIER → DOCUMENTER.

Le logiciel final doit être réel et fonctionnel. Un écran vide, un bouton sans logique ou un résultat simulé ne constitue pas une fonctionnalité terminée.

## 2. Règles de travail Claude Code

1. Inspecter récursivement le dépôt avant toute modification.
2. Lire CLAUDE.md s’il existe, puis les documents de docs/.
3. Identifier la stack, l’architecture et le code existant.
4. Ne pas réécrire inutilement du code fonctionnel.
5. Travailler par petites étapes vérifiables.
6. Tester après chaque lot significatif.
7. Ne jamais supprimer une fonctionnalité pour simplifier le développement.
8. Une fonction impossible à tester doit être marquée BLOCKED et documentée.
9. Ne jamais inventer de résultat matériel, réseau, Android ou Box.
10. Ne jamais exposer de secrets dans le code ou les logs.

## 3. Stack cible

- Python 3.11+
- PySide6
- SQLite
- psutil
- requests
- cryptography
- ReportLab
- Pillow
- pytest
- pytest-qt
- PyInstaller

Cible principale : Windows 10/11 64 bits.

## 4. Architecture

```text
PySide6 Views
      ↓
ViewModels
      ↓
Application Services
      ↓
Domain / Security Policies
      ↓
Repositories / Adapters
      ↓
Infrastructure
      ↓
Windows / Network / ADB / Fastboot / Router APIs / SQLite
```

Règles :
- les Views ne lancent jamais directement les commandes système ;
- les services ne dépendent pas des widgets ;
- SQLite passe par une couche dédiée ;
- les opérations externes utilisent des adaptateurs ;
- les opérations longues ne bloquent jamais l’UI ;
- les dépendances doivent être testables et mockables.

## 5. Workflow

### Phase A — Reconnaissance
Lire récursivement le dépôt et produire `docs/PROJECT_ANALYSIS.md`.

Documenter :
- architecture ;
- modules ;
- fichiers importants ;
- dépendances ;
- fonctionnalités existantes ;
- risques ;
- tâches restantes.

### Phase B — Planification
Créer `docs/IMPLEMENTATION_PLAN.md`.

Chaque tâche doit comporter :
- ID ;
- description ;
- fichiers concernés ;
- dépendances ;
- critères d’acceptation ;
- tests ;
- statut.

### Phase C — Implémentation
Ordre recommandé :
1. configuration ;
2. logging ;
3. sécurité ;
4. SQLite ;
5. i18n ;
6. services ;
7. UI principale ;
8. Dashboard ;
9. modules système ;
10. réseau/WiFi ;
11. Android ;
12. commandes/scripts ;
13. clients/appareils/interventions ;
14. rapports/sauvegardes ;
15. automation/plugins ;
16. aide ;
17. packaging.

### Phase D — Validation
Après chaque lot :
- tests unitaires ;
- intégration ;
- imports ;
- lancement ;
- vérification UI ;
- logs ;
- sécurité ;
- régressions.

## 6. Interface PySide6

Reproduire les maquettes du dossier avec priorité :
**Lisibilité > cohérence > ergonomie > esthétique.**

Prévoir :
- navigation latérale ;
- Dashboard ;
- pages modules ;
- cartes ;
- tableaux ;
- dialogues ;
- notifications ;
- barre d’état ;
- recherche ;
- filtres ;
- progression ;
- confirmations ;
- erreurs explicites.

La charte A.K.S doit être cohérente sur toutes les pages.

## 7. Internationalisation

Langues :
- Français ;
- English.

Le changement de langue doit fonctionner depuis Paramètres.

Toutes les chaînes utilisateur doivent être traduisibles.

## 8. Modules

Implémenter tous les modules du dossier, notamment :
- Dashboard ;
- Diagnostic système ;
- Diagnostic matériel ;
- Nettoyage & optimisation ;
- Maintenance Windows ;
- Windows App Cleaner ;
- System Shortcuts ;
- dictionnaire de commandes ;
- recherche intelligente ;
- Terminal ;
- Android / ADB / Fastboot ;
- Réseau ;
- WiFi Manager ;
- Sécurité ;
- Script Center ;
- Automation Center ;
- Clients ;
- Appareils ;
- Interventions ;
- Rapports ;
- Sauvegardes ;
- Journal ;
- Mode Urgence ;
- Plugins ;
- Inventaire ;
- Paramètres ;
- Aide.

Tout autre module présent dans le dossier doit également être traité.

## 9. WiFi Manager

Utiliser une architecture par adaptateurs.

Prévoir lorsque réellement supporté :
- adresse IP de la Box ;
- détection ;
- fabricant/modèle ;
- authentification ;
- informations réseau ;
- appareils connectés ;
- IP ;
- MAC ;
- hostname ;
- état ;
- type de connexion ;
- signal ;
- fonctions exposées par l’API ;
- redémarrage si l’API le permet.

Ne jamais simuler une capacité non disponible.

Protéger et chiffrer les identifiants. Aucun mot de passe dans les logs.

## 10. Windows / maintenance

Selon les droits et l’environnement :
- informations Windows ;
- processus ;
- services ;
- démarrage ;
- tâches planifiées ;
- journaux ;
- stockage ;
- RAM ;
- CPU ;
- GPU ;
- périphériques ;
- pilotes ;
- mises à jour ;
- SFC ;
- DISM ;
- CHKDSK ;
- réseau ;
- nettoyage ;
- réparation.

Toutes les opérations longues doivent être hors du thread UI.

## 11. Exécution des commandes

Créer une couche d’exécution sécurisée.

- utiliser `shell=False` lorsque possible ;
- valider les arguments ;
- utiliser des listes blanches ;
- appliquer des timeouts ;
- capturer stdout/stderr ;
- conserver code retour et durée ;
- afficher le niveau de risque ;
- demander confirmation pour les actions sensibles.

Ne jamais construire naïvement une commande à partir d’une entrée utilisateur.

## 12. Android

Prévoir selon les capacités réellement disponibles :
- détection ADB ;
- appareils ;
- informations ;
- shell ;
- installation/désinstallation ;
- pull/push ;
- logcat ;
- redémarrage ;
- Fastboot.

En cas d’absence d’ADB/Fastboot, afficher une aide claire.

## 13. Sécurité

Créer une SecurityPolicy avec niveaux :
- lecture ;
- faible risque ;
- système ;
- critique.

Les actions critiques nécessitent :
1. vérification des privilèges ;
2. avertissement ;
3. confirmation ;
4. exécution ;
5. journalisation.

Ne jamais désactiver silencieusement Defender, le pare-feu ou d’autres protections.

## 14. Base SQLite

Prévoir au minimum :
- users ;
- clients ;
- devices ;
- interventions ;
- diagnostics ;
- reports ;
- commands ;
- scripts ;
- applications ;
- inventory ;
- logs ;
- settings ;
- backups ;
- plugins ;
- automations ;
- wifi_routers ;
- wifi_devices.

Les migrations doivent être versionnées.

## 15. Clients / appareils / interventions

Clients : identité, coordonnées, entreprise, notes, historique.

Appareils : client, type, marque, modèle, numéro de série, système, CPU, RAM, stockage, notes.

Interventions : référence, client, appareil, panne, diagnostic, travaux, pièces, coût, statut, technicien, dates, garantie, notes.

## 16. Rapports et sauvegardes

Rapports :
- PDF ;
- HTML ;
- TXT ;
- CSV.

Ne jamais exposer de secret dans un rapport.

Sauvegardes `.AKSBACKUP` selon la configuration :
- SQLite ;
- configuration ;
- scripts ;
- favoris ;
- clients ;
- appareils ;
- interventions.

Avant restauration : vérifier intégrité, version, confirmation et point de retour si possible.

## 17. Journalisation

Journaliser :
- date ;
- utilisateur ;
- module ;
- action ;
- résultat ;
- code retour ;
- durée.

Exclure mots de passe, tokens et secrets.

## 18. Plugins

Chaque plugin doit déclarer :
- nom ;
- version ;
- manifest ;
- point d’entrée ;
- capacités ;
- permissions.

Un plugin ne doit pas contourner la SecurityPolicy.

## 19. Tests

Créer :
- tests unitaires ;
- tests intégration ;
- tests UI ;
- tests sécurité ;
- tests SQLite ;
- tests i18n ;
- tests adaptateurs.

Tester les environnements Windows disponibles et utiliser des mocks pour les dépendances matérielles ou réseau lorsque nécessaire.

## 20. Traçabilité

Créer `docs/TRACEABILITY.md`.

Format :

| ID | Exigence | Module | Fichiers | Test | Statut |
|---|---|---|---|---|---|

Statuts :
- PLANNED ;
- IN_PROGRESS ;
- IMPLEMENTED ;
- VERIFIED ;
- BLOCKED.

Une fonctionnalité ne peut être VERIFIED que si elle a été réellement testée.

## 21. Documentation obligatoire

Maintenir :
- README.md ;
- CLAUDE.md ;
- docs/PROJECT_ANALYSIS.md ;
- docs/IMPLEMENTATION_PLAN.md ;
- docs/ARCHITECTURE.md ;
- docs/TRACEABILITY.md ;
- docs/SECURITY.md ;
- docs/WIFI_MANAGER.md ;
- docs/USER_GUIDE.md ;
- docs/TROUBLESHOOTING.md ;
- docs/RELEASE.md.

## 22. CLAUDE.md

À la racine du projet, créer un CLAUDE.md contenant :
- commandes de lancement ;
- commandes de tests ;
- architecture ;
- conventions ;
- sécurité ;
- structure ;
- procédure de validation ;
- fichiers importants.

Claude Code doit lire et respecter ce fichier à chaque session.

## 23. Critères d’acceptation

Le projet est accepté seulement si :
- application démarrable ;
- imports corrects ;
- navigation complète ;
- Dashboard opérationnel ;
- SQLite opérationnel ;
- FR/EN opérationnels ;
- services reliés aux Views ;
- diagnostics fonctionnels ;
- réseau fonctionnel ;
- WiFi Manager réel selon capacités ;
- commandes sécurisées ;
- UI non bloquante ;
- logs fonctionnels ;
- rapports fonctionnels ;
- sauvegardes/restaurations testées ;
- tests passants ;
- packaging vérifié.

## 24. Gestion des blocages

Pour tout blocage :
1. identifier la cause ;
2. tenter une résolution sûre ;
3. tester ;
4. si impossible, marquer BLOCKED ;
5. documenter cause, impact, dépendance, solution attendue et test nécessaire.

Ne jamais masquer un blocage.

## 25. Interdictions

Ne pas :
- supprimer des fonctionnalités pour faire passer les tests ;
- remplacer une fonction réelle par un faux résultat ;
- ignorer les maquettes ;
- contourner les protections ;
- stocker des secrets en clair ;
- bloquer l’interface ;
- casser les traductions ;
- modifier la base sans migration ;
- supprimer les tests ;
- déclarer VERIFIED sans preuve ;
- ajouter des dépendances inutiles ;
- réécrire massivement sans justification.

## 26. Définition de terminé

Une fonctionnalité est VERIFIED seulement si :
- UI présente ;
- ViewModel/service présent ;
- logique métier réelle ;
- gestion d’erreurs ;
- sécurité ;
- logs si nécessaire ;
- tests ;
- documentation ;
- intégration ;
- validation réelle.

## 27. Rapport final

Créer `FINAL_VALIDATION_REPORT.md` avec :
- résumé ;
- architecture finale ;
- fonctionnalités ;
- tests ;
- bugs corrigés ;
- VERIFIED ;
- BLOCKED ;
- dépendances externes ;
- risques ;
- lancement ;
- build ;
- packaging ;
- matrice finale.

## 28. Instruction finale

Ne demande pas à l’utilisateur de recopier les documents déjà présents dans le dépôt.

Commence par analyser le dépôt.

Puis :
**PLANIFIE → IMPLÉMENTE → TESTE → CORRIGE → VÉRIFIE → DOCUMENTE.**

Conserve le projet exécutable à chaque étape autant que possible.

La qualité, la sécurité, la fiabilité et la traçabilité priment sur la vitesse.
