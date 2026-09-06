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
Main Application Window Shell for A.K.S ULTIMATE BOX.
Provides top header with logo, navigation sidebar, stacked view container,
and status bar.
"""

import os
from pathlib import Path
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QIcon, QPixmap
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QStackedWidget,
    QStatusBar,
    QFrame,
)

from app.core.configuration import config
from app.core.platform_detection import get_platform_summary
from app.gui.styles import DARK_TECH_STYLESHEET


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("A.K.S ULTIMATE BOX")
        self.resize(1200, 750)
        self.setStyleSheet(DARK_TECH_STYLESHEET)

        # Main Layout
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        self.root_layout = QVBoxLayout(main_widget)
        self.root_layout.setContentsMargins(0, 0, 0, 0)
        self.root_layout.setSpacing(0)

        # Header Bar
        self._build_header()

        # Body (Sidebar + Stacked Views)
        body_widget = QWidget()
        self.body_layout = QHBoxLayout(body_widget)
        self.body_layout.setContentsMargins(0, 0, 0, 0)
        self.body_layout.setSpacing(0)

        # Sidebar Navigation
        self.nav_buttons = {}
        self._build_sidebar()

        # Dynamic View Stack
        self.view_stack = QStackedWidget()
        self.body_layout.addWidget(self.view_stack)

        self.root_layout.addWidget(body_widget, stretch=1)

        # Status Bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self._update_status_bar()

    def _build_header(self):
        header = QFrame()
        header.setObjectName("HeaderBar")
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(20, 10, 20, 10)

        # Logo
        logo_label = QLabel()
        logo_path = config.base_dir / "assets" / "logo" / "logo.png"
        if logo_path.exists():
            pix = QPixmap(str(logo_path)).scaled(40, 40, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            logo_label.setPixmap(pix)
        else:
            logo_label.setText("🛡️")
            logo_label.setStyleSheet("font-size: 24px;")
        header_layout.addWidget(logo_label)

        # Title Info
        title_box = QVBoxLayout()
        title_box.setSpacing(0)
        title_label = QLabel("A.K.S ULTIMATE BOX")
        title_label.setObjectName("AppTitle")
        sub_label = QLabel("Union, Discipline, Travail • Solution informatique autonome & multiplateforme")
        sub_label.setObjectName("AppSubtitle")
        title_box.addWidget(title_label)
        title_box.addWidget(sub_label)
        header_layout.addLayout(title_box)

        header_layout.addStretch()

        # Mode Indicator
        plat = get_platform_summary()
        mode_label = QLabel(f"Mode: Portable | OS: {plat['os']} ({plat['architecture']})")
        mode_label.setStyleSheet("color: #00FF66; font-size: 12px; font-weight: bold;")
        header_layout.addWidget(mode_label)

        self.root_layout.addWidget(header)

    def _build_sidebar(self):
        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(0, 10, 0, 10)
        sidebar_layout.setSpacing(2)

        nav_items = [
            ("dashboard", "📊 Tableau de bord"),
            ("system_diag", "🖥️ Diagnostic Système"),
            ("hardware_diag", "⚙️ Diagnostic Matériel"),
            ("network_diag", "🌐 Diagnostic Réseau"),
            ("maintenance", "🧹 Maintenance"),
            ("security", "🔒 Sécurité"),
            ("automation", "⚡ Automatisation"),
            ("script_manager", "📜 Scripts"),
            ("dependency_center", "⭐ Dependency Center"),
            ("settings", "⚙️ Paramètres"),
        ]

        for nav_id, label_text in nav_items:
            btn = QPushButton(label_text)
            btn.setObjectName("NavButton")
            btn.setCheckable(True)
            btn.clicked.connect(lambda checked, nid=nav_id: self.switch_view(nid))
            sidebar_layout.addWidget(btn)
            self.nav_buttons[nav_id] = btn

        sidebar_layout.addStretch()
        self.body_layout.addWidget(sidebar)

    def register_view(self, view_id: str, widget: QWidget):
        index = self.view_stack.addWidget(widget)
        widget.setProperty("view_index", index)

    def switch_view(self, view_id: str):
        for nid, btn in self.nav_buttons.items():
            btn.setChecked(nid == view_id)

        # Find widget corresponding to view_id if registered
        for i in range(self.view_stack.count()):
            w = self.view_stack.widget(i)
            if getattr(w, "view_id", "") == view_id:
                self.view_stack.setCurrentIndex(i)
                break

    def _update_status_bar(self):
        plat = get_platform_summary()
        self.status_bar.showMessage(
            f"Statut: Prêt | Connexion: {plat['network']} | Privilèges: {plat['permissions']}"
        )
