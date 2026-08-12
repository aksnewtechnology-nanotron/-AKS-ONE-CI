# IMPLEMENTATION_PLAN

Ce document décrit le plan d'implémentation par étapes d'**AKS Ultimate Box**. Chaque étape est conçue pour être modulaire, testable et vérifiable.

---

## Phase 1 : Core & Infrastructure de Base (Base Sûre)

### Tâche 1.1 : Initialisation de la Configuration et des Logs
- **ID** : `AKS-CORE-001`
- **Objectif** : Mettre en place la configuration de l'application (chemins, constantes, clés de chiffrement) et configurer un système de logging robuste.
- **Fichiers concernés** :
  - `app/config/settings.py`
  - `app/core/logger.py`
- **Dépendances** : Aucune.
- **Implémentation** :
  - Centralisation des configurations (langue par défaut, chemin DB, etc.).
  - Configuration de `logging` Python vers un fichier tournant et la console standard.
  - S'assurer qu'aucun mot de passe ou secret n'est journalisé (filtre de secrets).
- **Test** : Écrire des tests unitaires validant l'absence de fuite de secrets dans les logs et la configuration correcte.
- **Statut** : PLANNED

### Tâche 1.2 : Base de données SQLite & Migrations Versionnées
- **ID** : `AKS-DB-001`
- **Objectif** : Initialiser la base SQLite locale avec les 17 tables nécessaires et un mécanisme de migration versionné.
- **Fichiers concernés** :
  - `app/infrastructure/database/connection.py`
  - `app/infrastructure/database/migrations.py`
- **Dépendances** : `AKS-CORE-001`
- **Implémentation** :
  - Définition du schéma SQL pour toutes les tables (users, clients, devices, interventions, logs, settings, etc.).
  - Hachage sécurisé des mots de passe avec SHA-256 (pour les utilisateurs).
  - Versionnement et exécution automatique des migrations sur une base vierge.
- **Test** : Tests unitaires de création de base de données, insertion et mise à jour de données.
- **Statut** : PLANNED

---

## Phase 2 : Couche de Sécurité & Commandes Système (Sécurité & Robustesse)

### Tâche 2.1 : SecurityPolicy
- **ID** : `AKS-SEC-001`
- **Objectif** : Implémenter le contrôleur de politique de sécurité avec ses 4 niveaux.
- **Fichiers concernés** :
  - `app/infrastructure/security/policy.py`
  - `app/domain/enums/security_level.py`
- **Dépendances** : `AKS-DB-001`
- **Implémentation** :
  - Définition des niveaux : `READ_ONLY`, `LOW`, `SYSTEM`, `CRITICAL`.
  - Contrôle d'accès pour chaque commande ou script.
  - Journalisation de toutes les actions auditées (qui, quoi, quand, durée, résultat).
- **Test** : Tests unitaires de vérification de permission et de refus d'accès pour des actions non autorisées.
- **Statut** : PLANNED

### Tâche 2.2 : CommandRunner Sécurisé
- **ID** : `AKS-SYS-001`
- **Objectif** : Créer un exécuteur de commandes centralisé, robuste et supportant le mock pour les environnements de test Linux.
- **Fichiers concernés** :
  - `app/infrastructure/system/command_runner.py`
- **Dépendances** : `AKS-SEC-001`
- **Implémentation** :
  - Utilisation de `subprocess.run` avec `shell=False` par défaut.
  - Validation rigoureuse des arguments de commande (listes blanches).
  - Gestion des timeouts, capture de stdout/stderr, code de retour.
  - Simulation (Mock) intelligente des outils spécifiques à Windows (SFC, DISM) ou réseaux sous Linux pour assurer la réussite des tests automatiques de CI.
- **Test** : Tests unitaires simulant des exécutions de commandes réussies, en échec et en timeout.
- **Statut** : PLANNED

---

## Phase 3 : Internationalisation & Services Applicatifs

### Tâche 3.1 : Internationalisation Dynamique (i18n)
- **ID** : `AKS-I18N-001`
- **Objectif** : Fournir un gestionnaire de traductions dynamiques pour FR et EN sans coder de chaînes en dur.
- **Fichiers concernés** :
  - `app/presentation/i18n/translator.py`
  - `resources/translations/fr.json`
  - `resources/translations/en.json`
- **Dépendances** : `AKS-CORE-001`
- **Implémentation** :
  - Un gestionnaire de langues lisant des fichiers JSON.
  - Intégration avec les mécanismes de rafraîchissement d'IHM Qt.
- **Test** : Tests de récupération des clés dans les deux langues.
- **Statut** : PLANNED

### Tâche 3.2 : Services de Diagnostic, Réseau, Android & Routeurs (WiFi Manager)
- **ID** : `AKS-SERV-001`
- **Objectif** : Coder les services métiers fondamentaux.
- **Fichiers concernés** :
  - `app/application/services/diagnostic_service.py`
  - `app/application/services/network_service.py`
  - `app/application/services/android_service.py`
  - `app/application/services/wifi_manager_service.py`
  - `app/infrastructure/router_adapters/`
- **Dépendances** : `AKS-SYS-001`
- **Implémentation** :
  - `DiagnosticService` : collecte CPU, RAM, OS, disques.
  - `NetworkService` : scan réseau local (ping, traceroute).
  - `AndroidService` : liste les appareils ADB, connectivité Fastboot.
  - `WifiManagerService` & `RouterAdapters` : adaptateurs TP-Link, Huawei, Generic, etc. Aucun faux résultat, renvoie une non-disponibilité si l'API ne supporte pas.
