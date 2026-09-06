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
A.K.S ULTIMATE BOX Configuration Management.
Provides dynamic relative path calculation for portable mode execution,
offline configuration flags, and persistent application settings.
"""

import json
import os
import sys
from pathlib import Path
from typing import Any, Dict


class Configuration:
    def __init__(self, base_dir: Path = None):
        if base_dir is None:
            # Determine portable root relative to executable or script
            if getattr(sys, "frozen", False):
                self.base_dir = Path(sys.executable).resolve().parent
            else:
                self.base_dir = Path(__file__).resolve().parent.parent.parent
        else:
            self.base_dir = Path(base_dir).resolve()

        # Dynamic portable directories
        self.config_dir = self.base_dir / "config"
        self.data_dir = self.base_dir / "data"
        self.logs_dir = self.base_dir / "logs"
        self.cache_dir = self.base_dir / "cache"
        self.runtimes_dir = self.base_dir / "app" / "runtimes"
        self.scripts_dir = self.base_dir / "scripts"

        # Ensure directories exist
        for d in [
            self.config_dir,
            self.data_dir,
            self.logs_dir,
            self.cache_dir,
            self.runtimes_dir,
            self.scripts_dir,
        ]:
            d.mkdir(parents=True, exist_ok=True)

        self.config_file = self.config_dir / "settings.json"
        self.settings: Dict[str, Any] = self._get_default_settings()
        self.load()

    def _get_default_settings(self) -> Dict[str, Any]:
        return {
            "app_name": "A.K.S ULTIMATE BOX",
            "version": "1.0.0",
            "language": "fr",
            "theme": "dark_tech",
            "notifications_enabled": True,
            "offline_mode_preference": False,
            "log_level": "INFO",
            "download_policy": "manual",  # manual confirmation required
            "update_policy": "manual",
            "download_whitelist": [
                "python.org",
                "www.python.org",
                "microsoft.com",
                "www.microsoft.com",
                "github.com",
                "raw.githubusercontent.com",
            ],
            "dependency_center": {
                "verify_sha256": True,
                "verify_https": True,
                "auto_rollback_on_failure": True,
            },
        }

    def load(self) -> None:
        if self.config_file.exists():
            try:
                with open(self.config_file, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                    self.settings.update(loaded)
            except Exception as e:
                print(f"[Configuration Error] Failed to load config: {e}")

    def save(self) -> None:
        try:
            with open(self.config_file, "w", encoding="utf-8") as f:
                json.dump(self.settings, f, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"[Configuration Error] Failed to save config: {e}")

    def get(self, key: str, default: Any = None) -> Any:
        return self.settings.get(key, default)

    def set(self, key: str, value: Any) -> None:
        self.settings[key] = value
        self.save()


# Global singleton instance for easy import
config = Configuration()
