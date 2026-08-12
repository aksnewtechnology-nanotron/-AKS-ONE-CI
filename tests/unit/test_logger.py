# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

import os
import unittest
from unittest.mock import MagicMock
from app.config.settings import Settings
from app.core.logger import logger, SecretFilter

class TestLogger(unittest.TestCase):
    def test_settings_directories(self):
        self.assertTrue(os.path.exists(Settings.LOG_DIR))
        self.assertTrue(os.path.exists(Settings.BACKUP_DIR))
        self.assertTrue(os.path.exists(Settings.REPORTS_DIR))

    def test_logger_sensitive_filtering(self):
        record_pass = MagicMock()
        record_pass.msg = "User typed their password or API key here."

        filt = SecretFilter()
        filt.filter(record_pass)

        self.assertIn("[SCRUBBED]", record_pass.msg)

if __name__ == "__main__":
    unittest.main()
