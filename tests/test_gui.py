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

import sys
import pytest
from PySide6.QtWidgets import QApplication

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


@pytest.fixture(scope="session")
def qapp():
    app = QApplication.instance()
    if app is None:
        app = QApplication(sys.argv)
    yield app


def test_gui_main_window_and_views_integration(qapp):
    win = MainWindow()

    views = [
        DashboardView(win),
        SystemDiagView(win),
        HardwareDiagView(win),
        NetworkDiagView(win),
        MaintenanceView(win),
        SecurityView(win),
        AutomationView(win),
        ScriptManagerView(win),
        DependencyCenterView(win),
        SettingsView(win),
    ]

    for v in views:
        win.register_view(v.view_id, v)

    assert win.view_stack.count() == 10

    # Test switching views
    win.switch_view("dependency_center")
    assert win.view_stack.currentWidget().view_id == "dependency_center"

    win.switch_view("dashboard")
    assert win.view_stack.currentWidget().view_id == "dashboard"
