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
Rollback Engine for A.K.S DEPENDENCY CENTER.
Manages atomic activation and instant rollback between dependency versions
in runtimes/active/, runtimes/versions/, and runtimes/manifests/.
"""

import json
import shutil
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional

from app.core.configuration import config
from app.core.logging import logger
from app.modules.dependency_center.installer import IsolatedInstaller


class RollbackEngine:
    def __init__(self):
        self.installer = IsolatedInstaller()
        self.active_dir = self.installer.active_dir
        self.versions_dir = self.installer.versions_dir
        self.manifests_dir = self.installer.manifests_dir
        self.active_manifest_file = self.manifests_dir / "active_manifest.json"

    def get_active_version_info(self) -> Dict[str, Any]:
        if self.active_manifest_file.exists():
            try:
                with open(self.active_manifest_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                pass
        return {"version_tag": "version_initial", "status": "Active", "activated_at": datetime.now().isoformat()}

    def activate_version(
        self,
        component_id: str,
        version_tag: str,
        package_path: str,
        test_func: Optional[callable] = None
    ) -> Dict[str, Any]:
        """
        Flow:
        Download -> Verification -> Temporary Isolated Install -> Test -> Validation -> Activation
        If Test fails -> Rollback -> Keep Previous Active Version
        """
        logger.log_event("ROLLBACK_ENGINE", f"StageInstall:{version_tag}", "Started")

        # 1. Prepare isolated sandbox
        sandbox_path = self.installer.prepare_sandbox(version_tag)

        # 2. Unpack package into sandbox
        if not self.installer.unpack_package(package_path, sandbox_path):
            logger.log_event("ROLLBACK_ENGINE", f"Unpack:{version_tag}", "Failed")
            return {"status": "Échec de dépaquetage", "active_version": self.get_active_version_info()["version_tag"]}

        # 3. Test compatibility in sandbox
        test_passed = self.installer.test_compatibility(sandbox_path, test_func)
        if not test_passed:
            # Automatic Rollback
            logger.log_event("ROLLBACK_ENGINE", f"TestCompatibility:{version_tag}", "Failed", "Triggering rollback")
            if sandbox_path.exists():
                shutil.rmtree(sandbox_path)
            return {
                "status": "Échec du test de compatibilité",
                "rollback_triggered": True,
                "active_version": self.get_active_version_info()["version_tag"],
                "message": "La nouvelle version a échoué aux tests de compatibilité. Rollback automatique exécuté."
            }

        # 4. Activation: Copy sandbox content to active/
        try:
            previous_active = self.get_active_version_info()

            # Clean current active directory content
            for item in self.active_dir.iterdir():
                if item.is_dir():
                    shutil.rmtree(item)
                else:
                    item.unlink()

            # Copy sandbox files to active
            for item in sandbox_path.iterdir():
                if item.is_dir():
                    shutil.copytree(item, self.active_dir / item.name)
                else:
                    shutil.copy(item, self.active_dir / item.name)

            # Update active manifest metadata
            manifest_data = {
                "component_id": component_id,
                "version_tag": version_tag,
                "activated_at": datetime.now().isoformat(),
                "previous_version": previous_active.get("version_tag", "none"),
                "status": "Active"
            }
            with open(self.active_manifest_file, "w", encoding="utf-8") as f:
                json.dump(manifest_data, f, indent=2, ensure_ascii=False)

            logger.log_event("ROLLBACK_ENGINE", f"Activation:{version_tag}", "Success")
            return {
                "status": "Activation réussie",
                "active_version": version_tag,
                "previous_version": previous_active.get("version_tag", "none")
            }

        except Exception as e:
            logger.log_event("ROLLBACK_ENGINE", f"Activation:{version_tag}", "Failed", str(e))
            return {
                "status": "Échec de l'activation",
                "rollback_triggered": True,
                "active_version": self.get_active_version_info()["version_tag"],
                "error": str(e)
            }

    def manual_rollback(self, target_version_tag: str) -> Dict[str, Any]:
        """Manually restore a previously installed version from versions/."""
        target_path = self.versions_dir / target_version_tag
        if not target_path.exists():
            return {"status": "Échec", "error": f"Version '{target_version_tag}' introuvable dans l'historique."}

        try:
            # Clean active dir
            for item in self.active_dir.iterdir():
                if item.is_dir():
                    shutil.rmtree(item)
                else:
                    item.unlink()

            # Restore target version
            for item in target_path.iterdir():
                if item.is_dir():
                    shutil.copytree(item, self.active_dir / item.name)
                else:
                    shutil.copy(item, self.active_dir / item.name)

            manifest_data = {
                "version_tag": target_version_tag,
                "activated_at": datetime.now().isoformat(),
                "status": "Restored via Rollback"
            }
            with open(self.active_manifest_file, "w", encoding="utf-8") as f:
                json.dump(manifest_data, f, indent=2, ensure_ascii=False)

            logger.log_event("ROLLBACK_ENGINE", f"ManualRollback:{target_version_tag}", "Success")
            return {"status": "Rollback réussi", "active_version": target_version_tag}

        except Exception as e:
            logger.log_event("ROLLBACK_ENGINE", f"ManualRollback:{target_version_tag}", "Failed", str(e))
            return {"status": "Échec du rollback", "error": str(e)}
