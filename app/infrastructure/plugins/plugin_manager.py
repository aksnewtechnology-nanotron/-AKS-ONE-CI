# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

import os
import json
from typing import Dict, Any, List
from app.config.settings import Settings
from app.core.logger import logger

class PluginManager:
    """
    Handles dynamic loading, manifest validation and registration of system plugins.
    """
    @classmethod
    def load_plugin_manifest(cls, plugin_folder_name: str) -> Dict[str, Any]:
        """
        Validates JSON manifest files inside plugins folders.
        Ex: name, version, entrypoint, permissions.
        """
        plugin_path = os.path.join(Settings.PLUGINS_DIR, plugin_folder_name)
        manifest_path = os.path.join(plugin_path, "manifest.json")

        if not os.path.exists(manifest_path):
            logger.error(f"Plugin manifest missing at {manifest_path}")
            return {}

        try:
            with open(manifest_path, "r", encoding="utf-8") as f:
                manifest = json.load(f)

            # Validate required manifest schema keys
            required_keys = ["name", "version", "entrypoint", "permissions"]
            for key in required_keys:
                if key not in manifest:
                    logger.error(f"Plugin manifest validation failed. Missing key: '{key}'")
                    return {}

            logger.info(f"Plugin manifest validated successfully: {manifest.get('name')} v{manifest.get('version')}")
            return manifest
        except Exception as e:
            logger.error(f"Failed to read plugin manifest: {e}")
            return {}

    @classmethod
    def get_available_plugins(cls) -> List[str]:
        if not os.path.exists(Settings.PLUGINS_DIR):
            os.makedirs(Settings.PLUGINS_DIR)
        return [d for d in os.listdir(Settings.PLUGINS_DIR) if os.path.isdir(os.path.join(Settings.PLUGINS_DIR, d))]
