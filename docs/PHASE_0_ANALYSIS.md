# A.K.S ULTIMATE BOX — Spécification d'Architecture & Conception Technique (PHASE 0)

## 1. Vision et Objectif du Projet
**A.K.S ULTIMATE BOX** est une boîte à outils informatique professionnelle, multiplateforme (Windows 10/11, macOS Intel/Apple Silicon, Linux x64/ARM64), portable, autonome, sécurisée et modulaire.
Elle permet d'effectuer des diagnostics système/matériel/réseau, des opérations de maintenance, de la sécurisation, de l'automatisation, la gestion de scripts, et d'administrer dynamiquement ses propres dépendances via le **A.K.S Dependency Center**.

> **Règle absolue :** Le module **Rapport Client** est définitivement supprimé. Il ne figure dans aucun composant, code, menu, base de données, test ou documentation.

---

## 2. Stack Technique Recommandée & Justification

| Composant | Technologie | Justification |
| :--- | :--- | :--- |
| **Langage de base** | Python 3.12+ | Portable, typage moderne, support natif multiplateforme, rich écosystème système. |
| **Framework GUI** | PySide6 (Qt 6) | Performance native, GPU acceleration, stylisable via QSS (Noir / Vert Technologique / Gris Métallique), gestion robuste du threading (`QThread`, `QRunnable`). |
| **Système / Réseau** | `psutil`, `netifaces`/`socket`, `subprocess` natif | Accès bas niveau multiplateforme pour processeur, mémoire, disque, interfaces réseau et processus. |
| **Sécurité & Hash** | `hashlib` (SHA-256), `ssl`, `urllib.request` | Validation cryptographique sans dépendances externes lourdes. |
| **Stockage & Config** | JSON / SQLite (`sqlite3` natif) | Zéro serveur, écriture locale sécurisée, parfaite portabilité sur clé USB/SSD externe. |
| **Tests & Qualité** | `pytest`, `pytest-qt` | Tests unitaires, fonctionnels et UI non-bloquants. |

---

## 3. Architecture des Dossiers du Projet

```text
aks_ultimate_box/
├── main.py                     # Point d'entrée principal de l'application
├── requirements.txt            # Dépendances Python nécessaires
├── README.md                   # Documentation utilisateur et installation
├── docs/
│   └── PHASE_0_ANALYSIS.md     # Spécification d'architecture
├── app/
│   ├── __init__.py
│   ├── core/                   # Cœur d'A.K.S
│   │   ├── __init__.py
│   │   ├── engine.py           # Orchestrateur d'application & Lifecycle
│   │   ├── platform.py         # Détection dynamique d'OS & Architecture
│   │   ├── security.py         # Validation SHA-256, HTTPS, Whitelist URL
│   │   ├── logging.py          # Système centralisé de journalisation
│   │   ├── config.py           # Gestionnaire de configuration (JSON)
│   │   └── permissions.py      # Vérification des privilèges (Admin/Root)
│   ├── gui/                    # Interface Graphique PySide6
│   │   ├── __init__.py
│   │   ├── window.py           # Fenêtre principale (MainWindow)
│   │   ├── theme.py            # Charte graphique QSS (Noir/Vert/Gris)
│   │   ├── components/         # Composants UI réutilisables (Cards, Nav, Status)
│   │   └── views/              # Vues par module (Dashboard, Diagnostic, etc.)
│   ├── modules/                # Modules métiers isolés
│   │   ├── __init__.py
│   │   ├── base.py             # Interface abstraite BaseModule
│   │   ├── system/             # Diagnostic système
│   │   ├── hardware/           # Diagnostic matériel
│   │   ├── network/            # Diagnostic réseau
│   │   ├── maintenance/        # Opérations de nettoyage & optimisation
│   │   ├── security/           # Vérification sécurité & pare-feu
│   │   ├── automation/         # Tâches d'automatisation
│   │   ├── scripts/            # Gestionnaire de scripts utilisateur
│   │   └── dependency_center/ # A.K.S Dependency Center & Catalog
│   ├── runtimes/               # Gestion des runtimes isolés
│   │   ├── active/             # Runtime en cours d'exécution
│   │   ├── versions/           # Versions téléchargées (A, B, C...)
│   │   └── manifests/          # Fichiers de configuration des runtimes
│   └── resources/              # Ressources statiques
│       ├── assets/             # Icônes, Logos, Preview
│       ├── scripts/            # Scripts par défaut
│       └── catalog/            # Catalogues de dépendances JSON
├── data/                       # Données utilisateur (Mode portable)
├── logs/                       # Journaux de bord
└── tests/                      # Suite de tests automatisés (pytest)
```

