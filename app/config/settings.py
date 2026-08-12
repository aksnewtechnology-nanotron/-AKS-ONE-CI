# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

import os

class Settings:
    # Application Info
    APP_NAME = "AKS Ultimate Box"
    VERSION = "1.0.0"
    MOTTO = "Union, Discipline, Travail"
    CONTACT_PHONE = "+2250101521947"
    CONTACT_EMAIL = "aksnewtechnology@gmail.com"

    # Paths
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    DB_PATH = os.path.join(BASE_DIR, "database.db")
    LOG_DIR = os.path.join(BASE_DIR, "logs")
    BACKUP_DIR = os.path.join(BASE_DIR, "backups")
    REPORTS_DIR = os.path.join(BASE_DIR, "reports")
    TRANSLATIONS_DIR = os.path.join(BASE_DIR, "resources", "translations")
    PLUGINS_DIR = os.path.join(BASE_DIR, "app", "infrastructure", "plugins")

    # Security & Encryption
    # In a real app, this should be loaded from a secure environment or system vault.
    SECRET_KEY = b"AKS_ULTIMATE_BOX_SUPER_SECRET_KEY_2026!!!"
    PASSWORD_SALT = "AKS_ONE_CI_SALT_2026"

    # Default Language
    DEFAULT_LANGUAGE = "fr"

    @classmethod
    def ensure_directories(cls):
        for directory in [cls.LOG_DIR, cls.BACKUP_DIR, cls.REPORTS_DIR]:
            if not os.path.exists(directory):
                os.makedirs(directory)

Settings.ensure_directories()
