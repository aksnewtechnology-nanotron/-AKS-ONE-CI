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
Settings View Panel for A.K.S ULTIMATE BOX.
Manages theme, language, offline preference, log viewing, and download safety policies.
"""

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QCheckBox,
    QComboBox,
    QTextEdit,
    QMessageBox,
)

from app.core.configuration import config
from app.core.logging import logger


class SettingsView(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.view_id = "settings"

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)

        title = QLabel("Paramètres de l'Application")
        title.setStyleSheet("font-size: 18px; font-weight: bold; color: #00FF66;")
        layout.addWidget(title)

        # Options
        opts_layout = QHBoxLayout()

        self.chk_offline = QCheckBox("Forcer le Mode Hors Ligne Strict")
        self.chk_offline.setChecked(config.get("offline_mode_preference", False))
        opts_layout.addWidget(self.chk_offline)

        self.combo_lang = QComboBox()
        self.combo_lang.addItems(["Français (fr)", "English (en)"])
        opts_layout.addWidget(self.combo_lang)

        layout.addLayout(opts_layout)

        btn_save = QPushButton("💾 Sauvegarder la Configuration")
        btn_save.clicked.connect(self.save_settings)
        layout.addWidget(btn_save)

        # Log Viewer Section
        lbl_logs = QLabel("Journaux Techniques de l'Application")
        lbl_logs.setStyleSheet("font-weight: bold; margin-top: 15px;")
        layout.addWidget(lbl_logs)

        self.log_viewer = QTextEdit()
        self.log_viewer.setReadOnly(True)
        layout.addWidget(self.log_viewer)

        btn_refresh_logs = QPushButton("↻ Actualiser les Journaux")
        btn_refresh_logs.clicked.connect(self.refresh_logs)
        layout.addWidget(btn_refresh_logs)

        self.refresh_logs()

    def save_settings(self):
        config.set("offline_mode_preference", self.chk_offline.isChecked())
        lang_code = "fr" if "Français" in self.combo_lang.currentText() else "en"
        config.set("language", lang_code)
        QMessageBox.information(self, "Succès", "Paramètres sauvegardés avec succès.")

    def refresh_logs(self):
        self.log_viewer.setText(logger.get_logs())
