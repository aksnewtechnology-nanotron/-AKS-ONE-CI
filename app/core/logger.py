# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

import os
import logging
from logging.handlers import RotatingFileHandler
from app.config.settings import Settings

class SecretFilter(logging.Filter):
    """
    A filter that scrubs passwords, tokens, and keys from being logged.
    """
    def __init__(self, patterns=None):
        super().__init__()
        self.patterns = patterns or ["password", "token", "secret", "key", "pass", "auth"]

    def filter(self, record):
        if isinstance(record.msg, str):
            msg_lower = record.msg.lower()
            for pattern in self.patterns:
                if pattern in msg_lower:
                    # Scrub potential secret in log message
                    record.msg = f"[SCRUBBED] Log message contained reference to sensitive keyword '{pattern}'"
                    break
        return True

def setup_logger():
    Settings.ensure_directories()
    log_file_path = os.path.join(Settings.LOG_DIR, "app.log")

    logger = logging.getLogger("AKSUltimateBox")
    logger.setLevel(logging.DEBUG)

    # Clear existing handlers to prevent duplicates
    if logger.handlers:
        logger.handlers.clear()

    # Formatter
    formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] [%(filename)s:%(lineno)d] - %(message)s"
    )

    # Console Handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)
    console_handler.addFilter(SecretFilter())

    # Rotating File Handler (10MB max per file, keep 5 backups)
    file_handler = RotatingFileHandler(
        log_file_path, maxBytes=10*1024*1024, backupCount=5, encoding="utf-8"
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)
    file_handler.addFilter(SecretFilter())

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger

# Global logger instance
logger = setup_logger()
