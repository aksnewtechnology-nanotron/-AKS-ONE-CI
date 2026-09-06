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
Automation View Panel for A.K.S ULTIMATE BOX.
Executes pre-defined cross-platform automated task sequences with confirmation.
"""

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QListWidget,
    QListWidgetItem,
    QTextEdit,
    QMessageBox,
)

from app.modules.automation.automation_engine import AutomationEngine


class AutomationView(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.view_id = "automation"
        self.engine = AutomationEngine()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)

        title = QLabel("Moteur d'Automatisation")
        title.setStyleSheet("font-size: 18px; font-weight: bold; color: #00FF66;")
        layout.addWidget(title)

        # Body Split
        body_layout = QHBoxLayout()

        # Task List
        self.task_list = QListWidget()
        self.task_list.setMaximumWidth(300)
        body_layout.addWidget(self.task_list)

        # Output Box
        self.output_box = QTextEdit()
        self.output_box.setReadOnly(True)
        body_layout.addWidget(self.output_box)

        layout.addLayout(body_layout)

        # Bottom Controls
        btn_run = QPushButton("⚡ Exécuter la Tâche Sélectionnée")
        btn_run.clicked.connect(self.run_selected_task)
        layout.addWidget(btn_run)

        self.load_tasks()

    def load_tasks(self):
        self.task_list.clear()
        for task in self.engine.get_predefined_tasks():
            item = QListWidgetItem(f"⚡ {task['name']}")
            item.setData(100, task["id"])
            self.task_list.addItem(item)

    def run_selected_task(self):
        curr_item = self.task_list.currentItem()
        if not curr_item:
            QMessageBox.warning(self, "Avertissement", "Veuillez sélectionner une tâche à exécuter.")
            return

        task_id = curr_item.data(100)
        reply = QMessageBox.question(
            self,
            "Confirmation d'Exécution",
            f"Voulez-vous vraiment exécuter la tâche d'automatisation '{curr_item.text()}' ?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            res = self.engine.execute_task(task_id, confirm=True)
            exec_data = res.get("execution", {})
            out_str = f"=== RÉSULTAT EXÉCUTION AUTOMATISATION ===\nStatut: {res.get('status')}\n\n"
            for cmd_res in exec_data.get("details", []):
                out_str += f"Commande: {cmd_res['command']}\nSuccès: {cmd_res['success']}\nSortie:\n{cmd_res.get('stdout')}\nErreurs:\n{cmd_res.get('stderr')}\n---\n"
            self.output_box.setText(out_str)
