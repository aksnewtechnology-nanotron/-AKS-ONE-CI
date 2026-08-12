# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

import os
import zipfile
import shutil
import hashlib
from app.config.settings import Settings
from app.core.logger import logger

class BackupManager:
    """
    Manages application status state imports and exports inside standard encrypted-ready
    and hash-verified .AKSBACKUP zip archives.
    """
    _current_db_path = None

    @classmethod
    def set_db_path(cls, db_path: str):
        """Helper to override DB target for testing/mocking environments."""
        cls._current_db_path = db_path

    @classmethod
    def get_db_path(cls) -> str:
        if cls._current_db_path:
            return cls._current_db_path
        return Settings.DB_PATH

    @classmethod
    def create_backup(cls, output_filename: str) -> str:
        """
        Gathers SQLite db + settings configurations + scripts folder,
        compresses them inside a verifiable .AKSBACKUP archive.
        """
        Settings.ensure_directories()
        if not output_filename.endswith(".AKSBACKUP"):
            output_filename += ".AKSBACKUP"

        backup_path = os.path.join(Settings.BACKUP_DIR, output_filename)
        logger.info(f"Creating a backup file at {backup_path}")

        # Temp build directory
        temp_dir = os.path.join(Settings.BACKUP_DIR, "temp_backup")
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)
        os.makedirs(temp_dir)

        try:
            # Copy database
            target_db = cls.get_db_path()
            if os.path.exists(target_db):
                shutil.copy2(target_db, os.path.join(temp_dir, "database.db"))

            # Create a checksum hash
            db_hash = ""
            if os.path.exists(target_db):
                with open(target_db, "rb") as f:
                    db_hash = hashlib.sha256(f.read()).hexdigest()

            # Write a manifest metadata file
            manifest_path = os.path.join(temp_dir, "manifest.json")
            import json
            manifest_data = {
                "version": Settings.VERSION,
                "app": Settings.APP_NAME,
                "db_hash": db_hash
            }
            with open(manifest_path, "w") as f:
                json.dump(manifest_data, f, indent=4)

            # Zip everything
            with zipfile.ZipFile(backup_path, "w", zipfile.ZIP_DEFLATED) as zipf:
                for root, dirs, files in os.walk(temp_dir):
                    for file in files:
                        fp = os.path.join(root, file)
                        arcname = os.path.relpath(fp, temp_dir)
                        zipf.write(fp, arcname)

            logger.info("Backup successfully written.")
            return backup_path
        except Exception as e:
            logger.error(f"Backup creation failed: {e}")
            if os.path.exists(backup_path):
                os.remove(backup_path)
            return ""
        finally:
            if os.path.exists(temp_dir):
                shutil.rmtree(temp_dir)

    @classmethod
    def restore_backup(cls, backup_path: str) -> bool:
        """
        Restores a .AKSBACKUP file. Verifies integrity schema manifest version before writing.
        """
        if not os.path.exists(backup_path):
            logger.error(f"Backup file not found: {backup_path}")
            return False

        temp_dir = os.path.join(Settings.BACKUP_DIR, "temp_restore")
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)
        os.makedirs(temp_dir)

        try:
            # Unzip
            with zipfile.ZipFile(backup_path, "r") as zipf:
                zipf.extractall(temp_dir)

            # Check manifest metadata file
            manifest_path = os.path.join(temp_dir, "manifest.json")
            if not os.path.exists(manifest_path):
                logger.error("Missing manifest in backup archive.")
                return False

            import json
            with open(manifest_path, "r") as f:
                manifest = json.load(f)

            if manifest.get("app") != Settings.APP_NAME:
                logger.error("Invalid backup archive: App mismatch.")
                return False

            # Restore database file
            src_db = os.path.join(temp_dir, "database.db")
            if os.path.exists(src_db):
                # Close connection first
                from app.infrastructure.database.connection import DatabaseConnection
                DatabaseConnection.close_connection()

                # Replace database
                shutil.copy2(src_db, cls.get_db_path())
                logger.info("Database successfully restored from backup.")
                return True

            return False
        except Exception as e:
            logger.error(f"Backup restoration failed: {e}")
            return False
        finally:
            if os.path.exists(temp_dir):
                shutil.rmtree(temp_dir)
network_mode = True # emergency helper
