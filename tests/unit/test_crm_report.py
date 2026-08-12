# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

import os
import unittest
from app.infrastructure.reports.report_generator import ReportGenerator
from app.infrastructure.backup.backup_manager import BackupManager
from app.infrastructure.database.migrations import apply_migrations
from app.infrastructure.database.connection import DatabaseConnection

class TestCRMAndReporting(unittest.TestCase):
    def setUp(self):
        self.test_db = "test_crm_rep.db"
        if os.path.exists(self.test_db):
            os.remove(self.test_db)
        apply_migrations(self.test_db)
        BackupManager.set_db_path(self.test_db)

    def tearDown(self):
        DatabaseConnection.close_connection()
        BackupManager.set_db_path(None)
        if os.path.exists(self.test_db):
            os.remove(self.test_db)
        for f in ["test_report.pdf", "test_export.csv", "test_save.AKSBACKUP"]:
            fp = os.path.join("backups", f)
            if os.path.exists(fp):
                os.remove(fp)
            if os.path.exists(f):
                os.remove(f)

    def test_report_pdf_generation(self):
        data = {
            "reference": "AKS-INT-99",
            "client_name": "Koffi Yao",
            "device_model": "HP EliteBook 840",
            "work_done": "Remplacement pâte thermique, dépoussiérage et réinstallation Windows.",
            "cost": 15000.0,
            "status": "COMPLETED"
        }
        res = ReportGenerator.generate_pdf_intervention_report("test_report.pdf", data)
        self.assertTrue(res)
        self.assertTrue(os.path.exists("test_report.pdf"))

    def test_csv_generation(self):
        headers = ["ID", "Name", "Cost"]
        rows = [[1, "Test Device Repair", 500.0]]
        res = ReportGenerator.generate_csv_export("test_export.csv", headers, rows)
        self.assertTrue(res)
        self.assertTrue(os.path.exists("test_export.csv"))

    def test_backup_and_restore(self):
        # Insert a test client to verify restoration
        conn = DatabaseConnection.get_connection(self.test_db)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO clients (name, phone) VALUES ('Koffi Marie', '+225001122');")
        conn.commit()

        # Create backup
        backup_path = BackupManager.create_backup("test_save.AKSBACKUP")
        self.assertTrue(os.path.exists(backup_path))

        # Clear/Delete database client row
        cursor.execute("DELETE FROM clients;")
        conn.commit()

        # Restore from backup
        res = BackupManager.restore_backup(backup_path)
        self.assertTrue(res)

        # Confirm client restored
        conn_restored = DatabaseConnection.get_connection(self.test_db)
        cursor_restored = conn_restored.cursor()
        cursor_restored.execute("SELECT name FROM clients WHERE phone='+225001122';")
        restored_client = cursor_restored.fetchone()
        self.assertIsNotNone(restored_client)
        self.assertEqual(restored_client[0], "Koffi Marie")

if __name__ == "__main__":
    unittest.main()
