# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

import os
from app.domain.enums.security_level import SecurityLevel
from app.infrastructure.database.connection import DatabaseConnection
from app.core.logger import logger

class SecurityPolicy:
    """
    Manages user privileges and security levels.
    """
    @classmethod
    def check_permission(cls, user_role: str, security_level: SecurityLevel) -> bool:
        """
        Validates if a user with a certain role has permission for a specific security level.
        Roles: 'ADMIN', 'TECHNICIAN', 'GUEST'
        """
        # ADMIN can do everything
        if user_role == "ADMIN":
            return True

        # TECHNICIAN cannot perform CRITICAL operations without elevation
        if user_role == "TECHNICIAN":
            if security_level == SecurityLevel.CRITICAL:
                return False
            return True

        # GUEST can only perform READ_ONLY operations
        if user_role == "GUEST" or not user_role:
            return security_level == SecurityLevel.READ_ONLY

        return False

    @classmethod
    def is_admin(cls) -> bool:
        """
        Helper method to check if the current process is running with Administrator privileges (Windows)
        or Root privileges (Linux).
        """
        try:
            import ctypes
            # Windows Admin Check
            if os.name == "nt":
                return ctypes.windll.shell32.IsUserAnAdmin() != 0
            else:
                # Linux Root Check
                return os.getuid() == 0
        except Exception as e:
            logger.warning(f"Failed to check admin privileges: {e}")
            return False

    @classmethod
    def audit_action(cls, username: str, module: str, action: str, result: str, return_code: int = 0, duration_ms: int = 0):
        """
        Audits user actions directly to the SQL database.
        """
        try:
            conn = DatabaseConnection.get_connection()
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO logs (username, module, action, result, return_code, duration_ms)
                VALUES (?, ?, ?, ?, ?, ?);
                """,
                (username, module, action, result, return_code, duration_ms)
            )
            conn.commit()
            logger.info(f"Audit log added: {username} performed {action} in {module} ({result})")
        except Exception as e:
            logger.error(f"Failed to write audit log to database: {e}")
