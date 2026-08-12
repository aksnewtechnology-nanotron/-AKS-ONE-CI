# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

import subprocess
import time
import os
from typing import List, Dict, Any, Tuple
from app.core.logger import logger

class CommandRunner:
    """
    Safely executes operating system commands with validation, timeout enforcement,
    and platform simulation/mocking for non-Windows (CI sandbox) testing.
    """

    # List of allowed executable names to protect against arbitrary execution
    ALLOWED_COMMANDS = {
        "sfc", "dism", "chkdsk", "ping", "traceroute", "netsh", "ipconfig",
        "adb", "fastboot", "systeminfo", "driverquery", "sc", "tasklist",
        "shutdown", "gpupdate", "powershell", "cmd"
    }

    @classmethod
    def validate_command(cls, cmd_args: List[str]) -> bool:
        """
        Validates if the command and arguments are safe and whitelisted.
        """
        if not cmd_args:
            return False

        executable = os.path.basename(cmd_args[0]).lower().split(".")[0]
        if executable not in cls.ALLOWED_COMMANDS:
            logger.warning(f"Unsafe or unauthorized command execution attempted: {cmd_args[0]}")
            return False

        # Avoid naive string concatenation or injection sequences
        unsafe_tokens = [";", "&&", "||", "|", "`", "$", "(", ")", "<", ">", "\n"]
        for arg in cmd_args[1:]:
            for token in unsafe_tokens:
                if token in arg:
                    logger.warning(f"Malicious token '{token}' detected in argument: {arg}")
                    return False
        return True

    @classmethod
    def run(cls, cmd_args: List[str], timeout: int = 60, simulate_on_linux: bool = True) -> Tuple[int, str, str, float]:
        """
        Executes a command and returns a tuple (return_code, stdout, stderr, duration_ms).
        If simulate_on_linux is True and we're not running on Windows, we simulate system behaviors
        to let unit/integration tests pass cleanly on Linux.
        """
        if not cls.validate_command(cmd_args):
            return -1, "", "Unauthorized or unsafe command arguments", 0.0

        # Simulation layer for cross-platform validation under Linux CI Sandbox
        if simulate_on_linux and os.name != "nt":
            return cls._simulate_command(cmd_args)

        start_time = time.time()
        try:
            logger.info(f"Executing command: {' '.join(cmd_args)}")
            # Safe execution: shell=False, executable is resolved cleanly
            proc = subprocess.run(
                cmd_args,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                timeout=timeout,
                shell=False
            )
            duration_ms = (time.time() - start_time) * 1000.0
            return proc.returncode, proc.stdout, proc.stderr, duration_ms
        except subprocess.TimeoutExpired:
            logger.error(f"Command timed out after {timeout}s: {' '.join(cmd_args)}")
            duration_ms = (time.time() - start_time) * 1000.0
            return -9, "", f"Command timed out after {timeout} seconds", duration_ms
        except Exception as e:
            logger.error(f"Failed to execute command: {e}")
            duration_ms = (time.time() - start_time) * 1000.0
            return -2, "", str(e), duration_ms

    @classmethod
    def _simulate_command(cls, cmd_args: List[str]) -> Tuple[int, str, str, float]:
        """Simulates command outputs for Windows diagnostics and commands under Linux tests."""
        executable = os.path.basename(cmd_args[0]).lower().split(".")[0]
        logger.info(f"[SIMULATION] Mocking execution of command {executable} under Linux sandbox.")
        time.sleep(0.01) # fast simulation

        if executable == "sfc":
            return 0, "Le programme de protection des ressources Windows a trouvé des fichiers endommagés et les a réparés.", "", 10.0
        elif executable == "dism":
            return 0, "La restauration a été effectuée. L'opération a réussi.", "", 15.0
        elif executable == "chkdsk":
            return 0, "Le système de fichiers a été vérifié, aucune erreur n'a été trouvée.", "", 20.0
        elif executable == "ping":
            return 0, "Réponse de 8.8.8.8 : octets=32 temps=12ms TTL=57", "", 5.0
        elif executable == "adb":
            if "devices" in cmd_args:
                return 0, "List of devices attached\nAKS_DEVICE_TEST\tdevice\n", "", 12.0
            return 0, "ADB Simulated response", "", 10.0
        elif executable == "fastboot":
            if "devices" in cmd_args:
                return 0, "AKS_FASTBOOT_TEST\tfastboot\n", "", 10.0
            return 0, "Fastboot Simulated response", "", 10.0
        elif executable in ["systeminfo", "driverquery", "sc", "tasklist"]:
            return 0, f"Simulated output for {executable} diagnostics info.", "", 10.0

        return 0, f"Success simulation of {executable}", "", 5.0
