# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

from PySide6.QtWidgets import QFrame, QVBoxLayout, QLabel, QPushButton, QSizePolicy
from PySide6.QtCore import Signal, Qt
from app.presentation.i18n.translator import _

class SidebarWidget(QFrame):
    """
    Vertical sidebar widget implementing the vertical menu options.
    """
    navigated = Signal(str) # emits navigation target page name

    def __init__(self):
        super().__init__()
        self.setObjectName("SidebarFrame")
        self.setFixedWidth(200)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 20, 10, 20)
        layout.setSpacing(10)

        # Title / branding
        title = QLabel(_("app_name"))
        title.setObjectName("SidebarTitle")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        motto = QLabel(_("motto"))
        motto.setObjectName("SidebarSubtitle")
        motto.setAlignment(Qt.AlignCenter)
        layout.addWidget(motto)

        # Separator spacing
        layout.addSpacing(20)

        # Buttons navigation
        self.btn_dashboard = QPushButton(_("dashboard"))
        self.btn_dashboard.clicked.connect(lambda: self.navigated.emit("dashboard"))
        layout.addWidget(self.btn_dashboard)

        self.btn_diag = QPushButton(_("diagnostics"))
        self.btn_diag.clicked.connect(lambda: self.navigated.emit("diagnostics"))
        layout.addWidget(self.btn_diag)

        self.btn_maint = QPushButton(_("maintenance"))
        self.btn_maint.clicked.connect(lambda: self.navigated.emit("maintenance"))
        layout.addWidget(self.btn_maint)

        self.btn_net = QPushButton(_("network"))
        self.btn_net.clicked.connect(lambda: self.navigated.emit("network"))
        layout.addWidget(self.btn_net)

        self.btn_android = QPushButton(_("android"))
        self.btn_android.clicked.connect(lambda: self.navigated.emit("android"))
        layout.addWidget(self.btn_android)

        # Spacer to push options down
        layout.addStretch()

        # Logout button
        self.btn_logout = QPushButton(_("logout"))
        self.btn_logout.clicked.connect(lambda: self.navigated.emit("logout"))
        layout.addWidget(self.btn_logout)
