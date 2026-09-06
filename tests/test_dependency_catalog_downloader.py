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
import pytest
from pathlib import Path
from app.modules.dependency_center.catalog import DependencyCatalog
from app.modules.dependency_center.downloader import DependencyDownloader


def test_dependency_catalog_multiplatform():
    cat = DependencyCatalog()
    comps = cat.get_components_for_platform()
    assert len(comps) > 0
    py_comp = cat.get_component_by_id("python_runtime")
    assert py_comp is not None
    assert "installed_version" in py_comp


def test_downloader_url_validation():
    dl = DependencyDownloader()

    # Valid HTTPS whitelisted URL
    val_ok = dl.validate_url("https://www.python.org/ftp/python/3.12.13/python.zip")
    assert val_ok["valid"] is True

    # HTTP URL rejection
    val_http = dl.validate_url("http://www.python.org/ftp/python/3.12.13/python.zip")
    assert val_http["valid"] is False
    assert "HTTPS" in val_http["reason"]

    # Unauthorized domain rejection
    val_unauth = dl.validate_url("https://malicious-site.com/payload.zip")
    assert val_unauth["valid"] is False
    assert "non autorisée" in val_unauth["reason"]


def test_downloader_sha256_verification():
    dl = DependencyDownloader()
    with tempfile.NamedTemporaryFile("wb", delete=False) as f:
        f.write(b"DEPENDENCY CONTENT TEST")
        fpath = Path(f.name)

    import hashlib
    correct_sha = hashlib.sha256(b"DEPENDENCY CONTENT TEST").hexdigest()

    assert dl.verify_sha256(fpath, correct_sha) is True
    assert dl.verify_sha256(fpath, "bad_hash_value") is False
