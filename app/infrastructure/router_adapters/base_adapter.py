# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

from abc import ABC, abstractmethod
from typing import Dict, Any, List

class RouterAdapter(ABC):
    """
    Abstract interface for router / modem manufacturer APIs.
    """
    def __init__(self, ip_address: str):
        self.ip_address = ip_address

    @abstractmethod
    def authenticate(self, username: str, password: str) -> bool:
        """Connects and authenticates with the router."""
        pass

    @abstractmethod
    def get_info(self) -> Dict[str, Any]:
        """Gathers hardware version, software model and generic box specifications."""
        pass

    @abstractmethod
    def get_connected_devices(self) -> List[Dict[str, Any]]:
        """Lists connected devices (IP, MAC, hostname, signal, connection type)."""
        pass

    @abstractmethod
    def reboot(self) -> bool:
        """Triggers system reboot if supported by the router API."""
        pass
