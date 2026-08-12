# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

from PySide6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QStackedWidget, QLabel, QVBoxLayout, QLineEdit, QHBoxLayout
from PySide6.QtCore import Qt
from app.presentation.widgets.sidebar import SidebarWidget
from app.presentation.i18n.translator import _

class MainWindow(QMainWindow):
    """
    Main central window holding stack-based modules views and sidebar controller.
    """
    def __init__(self):
        super().__init__()
        self.setWindowTitle(_("app_name"))
        self.resize(1024, 768)
        self.init_ui()

    def init_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # 1. Sidebar
        self.sidebar = SidebarWidget()
        self.sidebar.navigated.connect(self.on_navigation_changed)
        main_layout.addWidget(self.sidebar)

        # 2. Right Pane holding Header (Search) and Stacked Content
        right_pane = QWidget()
        right_layout = QVBoxLayout(right_pane)
        right_layout.setContentsMargins(15, 15, 15, 15)
        right_layout.setSpacing(10)
        main_layout.addWidget(right_pane)

        # Header Search bar
        header_layout = QHBoxLayout()
        self.search_bar = QLineEdit()
        self.search_bar.setPlaceholderText("Recherche intelligente...")
        header_layout.addWidget(self.search_bar)
        right_layout.addLayout(header_layout)

        # Stacked Views container
        self.stacked_views = QStackedWidget()
        right_layout.addWidget(self.stacked_views)

        # Set up default placeholders for modules
        self.dashboard_view = QLabel("Dashboard Module View - Placeholder")
        self.dashboard_view.setAlignment(Qt.AlignCenter)
        self.stacked_views.addWidget(self.dashboard_view)

        self.diag_view = QLabel("Diagnostics Module View - Placeholder")
        self.diag_view.setAlignment(Qt.AlignCenter)
        self.stacked_views.addWidget(self.diag_view)

        self.maint_view = QLabel("Maintenance Module View - Placeholder")
        self.maint_view.setAlignment(Qt.AlignCenter)
        self.stacked_views.addWidget(self.maint_view)

        self.net_view = QLabel("Network Module View - Placeholder")
        self.net_view.setAlignment(Qt.AlignCenter)
        self.stacked_views.addWidget(self.net_view)

        self.android_view = QLabel("Android Module View - Placeholder")
        self.android_view.setAlignment(Qt.AlignCenter)
        self.stacked_views.addWidget(self.android_view)

    def on_navigation_changed(self, target: str):
        if target == "dashboard":
            self.stacked_views.setCurrentWidget(self.dashboard_view)
        elif target == "diagnostics":
            self.stacked_views.setCurrentWidget(self.diag_view)
        elif target == "maintenance":
            self.stacked_views.setCurrentWidget(self.maint_view)
        elif target == "network":
            self.stacked_views.setCurrentWidget(self.net_view)
        elif target == "android":
            self.stacked_views.setCurrentWidget(self.android_view)
        elif target == "logout":
            self.close()
