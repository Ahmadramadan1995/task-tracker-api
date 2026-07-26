from __future__ import annotations

from typing import Optional, List, Dict
from datetime import datetime, timezone
import uuid

from app.models import TaskCreate, TaskUpdate, TaskResponse, TaskStatus, TaskPriority

_tasks: Dict[str, TaskResponse] = {}


def _normalize_tags(tags: Optional[List[str]]) -> List[str]:
    if tags is None:
        return []

    normalized_tags: List[str] = []
    for tag in tags:
        if not isinstance(tag, str):
            raise ValueError("tags must be a list of strings")

        trimmed = tag.strip()
        if not trimmed:
            raise ValueError("tags must not be empty after trimming")

        normalized_tags.append(trimmed)

    return normalized_tags


def add_task(payload: TaskCreate) -> TaskResponse:
    task_id = uuid.uuid4().hex
    now = datetime.now(timezone.utc)
    task = TaskResponse(
        id=task_id,
        title=payload.title,
        description=payload.description or "",
        status=payload.status,
        priority=payload.priority,
        assignee=payload.assignee,
        due_date=payload.due_date,
        tags=_normalize_tags(payload.tags),
        created_at=now,
        updated_at=now,
    )
    _tasks[task_id] = task
    return task


def get_all_tasks(
    status: Optional[TaskStatus] = None,
    priority: Optional[TaskPriority] = None,
    overdue: Optional[bool] = None,
    tag: Optional[str] = None,
) -> List[TaskResponse]:
    results: List[TaskResponse] = list(_tasks.values())
    if status is not None:
        results = [t for t in results if t.status == status]
    if priority is not None:
        results = [t for t in results if t.priority == priority]
    if overdue is not None:
        now = datetime.now(timezone.utc)
        if overdue:
            results = [t for t in results if t.due_date is not None and t.due_date < now]
        else:
            results = [t for t in results if t.due_date is None or t.due_date >= now]
    if tag is not None:
        normalized_tag = tag.strip()
        if normalized_tag:
            results = [t for t in results if normalized_tag in t.tags]
        else:
            results = []
    return results


def get_task_by_id(task_id: str) -> Optional[TaskResponse]:
    return _tasks.get(task_id)


def update_task(task_id: str, payload: TaskUpdate) -> Optional[TaskResponse]:
    existing = _tasks.get(task_id)
    if existing is None:
        return None

    updates = payload.model_dump(exclude_unset=True)
    if not updates:
        return existing

    updated = existing.model_copy(update=updates)
    updated = updated.model_copy(update={"updated_at": datetime.now(timezone.utc)})
    _tasks[task_id] = updated
    return updated


def delete_task(task_id: str) -> bool:
    return _tasks.pop(task_id, None) is not None


def _reset() -> None:
    _tasks.clear()
