# PROJECT_ANALYSIS

## 1. Résumé du projet et objectif du logiciel
**A.K.S Ultimate Box** (ou "AKS Ultimate Box") est une suite logicielle d'administration système, d'optimisation et d'assistance technique multi-plateforme (principale cible : Windows 10/11 64-bit et périphériques connectés tels que routeurs, appareils Android via ADB/Fastboot).
Il s'agit d'une boîte à outils tout-en-un pour les techniciens réseau et systèmes, permettant de centraliser les diagnostics, d'automatiser des scripts, d'administrer des routeurs ou modems via des adaptateurs réels (WiFi Manager), de gérer des clients, parcs d'appareils et interventions dans une base SQLite locale, d'exécuter des diagnostics et outils de nettoyage, de gérer des sauvegardes et d'éditer des rapports d'intervention.

L'application est construite en **Python 3.11+** avec l'interface graphique **PySide6** (Qt6) en respectant un paradigme d'architecture propre (Clean Architecture / MVVM), tout en garantissant que les tâches longues ne bloquent jamais l'interface utilisateur grâce à des threads asynchrones (`QThread` / `QThreadPool`).

---

## 2. Stack Technique
- **Langage de programmation** : Python 3.11+
- **Framework IHM** : PySide6 (6.11.1+)
- **Base de données** : SQLite (persistance locale)
- **Dépendances système/réseau** :
  - `psutil` (diagnostics CPU/RAM/disques/processus)
  - `requests` (communications API routeurs, téléchargements)
  - `cryptography` (sécurisation, hachage, chiffrement des données de configuration et secrets)
  - `reportlab` / `Pillow` (génération de rapports PDF, traitement d'images)
- **Tests** : `pytest`, `pytest-qt`
- **Packaging** : `PyInstaller` pour distribuer l'exécutable autonome sous Windows.

---

## 3. Architecture Détectée et Recommandée

### Architecture Logicielle Globale (Clean Architecture + MVVM)
L'application est structurée pour séparer strictement l'IHM (Views/Widgets) de la logique applicative (ViewModels/Services/Domain/Infrastructure).

```text
app/
├── core/                       # Gestion du cycle de vie, démarrage, configurations globales
├── config/                     # Paramètres d'application, configuration DB, variables d'environnement
├── domain/                     # Logique pure et entités métier (indépendantes de PySide6)
│   ├── models/                 # Modèles (User, Client, Device, Intervention, etc.)
│   └── enums/                  # Enums (Niveau sécurité, statut intervention, types)
├── application/                # Services applicatifs coordonnant le business log
│   ├── services/               # Services métier (WiFiManagerService, SystemDiagnosticService, etc.)
│   └── use_cases/              # Cas d'utilisation spécifiques
├── infrastructure/             # Connecteurs de bas niveau et implémentations concrètes
│   ├── database/               # SQLite, connexion, sessions et migrations versionnées
│   ├── security/               # SecurityPolicy, gestion des droits utilisateur, cryptographie
│   ├── system/                 # CommandRunner, diagnostics Windows, SFC/DISM
│   ├── network/                # Ping, détection d'interfaces
│   ├── android/                # Interfaçage ADB / Fastboot
│   ├── router_adapters/        # Adaptateurs pour chaque type de Box/Routeur (Huawei, TP-Link, Livebox, etc.)
│   ├── backup/                 # Sauvegardes .AKSBACKUP, vérification d'intégrité
│   ├── reports/                # Report generator (PDF, HTML, CSV, TXT)
│   └── plugins/                # Plugin manager (manifest, bac à sable, permissions)
└── presentation/               # Couche IHM Qt
    ├── views/                  # Fenêtres et conteneurs principaux (MainWindow, LoginView)
    ├── viewmodels/             # ViewModels (gestion de l'état d'interface, thread workers)
    ├── dialogs/                # Boîtes de dialogue (Confirmations, Ajout client/appareil)
    ├── widgets/                # Widgets customisés réutilisables
    └── i18n/                   # Internationalisation dynamique (FR / EN)
```

---

## 4. Liste Complète des Modules Requis (30 Modules)
1. **Dashboard** : Vue d'ensemble du système, raccourcis, métriques système rapides et historique des actions.
2. **Diagnostic système** : Informations détaillées OS, mises à jour, processus, services, démarrage, tâches planifiées.
3. **Diagnostic matériel** : Détails CPU, RAM, GPU, disques, périphériques, pilotes et températures.
4. **Nettoyage & optimisation** : Nettoyage de fichiers temporaires, caches, optimisation de la RAM, réparation système.
5. **Maintenance Windows** : Lanceur SFC, DISM, CHKDSK avec gestion du niveau de risque et avertissements clairs.
6. **Windows App Cleaner** : Désinstallation propre et suppression des bloatwares.
7. **System Shortcuts** : Raccourcis rapides vers les utilitaires système Windows (Gestionnaire de périphériques, Registre, Services, Observateur d'événements, etc.).
8. **Dictionnaire de commandes** : Base de données de commandes Windows, PowerShell, ADB, etc. triées par catégorie.
9. **Recherche intelligente** : Moteur de recherche universel dans les outils, les commandes, les clients ou le dictionnaire.
10. **Terminal** : Console interactive multi-environnement intégrée (CMD, PowerShell, Python, Batch, ADB).
11. **Android / ADB / Fastboot** : Détection de téléphones, shell, pull/push, installation APK, logcat, reboot.
12. **Réseau** : Détection des adaptateurs réseau, ping, traceroute, scan d'IP locales, DNS lookup.
13. **WiFi Manager** : Gestion des routeurs par adaptateur (TP-Link, Huawei, Livebox, Freebox, Technicolor, Zyxel, Ubiquiti).
14. **Sécurité** : Intégration de `SecurityPolicy` (READ_ONLY, LOW, SYSTEM, CRITICAL), historique d'audit, avertissements de sécurité.
15. **Script Center** : Bibliothèque et exécuteur sécurisé de scripts (.bat, .ps1, .py, .sh).
16. **Automation Center** : Planification de tâches et enchaînements d'actions automatiques (ex: Diagnostic + Nettoyage + Rapport).
17. **Clients** : Carnet de clients (identité, coordonnées, entreprise, historique, notes).
18. **Appareils** : Fiche technique des machines gérées, rattachées aux clients.
19. **Interventions** : Suivi des tickets d'assistance (panne, travaux effectués, coût, statut, technicien).
20. **Rapports** : Générateur de rapports professionnels (PDF, HTML, TXT, CSV) pour les interventions et diagnostics.
21. **Sauvegardes** : Export/Import crypté au format `.AKSBACKUP` de l'état de l'application (SQLite, scripts, configs).
22. **Journal (Logs)** : Historique d'audit global (action, utilisateur, durée, code retour), respectant le non-enregistrement de secrets.
23. **Mode Urgence** : Raccourci vers les diagnostics d'urgence, blocage réseau, restauration de sauvegarde rapide ou réinstallation de services système.
24. **Plugins** : Architecture d'extension avec bac à sable contrôlé et vérification des manifests JSON.
25. **Inventaire** : Gestion du matériel disponible (pièces détachées, routeurs, câbles) avec alertes de stock.
26. **Paramètres** : Sélection de la langue (FR/EN), personnalisation de l'IHM, configuration de la base de données.
27. **Aide** : Documentation intégrée, raccourcis clavier, liens d'assistance.
28. **Connexion / Authentification** (requis par la sécurité pour auditer les actions).
29. **Changement de Langue à la Volée** (requiert des traducteurs dynamiques ou rafraîchissement d'IHM).
30. **Utilitaire d'Installation / Configuration Initiale** (initialisation DB, détection ADB, etc.).

---

## 5. Analyse de l'existant
- **Fichiers dans le dépôt initial** : Le dépôt contenait uniquement un fichier `README.md` minimaliste lié à "AKS ONE CI" (une application web/mobile de services en Côte d'Ivoire).
- **Fichiers d'entrée de projet** (sous `/tmp/file_attachments/projet aks pour Claude code/` ou copiés dans `projet_aks_src/`) :
  - `PROMPT_CLAUDE_CODE.md` (un document Word DOCX contenant le Master Prompt)
  - `CAHIER_DES_CHARGES_CLAUDE_CODE_AKS_ULTIMATE_BOX.md` (le cahier des charges détaillé)
  - `icône du logiciel.png` (icône officielle de l'application)
  - `logo aks.png` (logo officiel AKS ONE CI)
  - `l’interface principale.png` (capture d'écran ou maquette graphique servant de référence visuelle)
- **Fichiers créés pour l'initialisation de l'analyse** :
  - Les structures de répertoires sous `app/`, `modules/`, `resources/`, `tests/` ont été créées pour amorcer le développement.
  - La base de données `database.db` est présente mais initialement vide.

---

## 6. Dépendances Externes, Risques et Cohérence

### Dépendances Externes Majeures :
- **Commandes Windows** : SFC, DISM, CHKDSK, netsh, ipconfig, etc. nécessitent des privilèges d'administrateur sous Windows.
- **ADB & Fastboot** : Requiert la présence des binaires de la plateforme Android SDK ou d'indiquer à l'utilisateur comment les installer en cas d'absence.
- **APIs de Box / Routeurs** : Les protocoles d'administration varient fortement selon les constructeurs. Des adaptateurs simulés/mocketés ou robustes doivent être prévus en cas de non-connexion réelle à une Box physique.

### Risques techniques identifiés :
1. **Accès Administrateur / UAC sous Windows** : Certaines commandes de maintenance (SFC/DISM) échoueront si l'application est lancée sans privilèges admin. Il faudra le détecter proprement et afficher un avertissement, ou demander une élévation de privilèges.
2. **Environnement Linux (Sandbox)** : Le développement et l'exécution dans ce sandbox se font sous Linux, alors que la cible principale est Windows. Les commandes système Windows (SFC, DISM, Registry, etc.) doivent être **mocketées** intelligemment sous Linux ou passer par un adaptateur d'exécution (`CommandRunner`) capable de simuler des comportements de test ou d'intercepter les appels système de manière transparente pour les tests unitaires et d'intégration, tout en étant 100% réel sur Windows.
3. **Bloquage de l'IHM** : Les opérations de maintenance (SFC/DISM) ou les scans réseau peuvent prendre plusieurs minutes. L'utilisation rigoureuse de threads asynchrones (`QThread` / `QThreadPool`) est indispensable.
4. **Intégrité de la Base de Données** : Les modifications de schéma de base de données doivent être bien documentées et versionnées sous forme de migrations pour éviter de corrompre les données utilisateur.

---

## 7. Plan d'Implémentation Recommandé
L'implémentation doit se faire de manière progressive et modulaire :
1. **Core / Config & Database** : Mise en place des configurations, du gestionnaire de logs, du chiffrement et du schéma SQLite initial (avec migrations).
2. **Security & System** : Implémentation du `SecurityPolicy` et du `CommandRunner` sécurisé capable d'exécuter des commandes et de simuler proprement leur exécution sous Linux (Sandbox) pour les tests.
3. **I18n (Internationalisation)** : Création de la couche de traduction FR/EN et du mécanisme de mise à jour dynamique.
4. **Application Services** : Développement des services de diagnostic, de maintenance, d'Android/ADB, de réseau et des routeurs (WiFi Manager).
5. **Presentation (IHM Qt - PySide6)** :
   - Mise en place de l'interface principale (navigation latérale, style CSS inspiré de la charte AKS).
   - Fenêtre de login et écran de démarrage (Splash Screen / Initialisation).
   - Intégration des ViewModels pour chaque module et liaison avec l'IHM.
6. **Modules métier** (Clients, Appareils, Interventions, Inventaire, Sauvegardes).
7. **Rapports & Plugins** : Moteur d'exportation de rapports (PDF via reportlab, etc.) et système de plugins.
8. **Validation & Packaging** : Tests unitaires, d'intégration et préparation du build PyInstaller.
