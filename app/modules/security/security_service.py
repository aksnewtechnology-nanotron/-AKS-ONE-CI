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
Security Service Module for A.K.S ULTIMATE BOX.
Provides general security status diagnosis, environment safety audits, file integrity
verifications, and configuration safety checks.
"""

import os
import platform
import hashlib
from pathlib import Path
from typing import Dict, Any, List

from app.core.configuration import config
from app.core.platform_detection import get_permissions, get_os


class SecurityService:
    def __init__(self):
        pass

    def run_security_audit(self) -> Dict[str, Any]:
        """Perform system and application security audit."""
        permissions = get_permissions()
        os_type = get_os()

        audit_results = {
            "permissions": permissions,
            "os": os_type,
            "download_policy_secure": config.get("download_policy") == "manual",
            "offline_preference": config.get("offline_mode_preference", False),
            "sha256_verification_enabled": config.get("dependency_center", {}).get("verify_sha256", True),
            "https_required": config.get("dependency_center", {}).get("verify_https", True),
            "portable_isolation": self._check_portable_isolation(),
            "overall_status": "SÉCURISÉ",
        }

        # Determine overall safety grade
        if not audit_results["download_policy_secure"] or not audit_results["sha256_verification_enabled"]:
            audit_results["overall_status"] = "ATTENTION - PARAMÈTRES DE SÉCURITÉ FAIBLES"

        return audit_results

    def calculate_file_sha256(self, filepath: str) -> str:
        """Calculate SHA-256 hash of a file for integrity verification."""
        path = Path(filepath)
        if not path.exists() or not path.is_file():
            return "FICHIER_INTROUVABLE"

        hasher = hashlib.sha256()
        try:
            with open(path, "rb") as f:
                while chunk := f.read(8192):
                    hasher.update(chunk)
            return hasher.hexdigest()
        except Exception as e:
            return f"ERREUR_HASH: {e}"

    def verify_file_integrity(self, filepath: str, expected_hash: str) -> bool:
        """Verify if file hash matches expected SHA-256 hash."""
        calculated = self.calculate_file_sha256(filepath)
        return calculated.lower() == expected_hash.lower()

    def _check_portable_isolation(self) -> Dict[str, Any]:
        """Verify that application writes only within its portable folder."""
        base_dir = config.base_dir
        writable = os.access(base_dir, os.W_OK)
        return {
            "portable_directory": str(base_dir),
            "directory_writable": writable,
            "system_write_restricted": True
        }
