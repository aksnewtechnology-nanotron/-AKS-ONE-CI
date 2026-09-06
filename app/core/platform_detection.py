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
A.K.S ULTIMATE BOX Platform Detection API.
Centralized module detection engine providing OS, architecture, CPU,
runtime, permissions, and network status information to all system modules.
"""

import os
import platform
import socket
import sys
import urllib.request
from typing import Dict, Any


def get_os() -> str:
    """Return OS system name (Windows, Darwin, Linux)."""
    return platform.system()


def get_architecture() -> str:
    """Return machine architecture (x86_64, arm64, AMD64, etc.)."""
    return platform.machine()


def get_cpu() -> str:
    """Return CPU processor name."""
    return platform.processor() or platform.uname().processor or "Unknown CPU"


def get_python_runtime() -> str:
    """Return current running Python version string."""
    return sys.version.split()[0]


def get_permissions() -> str:
    """Return user privileges/permissions level (Admin / Root / User)."""
    system = platform.system()
    try:
        if system == "Windows":
            import ctypes
            is_admin = ctypes.windll.shell32.IsUserAnAdmin() != 0
            return "Administrator" if is_admin else "Standard User"
        else:
            is_root = os.geteuid() == 0
            return "Root" if is_root else "Standard User"
    except Exception:
        return "Standard User"


def get_network() -> str:
    """Return network connectivity status ('Online' or 'Offline')."""
    try:
        # Check connectivity against reliable server or local socket test
        socket.setdefaulttimeout(3)
        socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect(("1.1.1.1", 53))
        return "Online"
    except Exception:
        return "Offline"


def get_platform_summary() -> Dict[str, Any]:
    """Return consolidated platform summary dict for Dashboard and modules."""
    return {
        "os": get_os(),
        "architecture": get_architecture(),
        "cpu": get_cpu(),
        "python_runtime": get_python_runtime(),
        "permissions": get_permissions(),
        "network": get_network(),
        "platform_details": platform.platform(),
    }
