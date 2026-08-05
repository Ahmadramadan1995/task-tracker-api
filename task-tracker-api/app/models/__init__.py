from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

_models_path = Path(__file__).resolve().parent.parent / "models.py"
_spec = importlib.util.spec_from_file_location("app._models_module", _models_path)
_models = importlib.util.module_from_spec(_spec)
assert _spec and _spec.loader
sys.modules[_spec.name] = _models
_spec.loader.exec_module(_models)

TaskCreate = _models.TaskCreate
TaskUpdate = _models.TaskUpdate
TaskResponse = _models.TaskResponse
TaskStatus = _models.TaskStatus
TaskPriority = _models.TaskPriority

__all__ = [
    "TaskCreate",
    "TaskUpdate",
    "TaskResponse",
    "TaskStatus",
    "TaskPriority",
]