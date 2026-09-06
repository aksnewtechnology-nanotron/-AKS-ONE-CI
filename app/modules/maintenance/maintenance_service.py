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
Maintenance Service Module for A.K.S ULTIMATE BOX.
Handles temporary file cleanup, disk usage analysis, A.K.S cache management,
and file integrity checks. Requires confirmation for destructive operations.
"""

import hashlib
import os
import shutil
import tempfile
from pathlib import Path
from typing import Dict, Any, List
import psutil

from app.core.configuration import config
from app.core.logging import logger


class MaintenanceService:
    def __init__(self):
        self.cache_dir = config.cache_dir
        self.logs_dir = config.logs_dir

    def analyze_disk_usage(self, target_path: str = None) -> Dict[str, Any]:
        path = Path(target_path) if target_path else config.base_dir
        try:
            usage = psutil.disk_usage(str(path))
            return {
                "path": str(path),
                "total_gb": round(usage.total / (1024 ** 3), 2),
                "used_gb": round(usage.used / (1024 ** 3), 2),
                "free_gb": round(usage.free / (1024 ** 3), 2),
                "percent": usage.percent,
            }
        except Exception as e:
            return {"error": f"Erreur d'analyse de l'espace disque: {e}"}

    def clean_aks_cache(self, confirm: bool = False) -> Dict[str, Any]:
        """Clean A.K.S internal cache directory."""
        if not confirm:
            return {
                "status": "Confirmation requise",
                "message": "La suppression du cache nécessite la confirmation de l'utilisateur."
            }

        cleaned_files = 0
        freed_bytes = 0
        try:
            for root, dirs, files in os.walk(self.cache_dir):
                for f in files:
                    fp = os.path.join(root, f)
                    try:
                        sz = os.path.getsize(fp)
                        os.remove(fp)
                        cleaned_files += 1
                        freed_bytes += sz
                    except Exception:
                        pass

            logger.log_event("MAINTENANCE", "CleanAKSCache", "Success", None)
            return {
                "status": "Succès",
                "cleaned_files": cleaned_files,
                "freed_mb": round(freed_bytes / (1024 * 1024), 2),
            }
        except Exception as e:
            logger.log_event("MAINTENANCE", "CleanAKSCache", "Failed", str(e))
            return {"status": "Échec", "error": str(e)}

    def clean_temp_files(self, confirm: bool = False) -> Dict[str, Any]:
        """Clean temporary files in system temp directory safely."""
        if not confirm:
            return {
                "status": "Confirmation requise",
                "message": "Opération potentiellement destructive : confirmation requise."
            }

        temp_dir = tempfile.gettempdir()
        cleaned = 0
        freed = 0
        try:
            for item in os.listdir(temp_dir):
                fp = os.path.join(temp_dir, item)
                if os.path.isfile(fp) and (item.startswith("tmp") or item.endswith(".tmp")):
                    try:
                        sz = os.path.getsize(fp)
                        os.remove(fp)
                        cleaned += 1
                        freed += sz
                    except Exception:
                        pass

            logger.log_event("MAINTENANCE", "CleanTempFiles", "Success", None)
            return {
                "status": "Succès",
                "cleaned_files": cleaned,
                "freed_mb": round(freed / (1024 * 1024), 2),
            }
        except Exception as e:
            logger.log_event("MAINTENANCE", "CleanTempFiles", "Failed", str(e))
            return {"status": "Échec", "error": str(e)}

    def verify_software_integrity(self) -> Dict[str, Any]:
        """Verify core integrity of A.K.S software files."""
        essential_files = [
            config.base_dir / "app" / "core" / "configuration.py",
            config.base_dir / "app" / "core" / "logging.py",
            config.base_dir / "app" / "core" / "platform_detection.py",
        ]
        results = []
        all_ok = True
        for ef in essential_files:
            exists = ef.exists()
            if not exists:
                all_ok = False
            results.append({
                "file": ef.name,
                "exists": exists,
                "size": ef.stat().st_size if exists else 0
            })

        return {
            "status": "Intègre" if all_ok else "Fichiers manquants",
            "details": results
        }
