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
System Diagnostic View Panel for A.K.S ULTIMATE BOX.
Displays real-time OS, CPU, memory, processes, and environment variables.
"""

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTextEdit,
    QProgressBar,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
)

from app.modules.system.system_diagnostic import SystemDiagnostic


class SystemDiagView(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.view_id = "system_diag"
        self.diagnostic = SystemDiagnostic()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)

        # Title + Controls
        top_box = QHBoxLayout()
        title = QLabel("Diagnostic Système")
        title.setStyleSheet("font-size: 18px; font-weight: bold; color: #00FF66;")
        top_box.addWidget(title)

        top_box.addStretch()

        self.btn_run = QPushButton("🔍 Lancer l'Analyse Système")
        self.btn_run.clicked.connect(self.run_analysis)
        top_box.addWidget(self.btn_run)

        layout.addLayout(top_box)

        # Results Display
        self.info_box = QTextEdit()
        self.info_box.setReadOnly(True)
        layout.addWidget(self.info_box)

        # Memory Progress
        self.mem_bar = QProgressBar()
        self.mem_bar.setRange(0, 100)
        self.mem_bar.setFormat("Utilisation Mémoire: %p%")
        layout.addWidget(self.mem_bar)

        self.run_analysis()

    def run_analysis(self):
        res = self.diagnostic.run_diagnostic()
        if "error" in res:
            self.info_box.setText(f"Erreur : {res['error']}")
            return

        text = (
            f"Système d'exploitation : {res['os']} {res['os_release']} ({res['architecture']})\n"
            f"Version du noyau        : {res['os_version']}\n"
            f"Privilèges actuels      : {res['permissions']}\n"
            f"Cœurs CPU Physiques     : {res['cpu_cores_physical']}\n"
            f"Cœurs CPU Logiques      : {res['cpu_cores_logical']}\n"
            f"Mémoire RAM Totale      : {res['memory_total_gb']} GB\n"
            f"Mémoire RAM Disponible  : {res['memory_available_gb']} GB ({res['memory_used_percent']}% utilisé)\n"
            f"Espace Swap             : {res['swap_total_gb']} GB ({res['swap_used_percent']}% utilisé)\n"
            f"Processus actifs        : {res['process_count']}\n"
            f"Utilisateurs connectés  : {', '.join(res['users'])}\n"
            f"Exécutable Python       : {res['python_executable']}\n"
        )
        self.info_box.setText(text)
        self.mem_bar.setValue(int(res['memory_used_percent']))
