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
Dependency Downloader for A.K.S DEPENDENCY CENTER.
Enforces HTTPS strict verification, whitelist source verification, SHA-256 checksums,
and handles offline network detection gracefully.
"""

import hashlib
import os
from pathlib import Path
from urllib.parse import urlparse
import requests
from typing import Dict, Any

from app.core.configuration import config
from app.core.logging import logger
from app.core.platform_detection import get_network


class DependencyDownloader:
    def __init__(self):
        self.whitelist = config.get("download_whitelist", [
            "python.org",
            "www.python.org",
            "microsoft.com",
            "www.microsoft.com",
            "github.com",
            "raw.githubusercontent.com"
        ])
        self.cache_dir = config.cache_dir / "downloads"
        self.cache_dir.mkdir(parents=True, exist_ok=True)

    def validate_url(self, url: str) -> Dict[str, Any]:
        """Validate HTTPS and domain whitelist."""
        try:
            parsed = urlparse(url)
            if parsed.scheme.lower() != "https":
                return {"valid": False, "reason": "Protocole HTTPS obligatoire non respecté."}

            domain = parsed.netloc.lower()
            allowed = any(domain == host or domain.endswith("." + host) for host in self.whitelist)
            if not allowed:
                return {"valid": False, "reason": f"Source non autorisée (domaine '{domain}' absent de la liste blanche)."}

            return {"valid": True, "domain": domain}
        except Exception as e:
            return {"valid": False, "reason": f"URL invalide: {e}"}

    def verify_sha256(self, filepath: Path, expected_sha256: str) -> bool:
        """Verify SHA-256 hash of downloaded file."""
        if not filepath.exists() or not expected_sha256:
            return False

        hasher = hashlib.sha256()
        try:
            with open(filepath, "rb") as f:
                while chunk := f.read(8192):
                    hasher.update(chunk)
            return hasher.hexdigest().lower() == expected_sha256.lower()
        except Exception:
            return False

    def download_component(
        self,
        component_id: str,
        url: str,
        expected_sha256: str = None
    ) -> Dict[str, Any]:
        """Download component with safety validation."""
        # Check network
        if get_network() == "Offline":
            return {
                "status": "Hors ligne",
                "error": "Impossible de télécharger : aucune connexion Internet active."
            }

        val = self.validate_url(url)
        if not val["valid"]:
            logger.log_event("DEPENDENCY_DOWNLOADER", f"ValidateURL:{component_id}", "Rejected", val["reason"])
            return {"status": "Source non autorisée", "error": val["reason"]}

        destination = self.cache_dir / f"{component_id}.zip"

        try:
            logger.log_event("DEPENDENCY_DOWNLOADER", f"StartDownload:{component_id}", "InProgress")
            response = requests.get(url, stream=True, timeout=15)
            response.raise_for_status()

            with open(destination, "wb") as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)

            # SHA256 Verification if provided
            if expected_sha256:
                if not self.verify_sha256(destination, expected_sha256):
                    if destination.exists():
                        os.remove(destination)
                    logger.log_event("DEPENDENCY_DOWNLOADER", f"SHA256:{component_id}", "Failed", "Checksum mismatch")
                    return {
                        "status": "Erreur d'intégrité",
                        "error": "Le contrôle du hash SHA-256 a échoué. Fichier supprimé."
                    }

            logger.log_event("DEPENDENCY_DOWNLOADER", f"Download:{component_id}", "Success")
            return {
                "status": "Téléchargé",
                "filepath": str(destination),
                "sha256_verified": True if expected_sha256 else False
            }

        except Exception as e:
            if destination.exists():
                try:
                    os.remove(destination)
                except Exception:
                    pass
            logger.log_event("DEPENDENCY_DOWNLOADER", f"Download:{component_id}", "Failed", str(e))
            return {"status": "Échec du téléchargement", "error": str(e)}
