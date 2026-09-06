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
Maintenance View Panel for A.K.S ULTIMATE BOX.
Provides disk analysis, cache cleaning, temporary file cleanup with confirmation dialogs,
and software integrity verification.
"""

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTextEdit,
    QMessageBox,
)

from app.modules.maintenance.maintenance_service import MaintenanceService


class MaintenanceView(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.view_id = "maintenance"
        self.service = MaintenanceService()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)

        title = QLabel("Centre de Maintenance")
        title.setStyleSheet("font-size: 18px; font-weight: bold; color: #00FF66;")
        layout.addWidget(title)

        # Action Buttons Row
        btn_box = QHBoxLayout()

        btn_analyze = QPushButton("📊 Analyser Disque")
        btn_analyze.clicked.connect(self.analyze_disk)
        btn_box.addWidget(btn_analyze)

        btn_cache = QPushButton("🧹 Nettoyer Cache A.K.S")
        btn_cache.clicked.connect(self.clean_cache)
        btn_box.addWidget(btn_cache)

        btn_temp = QPushButton("🗑️ Nettoyer Fichiers Temp")
        btn_temp.clicked.connect(self.clean_temp)
        btn_box.addWidget(btn_temp)

        btn_integrity = QPushButton("🛡️ Vérifier Intégrité Logiciel")
        btn_integrity.clicked.connect(self.verify_integrity)
        btn_box.addWidget(btn_integrity)

        layout.addLayout(btn_box)

        # Console
        self.console = QTextEdit()
        self.console.setReadOnly(True)
        layout.addWidget(self.console)

        self.analyze_disk()

    def analyze_disk(self):
        res = self.service.analyze_disk_usage()
        if "error" in res:
            self.console.setText(res["error"])
        else:
            self.console.setText(
                "=== ANALYSE DE L'ESPACE DISQUE ===\n"
                f"Chemin analysé    : {res['path']}\n"
                f"Capacité Totale   : {res['total_gb']} GB\n"
                f"Espace Utilisé    : {res['used_gb']} GB ({res['percent']}%)\n"
                f"Espace Libre      : {res['free_gb']} GB\n"
            )

    def clean_cache(self):
        reply = QMessageBox.question(
            self,
            "Confirmation de Nettoyage Cache",
            "Voulez-vous vraiment supprimer les fichiers du cache A.K.S ?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            res = self.service.clean_aks_cache(confirm=True)
            self.console.setText(
                "=== NETTOYAGE DU CACHE A.K.S ===\n"
                f"Statut : {res.get('status')}\n"
                f"Fichiers nettoyés : {res.get('cleaned_files', 0)}\n"
                f"Espace libéré     : {res.get('freed_mb', 0)} MB\n"
            )

    def clean_temp(self):
        reply = QMessageBox.question(
            self,
            "Confirmation de Nettoyage Fichiers Temporaires",
            "Cette opération va supprimer les fichiers temporaires du système. Continuer ?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            res = self.service.clean_temp_files(confirm=True)
            self.console.setText(
                "=== NETTOYAGE DES FICHIERS TEMPORAIRES ===\n"
                f"Statut : {res.get('status')}\n"
                f"Fichiers supprimés : {res.get('cleaned_files', 0)}\n"
                f"Espace libéré       : {res.get('freed_mb', 0)} MB\n"
            )

    def verify_integrity(self):
        res = self.service.verify_software_integrity()
        details_str = ""
        for item in res["details"]:
            details_str += f"  • {item['file']} : {'Présent' if item['exists'] else 'MANQUANT'} ({item['size']} octets)\n"

        self.console.setText(
            "=== VÉRIFICATION D'INTÉGRITÉ DU LOGICIEL A.K.S ===\n"
            f"Statut Global : {res['status']}\n\n"
            f"Détails des fichiers essentiels :\n{details_str}"
        )
