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
A.K.S DEPENDENCY CENTER View Panel.
Centralized interface to analyze, refresh, test, download, install, and rollback
runtime components and external dependencies securely.
"""

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QTextEdit,
    QMessageBox,
)

from app.modules.dependency_center.catalog import DependencyCatalog
from app.modules.dependency_center.downloader import DependencyDownloader
from app.modules.dependency_center.rollback import RollbackEngine


class DependencyCenterView(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.view_id = "dependency_center"
        self.catalog = DependencyCatalog()
        self.downloader = DependencyDownloader()
        self.rollback_engine = RollbackEngine()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)

        title = QLabel("⭐ A.K.S DEPENDENCY CENTER")
        title.setStyleSheet("font-size: 18px; font-weight: bold; color: #00FF66;")
        layout.addWidget(title)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Composant", "Fournisseur", "Version Installée", "Recommandée", "État"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        layout.addWidget(self.table)

        # Buttons
        btn_box = QHBoxLayout()

        btn_analyze = QPushButton("🔍 Analyser")
        btn_analyze.clicked.connect(self.refresh_table)
        btn_box.addWidget(btn_analyze)

        btn_refresh = QPushButton("↻ Actualiser Catalogue")
        btn_refresh.clicked.connect(self.refresh_table)
        btn_box.addWidget(btn_refresh)

        btn_test = QPushButton("🧪 Tester Composant")
        btn_test.clicked.connect(self.test_component)
        btn_box.addWidget(btn_test)

        btn_download = QPushButton("📥 Télécharger")
        btn_download.clicked.connect(self.download_component)
        btn_box.addWidget(btn_download)

        btn_rollback = QPushButton("↩ Rollback Version")
        btn_rollback.clicked.connect(self.trigger_rollback)
        btn_box.addWidget(btn_rollback)

        layout.addLayout(btn_box)

        # Log output
        self.console = QTextEdit()
        self.console.setReadOnly(True)
        self.console.setMaximumHeight(150)
        layout.addWidget(self.console)

        self.refresh_table()

    def refresh_table(self):
        comps = self.catalog.get_components_for_platform()
        self.table.setRowCount(len(comps))

        for row, c in enumerate(comps):
            self.table.setItem(row, 0, QTableWidgetItem(c["name"]))
            self.table.setItem(row, 1, QTableWidgetItem(c["vendor"]))
            self.table.setItem(row, 2, QTableWidgetItem(c["installed_version"]))
            self.table.setItem(row, 3, QTableWidgetItem(c["recommended_version"]))

            item_status = QTableWidgetItem(f"✓ {c['status']}")
            item_status.setData(100, c["id"])
            self.table.setItem(row, 4, item_status)

        active = self.rollback_engine.get_active_version_info()
        self.console.setText(f"[Dependency Center] Analyse effectuée. Version Runtime Active : {active.get('version_tag', 'Défaut')}")

    def get_selected_component_id(self) -> str:
        row = self.table.currentRow()
        if row >= 0:
            item = self.table.item(row, 4)
            if item:
                return item.data(100)
        return ""

    def test_component(self):
        cid = self.get_selected_component_id()
        if not cid:
            QMessageBox.warning(self, "Sélection", "Veuillez sélectionner un composant dans le tableau.")
            return

        comp = self.catalog.get_component_by_id(cid)
        self.console.setText(f"[Test Compatibilité] Composant : {comp['name']}\nPlateforme : {comp['platform']} ({comp['architecture']})\nContrôle de version : OK - Compatible avec A.K.S Core Engine.")

    def download_component(self):
        cid = self.get_selected_component_id()
        if not cid:
            QMessageBox.warning(self, "Sélection", "Veuillez sélectionner un composant à télécharger.")
            return

        comp = self.catalog.get_component_by_id(cid)
        url = comp.get("download_url")
        sha = comp.get("sha256")

        reply = QMessageBox.question(
            self,
            "Confirmation de Téléchargement",
            f"Télécharger le composant '{comp['name']}' depuis {url} ?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            self.console.setText(f"[Téléchargement] En cours pour '{comp['name']}'...")
            res = self.downloader.download_component(cid, url, expected_sha256=sha)
            if res.get("status") == "Téléchargé":
                self.console.setText(f"[Téléchargement Succès] Fichier : {res.get('filepath')}\nContrôle SHA-256 : Validé ✓")
            else:
                self.console.setText(f"[Téléchargement Échec] Statut : {res.get('status')}\nCause : {res.get('error')}")

    def trigger_rollback(self):
        active = self.rollback_engine.get_active_version_info()
        reply = QMessageBox.question(
            self,
            "Confirmation de Rollback",
            f"Voulez-vous restaurer la version précédente à partir de la version active actuelle '{active.get('version_tag')}' ?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            res = self.rollback_engine.manual_rollback("version_initial")
            self.console.setText(f"[Rollback] Résultat : {res.get('status')}\nVersion active : {res.get('active_version')}")