- **Test** : Mocks exhaustifs pour les adaptateurs de routeurs et les périphériques physiques.
- **Statut** : PLANNED

---

## Phase 4 : Interface Graphique PySide6 & ViewModels (MVVM)

### Tâche 4.1 : Fenêtre Principale (MainWindow) & Navigation Latérale
- **ID** : `AKS-UI-001`
- **Objectif** : Construire l'ossature graphique de l'application selon les maquettes de référence (couleur sombre, rouge/orange/vert, logo AKS).
- **Fichiers concernés** :
  - `app/presentation/views/main_window.py`
  - `app/presentation/widgets/sidebar.py`
  - `app/presentation/assets/stylesheet.qss`
- **Dépendances** : `AKS-I18N-001`
- **Implémentation** :
  - Barre latérale de navigation avec icônes.
  - Style centralisé QSS (Dark Theme, couleurs officielles AKS).
  - Zone de contenu dynamique (QStackedWidget).
  - Barre de recherche intelligente globale dans l'IHM.
- **Test** : Test de démarrage de l'IHM et de navigation entre les pages de base sans planter.
- **Statut** : PLANNED

### Tâche 4.2 : Connexion, Dashboard et Modules Système/Réseau/Android
- **ID** : `AKS-UI-002`
- **Objectif** : Implémenter les vues et ViewModels de base de l'application.
- **Fichiers concernés** :
  - `app/presentation/views/login_view.py`
  - `app/presentation/views/dashboard_view.py`
  - `app/presentation/viewmodels/`
  - `modules/` (liaison IHM/Services)
- **Dépendances** : `AKS-UI-001`, `AKS-SERV-001`
- **Implémentation** :
  - Écran de connexion sécurisé rattaché à la table `users`.
  - Dashboard avec widgets de statistiques et d'état.
  - Intégration de tous les modules système et réseaux dans la vue d'ensemble.
- **Test** : Tests UI avec `pytest-qt` pour vérifier l'interaction des boutons et l'envoi asynchrone des commandes.
- **Statut** : PLANNED

---

## Phase 5 : Gestion Clientèle, Interventions, Rapports et Sauvegardes (Métier Complet)

### Tâche 5.1 : Modules Clients, Appareils & Interventions (CRM Intégré)
- **ID** : `AKS-CRM-001`
- **Objectif** : Fournir l'IHM et les ViewModels pour gérer la clientèle et les interventions techniques.
- **Fichiers concernés** :
  - `app/presentation/views/crm_view.py`
  - `app/presentation/dialogs/client_dialog.py`
- **Dépendances** : `AKS-UI-001`
- **Implémentation** :
  - Tableaux interactifs avec filtres et recherche.
  - Modulaires de création et de mise à jour rattachés à la DB locale.
- **Test** : Tests unitaires et d'intégration d'insertion/lecture de fiches clients et d'appareils rattachés.
- **Statut** : PLANNED

### Tâche 5.2 : Rapports Professionnels, Sauvegardes .AKSBACKUP & Mode Urgence
- **ID** : `AKS-REP-001`
- **Objectif** : Implémenter la génération de rapports d'intervention (PDF/HTML/CSV) et l'outil de sauvegarde sécurisée.
- **Fichiers concernés** :
  - `app/infrastructure/reports/report_generator.py`
  - `app/infrastructure/backup/backup_manager.py`
  - `app/presentation/views/backup_view.py`
- **Dépendances** : `AKS-CRM-001`
- **Implémentation** :
  - `ReportGenerator` utilisant ReportLab pour les PDF (sans divulguer d'informations sensibles).
  - `BackupManager` empaquetant la base SQLite, les configurations et fichiers dans une archive `.AKSBACKUP` chiffrée.
  - Mode Urgence accessible instantanément.
- **Test** : Tests de génération de PDF valides, et de sauvegarde/restauration intègre.
- **Statut** : PLANNED

---

## Phase 6 : Finalisation, Plugins, Tests de Non-Régression & Packaging

### Tâche 6.1 : Système de Plugins & Finalisation Globale
- **ID** : `AKS-PLG-001`
- **Objectif** : Intégrer l'architecture de plugins et finaliser l'ensemble des modules auxiliaires (Aide, Inventaire, Scripts).
- **Fichiers concernés** :
  - `app/infrastructure/plugins/plugin_manager.py`
- **Dépendances** : `AKS-UI-002`
- **Implémentation** :
  - Chargement dynamique des plugins à partir de manifests JSON.
  - Vérification stricte des permissions accordées aux plugins.
- **Test** : Tests unitaires de chargement d'un plugin fictif valide et rejet d'un plugin non conforme.
- **Statut** : PLANNED

### Tâche 6.2 : Validation Globale & Script de Packaging PyInstaller
- **ID** : `AKS-PKG-001`
- **Objectif** : S'assurer que tous les tests passent et configurer le script de build pour Windows.
- **Fichiers concernés** :
  - `pyinstaller.spec`
  - `FINAL_VALIDATION_REPORT.md`
- **Dépendances** : Toutes les étapes précédentes.
- **Implémentation** :
  - Exécution complète de la suite de tests unitaires et UI.
  - Configuration de la compilation PyInstaller avec inclusion de l'icône et des assets graphiques.
  - Rédaction du rapport de validation final.
- **Test** : Lancement réussi de l'application packagée sans crash d'imports.
- **Statut** : PLANNED
