# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

import unittest
from app.application.services.wifi_manager_service import WifiManagerService

class TestWifiManager(unittest.TestCase):
    def test_router_adapters_selection_and_capabilities(self):
        # TP-Link AX50 Info Check
        res_tplink = WifiManagerService.query_router("TP-Link", "192.168.1.1", "info")
        self.assertTrue(res_tplink["success"])
        self.assertEqual(res_tplink["data"]["manufacturer"], "TP-Link")

        # Unsupported reboot check
        res_reboot = WifiManagerService.query_router("Huawei", "192.168.8.1", "reboot")
        self.assertFalse(res_reboot["success"])
        # Matches the error key in resources/translations JSONs
        self.assertEqual(res_reboot["error"], "not_available")

if __name__ == "__main__":
    unittest.main()
