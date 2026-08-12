# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

import sqlite3
import hashlib
from app.infrastructure.database.connection import DatabaseConnection
from app.config.settings import Settings
from app.core.logger import logger

# MIGRATIONS - 17 tables required as per Cahier des Charges:
# 1. users
# 2. clients
# 3. devices
# 4. interventions
# 5. diagnostics
# 6. reports
# 7. commands
# 8. scripts
# 9. applications
# 10. inventory
# 11. logs
# 12. settings
# 13. backups
# 14. plugins
# 15. automations
# 16. wifi_routers
# 17. wifi_devices

MIGRATIONS = [
    # Schema creation
    """
    CREATE TABLE IF NOT EXISTS schema_version (
        version INTEGER PRIMARY KEY
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        role TEXT NOT NULL,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS clients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        phone TEXT,
        email TEXT,
        company TEXT,
        notes TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS devices (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        client_id INTEGER,
        device_type TEXT NOT NULL,
        brand TEXT,
        model TEXT,
        serial_number TEXT,
        os TEXT,
        cpu TEXT,
        ram TEXT,
        storage TEXT,
        notes TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (client_id) REFERENCES clients(id) ON DELETE CASCADE
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS interventions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        reference TEXT UNIQUE NOT NULL,
        client_id INTEGER,
        device_id INTEGER,
        issue_description TEXT,
        diagnostic TEXT,
        work_done TEXT,
        parts_replaced TEXT,
        cost REAL,
        status TEXT,
        technician TEXT,
        warranty_period INTEGER,
        notes TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (client_id) REFERENCES clients(id) ON DELETE CASCADE,
        FOREIGN KEY (device_id) REFERENCES devices(id) ON DELETE CASCADE
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS diagnostics (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        device_id INTEGER,
        user_id INTEGER,
        category TEXT,
        metrics JSON,
        status TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (device_id) REFERENCES devices(id) ON DELETE CASCADE,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS reports (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        intervention_id INTEGER,
        report_type TEXT,
        filepath TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (intervention_id) REFERENCES interventions(id) ON DELETE CASCADE
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS commands (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL,
        cmd_string TEXT NOT NULL,
        category TEXT,
        risk_level TEXT,
        description TEXT
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS scripts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL,
        script_type TEXT NOT NULL,
        content TEXT NOT NULL,
        description TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS applications (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        app_name TEXT NOT NULL,
        package_name TEXT UNIQUE NOT NULL,
        is_bloatware INTEGER DEFAULT 0,
        description TEXT
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS inventory (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item_name TEXT NOT NULL,
        sku TEXT UNIQUE,
        quantity INTEGER DEFAULT 0,
        price REAL,
        supplier TEXT,
        alert_threshold INTEGER DEFAULT 5
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        module TEXT NOT NULL,
        action TEXT NOT NULL,
        result TEXT,
        return_code INTEGER,
        duration_ms INTEGER,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS settings (
        key TEXT PRIMARY KEY,
        value TEXT
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS backups (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        filename TEXT NOT NULL,
        filepath TEXT NOT NULL,
        size_bytes INTEGER,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS plugins (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL,
        version TEXT NOT NULL,
        entrypoint TEXT NOT NULL,
        is_active INTEGER DEFAULT 1,
        permissions JSON
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS automations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL,
        sequence JSON NOT NULL,
        is_enabled INTEGER DEFAULT 1
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS wifi_routers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ip_address TEXT UNIQUE NOT NULL,
        manufacturer TEXT,
        model TEXT,
        username_encrypted BLOB,
        password_encrypted BLOB,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS wifi_devices (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        router_id INTEGER,
        mac_address TEXT UNIQUE NOT NULL,
        ip_address TEXT,
        hostname TEXT,
        connection_type TEXT,
        signal_strength INTEGER,
        status TEXT,
        updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (router_id) REFERENCES wifi_routers(id) ON DELETE CASCADE
    );
    """
]

def hash_password(password: str) -> str:
    """Securely hash a password using SHA-256 and salt."""
    salted = password + Settings.PASSWORD_SALT
    return hashlib.sha256(salted.encode("utf-8")).hexdigest()

def apply_migrations(db_path=None):
    conn = DatabaseConnection.get_connection(db_path)
    cursor = conn.cursor()

    # Step 1: Ensure the migrations table exists
    cursor.execute(MIGRATIONS[0])
    conn.commit()

    # Get current schema version
    cursor.execute("SELECT version FROM schema_version;")
    row = cursor.fetchone()
    current_version = row[0] if row else 0

    logger.info(f"Database schema version is at level: {current_version}")

    # Step 2: Apply pending migrations
    for i in range(1, len(MIGRATIONS)):
        target_version = i
        if target_version > current_version:
            sql_stmt = MIGRATIONS[i]
            logger.info(f"Applying database migration version {target_version}")
            try:
                cursor.execute(sql_stmt)
                conn.commit()
            except sqlite3.OperationalError as e:
                # If some table is already there from older runs
                logger.warning(f"Migration version {target_version} encountered warning: {e}")

            # Update version count
            cursor.execute("DELETE FROM schema_version;")
            cursor.execute("INSERT INTO schema_version (version) VALUES (?);", (target_version,))
            conn.commit()
            current_version = target_version

    # Step 3: Insert default Admin user if 'users' table is empty
    cursor.execute("SELECT COUNT(*) FROM users;")
    count = cursor.fetchone()[0]
    if count == 0:
        admin_pass_hash = hash_password("admin123")
        cursor.execute(
            "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?);",
            ("admin", admin_pass_hash, "ADMIN")
        )
        conn.commit()
        logger.info("Created default administrator account 'admin'")

    logger.info("Database schema migrations successfully completed.")
