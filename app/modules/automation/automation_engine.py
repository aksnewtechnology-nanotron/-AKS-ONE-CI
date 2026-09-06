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
Automation Engine Module for A.K.S ULTIMATE BOX.
Executes automated task sequences, maps commands per target OS, and records
execution history. Enforces confirmation for task execution.
"""

import json
import os
import subprocess
from datetime import datetime
from typing import Dict, Any, List

from app.core.configuration import config
from app.core.logging import logger
from app.core.platform_detection import get_os


class AutomationEngine:
    def __init__(self):
        self.history_file = config.data_dir / "automation_history.json"
        self.history: List[Dict[str, Any]] = self._load_history()

    def _load_history(self) -> List[Dict[str, Any]]:
        if self.history_file.exists():
            try:
                with open(self.history_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                pass
        return []

    def _save_history(self) -> None:
        try:
            with open(self.history_file, "w", encoding="utf-8") as f:
                json.dump(self.history[-100:], f, indent=2, ensure_ascii=False)
        except Exception as e:
            logger.log_event("AUTOMATION", "SaveHistory", "Failed", str(e))

    def get_predefined_tasks(self) -> List[Dict[str, Any]]:
        return [
            {
                "id": "task_ping_dns",
                "name": "Diagnostic Connectivité Réseau",
                "description": "Vérifie la résolution DNS et la latence réseau.",
                "commands": {
                    "Windows": ["ping -n 2 1.1.1.1", "nslookup google.com"],
                    "Linux": ["ping -c 2 1.1.1.1", "host google.com"],
                    "Darwin": ["ping -c 2 1.1.1.1", "host google.com"],
                }
            },
            {
                "id": "task_system_info",
                "name": "Rapport Synthétique Système",
                "description": "Affiche les informations d'utilisation du système.",
                "commands": {
                    "Windows": ["systeminfo"],
                    "Linux": ["uname -a", "df -h"],
                    "Darwin": ["uname -a", "df -h"],
                }
            }
        ]

    def execute_task(self, task_id: str, confirm: bool = False) -> Dict[str, Any]:
        if not confirm:
            return {
                "status": "Confirmation requise",
                "message": "L'exécution d'une tâche d'automatisation nécessite une confirmation explicite."
            }

        tasks = {t["id"]: t for t in self.get_predefined_tasks()}
        if task_id not in tasks:
            return {"status": "Échec", "error": f"Tâche inconnue: {task_id}"}

        task = tasks[task_id]
        current_os = get_os()
        commands = task["commands"].get(current_os, task["commands"].get("Linux", []))

        results = []
        overall_success = True

        for cmd in commands:
            try:
                res = subprocess.run(
                    cmd,
                    shell=True,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    timeout=10,
                    text=True
                )
                success = res.returncode == 0
                if not success:
                    overall_success = False
                results.append({
                    "command": cmd,
                    "success": success,
                    "stdout": res.stdout.strip(),
                    "stderr": res.stderr.strip()
                })
            except Exception as e:
                overall_success = False
                results.append({"command": cmd, "success": False, "error": str(e)})

        record = {
            "task_id": task_id,
            "task_name": task["name"],
            "timestamp": datetime.now().isoformat(),
            "os": current_os,
            "success": overall_success,
            "details": results
        }
        self.history.append(record)
        self._save_history()
        logger.log_event("AUTOMATION", f"TaskExecution:{task_id}", "Success" if overall_success else "Failed")

        return {
            "status": "Succès" if overall_success else "Avertissement / Échec partiel",
            "execution": record
        }

    def get_history(self) -> List[Dict[str, Any]]:
        return self.history
