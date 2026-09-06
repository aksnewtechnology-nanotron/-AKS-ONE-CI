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
Hardware Diagnostic Module for A.K.S ULTIMATE BOX.
Gathers CPU details, RAM hardware information, GPU detection, disks & partitions,
battery status, thermal sensors, and firmware info. Handles unsupported hardware
features gracefully by reporting 'Non disponible sur cette plateforme'.
"""

import platform
import subprocess
import psutil
from typing import Dict, Any, List


class HardwareDiagnostic:
    def __init__(self):
        pass

    def run_diagnostic(self) -> Dict[str, Any]:
        """Collect complete hardware diagnostic info."""
        return {
            "cpu_info": self.get_cpu_details(),
            "ram_info": self.get_ram_details(),
            "gpu_info": self.get_gpu_details(),
            "disk_info": self.get_disk_details(),
            "battery_info": self.get_battery_details(),
            "temperature_info": self.get_temperature_details(),
            "firmware_info": self.get_firmware_details(),
        }

    def get_cpu_details(self) -> Dict[str, Any]:
        try:
            freq = psutil.cpu_freq()
            freq_current = round(freq.current, 2) if freq else "Non disponible sur cette plateforme"
            freq_max = round(freq.max, 2) if freq and freq.max else "Non disponible sur cette plateforme"
            return {
                "processor": platform.processor() or "Non disponible sur cette plateforme",
                "physical_cores": psutil.cpu_count(logical=False) or "Non disponible sur cette plateforme",
                "logical_cores": psutil.cpu_count(logical=True) or "Non disponible sur cette plateforme",
                "cpu_usage_percent": psutil.cpu_percent(interval=0.1),
                "frequency_current_mhz": freq_current,
                "frequency_max_mhz": freq_max,
            }
        except Exception:
            return {"error": "Non disponible sur cette plateforme"}

    def get_ram_details(self) -> Dict[str, Any]:
        try:
            mem = psutil.virtual_memory()
            return {
                "total_gb": round(mem.total / (1024 ** 3), 2),
                "available_gb": round(mem.available / (1024 ** 3), 2),
                "used_gb": round(mem.used / (1024 ** 3), 2),
                "usage_percent": mem.percent,
            }
        except Exception:
            return {"error": "Non disponible sur cette plateforme"}

    def get_gpu_details(self) -> List[Dict[str, Any]]:
        """GPU real detection attempt using system utilities."""
        gpus = []
        system = platform.system().lower()
        try:
            if system == "linux":
                res = subprocess.run(["lspci"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=3)
                if res.returncode == 0:
                    for line in res.stdout.splitlines():
                        if "VGA" in line or "3D" in line or "Display" in line:
                            gpus.append({"card": line.split(":", 2)[-1].strip()})
            elif system == "windows":
                res = subprocess.run(["wmic", "path", "win32_VideoController", "get", "name"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=3)
                if res.returncode == 0:
                    lines = [line.strip() for line in res.stdout.splitlines() if line.strip() and "Name" not in line]
                    for name in lines:
                        gpus.append({"card": name})
            elif system == "darwin":
                res = subprocess.run(["system_profiler", "SPDisplaysDataType"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=3)
                if res.returncode == 0:
                    for line in res.stdout.splitlines():
                        if "Chipset Model:" in line:
                            gpus.append({"card": line.split(":", 1)[-1].strip()})
        except Exception:
            pass

        return gpus if gpus else [{"info": "Non disponible sur cette plateforme"}]

    def get_disk_details(self) -> List[Dict[str, Any]]:
        disks = []
        try:
            partitions = psutil.disk_partitions(all=False)
            for part in partitions:
                try:
                    usage = psutil.disk_usage(part.mountpoint)
                    disks.append({
                        "device": part.device,
                        "mountpoint": part.mountpoint,
                        "fstype": part.fstype or "Inconnu",
                        "total_gb": round(usage.total / (1024 ** 3), 2),
                        "used_gb": round(usage.used / (1024 ** 3), 2),
                        "free_gb": round(usage.free / (1024 ** 3), 2),
                        "percent": usage.percent,
                    })
                except (PermissionError, OSError):
                    continue
        except Exception:
            pass
        return disks if disks else [{"info": "Non disponible sur cette plateforme"}]

    def get_battery_details(self) -> Dict[str, Any]:
        try:
            if hasattr(psutil, "sensors_battery"):
                battery = psutil.sensors_battery()
                if battery:
                    return {
                        "percent": battery.percent,
                        "power_plugged": battery.power_plugged,
                        "time_left_minutes": round(battery.secsleft / 60, 1) if battery.secsleft > 0 else "N/A",
                    }
        except Exception:
            pass
        return {"status": "Non disponible sur cette plateforme"}

    def get_temperature_details(self) -> Dict[str, Any]:
        try:
            if hasattr(psutil, "sensors_temperatures"):
                temps = psutil.sensors_temperatures()
                if temps:
                    result = {}
                    for name, entries in temps.items():
                        result[name] = [{"label": e.label or name, "current": e.current} for e in entries]
                    return result
        except Exception:
            pass
        return {"status": "Non disponible sur cette plateforme"}

    def get_firmware_details(self) -> Dict[str, Any]:
        return {"architecture": platform.machine(), "platform": platform.platform()}
