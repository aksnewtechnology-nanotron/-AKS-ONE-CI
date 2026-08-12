# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

from PySide6.QtCore import QThread, Signal
from typing import Callable, Any

class WorkerThread(QThread):
    """
    General worker thread for executing long running background processes
    without blocking the PySide6 UI thread.
    """
    finished = Signal(object) # emits (success, result_data_or_error_msg)

    def __init__(self, task_callable: Callable[[], Any], *args, **kwargs):
        super().__init__()
        self.task_callable = task_callable
        self.args = args
        self.kwargs = kwargs

    def run(self):
        try:
            res = self.task_callable(*self.args, **self.kwargs)
            self.finished.emit((True, res))
        except Exception as e:
            self.finished.emit((False, str(e)))
