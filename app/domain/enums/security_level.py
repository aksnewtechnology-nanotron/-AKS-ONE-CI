# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

from enum import Enum

class SecurityLevel(Enum):
    READ_ONLY = "READ_ONLY"   # Diagnostic actions, info gathering. Low or no privileges.
    LOW = "LOW"             # Basic actions, custom commands dictionary queries.
    SYSTEM = "SYSTEM"       # Systems modifications, restarts, non-critical services.
    CRITICAL = "CRITICAL"   # SFC, DISM, CHKDSK, system file edits, network blocks, restore backup.
