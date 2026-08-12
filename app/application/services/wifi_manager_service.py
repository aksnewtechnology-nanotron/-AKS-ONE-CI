# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

from typing import Dict, Any, List
from app.infrastructure.router_adapters.generic_adapter import GenericRouterAdapter
from app.infrastructure.router_adapters.brand_adapters import TPLinkAdapter, HuaweiAdapter
from app.core.logger import logger

class WifiManagerService:
    """
    Main controller service that loads the correct router adapter based on manufacturer.
    """
    @classmethod
    def get_adapter(cls, manufacturer: str, ip_address: str):
        manufacturer_lower = manufacturer.lower()
        if "tp-link" in manufacturer_lower or "tplink" in manufacturer_lower:
            return TPLinkAdapter(ip_address)
        elif "huawei" in manufacturer_lower:
            return HuaweiAdapter(ip_address)
        else:
            return GenericRouterAdapter(ip_address)

    @classmethod
    def query_router(cls, manufacturer: str, ip_address: str, action: str, **kwargs) -> Dict[str, Any]:
        """
        Executes an action (info, devices, reboot) safely against a router IP.
        Handles unsupported operations cleanly with standard translation/error output.
        """
        adapter = cls.get_adapter(manufacturer, ip_address)

        try:
            if action == "info":
                return {"success": True, "data": adapter.get_info()}
            elif action == "devices":
                return {"success": True, "devices": adapter.get_connected_devices()}
            elif action == "reboot":
                success = adapter.reboot()
                return {"success": success, "message": "Rebooted successfully"}
            else:
                return {"success": False, "error": "Action inconnue"}
        except NotImplementedError as e:
            logger.info(f"Capability not supported for {manufacturer} at {ip_address}: {e}")
            return {"success": False, "error": "not_available", "message": str(e)}
        except Exception as e:
            logger.error(f"Error querying router: {e}")
            return {"success": False, "error": str(e)}
