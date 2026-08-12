# TRACEABILITY MATRIX

Ce document assure le suivi et la traçabilité de toutes les exigences requises pour le projet **AKS Ultimate Box**.

| ID | Exigence | Source | Module | Fichiers | Test | Statut |
|---|---|---|---|---|---|---|
| **AKS-CORE-001** | Initialisation de la Configuration et des Logs (sans fuites de secrets) | Cahier des charges §3 | Configuration / Core | `app/config/settings.py`, `app/core/logger.py` | `tests/unit/test_logger.py` | PLANNED |
| **AKS-DB-001** | Base de données SQLite locale avec les 17 tables & migrations versionnées | Cahier des charges §14 / §18 | Database | `app/infrastructure/database/connection.py`, `app/infrastructure/database/migrations.py` | `tests/unit/test_database.py` | PLANNED |
| **AKS-SEC-001** | Contrôleur SecurityPolicy avec 4 niveaux (READ_ONLY, LOW, SYSTEM, CRITICAL) | Cahier des charges §13 / §17 | Sécurité | `app/infrastructure/security/policy.py`, `app/domain/enums/security_level.py` | `tests/unit/test_security.py` | PLANNED |
| **AKS-SYS-001** | CommandRunner sécurisé avec shell=False et mock d'exécution de test | Cahier des charges §11 / §14 | Système | `app/infrastructure/system/command_runner.py` | `tests/unit/test_command_runner.py` | PLANNED |
| **AKS-I18N-001** | Internationalisation dynamique complète (Français / Anglais) | Cahier des charges §7 / §9 | I18n | `app/presentation/i18n/translator.py` | `tests/unit/test_i18n.py` | PLANNED |
| **AKS-SERV-001** | Services de Diagnostic, Réseau, Android & Routeurs (WiFi Manager réel) | Cahier des charges §8 / §9 / §10 / §11 | Métier | `app/application/services/*`, `app/infrastructure/router_adapters/*` | `tests/unit/test_services.py` | PLANNED |
| **AKS-UI-001** | IHM Fenêtre Principale (MainWindow) & Navigation latérale | Cahier des charges §6 / §8 | Présentation | `app/presentation/views/main_window.py`, `app/presentation/widgets/sidebar.py` | `tests/ui/test_main_window.py` | PLANNED |
| **AKS-UI-002** | IHM Connexion, Dashboard et Liaison ViewModels-Services | Cahier des charges §6 / §8 / §23 | Présentation | `app/presentation/views/login_view.py`, `app/presentation/views/dashboard_view.py` | `tests/ui/test_ui_modules.py` | PLANNED |
| **AKS-CRM-001** | Gestion complète Clients, Appareils & Interventions (CRM) | Cahier des charges §15 | Présentation | `app/presentation/views/crm_view.py` | `tests/integration/test_crm_flow.py` | PLANNED |
| **AKS-REP-001** | Rapports (PDF/HTML/CSV/TXT), Sauvegardes `.AKSBACKUP` & Mode Urgence | Cahier des charges §16 / §21 | Infrastructure | `app/infrastructure/reports/*`, `app/infrastructure/backup/*` | `tests/unit/test_backup_report.py` | PLANNED |
| **AKS-PLG-001** | Architecture de Plugins extensible et sécurisée par Manifest | Cahier des charges §18 / §25 | Plugins | `app/infrastructure/plugins/plugin_manager.py` | `tests/unit/test_plugins.py` | PLANNED |
| **AKS-PKG-001** | Compilation et empaquetage autonome via PyInstaller pour Windows | Cahier des charges §3 / §36 | Packaging | `pyinstaller.spec` | Lancement de l'exécutable | PLANNED |
