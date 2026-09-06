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
Hardware Diagnostic View Panel for A.K.S ULTIMATE BOX.
Displays CPU details, RAM hardware specs, GPU, disk partitions, battery,
and thermal sensors.
"""

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTextEdit,
)

from app.modules.hardware.hardware_diagnostic import HardwareDiagnostic


class HardwareDiagView(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.view_id = "hardware_diag"
        self.diagnostic = HardwareDiagnostic()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)

        # Header
        top_box = QHBoxLayout()
        title = QLabel("Diagnostic Matériel")
        title.setStyleSheet("font-size: 18px; font-weight: bold; color: #00FF66;")
        top_box.addWidget(title)

        top_box.addStretch()

        self.btn_run = QPushButton("🔍 Analyser le Matériel")
        self.btn_run.clicked.connect(self.run_analysis)
        top_box.addWidget(self.btn_run)

        layout.addLayout(top_box)

        # Output
        self.info_box = QTextEdit()
        self.info_box.setReadOnly(True)
        layout.addWidget(self.info_box)

        self.run_analysis()

    def run_analysis(self):
        res = self.diagnostic.run_diagnostic()
        cpu = res["cpu_info"]
        ram = res["ram_info"]
        disks = res["disk_info"]
        bat = res["battery_info"]
        temp = res["temperature_info"]

        disks_str = ""
        for d in disks:
            if "device" in d:
                disks_str += f"  • {d['device']} (Monté sur '{d['mountpoint']}') : {d['used_gb']} GB / {d['total_gb']} GB ({d['percent']}% utilisé)\n"
            else:
                disks_str += f"  • {d.get('info', 'Non disponible')}\n"

        text = (
            "=== PROCESSEUR (CPU) ===\n"
            f"Modèle / Modèle CPU  : {cpu.get('processor')}\n"
            f"Cœurs Physiques      : {cpu.get('physical_cores')}\n"
            f"Cœurs Logiques       : {cpu.get('logical_cores')}\n"
            f"Fréquence Actuelle   : {cpu.get('frequency_current_mhz')} MHz\n"
            f"Utilisation CPU      : {cpu.get('cpu_usage_percent')}%\n\n"
            "=== MÉMOIRE VIVE (RAM) ===\n"
            f"Capacité Totale      : {ram.get('total_gb')} GB\n"
            f"RAM Utilisée         : {ram.get('used_gb')} GB\n"
            f"RAM Disponible       : {ram.get('available_gb')} GB\n\n"
            "=== DISQUES ET PARTITIONS ===\n"
            f"{disks_str}\n"
            "=== BATTERIE ET CAPTEURS THERMIQUES ===\n"
            f"Batterie Status      : {bat.get('status', bat.get('percent', 'N/A'))}\n"
            f"Températures         : {temp.get('status', 'Analyse effectuée')}\n"
        )
        self.info_box.setText(text)
