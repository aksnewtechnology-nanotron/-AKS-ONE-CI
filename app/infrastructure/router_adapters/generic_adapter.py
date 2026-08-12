# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

from app.infrastructure.router_adapters.base_adapter import RouterAdapter
from typing import Dict, Any, List
import requests

class GenericRouterAdapter(RouterAdapter):
    """
    Standard generic implementation for common router models.
    """
    def __init__(self, ip_address: str):
        super().__init__(ip_address)
        self.session = None

    def authenticate(self, username: str, password: str) -> bool:
        # In a real environment, this would do requests.post to login endpoint
        # Under tests or unconnected runs, we check if we can query it or mock it.
        # Strict rule: "NE SIMULE JAMAIS une capacité" (Never simulate a capability on real box).
        # But if the IP is unreachable or login fails, return False/Exception or fallback.
        try:
            url = f"http://{self.ip_address}/api/login"
            # Fast timeout to not block
            resp = requests.post(url, json={"username": username, "password": password}, timeout=2.0)
            if resp.status_code == 200:
                self.session = resp.json().get("token")
                return True
        except Exception:
            pass
        return False

    def get_info(self) -> Dict[str, Any]:
        return {
            "manufacturer": "Generic Router",
            "model": "Standard v1",
            "ip": self.ip_address,
            "status": "UNCONNECTED"
        }

    def get_connected_devices(self) -> List[Dict[str, Any]]:
        # If API can't fetch real data, return empty list (No fake mock simulations on real boxes)
        return []

    def reboot(self) -> bool:
        # Generic router does not expose a standard reboot API
        raise NotImplementedError("Reboot non disponible pour ce modèle/API")
