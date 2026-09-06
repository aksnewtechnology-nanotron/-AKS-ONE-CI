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

import tempfile
import zipfile
import pytest
from pathlib import Path
from app.modules.dependency_center.rollback import RollbackEngine


def test_rollback_successful_activation():
    rb = RollbackEngine()

    # Create dummy package zip
    with tempfile.NamedTemporaryFile("wb", delete=False, suffix=".zip") as f:
        pkg_path = f.name
        with zipfile.ZipFile(pkg_path, "w") as zf:
            zf.writestr("python_executable", "BINARY DATA HERE")

    res = rb.activate_version(
        component_id="python_runtime",
        version_tag="version_A",
        package_path=pkg_path,
        test_func=lambda s: True
    )

    assert res["status"] == "Activation réussie"
    assert res["active_version"] == "version_A"
    assert (rb.active_dir / "python_executable").exists()


def test_rollback_failed_test_triggers_rollback():
    rb = RollbackEngine()

    # Create initial active version
    with tempfile.NamedTemporaryFile("wb", delete=False, suffix=".zip") as f:
        pkg_path_v1 = f.name
        with zipfile.ZipFile(pkg_path_v1, "w") as zf:
            zf.writestr("version.txt", "v1.0")

    rb.activate_version(
        component_id="python_runtime",
        version_tag="version_v1",
        package_path=pkg_path_v1,
        test_func=lambda s: True
    )

    # Now attempt version v2 that fails test
    with tempfile.NamedTemporaryFile("wb", delete=False, suffix=".zip") as f:
        pkg_path_v2 = f.name
        with zipfile.ZipFile(pkg_path_v2, "w") as zf:
            zf.writestr("version.txt", "v2.0_broken")

    res_v2 = rb.activate_version(
        component_id="python_runtime",
        version_tag="version_v2_broken",
        package_path=pkg_path_v2,
        test_func=lambda s: False  # Fail test
    )

    assert res_v2["status"] == "Échec du test de compatibilité"
    assert res_v2["rollback_triggered"] is True
    # Verify active version remains v1
    assert rb.get_active_version_info()["version_tag"] == "version_v1"
    with open(rb.active_dir / "version.txt", "r") as vf:
        assert vf.read() == "v1.0"
