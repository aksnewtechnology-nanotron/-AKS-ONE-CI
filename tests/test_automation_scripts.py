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
from app.modules.automation.automation_engine import AutomationEngine
from app.modules.scripts.script_manager import ScriptManager


def test_automation_engine_unconfirmed():
    engine = AutomationEngine()
    tasks = engine.get_predefined_tasks()
    assert len(tasks) > 0
    res = engine.execute_task(tasks[0]["id"], confirm=False)
    assert res["status"] == "Confirmation requise"


def test_automation_engine_confirmed():
    engine = AutomationEngine()
    tasks = engine.get_predefined_tasks()
    res = engine.execute_task(tasks[0]["id"], confirm=True)
    assert res["status"] in ["Succès", "Avertissement / Échec partiel"]
    assert len(engine.get_history()) > 0


def test_script_manager_crud_execute():
    sm = ScriptManager()

    # 1. Create script
    res_create = sm.create_or_update_script(
        script_id="test_hello",
        title="Test Hello Script",
        category="Maintenance",
        target_os="Tous",
        script_type="python",
        content="print('Hello AKS Ultimate Box')"
    )
    assert res_create["status"] == "Succès"

    # 2. Verify content
    content = sm.get_script_content("test_hello")
    assert "Hello AKS Ultimate Box" in content

    # 3. Unconfirmed execution
    res_exec_unconf = sm.execute_script("test_hello", confirm=False)
    assert res_exec_unconf["status"] == "Confirmation requise"

    # 4. Confirmed execution
    res_exec = sm.execute_script("test_hello", confirm=True)
    assert res_exec["status"] == "Succès"
    assert "Hello AKS Ultimate Box" in res_exec["stdout"]

    # 5. Delete script
    res_del = sm.delete_script("test_hello")
    assert res_del["status"] == "Succès"
    assert sm.get_script_content("test_hello") == ""
