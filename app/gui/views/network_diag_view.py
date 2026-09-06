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
Network Diagnostic View Panel for A.K.S ULTIMATE BOX.
Displays network interfaces, active IP addresses, DNS resolution tests,
and ping latency tests.
"""

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTextEdit,
)

from app.modules.network.network_diagnostic import NetworkDiagnostic


class NetworkDiagView(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.view_id = "network_diag"
        self.diagnostic = NetworkDiagnostic()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)

        top_box = QHBoxLayout()
        title = QLabel("Diagnostic Réseau")
        title.setStyleSheet("font-size: 18px; font-weight: bold; color: #00FF66;")
        top_box.addWidget(title)

        top_box.addStretch()

        self.btn_run = QPushButton("🌐 Tester le Réseau")
        self.btn_run.clicked.connect(self.run_analysis)
        top_box.addWidget(self.btn_run)

        layout.addLayout(top_box)

        self.info_box = QTextEdit()
        self.info_box.setReadOnly(True)
        layout.addWidget(self.info_box)

        self.run_analysis()

    def run_analysis(self):
        res = self.diagnostic.run_diagnostic()
        ifaces = res["interfaces"]

        ifaces_str = ""
        for iface in ifaces:
            if "interface" in iface:
                ip = ", ".join(iface["ipv4"]) if iface["ipv4"] else "Aucune IPv4"
                status = "ACTIF" if iface["is_up"] else "INACTIF"
                ifaces_str += f"  • {iface['interface']} [{status}] : {ip}\n"

        ping_res = res["ping_test"]
        dns_res = res["dns_resolution"]

        text = (
            f"Nom de l'hôte (Hostname) : {res['hostname']}\n"
            f"Adresse IP Principale    : {res['primary_ip']}\n"
            f"Connectivité Globale    : {res['connectivity_status']}\n\n"
            "=== INTERFACES RÉSEAU ===\n"
            f"{ifaces_str}\n"
            "=== TESTS DE CONNECTIVITÉ ===\n"
            f"Test Résolution DNS (google.com) : {dns_res.get('status')} -> IP: {dns_res.get('resolved_ip', dns_res.get('error'))}\n"
            f"Test Ping IP (1.1.1.1)            : {'Succès' if ping_res.get('success') else 'Échec'}\n"
        )
        self.info_box.setText(text)
