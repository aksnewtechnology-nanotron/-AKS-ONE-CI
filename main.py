# Copyright © 2026 AKS ONE CI
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""
A.K.S ULTIMATE BOX Main Executable Launcher.
Initializes PySide6 application, registers all GUI views, and starts the application loop.
"""

import sys
from PySide6.QtWidgets import QApplication

from app.core.logging import logger
from app.gui.main_window import MainWindow
from app.gui.views.dashboard_view import DashboardView
from app.gui.views.system_diag_view import SystemDiagView
from app.gui.views.hardware_diag_view import HardwareDiagView
from app.gui.views.network_diag_view import NetworkDiagView
from app.gui.views.maintenance_view import MaintenanceView
from app.gui.views.security_view import SecurityView
from app.gui.views.automation_view import AutomationView
from app.gui.views.script_manager_view import ScriptManagerView
from app.gui.views.dependency_center_view import DependencyCenterView
from app.gui.views.settings_view import SettingsView


def main():
    logger.log_event("LAUNCHER", "StartApp", "Success")

    app = QApplication(sys.argv)
    window = MainWindow()

    # Register View Panels
    views = [
        DashboardView(window),
        SystemDiagView(window),
        HardwareDiagView(window),
        NetworkDiagView(window),
        MaintenanceView(window),
        SecurityView(window),
        AutomationView(window),
        ScriptManagerView(window),
        DependencyCenterView(window),
        SettingsView(window),
    ]

    for view in views:
        window.register_view(view.view_id, view)

    # Set initial view to Dashboard
    window.switch_view("dashboard")
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
