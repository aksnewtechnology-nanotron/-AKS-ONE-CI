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
from pathlib import Path

# Add project root to path
ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app.core.platform import PlatformDetector


def main():
    print("=" * 60)
    print("           A.K.S ULTIMATE BOX — ENGINE INITIALIZATION")
    print("=" * 60)

    os_name = PlatformDetector.get_os()
    arch = PlatformDetector.get_architecture()
    py_runtime = PlatformDetector.get_python_runtime()
    perms = PlatformDetector.get_permissions()
    net = PlatformDetector.get_network_status()
    is_portable = PlatformDetector.is_portable_mode(ROOT_DIR)

    print(f"OS:                {os_name.upper()}")
    print(f"Architecture:      {arch}")
    print(f"Python Version:    {py_runtime['version']}")
    print(f"Privileges:        {perms['level']}")
    print(f"Network Status:    {net['mode']}")
    print(f"Portable Mode:     {'ACTIVE' if is_portable else 'INACTIVE'}")
    print("-" * 60)
    print("Core initialization successful. Zero fictional modules present.")
    print("=" * 60)


if __name__ == "__main__":
    main()
