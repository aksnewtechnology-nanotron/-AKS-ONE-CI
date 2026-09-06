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
System Diagnostic Module for A.K.S ULTIMATE BOX.
Gathers OS information, release version, architecture, CPU count, memory usage,
running processes, active user session, and environment variables.
"""

import os
import platform
import sys
from typing import Dict, Any, List
import psutil

from app.core.platform_detection import get_os, get_architecture, get_permissions


class SystemDiagnostic:
    def __init__(self):
        pass

    def run_diagnostic(self) -> Dict[str, Any]:
        """Collect complete system diagnostic info."""
        try:
            mem = psutil.virtual_memory()
            swap = psutil.swap_memory()

            # Retrieve process list safely
            processes = []
            for proc in psutil.process_iter(['pid', 'name', 'username', 'cpu_percent', 'memory_percent']):
                try:
                    pinfo = proc.info
                    processes.append(pinfo)
                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                    pass

            # Environment variables summary
            env_vars = dict(os.environ)

            return {
                "os": get_os(),
                "os_release": platform.release(),
                "os_version": platform.version(),
                "architecture": get_architecture(),
                "permissions": get_permissions(),
                "cpu_cores_physical": psutil.cpu_count(logical=False) or "Non disponible sur cette plateforme",
                "cpu_cores_logical": psutil.cpu_count(logical=True) or "Non disponible sur cette plateforme",
                "memory_total_gb": round(mem.total / (1024 ** 3), 2),
                "memory_available_gb": round(mem.available / (1024 ** 3), 2),
                "memory_used_percent": mem.percent,
                "swap_total_gb": round(swap.total / (1024 ** 3), 2),
                "swap_used_percent": swap.percent,
                "process_count": len(processes),
                "top_processes": sorted(processes, key=lambda x: x.get('memory_percent') or 0, reverse=True)[:10],
                "users": [u.name for u in psutil.users()] if hasattr(psutil, "users") else ["Unknown"],
                "environment_vars_count": len(env_vars),
                "python_executable": sys.executable,
            }
        except Exception as e:
            return {
                "error": f"Erreur lors du diagnostic système : {str(e)}",
                "os": get_os(),
            }
