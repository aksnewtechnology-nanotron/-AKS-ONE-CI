# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

from PySide6.QtWidgets import QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, QPushButton, QHBoxLayout, QLabel, QLineEdit
from PySide6.QtCore import Qt
from app.infrastructure.database.connection import DatabaseConnection
from app.presentation.i18n.translator import _

class CRMView(QWidget):
    """
    CRM view module for viewing clients, their devices, and tracking technical interventions.
    """
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)

        # Title
        title = QLabel("Gestion Clientèle et Interventions (CRM)")
        title.setStyleSheet("font-size: 16px; font-weight: bold; color: #FF8C00;")
        layout.addWidget(title)

        # Search Bar and Buttons Row
        controls = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Filtrer par nom, téléphone, modèle...")
        self.search_input.textChanged.connect(self.load_data)
        controls.addWidget(self.search_input)

        self.btn_add_client = QPushButton("Ajouter un Client")
        controls.addWidget(self.btn_add_client)

        layout.addLayout(controls)

        # Clients Table
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Nom", "Téléphone", "Entreprise", "Créé le"])
        layout.addWidget(self.table)

        self.load_data()

    def load_data(self):
        filter_text = self.search_input.text()
        conn = DatabaseConnection.get_connection()
        cursor = conn.cursor()

        query = "SELECT id, name, phone, company, created_at FROM clients"
        args = []
        if filter_text:
            query += " WHERE name LIKE ? OR phone LIKE ? OR company LIKE ?"
            like_val = f"%{filter_text}%"
            args = [like_val, like_val, like_val]

        cursor.execute(query, args)
        rows = cursor.fetchall()

        self.table.setRowCount(0)
        for row_idx, row in enumerate(rows):
            self.table.insertRow(row_idx)
            for col_idx, value in enumerate(row):
                item = QTableWidgetItem(str(value if value is not None else ""))
                item.setFlags(item.flags() ^ Qt.ItemIsEditable) # Read-only items
                self.table.setItem(row_idx, col_idx, item)
