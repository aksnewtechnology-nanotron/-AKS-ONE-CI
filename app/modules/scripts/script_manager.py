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
Script Manager Module for A.K.S ULTIMATE BOX.
Supports creating, editing, saving, organizing by categories, executing, and deleting custom scripts.
Enforces confirmation before execution and logs execution history.
"""

import json
import os
import sys
import subprocess
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List

from app.core.configuration import config
from app.core.logging import logger
from app.core.platform_detection import get_os


class ScriptManager:
    def __init__(self):
        self.scripts_dir = config.scripts_dir
        self.metadata_file = self.scripts_dir / "scripts_metadata.json"
        self.metadata: Dict[str, Dict[str, Any]] = self._load_metadata()

    def _load_metadata(self) -> Dict[str, Dict[str, Any]]:
        if self.metadata_file.exists():
            try:
                with open(self.metadata_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                pass
        return {}

    def _save_metadata(self) -> None:
        try:
            with open(self.metadata_file, "w", encoding="utf-8") as f:
                json.dump(self.metadata, f, indent=2, ensure_ascii=False)
        except Exception as e:
            logger.log_event("SCRIPT_MANAGER", "SaveMetadata", "Failed", str(e))

    def create_or_update_script(
        self,
        script_id: str,
        title: str,
        category: str,
        target_os: str,
        script_type: str,  # bash, python, powershell, batch
        content: str
    ) -> Dict[str, Any]:
        """Save script file and register metadata."""
        ext_map = {
            "bash": ".sh",
            "python": ".py",
            "powershell": ".ps1",
            "batch": ".bat"
        }
        ext = ext_map.get(script_type.lower(), ".txt")
        filename = f"{script_id}{ext}"
        filepath = self.scripts_dir / filename

        try:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)

            # Make executable if Unix shell script
            if ext == ".sh":
                os.chmod(filepath, 0o755)

            self.metadata[script_id] = {
                "id": script_id,
                "title": title,
                "category": category,
                "target_os": target_os,
                "script_type": script_type,
                "filename": filename,
                "updated_at": datetime.now().isoformat()
            }
            self._save_metadata()
            logger.log_event("SCRIPT_MANAGER", f"SaveScript:{script_id}", "Success")
            return {"status": "Succès", "script_id": script_id, "filepath": str(filepath)}
        except Exception as e:
            logger.log_event("SCRIPT_MANAGER", f"SaveScript:{script_id}", "Failed", str(e))
            return {"status": "Échec", "error": str(e)}

    def list_scripts(self) -> List[Dict[str, Any]]:
        scripts_list = []
        for sid, meta in self.metadata.items():
            fpath = self.scripts_dir / meta["filename"]
            meta["exists"] = fpath.exists()
            scripts_list.append(meta)
        return scripts_list

    def get_script_content(self, script_id: str) -> str:
        if script_id not in self.metadata:
            return ""
        filepath = self.scripts_dir / self.metadata[script_id]["filename"]
        if not filepath.exists():
            return ""
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                return f.read()
        except Exception:
            return ""

    def execute_script(self, script_id: str, confirm: bool = False) -> Dict[str, Any]:
        if not confirm:
            return {
                "status": "Confirmation requise",
                "message": "L'exécution d'un script personnalisé nécessite une confirmation explicite."
            }

        if script_id not in self.metadata:
            return {"status": "Échec", "error": "Script introuvable."}

        meta = self.metadata[script_id]
        filepath = self.scripts_dir / meta["filename"]

        if not filepath.exists():
            return {"status": "Échec", "error": "Fichier de script absent sur le disque."}

        stype = meta["script_type"].lower()
        if stype == "python":
            python_bin = sys.executable
            if (config.base_dir / "bin" / "python").exists():
                python_bin = str(config.base_dir / "bin" / "python")
            cmd = [python_bin, str(filepath)]
        elif stype == "bash":
            cmd = ["bash", str(filepath)]
        elif stype == "powershell":
            cmd = ["powershell", "-ExecutionPolicy", "Bypass", "-File", str(filepath)]
        elif stype == "batch":
            cmd = ["cmd.exe", "/c", str(filepath)]
        else:
            cmd = [str(filepath)]

        try:
            res = subprocess.run(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=30,
                text=True
            )
            success = res.returncode == 0
            logger.log_event("SCRIPT_MANAGER", f"ExecuteScript:{script_id}", "Success" if success else "Failed")
            return {
                "status": "Succès" if success else "Échec d'exécution",
                "returncode": res.returncode,
                "stdout": res.stdout.strip(),
                "stderr": res.stderr.strip()
            }
        except Exception as e:
            logger.log_event("SCRIPT_MANAGER", f"ExecuteScript:{script_id}", "Failed", str(e))
            return {"status": "Échec", "error": str(e)}

    def delete_script(self, script_id: str) -> Dict[str, Any]:
        if script_id in self.metadata:
            filename = self.metadata[script_id]["filename"]
            filepath = self.scripts_dir / filename
            if filepath.exists():
                try:
                    os.remove(filepath)
                except Exception:
                    pass
            del self.metadata[script_id]
            self._save_metadata()
            logger.log_event("SCRIPT_MANAGER", f"DeleteScript:{script_id}", "Success")
            return {"status": "Succès"}
        return {"status": "Échec", "error": "Script non trouvé."}
