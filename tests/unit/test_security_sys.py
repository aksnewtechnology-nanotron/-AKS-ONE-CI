# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

import os
import unittest
from app.domain.enums.security_level import SecurityLevel
from app.infrastructure.security.policy import SecurityPolicy
from app.infrastructure.system.command_runner import CommandRunner
from app.infrastructure.database.connection import DatabaseConnection
from app.infrastructure.database.migrations import apply_migrations

class TestSecurityAndSystem(unittest.TestCase):
    def setUp(self):
        self.test_db = "test_sec_sys.db"
        if os.path.exists(self.test_db):
            os.remove(self.test_db)
        apply_migrations(self.test_db)

    def tearDown(self):
        DatabaseConnection.close_connection()
        if os.path.exists(self.test_db):
            os.remove(self.test_db)

    def test_security_policy_permissions(self):
        # Admin can do anything
        self.assertTrue(SecurityPolicy.check_permission("ADMIN", SecurityLevel.CRITICAL))
        self.assertTrue(SecurityPolicy.check_permission("ADMIN", SecurityLevel.SYSTEM))

        # Technician can do system, low, read_only, but NOT critical
        self.assertFalse(SecurityPolicy.check_permission("TECHNICIAN", SecurityLevel.CRITICAL))
        self.assertTrue(SecurityPolicy.check_permission("TECHNICIAN", SecurityLevel.SYSTEM))
        self.assertTrue(SecurityPolicy.check_permission("TECHNICIAN", SecurityLevel.LOW))

        # Guest can only do read_only
        self.assertFalse(SecurityPolicy.check_permission("GUEST", SecurityLevel.SYSTEM))
        self.assertTrue(SecurityPolicy.check_permission("GUEST", SecurityLevel.READ_ONLY))

    def test_audit_logging(self):
        SecurityPolicy.audit_action("tester", "Security", "Tested Policy Rules", "PASSED", 0, 50)

        conn = DatabaseConnection.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT username, module, action, result FROM logs WHERE username='tester';")
        log = cursor.fetchone()

        self.assertIsNotNone(log)
        self.assertEqual(log[1], "Security")
        self.assertEqual(log[2], "Tested Policy Rules")
        self.assertEqual(log[3], "PASSED")

    def test_command_runner_validations(self):
        # Valid whitelist command
        self.assertTrue(CommandRunner.validate_command(["ping", "8.8.8.8"]))
        self.assertTrue(CommandRunner.validate_command(["sfc", "/scannow"]))

        # Unauthorized command
        self.assertFalse(CommandRunner.validate_command(["rm", "-rf", "/"]))

        # Command injection check
        self.assertFalse(CommandRunner.validate_command(["ping", "8.8.8.8; rm -rf /"]))
        self.assertFalse(CommandRunner.validate_command(["ping", "8.8.8.8 && sc stop Defender"]))

    def test_command_runner_simulated_execution(self):
        # Running SFC simulation
        code, stdout, stderr, dur = CommandRunner.run(["sfc", "/scannow"], simulate_on_linux=True)
        self.assertEqual(code, 0)
        self.assertIn("fichiers endommagés", stdout)
        self.assertEqual(stderr, "")
        self.assertTrue(dur > 0)

if __name__ == "__main__":
    unittest.main()
