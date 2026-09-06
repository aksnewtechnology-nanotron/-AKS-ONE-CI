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
A.K.S ULTIMATE BOX Logger.
Provides structured technical log records containing date, time, module,
operation, result, error, version, and platform metadata.
"""

import datetime
import logging
import platform
import sys
from pathlib import Path
from app.core.configuration import config


class AKSLogger:
    def __init__(self, name: str = "AKS"):
        self.name = name
        self.log_file = config.logs_dir / "aks_ultimate_box.log"
        self._setup_logger()

    def _setup_logger(self):
        self.logger = logging.getLogger(self.name)
        self.logger.setLevel(logging.INFO)

        # Prevent multiple duplicate handlers
        if not self.logger.handlers:
            handler = logging.FileHandler(self.log_file, encoding="utf-8")
            formatter = logging.Formatter(
                "[%(asctime)s] [%(levelname)s] [%(name)s] %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S"
            )
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)

            # Stream handler for stdout
            stream_handler = logging.StreamHandler(sys.stdout)
            stream_handler.setFormatter(formatter)
            self.logger.addHandler(stream_handler)

    def log_event(
        self,
        module: str,
        operation: str,
        result: str,
        error: str = None,
        level: str = "INFO"
    ) -> None:
        """
        Record a structured technical event log entry.
        Format requirement: date, time, module, operation, result, error, version, platform.
        """
        app_version = config.get("version", "1.0.0")
        os_platform = f"{platform.system()} {platform.machine()}"

        log_msg = (
            f"[{module.upper()}] | Operation: {operation} | Result: {result} | "
            f"Error: {error if error else 'None'} | Version: {app_version} | Platform: {os_platform}"
        )

        if level.upper() == "ERROR" or error:
            self.logger.error(log_msg)
        elif level.upper() == "WARNING":
            self.logger.warning(log_msg)
        else:
            self.logger.info(log_msg)

    def get_logs(self, max_lines: int = 200) -> str:
        """Read recent log entries for UI log viewer."""
        if not self.log_file.exists():
            return "Aucun journal disponible."
        try:
            with open(self.log_file, "r", encoding="utf-8") as f:
                lines = f.readlines()
                return "".join(lines[-max_lines:])
        except Exception as e:
            return f"Erreur lors de la lecture des journaux : {e}"


# Global default logger instance
logger = AKSLogger()
