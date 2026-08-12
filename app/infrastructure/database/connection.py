# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

import sqlite3
import os
from app.config.settings import Settings
from app.core.logger import logger

class DatabaseConnection:
    """
    Manages connection to the local SQLite database.
    """
    _connection = None

    @classmethod
    def get_connection(cls, db_path=None):
        if db_path is None:
            db_path = Settings.DB_PATH

        if cls._connection is None:
            logger.info(f"Initializing connection to SQLite database at {db_path}")
            # Ensure parent directories exist
            parent_dir = os.path.dirname(db_path)
            if parent_dir and not os.path.exists(parent_dir):
                os.makedirs(parent_dir)
            cls._connection = sqlite3.connect(db_path, check_same_thread=False)
            # Enable foreign key support
            cls._connection.execute("PRAGMA foreign_keys = ON;")
        return cls._connection

    @classmethod
    def close_connection(cls):
        if cls._connection is not None:
            logger.info("Closing database connection")
            cls._connection.close()
            cls._connection = None
