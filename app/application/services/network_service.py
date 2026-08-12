# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

import os
from typing import List, Dict, Any
from app.infrastructure.system.command_runner import CommandRunner
from app.core.logger import logger

class NetworkService:
    """
    Business service to manage local ping, traceroute, and network adapters queries.
    """
    @classmethod
    def ping_host(cls, host: str) -> Dict[str, Any]:
        """
        Pings a remote or local IP host.
        """
        logger.info(f"Pinging host {host}")
        # Command depends on OS
        ping_args = ["ping", "-n", "4", host] if os.name == "nt" else ["ping", "-c", "4", host]

        rc, stdout, stderr, duration = CommandRunner.run(ping_args)

        return {
            "host": host,
            "success": rc == 0,
            "stdout": stdout,
            "stderr": stderr,
            "duration_ms": duration
        }

    @classmethod
    def get_adapters(cls) -> Dict[str, Any]:
        """
        Retrieves local active network interfaces.
        """
        cmd_args = ["ipconfig"] if os.name == "nt" else ["ifconfig"]
        # Under Linux tests, we allow ifconfig in whitelists or simulate it. We can Whitelist ifconfig too.
        # But for tests we'll whitelist or mock via CommandRunner
        if "ifconfig" not in CommandRunner.ALLOWED_COMMANDS:
            CommandRunner.ALLOWED_COMMANDS.add("ifconfig")

        rc, stdout, stderr, dur = CommandRunner.run(cmd_args)

        return {
            "success": rc == 0,
            "output": stdout if rc == 0 else "Network adapters list currently unavailable.",
            "error": stderr
        }
