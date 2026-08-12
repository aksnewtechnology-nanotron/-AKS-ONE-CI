# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

import os
import unittest
from app.application.services.diagnostic_service import DiagnosticService
from app.application.services.network_service import NetworkService
from app.application.services.android_service import AndroidService

class TestCoreServices(unittest.TestCase):
    def test_diagnostic_service_metrics(self):
        metrics = DiagnosticService.get_system_diagnostic()
        self.assertIn("cpu_percent", metrics)
        self.assertIn("ram", metrics)
        self.assertIn("disks", metrics)
        self.assertIn("processes_count", metrics)

        ram = metrics["ram"]
        self.assertTrue(ram["total_gb"] > 0)

    def test_diagnostic_service_cleanup(self):
        # Create a mock file in tmp directory to clean up
        test_file = "/tmp/test_temp_clean.txt" if os.name != "nt" else os.path.join(os.environ.get("TEMP", ""), "test_temp_clean.txt")
        with open(test_file, "w") as f:
            f.write("temporary file content")

        res = DiagnosticService.run_cleanup()
        self.assertEqual(res["status"], "SUCCESS")
        self.assertTrue(res["freed_bytes"] > 0 or len(res["cleaned_files"]) > 0)
        self.assertFalse(os.path.exists(test_file))

    def test_network_service_ping(self):
        res = NetworkService.ping_host("127.0.0.1")
        self.assertEqual(res["host"], "127.0.0.1")
        self.assertTrue(res["success"])

    def test_android_service_simulation(self):
        presence = AndroidService.check_tools_presence()
        # On headless linux sandbox, real adb/fastboot will not be found, check help fallback instructions are returned
        if not presence["adb_present"]:
            self.assertIn("Certains outils Android", presence["help_instructions"])

        # Running simulated lists
        devices = AndroidService.list_devices()
        self.assertEqual(len(devices), 1)
        self.assertEqual(devices[0]["id"], "AKS_DEVICE_TEST")
        self.assertEqual(devices[0]["status"], "device")

if __name__ == "__main__":
    unittest.main()
