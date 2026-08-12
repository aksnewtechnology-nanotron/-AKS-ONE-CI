# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

import os
import json
import unittest
import shutil
from app.infrastructure.plugins.plugin_manager import PluginManager
from app.application.services.emergency_service import EmergencyService
from app.config.settings import Settings

class TestPluginsAndEmergency(unittest.TestCase):
    def setUp(self):
        self.plugin_name = "mock_test_plugin"
        self.plugin_path = os.path.join(Settings.PLUGINS_DIR, self.plugin_name)
        if os.path.exists(self.plugin_path):
            shutil.rmtree(self.plugin_path)
        os.makedirs(self.plugin_path)

    def tearDown(self):
        if os.path.exists(self.plugin_path):
            shutil.rmtree(self.plugin_path)

    def test_plugin_manager_manifest_loading(self):
        # Create manifest
        manifest_data = {
            "name": "AKS Optimizer Extra",
            "version": "1.2.0",
            "entrypoint": "main.py",
            "permissions": ["SYSTEM", "READ_ONLY"]
        }
        with open(os.path.join(self.plugin_path, "manifest.json"), "w", encoding="utf-8") as f:
            json.dump(manifest_data, f, indent=4)

        manifest = PluginManager.load_plugin_manifest(self.plugin_name)
        self.assertEqual(manifest.get("name"), "AKS Optimizer Extra")
        self.assertEqual(manifest.get("version"), "1.2.0")

    def test_plugin_manager_invalid_manifest(self):
        # Missing permissions key
        manifest_data = {
            "name": "AKS Optimizer Extra",
            "version": "1.2.0",
            "entrypoint": "main.py"
        }
        with open(os.path.join(self.plugin_path, "manifest.json"), "w", encoding="utf-8") as f:
            json.dump(manifest_data, f, indent=4)

        manifest = PluginManager.load_plugin_manifest(self.plugin_name)
        self.assertEqual(manifest, {})

    def test_emergency_network_block(self):
        res = EmergencyService.block_network()
        self.assertTrue(res)

if __name__ == "__main__":
    unittest.main()
