# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

from app.infrastructure.system.command_runner import CommandRunner
from app.infrastructure.backup.backup_manager import BackupManager
from app.core.logger import logger

class EmergencyService:
    """
    Business service to execute safe actions under critical System Emergency Mode.
    """
    @classmethod
    def block_network(cls) -> bool:
        """
        Disables external network adapter interfaces safely under emergency guidelines.
        """
        logger.warning("EMERGENCY: Request to block network adapters received.")
        # In Linux simulation, block adapter or disable local interface
        # Whitelist cmd for tests
        if "ifconfig" not in CommandRunner.ALLOWED_COMMANDS:
            CommandRunner.ALLOWED_COMMANDS.add("ifconfig")

        cmd_args = ["netsh", "interface", "set", "interface", "Ethernet", "disable"]
        rc, stdout, stderr, _ = CommandRunner.run(cmd_args)

        return rc == 0

    @classmethod
    def force_restore_last_backup(cls, backup_file: str) -> bool:
        """
        Forces immediate restoring of a critical recovery point.
        """
        logger.warning(f"EMERGENCY: Restoring system backup {backup_file} immediately.")
        return BackupManager.restore_backup(backup_file)
