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
Security View Panel for A.K.S ULTIMATE BOX.
Displays system security status, file SHA-256 integrity calculator,
and policy verification.
"""

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTextEdit,
    QLineEdit,
)

from app.modules.security.security_service import SecurityService


class SecurityView(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.view_id = "security"
        self.service = SecurityService()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)

        title = QLabel("Centre de Sécurité & Audit")
        title.setStyleSheet("font-size: 18px; font-weight: bold; color: #00FF66;")
        layout.addWidget(title)

        # Audit Output
        self.audit_box = QTextEdit()
        self.audit_box.setReadOnly(True)
        layout.addWidget(self.audit_box)

        # File SHA-256 Calculator Box
        calc_layout = QHBoxLayout()
        self.file_input = QLineEdit()
        self.file_input.setPlaceholderText("Saisissez le chemin du fichier pour calculer le hash SHA-256...")
        calc_layout.addWidget(self.file_input)

        btn_calc = QPushButton("🔐 Calculer Hash SHA-256")
        btn_calc.clicked.connect(self.calculate_hash)
        calc_layout.addWidget(btn_calc)

        layout.addLayout(calc_layout)

        self.run_audit()

    def run_audit(self):
        audit = self.service.run_security_audit()
        iso = audit["portable_isolation"]

        text = (
            "=== AUDIT GÉNÉRAL DE SÉCURITÉ ===\n"
            f"Statut Global : {audit['overall_status']}\n"
            f"Niveau de Privilèges : {audit['permissions']}\n"
            f"Système d'Exploitation : {audit['os']}\n"
            f"Politique de Téléchargement Securisée : {'Oui (Manuelle)' if audit['download_policy_secure'] else 'Non'}\n"
            f"Mode Hors Ligne Préféré : {'Oui' if audit['offline_preference'] else 'Non'}\n"
            f"Vérification SHA-256 Activée : {'Oui' if audit['sha256_verification_enabled'] else 'Non'}\n"
            f"Portabilité & Isolation : Répertoire {iso['portable_directory']} (Inscriptible : {'Oui' if iso['directory_writable'] else 'Non'})\n"
        )
        self.audit_box.setText(text)

    def calculate_hash(self):
        filepath = self.file_input.text().strip()
        if not filepath:
            self.audit_box.append("\n[Erreur] Veuillez indiquer un chemin de fichier valide.")
            return

        sha = self.service.calculate_file_sha256(filepath)
        self.audit_box.append(f"\n[Calcul Hash] Fichier: {filepath}\nSHA-256: {sha}")
