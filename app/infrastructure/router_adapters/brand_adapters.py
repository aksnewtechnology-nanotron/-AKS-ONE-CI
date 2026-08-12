# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

from app.infrastructure.router_adapters.base_adapter import RouterAdapter
from typing import Dict, Any, List

class TPLinkAdapter(RouterAdapter):
    """
    Adapter for TP-Link router APIs.
    """
    def authenticate(self, username: str, password: str) -> bool:
        # Connect to TP-Link CGI endpoint
        return False

    def get_info(self) -> Dict[str, Any]:
        return {
            "manufacturer": "TP-Link",
            "model": "Archer AX50",
            "ip": self.ip_address,
            "status": "UNCONNECTED"
        }

    def get_connected_devices(self) -> List[Dict[str, Any]]:
        return []

    def reboot(self) -> bool:
        raise NotImplementedError("Reboot non disponible pour ce modèle/API")

class HuaweiAdapter(RouterAdapter):
    """
    Adapter for Huawei router APIs (hilink).
    """
    def authenticate(self, username: str, password: str) -> bool:
        return False

    def get_info(self) -> Dict[str, Any]:
        return {
            "manufacturer": "Huawei",
            "model": "B535-232",
            "ip": self.ip_address,
            "status": "UNCONNECTED"
        }

    def get_connected_devices(self) -> List[Dict[str, Any]]:
        return []

    def reboot(self) -> bool:
        raise NotImplementedError("Reboot non disponible pour ce modèle/API")
