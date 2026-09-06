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
Network Diagnostic Module for A.K.S ULTIMATE BOX.
Inspects network interfaces, IP addresses, DNS settings, default gateway,
and conducts ping/DNS resolution tests for local and internet connectivity.
"""

import socket
import subprocess
import platform
import psutil
from typing import Dict, Any, List


class NetworkDiagnostic:
    def __init__(self):
        pass

    def run_diagnostic(self) -> Dict[str, Any]:
        """Collect complete network diagnostic info."""
        return {
            "interfaces": self.get_interfaces(),
            "hostname": socket.gethostname(),
            "primary_ip": self.get_primary_ip(),
            "dns_resolution": self.test_dns_resolution("google.com"),
            "ping_test": self.ping_host("1.1.1.1"),
            "connectivity_status": self.check_connectivity(),
        }

    def get_interfaces(self) -> List[Dict[str, Any]]:
        interfaces = []
        try:
            addrs = psutil.net_if_addrs()
            stats = psutil.net_if_stats()
            for name, addr_list in addrs.items():
                is_up = stats[name].isup if name in stats else False
                speed = stats[name].speed if name in stats else 0
                ip_addresses = [addr.address for addr in addr_list if addr.family == socket.AF_INET]
                mac_addresses = [addr.address for addr in addr_list if hasattr(socket, "AF_PACKET") and addr.family == socket.AF_PACKET]

                interfaces.append({
                    "interface": name,
                    "is_up": is_up,
                    "speed_mbps": speed,
                    "ipv4": ip_addresses,
                    "mac": mac_addresses,
                })
        except Exception as e:
            interfaces.append({"error": f"Erreur de lecture des interfaces: {e}"})
        return interfaces

    def get_primary_ip(self) -> str:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.settimeout(2.0)
            s.connect(("1.1.1.1", 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except Exception:
            return "127.0.0.1 (Hors ligne)"

    def test_dns_resolution(self, host: str = "google.com") -> Dict[str, Any]:
        try:
            ip = socket.gethostbyname(host)
            return {"host": host, "resolved_ip": ip, "status": "Succès"}
        except Exception as e:
            return {"host": host, "error": str(e), "status": "Échec"}

    def ping_host(self, host: str = "1.1.1.1") -> Dict[str, Any]:
        param = "-n" if platform.system().lower() == "windows" else "-c"
        cmd = ["ping", param, "1", "-w", "2000" if platform.system().lower() == "windows" else "2", host]
        try:
            result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=4)
            return {
                "host": host,
                "success": result.returncode == 0,
                "output": result.stdout.decode("utf-8", errors="ignore").strip(),
            }
        except Exception as e:
            return {"host": host, "success": False, "error": str(e)}

    def check_connectivity(self) -> str:
        try:
            socket.setdefaulttimeout(3)
            socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect(("1.1.1.1", 53))
            return "Connecté à Internet"
        except Exception:
            return "Mode Hors Ligne / Réseau Restreint"
