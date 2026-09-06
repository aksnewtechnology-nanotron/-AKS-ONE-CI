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

from pathlib import Path
from app.core.platform import PlatformDetector


def test_platform_os():
    os_name = PlatformDetector.get_os()
    assert os_name in ["windows", "darwin", "linux"]


def test_platform_architecture():
    arch = PlatformDetector.get_architecture()
    assert arch in ["x86_64", "arm64", "i386", "aarch64", "x86"]


def test_python_runtime():
    runtime = PlatformDetector.get_python_runtime()
    assert "version" in runtime
    assert "executable" in runtime
    assert "architecture" in runtime


def test_permissions():
    perms = PlatformDetector.get_permissions()
    assert "is_admin" in perms
    assert perms["level"] in ["Administrator/Root", "User"]


def test_network_status():
    net = PlatformDetector.get_network_status()
    assert "is_connected" in net
    assert net["mode"] in ["ONLINE", "OFFLINE"]


def test_portable_mode(tmp_path):
    assert PlatformDetector.is_portable_mode(tmp_path) is False
    (tmp_path / "data").mkdir()
    assert PlatformDetector.is_portable_mode(tmp_path) is True
