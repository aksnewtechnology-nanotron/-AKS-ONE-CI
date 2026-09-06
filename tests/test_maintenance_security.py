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
from app.modules.maintenance.maintenance_service import MaintenanceService
from app.modules.security.security_service import SecurityService


def test_maintenance_unconfirmed_cleanup():
    maint = MaintenanceService()
    res = maint.clean_aks_cache(confirm=False)
    assert res["status"] == "Confirmation requise"

    res_temp = maint.clean_temp_files(confirm=False)
    assert res_temp["status"] == "Confirmation requise"


def test_maintenance_confirmed_cleanup():
    maint = MaintenanceService()
    res = maint.clean_aks_cache(confirm=True)
    assert res["status"] == "Succès"


def test_security_audit():
    sec = SecurityService()
    audit = sec.run_security_audit()
    assert "permissions" in audit
    assert "overall_status" in audit
    assert audit["download_policy_secure"] is True


def test_security_hash_verification():
    sec = SecurityService()
    with tempfile.NamedTemporaryFile("wb", delete=False) as f:
        f.write(b"AKS ULTIMATE BOX SECURITY TEST DATA")
        fpath = f.name

    # SHA256 of "AKS ULTIMATE BOX SECURITY TEST DATA"
    # b"AKS ULTIMATE BOX SECURITY TEST DATA"
    import hashlib
    expected_hash = hashlib.sha256(b"AKS ULTIMATE BOX SECURITY TEST DATA").hexdigest()

    calc_hash = sec.calculate_file_sha256(fpath)
    assert calc_hash == expected_hash
    assert sec.verify_file_integrity(fpath, expected_hash) is True
    assert sec.verify_file_integrity(fpath, "wrong_hash") is False
