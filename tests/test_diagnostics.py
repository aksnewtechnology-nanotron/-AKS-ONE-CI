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

import pytest
from app.modules.system.system_diagnostic import SystemDiagnostic
from app.modules.hardware.hardware_diagnostic import HardwareDiagnostic
from app.modules.network.network_diagnostic import NetworkDiagnostic


def test_system_diagnostic():
    diag = SystemDiagnostic()
    res = diag.run_diagnostic()
    assert "os" in res
    assert "architecture" in res
    assert "memory_total_gb" in res
    assert res["memory_total_gb"] > 0


def test_hardware_diagnostic():
    hw = HardwareDiagnostic()
    res = hw.run_diagnostic()
    assert "cpu_info" in res
    assert "ram_info" in res
    assert "disk_info" in res
    assert isinstance(res["disk_info"], list)


def test_network_diagnostic():
    net = NetworkDiagnostic()
    res = net.run_diagnostic()
    assert "hostname" in res
    assert "interfaces" in res
    assert "connectivity_status" in res
