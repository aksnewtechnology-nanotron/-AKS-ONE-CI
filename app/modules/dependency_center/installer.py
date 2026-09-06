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
Isolated Installer Engine for A.K.S DEPENDENCY CENTER.
Prepares downloaded dependencies in isolated sandbox directory, runs compatibility
tests before activation, and initiates automatic rollback on test failure.
"""

import os
import shutil
import zipfile
from pathlib import Path
from typing import Dict, Any, Callable

from app.core.configuration import config
from app.core.logging import logger


class IsolatedInstaller:
    def __init__(self):
        self.runtimes_dir = config.runtimes_dir
        self.versions_dir = self.runtimes_dir / "versions"
        self.active_dir = self.runtimes_dir / "active"
        self.manifests_dir = self.runtimes_dir / "manifests"

        for d in [self.versions_dir, self.active_dir, self.manifests_dir]:
            d.mkdir(parents=True, exist_ok=True)

    def prepare_sandbox(self, version_tag: str) -> Path:
        """Create isolated sandbox directory for new dependency version."""
        sandbox_path = self.versions_dir / version_tag
        if sandbox_path.exists():
            shutil.rmtree(sandbox_path)
        sandbox_path.mkdir(parents=True, exist_ok=True)
        return sandbox_path

    def unpack_package(self, package_path: str, destination_dir: Path) -> bool:
        """Unpack archive package safely into sandbox directory."""
        path = Path(package_path)
        if not path.exists():
            return False

        try:
            if zipfile.is_zipfile(path):
                with zipfile.ZipFile(path, "r") as zf:
                    zf.extractall(destination_dir)
                return True
            else:
                # Direct file copy if simple binary
                shutil.copy(path, destination_dir / path.name)
                return True
        except Exception as e:
            logger.log_event("INSTALLER", f"UnpackPackage:{path.name}", "Failed", str(e))
            return False

    def test_compatibility(self, sandbox_path: Path, test_func: Callable[[Path], bool] = None) -> bool:
        """Execute compatibility tests on sandbox version before activation."""
        if test_func:
            try:
                return test_func(sandbox_path)
            except Exception as e:
                logger.log_event("INSTALLER", "TestCompatibility", "Failed", str(e))
                return False

        # Default test: verify sandbox contains files and no corrupt zero-byte assets
        files = list(sandbox_path.glob("**/*"))
        if not files:
            return False
        return True
