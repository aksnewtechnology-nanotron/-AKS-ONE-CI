"""
Copyright © 2026 AKS ONE CI
Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
"""

import sys
import os
import platform
import socket
import psutil
from pathlib import Path


class PlatformDetector:
    """
    Core platform detection utility for A.K.S ULTIMATE BOX.
    Provides platform, architecture, CPU, permissions, and network status API.
    """

    @staticmethod
    def get_os() -> str:
        """Returns normalized OS name: 'windows', 'darwin' (macOS), or 'linux'."""
        system_name = platform.system().lower()
        if "win" in system_name:
            return "windows"
        elif "darwin" in system_name or "mac" in system_name:
            return "darwin"
        elif "linux" in system_name:
            return "linux"
        return system_name

    @staticmethod
    def get_architecture() -> str:
        """Returns normalized architecture: 'x86_64' or 'arm64'."""
        machine = platform.machine().lower()
        if machine in ["amd64", "x86_64", "x64"]:
            return "x86_64"
        elif machine in ["arm64", "aarch64"]:
            return "arm64"
        return machine

    @staticmethod
    def get_python_runtime() -> dict:
        """Returns details about current Python environment."""
        return {
            "version": platform.python_version(),
            "executable": sys.executable,
            "architecture": platform.architecture()[0],
        }

    @staticmethod
    def get_permissions() -> dict:
        """Checks if current user has elevated administrative/root privileges."""
        is_admin = False
        try:
            if PlatformDetector.get_os() == "windows":
                import ctypes
                is_admin = ctypes.windll.shell32.IsUserAnAdmin() != 0
            else:
                is_admin = os.geteuid() == 0
        except Exception:
            is_admin = False
        return {
            "is_admin": is_admin,
            "level": "Administrator/Root" if is_admin else "User",
        }

    @staticmethod
    def get_network_status() -> dict:
        """Checks network connectivity in a non-blocking fast socket manner."""
        is_connected = False
        try:
            # Quick check to 1.1.1.1:53 with a 1.5s socket timeout
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1.5)
            sock.connect(("1.1.1.1", 53))
            sock.close()
            is_connected = True
        except Exception:
            is_connected = False
        return {
            "is_connected": is_connected,
            "mode": "ONLINE" if is_connected else "OFFLINE",
        }

    @staticmethod
    def is_portable_mode(app_root: Path) -> bool:
        """Determines if application is running in portable mode."""
        # Portable mode is active if data/ directory exists within app root or runtime is on removable media
        data_dir = app_root / "data"
        return data_dir.exists()
