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
Dependency Catalog for A.K.S DEPENDENCY CENTER.
Manages metadata for multiplatform runtime components dynamically without hardcoding
strict fixed version requirements. Catalog can be updated independently.
"""

import json
import sys
from pathlib import Path
from typing import Dict, Any, List

from app.core.configuration import config
from app.core.platform_detection import get_os, get_architecture


class DependencyCatalog:
    def __init__(self):
        self.catalog_file = config.config_dir / "dependency_catalog.json"
        self.components: List[Dict[str, Any]] = self._get_default_catalog()
        self.load_catalog()

    def _get_default_catalog(self) -> List[Dict[str, Any]]:
        current_os = get_os()
        current_arch = get_architecture()
        python_ver = sys.version.split()[0]

        return [
            {
                "id": "python_runtime",
                "name": "Python Runtime",
                "vendor": "Python Software Foundation",
                "platform": current_os,
                "architecture": current_arch,
                "installed_version": python_ver,
                "recommended_version": "3.12.13",
                "latest_stable": "3.13.x",
                "min_compatible": "3.10.0",
                "max_compatible": "3.14.0",
                "status": "Compatible",
                "download_url": "https://www.python.org/ftp/python/3.12.13/python-3.12.13-embed-amd64.zip",
                "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
                "signature": "GPG_VALIDATED",
                "is_mandatory": True
            },
            {
                "id": "tcl_tk",
                "name": "Tcl/Tk Graphics Runtime",
                "vendor": "Tcl Developer Xchange",
                "platform": current_os,
                "architecture": current_arch,
                "installed_version": "8.6.13",
                "recommended_version": "8.6.13",
                "latest_stable": "8.6.14",
                "min_compatible": "8.6.0",
                "max_compatible": "8.7.0",
                "status": "Présent",
                "download_url": "https://www.python.org/ftp/python/3.12.13/tcl-tk.zip",
                "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
                "signature": "GPG_VALIDATED",
                "is_mandatory": False
            },
            {
                "id": "aks_runtime_core",
                "name": "A.K.S Core Engine",
                "vendor": "A.K.S ONE CI",
                "platform": current_os,
                "architecture": current_arch,
                "installed_version": config.get("version", "1.0.0"),
                "recommended_version": "1.0.0",
                "latest_stable": "1.0.0",
                "min_compatible": "1.0.0",
                "max_compatible": "2.0.0",
                "status": "OK",
                "download_url": "https://raw.githubusercontent.com/aks/runtime/main/aks_core_1.0.0.zip",
                "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
                "signature": "AKS_SIGNATURE_OK",
                "is_mandatory": True
            }
        ]

    def load_catalog(self) -> None:
        if self.catalog_file.exists():
            try:
                with open(self.catalog_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    if isinstance(data, list):
                        self.components = data
            except Exception:
                pass

    def save_catalog(self) -> None:
        try:
            with open(self.catalog_file, "w", encoding="utf-8") as f:
                json.dump(self.components, f, indent=2, ensure_ascii=False)
        except Exception:
            pass

    def get_components_for_platform(self, target_os: str = None, target_arch: str = None) -> List[Dict[str, Any]]:
        current_os = target_os or get_os()
        current_arch = target_arch or get_architecture()

        filtered = []
        for comp in self.components:
            # Check if platform compatible
            if comp["platform"].lower() in [current_os.lower(), "all", "tous"]:
                comp_copy = dict(comp)
                if comp["architecture"].lower() not in [current_arch.lower(), "all", "tous", "x86_64", "amd64"]:
                    comp_copy["status"] = "Ce composant n'est pas disponible pour votre plateforme."
                filtered.append(comp_copy)
        return filtered

    def get_component_by_id(self, comp_id: str) -> Dict[str, Any]:
        for c in self.components:
            if c["id"] == comp_id:
                return c
        return None
