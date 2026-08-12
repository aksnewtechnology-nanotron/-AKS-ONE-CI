# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

import unittest
from PySide6.QtWidgets import QApplication
import sys
from app.presentation.views.main_window import MainWindow

class TestUIElements(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Create single QApplication instance for Qt headless execution tests
        cls.app = QApplication.instance()
        if cls.app is None:
            cls.app = QApplication(sys.argv)

    def test_main_window_and_sidebar(self):
        window = MainWindow()
        self.assertEqual(window.windowTitle(), "AKS Ultimate Box")

        # Verify navigation clicks change stacking views
        # Switch to diagnostics page
        window.sidebar.navigated.emit("diagnostics")
        self.assertEqual(window.stacked_views.currentWidget(), window.diag_view)

        # Switch back to dashboard
        window.sidebar.navigated.emit("dashboard")
        self.assertEqual(window.stacked_views.currentWidget(), window.dashboard_view)

if __name__ == "__main__":
    unittest.main()
