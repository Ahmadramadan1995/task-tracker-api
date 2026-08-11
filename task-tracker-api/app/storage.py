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
    """Create and store a new task.

    Generates a new UUID4 hex string as the task ID and sets both
    ``created_at`` and ``updated_at`` to the current UTC time.

    Args:
        payload: Validated task creation data.

    Returns:
        TaskResponse: The newly created and stored task.

    Raises:
        ValueError: Defensively re-validated via the module-level
            ``_normalize_tags`` helper if ``payload.tags`` contains a
            non-string element or a tag that is empty/whitespace-only
            after stripping. In practice this is unreachable when
            called through the API: ``TaskCreate`` already normalizes
            and validates ``tags`` via its own ``field_validator``
            before ``create_task`` ever calls this function. This
            guard only matters for callers that construct or bypass a
            ``TaskCreate`` without going through normal Pydantic
            validation.
    """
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
    """Return stored tasks, optionally filtered.

    Filters are combined with AND semantics; a task must match every
    provided filter to be included in the result.

    Args:
        status: If provided, only include tasks with this status.
        priority: If provided, only include tasks with this priority.
        overdue: If True, only include tasks whose ``due_date`` is
            earlier than the current UTC time. If False, only include
            tasks with no due date or a due date at/after the current
            UTC time. If None, this filter is skipped.
        tag: If provided, only include tasks containing this exact tag
            after stripping whitespace. An empty or whitespace-only
            string results in an empty list being returned.

    Returns:
        List[TaskResponse]: Tasks matching all provided filters.
    """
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
    """Look up a task by its ID.

    Args:
        task_id: Unique identifier of the task.

    Returns:
        Optional[TaskResponse]: The matching task, or None if no task
        exists with that ID.
    """
    return _tasks.get(task_id)


def update_task(task_id: str, payload: TaskUpdate) -> Optional[TaskResponse]:
    """Apply a partial update to an existing task.

    Only fields explicitly set on ``payload`` are applied (via
    ``model_dump(exclude_unset=True)``); fields left unset are
    unchanged. ``updated_at`` is refreshed to the current UTC time
    whenever at least one field is updated.

    Args:
        task_id: Unique identifier of the task to update.
        payload: Partial update data; unset fields are ignored.

    Returns:
        Optional[TaskResponse]: The updated task; the unchanged
        existing task if ``payload`` has no fields set; or None if no
        task exists with the given ``task_id``.
    """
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
    """Delete a task by its ID.

    Args:
        task_id: Unique identifier of the task to delete.

    Returns:
        bool: True if a task was found and removed, False otherwise.
    """
    return _tasks.pop(task_id, None) is not None


def _reset() -> None:
    _tasks.clear()
