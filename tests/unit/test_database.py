# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

import os
import unittest
import sqlite3
from app.infrastructure.database.connection import DatabaseConnection
from app.infrastructure.database.migrations import apply_migrations, hash_password

class TestDatabase(unittest.TestCase):
    def setUp(self):
        self.test_db = "test_database.db"
        if os.path.exists(self.test_db):
            os.remove(self.test_db)

    def tearDown(self):
        DatabaseConnection.close_connection()
        if os.path.exists(self.test_db):
            os.remove(self.test_db)

    def test_database_migrations_and_tables(self):
        apply_migrations(self.test_db)

        conn = DatabaseConnection.get_connection(self.test_db)
        cursor = conn.cursor()

        # Verify schema version
        cursor.execute("SELECT version FROM schema_version;")
        version = cursor.fetchone()[0]
        self.assertEqual(version, 17) # total migrations count

        # Verify tables list
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = [row[0] for row in cursor.fetchall()]

        expected_tables = [
            "schema_version", "users", "clients", "devices", "interventions",
            "diagnostics", "reports", "commands", "scripts", "applications",
            "inventory", "logs", "settings", "backups", "plugins", "automations",
            "wifi_routers", "wifi_devices"
        ]

        for table in expected_tables:
            self.assertIn(table, tables)

        # Verify default admin account creation
        cursor.execute("SELECT username, role, password_hash FROM users WHERE username='admin';")
        admin = cursor.fetchone()
        self.assertIsNotNone(admin)
        self.assertEqual(admin[1], "ADMIN")
        self.assertEqual(admin[2], hash_password("admin123"))

if __name__ == "__main__":
    unittest.main()
