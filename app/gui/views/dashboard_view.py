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
Dashboard View Panel for A.K.S ULTIMATE BOX.
Displays real-time overview indicators for System, Hardware, Network, Security,
Dependencies, and Runtime, with action buttons to launch diagnoses.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QLabel,
    QPushButton,
    QFrame,
    QGroupBox,
)

from app.core.platform_detection import get_platform_summary


class DashboardView(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.view_id = "dashboard"
        self.main_window = main_window

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        # Header Title
        title = QLabel("Tableau de bord — Vue Générale")
        title.setStyleSheet("font-size: 18px; font-weight: bold; color: #00FF66;")
        layout.addWidget(title)

        # Overview Grid
        grid = QGridLayout()
        grid.setSpacing(15)

        plat = get_platform_summary()

        self.cards = {
            "system": self._create_card("Système", f"{plat['os']} {plat['architecture']}", "● OK", "StatusOk"),
            "hardware": self._create_card("Matériel", f"CPU: {plat['cpu']}", "● OK", "StatusOk"),
            "network": self._create_card("Réseau", f"Statut: {plat['network']}", "● OK" if plat['network'] == "Online" else "● Hors Ligne", "StatusOk" if plat['network'] == "Online" else "StatusWarning"),
            "security": self._create_card("Sécurité", f"Privilèges: {plat['permissions']}", "● OK", "StatusOk"),
            "dependencies": self._create_card("Dépendances", "A.K.S Dependency Center", "● À jour", "StatusOk"),
            "runtime": self._create_card("Runtime", f"Python {plat['python_runtime']}", "● OK", "StatusOk"),
        }

        grid.addWidget(self.cards["system"], 0, 0)
        grid.addWidget(self.cards["hardware"], 0, 1)
        grid.addWidget(self.cards["network"], 0, 2)
        grid.addWidget(self.cards["security"], 1, 0)
        grid.addWidget(self.cards["dependencies"], 1, 1)
        grid.addWidget(self.cards["runtime"], 1, 2)

        layout.addLayout(grid)

        # Quick Actions Box
        actions_box = QGroupBox("Actions Rapides de Diagnostic & Control")
        actions_box.setStyleSheet("QGroupBox { color: #00FF66; font-weight: bold; border: 1px solid #2B2B2B; margin-top: 10px; }")
        actions_layout = QHBoxLayout(actions_box)

        btn_sys = QPushButton("Diagnostic Système")
        btn_sys.clicked.connect(lambda: self._navigate("system_diag"))

        btn_hw = QPushButton("Diagnostic Matériel")
        btn_hw.clicked.connect(lambda: self._navigate("hardware_diag"))

        btn_net = QPushButton("Diagnostic Réseau")
        btn_net.clicked.connect(lambda: self._navigate("network_diag"))

        btn_maint = QPushButton("Maintenance")
        btn_maint.clicked.connect(lambda: self._navigate("maintenance"))

        btn_dep = QPushButton("Dependency Center")
        btn_dep.clicked.connect(lambda: self._navigate("dependency_center"))

        for b in [btn_sys, btn_hw, btn_net, btn_maint, btn_dep]:
            actions_layout.addWidget(b)

        layout.addWidget(actions_box)
        layout.addStretch()

    def _create_card(self, title: str, subtitle: str, status_text: str, status_class: str) -> QFrame:
        card = QFrame()
        card.setObjectName("Card")
        card_layout = QVBoxLayout(card)

        lbl_title = QLabel(title)
        lbl_title.setStyleSheet("font-size: 15px; font-weight: bold; color: #FFFFFF;")

        lbl_sub = QLabel(subtitle)
        lbl_sub.setStyleSheet("font-size: 12px; color: #AAAAAA;")

        lbl_status = QLabel(status_text)
        lbl_status.setProperty("class", status_class)
        lbl_status.setStyleSheet("font-size: 13px; margin-top: 8px;")

        card_layout.addWidget(lbl_title)
        card_layout.addWidget(lbl_sub)
        card_layout.addWidget(lbl_status)
        return card

    def _navigate(self, view_id: str):
        if self.main_window:
            self.main_window.switch_view(view_id)
