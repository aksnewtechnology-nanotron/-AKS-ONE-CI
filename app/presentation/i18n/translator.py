# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

import os
import json
from app.config.settings import Settings
from app.core.logger import logger

class Translator:
    """
    Manages translation loads and translations lookups.
    """
    _translations = {}
    _current_lang = "fr"

    @classmethod
    def load_translations(cls, lang=None):
        if lang is None:
            lang = cls._current_lang

        cls._current_lang = lang
        file_path = os.path.join(Settings.TRANSLATIONS_DIR, f"{lang}.json")

        # Ensure directories
        if not os.path.exists(Settings.TRANSLATIONS_DIR):
            os.makedirs(Settings.TRANSLATIONS_DIR)

        if not os.path.exists(file_path):
            logger.warning(f"Translation file not found: {file_path}. Creating fallback.")
            # Create a basic fallback json if it's missing
            fallback = {"app_name": Settings.APP_NAME, "motto": Settings.MOTTO}
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(fallback, f, indent=4)

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                cls._translations = json.load(f)
            logger.info(f"Loaded translations for language '{lang}' successfully.")
        except Exception as e:
            logger.error(f"Failed to load translations for '{lang}': {e}")
            cls._translations = {}

    @classmethod
    def translate(cls, key: str, default: str = None) -> str:
        """
        Translates a given translation key. Returns fallback/default if not found.
        """
        if not cls._translations:
            cls.load_translations()
        return cls._translations.get(key, default if default is not None else key)

    @classmethod
    def set_language(cls, lang: str):
        """
        Sets and reloads the current language translations dynamically.
        """
        if lang in ["fr", "en"]:
            cls.load_translations(lang)
        else:
            logger.warning(f"Unsupported language requested: {lang}")

    @classmethod
    def get_current_language(cls) -> str:
        return cls._current_lang

# Shorthand alias function
_ = Translator.translate