---

## 4. Architecture Core & Platform Adapter

### 4.1. Core API
Le cœur d'A.K.S expose une API unique pour la détection de système sans que les modules individuels n'interrogent le système eux-mêmes :
- `get_os()` -> `"windows" | "darwin" | "linux"`
- `get_architecture()` -> `"x86_64" | "arm64"`
- `get_cpu_info()` -> `dict`
- `get_permissions()` -> `bool` (Admin/Root check)
- `is_portable_mode()` -> `bool`

### 4.2. Isolation Plateforme
Chaque fonctionnalité spécifique à un OS (ex: Registre Windows, Systemd Linux, macOS plist) est encapsulée dans un adaptateur sous `app/core/adapters/`. Si une fonction n'est pas supportée, elle retourne un statut standardisé : `NOT_AVAILABLE`.

---

## 5. Stratégie Portable & Mode Hors-Ligne

1. **Chemins Relatifs Dynamiques :** Aucun chemin absolu durci (`C:\...`). Tous les répertoires de données, logs, cache et runtimes sont résolus par rapport à la racine du binaire ou du script parent `Path(__file__).resolve().parent`.
2. **Mode Hors-Ligne Natif :** Toutes les opérations de diagnostic, maintenance et exécution de scripts fonctionnent sans connexion réseau.
3. **Protection Réseau :** Les requêtes HTTP ne sont émises que sur demande explicite de l'utilisateur (mise à jour, Dependency Center). Des timeouts stricts (5s) préviennent tout blocage d'interface.

---

## 6. Architecture A.K.S Dependency Center, Sécurité & Rollback

### 6.1. Whitelist des Sources
Seules les connexions HTTPS vers les domaines whitelistés sont autorisées :
- `python.org`
- `github.com` (Release assets officiels A.K.S)
- `microsoft.com`

### 6.2. Workflow de Téléchargement & Rollback Atomique
```text
[ Recherche Catalog ]
          ↓
[ Téléchargement HTTPS ] → Temp Folder
          ↓
[ Contrôle SHA-256 & Signature ] ❌ (Si échec -> Abandon)
          ↓
[ Installation dans runtimes/versions/vX ]
          ↓
[ Exécution Tests de Compatibilité en Mode Isolé ]
          ↓
   [ Reussite ? ]
    ├── Oui → Mise à jour du lien symbolique / pointeur dans runtimes/active (Activation)
    └── Non → Destruction de vX & Maintien de l'ancienne version active (Rollback)
```

---

## 7. Identité Visuelle & UI/UX (Noir / Vert / Gris)

- **Fond Principal :** `#121212` / `#1A1A1A` (Noir pur & Charcoal)
- **Accents Technologiques :** `#00FF66` / `#00E65C` (Vert Néon / Vert Mat)
- **Bordures & Conteneurs :** `#2D2D2D` / `#3A3A3A` (Gris Métallique)
- **Textes :** `#FFFFFF` (Titres), `#B0B0B0` (Secondaire)
- **Règles UX :** Tout chargement long s'exécute dans un thread d'arrière-plan (`QThread`). Aucun gel d'interface GUI.

---

## 8. Feuille de Route & Phases de Développement

1. **PHASE 0 — Architecture & Conception (Actuelle)**
2. **PHASE 1 — Core Engine & Platform Adapter** (Logging, Config, Permissions, Platform API)
3. **PHASE 2 — Interface Graphique & Dashboard** (Theme QSS, MainWindow, Nav, Cards, Statuts)
4. **PHASE 3 — Diagnostic Système, Matériel & Réseau** (psutil, socket, netifaces)
5. **PHASE 4 — Maintenance, Sécurité & Automatisation** (Nettoyage, Pare-feu, Cron/Tasks)
6. **PHASE 5 — Gestionnaire de Scripts** (Runner sécurisé, Python/Bash/Powershell)
7. **PHASE 6 — A.K.S Dependency Center & Rollback** (Catalog JSON, HTTPS, SHA-256, Isolation, Rollback)
8. **PHASE 7 — Tests Globaux, Multiplateforme & Documentation**
