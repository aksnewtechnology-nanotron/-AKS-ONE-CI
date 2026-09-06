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
Script Manager View Panel for A.K.S ULTIMATE BOX.
Allows creating, editing, saving, executing, and deleting custom scripts.
"""

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QLineEdit,
    QComboBox,
    QTextEdit,
    QListWidget,
    QListWidgetItem,
    QMessageBox,
)

from app.modules.scripts.script_manager import ScriptManager


class ScriptManagerView(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.view_id = "script_manager"
        self.manager = ScriptManager()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)

        title = QLabel("Gestionnaire de Scripts Personnalisés")
        title.setStyleSheet("font-size: 18px; font-weight: bold; color: #00FF66;")
        layout.addWidget(title)

        body_layout = QHBoxLayout()

        # Left list
        self.script_list = QListWidget()
        self.script_list.setMaximumWidth(250)
        self.script_list.itemClicked.connect(self.on_script_selected)
        body_layout.addWidget(self.script_list)

        # Right Editor Box
        editor_box = QVBoxLayout()

        meta_layout = QHBoxLayout()
        self.input_id = QLineEdit()
        self.input_id.setPlaceholderText("ID du script (ex: my_script)")
        meta_layout.addWidget(self.input_id)

        self.input_title = QLineEdit()
        self.input_title.setPlaceholderText("Titre du script")
        meta_layout.addWidget(self.input_title)

        self.combo_type = QComboBox()
        self.combo_type.addItems(["Python", "Bash", "PowerShell", "Batch"])
        meta_layout.addWidget(self.combo_type)

        editor_box.addLayout(meta_layout)

        self.code_editor = QTextEdit()
        self.code_editor.setPlaceholderText("Saisissez votre code script ici...")
        editor_box.addWidget(self.code_editor)

        self.output_box = QTextEdit()
        self.output_box.setReadOnly(True)
        self.output_box.setMaximumHeight(150)
        self.output_box.setPlaceholderText("Console de sortie du script...")
        editor_box.addWidget(self.output_box)

        body_layout.addLayout(editor_box)
        layout.addLayout(body_layout)

        # Action Buttons
        btn_layout = QHBoxLayout()

        btn_save = QPushButton("💾 Enregistrer")
        btn_save.clicked.connect(self.save_script)
        btn_layout.addWidget(btn_save)

        btn_run = QPushButton("▶️ Exécuter")
        btn_run.clicked.connect(self.run_script)
        btn_layout.addWidget(btn_run)

        btn_delete = QPushButton("🗑️ Supprimer")
        btn_delete.clicked.connect(self.delete_script)
        btn_layout.addWidget(btn_delete)

        layout.addLayout(btn_layout)

        self.refresh_list()

    def refresh_list(self):
        self.script_list.clear()
        for s in self.manager.list_scripts():
            item = QListWidgetItem(f"📜 {s['title']} ({s['script_type']})")
            item.setData(100, s["id"])
            self.script_list.addItem(item)

    def on_script_selected(self, item):
        sid = item.data(100)
        meta = self.manager.metadata.get(sid, {})
        content = self.manager.get_script_content(sid)

        self.input_id.setText(sid)
        self.input_title.setText(meta.get("title", ""))
        idx = self.combo_type.findText(meta.get("script_type", "Python"))
        if idx >= 0:
            self.combo_type.setCurrentIndex(idx)
        self.code_editor.setText(content)

    def save_script(self):
        sid = self.input_id.text().strip()
        title = self.input_title.text().strip()
        stype = self.combo_type.currentText()
        content = self.code_editor.toPlainText()

        if not sid or not title or not content:
            QMessageBox.warning(self, "Champ Manquant", "Veuillez remplir l'ID, le titre et le contenu du script.")
            return

        res = self.manager.create_or_update_script(
            script_id=sid,
            title=title,
            category="Général",
            target_os="Tous",
            script_type=stype,
            content=content
        )
        if res["status"] == "Succès":
            QMessageBox.information(self, "Succès", "Script sauvegardé avec succès.")
            self.refresh_list()
        else:
            QMessageBox.critical(self, "Erreur", f"Échec de sauvegarde : {res.get('error')}")

    def run_script(self):
        sid = self.input_id.text().strip()
        if not sid:
            QMessageBox.warning(self, "Sélection", "Veuillez choisir ou sauvegarder un script d'abord.")
            return

        reply = QMessageBox.question(
            self,
            "Confirmation d'Exécution",
            f"Êtes-vous sûr de vouloir exécuter le script '{sid}' ?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            res = self.manager.execute_script(sid, confirm=True)
            self.output_box.setText(
                f"=== SORTIE SCRIPT [{sid}] ===\n"
                f"Statut : {res.get('status')}\n"
                f"Code de retour : {res.get('returncode')}\n\n"
                f"STDOUT:\n{res.get('stdout')}\n\n"
                f"STDERR:\n{res.get('stderr')}\n"
            )

    def delete_script(self):
        sid = self.input_id.text().strip()
        if not sid:
            return
        reply = QMessageBox.question(
            self,
            "Confirmation de Suppression",
            f"Voulez-vous supprimer définitivement le script '{sid}' ?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            self.manager.delete_script(sid)
            self.input_id.clear()
            self.input_title.clear()
            self.code_editor.clear()
            self.output_box.clear()
            self.refresh_list()
