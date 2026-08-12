# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

import os
from typing import Dict, Any, List
from app.infrastructure.system.command_runner import CommandRunner
from app.core.logger import logger

class AndroidService:
    """
    Business service to manage interactions with Android devices using ADB and Fastboot commands.
    """
    @classmethod
    def check_tools_presence(cls) -> Dict[str, Any]:
        """
        Verifies if adb and fastboot binaries are installed and accessible.
        If missing, provides clear, user-friendly help text to resolve it.
        """
        adb_rc, _, _, _ = CommandRunner.run(["adb", "--version"], simulate_on_linux=False)
        fastboot_rc, _, _, _ = CommandRunner.run(["fastboot", "--version"], simulate_on_linux=False)

        adb_present = (adb_rc == 0)
        fastboot_present = (fastboot_rc == 0)

        help_text = ""
        if not adb_present or not fastboot_present:
            help_text = (
                "Certains outils Android (ADB ou Fastboot) sont manquants.\n\n"
                "Comment installer :\n"
                "1. Téléchargez les 'Platform Tools' officiels de Google Android.\n"
                "2. Extrayez les fichiers dans un dossier (ex: C:\\platform-tools).\n"
                "3. Ajoutez ce dossier à votre variable d'environnement PATH système.\n"
                "4. Redémarrez l'application pour appliquer les changements."
            )

        return {
            "adb_present": adb_present,
            "fastboot_present": fastboot_present,
            "help_instructions": help_text
        }

    @classmethod
    def list_devices(cls) -> List[Dict[str, str]]:
        """
        Lists active ADB devices.
        """
        devices = []
        rc, stdout, stderr, _ = CommandRunner.run(["adb", "devices"])
        if rc == 0:
            lines = stdout.strip().split("\n")
            # First line is "List of devices attached"
            for line in lines[1:]:
                if line.strip() and "\t" in line:
                    parts = line.split("\t")
                    devices.append({
                        "id": parts[0].strip(),
                        "status": parts[1].strip()
                    })
        return devices

    @classmethod
    def get_device_info(cls, device_id: str) -> Dict[str, str]:
        """
        Retrieves OS model and manufacturer details from device property.
        """
        info = {"id": device_id}

        # Get manufacturer
        rc1, stdout1, _, _ = CommandRunner.run(["adb", "-s", device_id, "shell", "getprop", "ro.product.manufacturer"])
        if rc1 == 0:
            info["manufacturer"] = stdout1.strip()

        # Get model
        rc2, stdout2, _, _ = CommandRunner.run(["adb", "-s", device_id, "shell", "getprop", "ro.product.model"])
        if rc2 == 0:
            info["model"] = stdout2.strip()

        return info
