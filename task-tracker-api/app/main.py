from fastapi import FastAPI
from fastapi import HTTPException
from fastapi import status
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import health
from app.core.config import settings
from app.models import TaskCreate, TaskResponse, TaskUpdate, TaskStatus, TaskPriority
from app import storage
from app.business_rules import validate_status_transition

app = FastAPI(
    title=settings.app_name,
    description="A minimal learning-project REST API for tracking tasks.",
    version=settings.version,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500",
        "http://localhost:5173",
        "null",
    ],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=False,
)


@app.post(
    "/tasks",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["tasks"],
)
def create_task(payload: TaskCreate) -> TaskResponse:
    """Create a new task.

    Route:
        POST /tasks -> 201 Created

    Note:
        Status transition rules (see
        ``business_rules.validate_status_transition``) are not enforced
        here. ``payload.status`` may be set to any valid ``TaskStatus``
        directly (e.g. creating a task that is already ``Done``), since
        there is no prior status to transition from. Transition
        validation only applies to ``PATCH /tasks/{task_id}``.

    Args:
        payload: Task creation data validated against ``TaskCreate``.

    Returns:
        TaskResponse: The newly created task, including its generated
        ``id``, ``created_at``, and ``updated_at`` timestamps.

    Raises:
        HTTPException: 422, raised by FastAPI's automatic request
            validation (not by this function) if ``payload`` fails
            ``TaskCreate`` validation — e.g. a blank/too-long title, an
            unknown field, or an invalid ``status``/``priority`` value.
    """
    return storage.add_task(payload)


@app.get(
    "/tasks/{task_id}",
    response_model=TaskResponse,
    tags=["tasks"],
)
def get_task(task_id: str) -> TaskResponse:
    """Retrieve a single task by its ID.

    Route:
        GET /tasks/{task_id}

    Args:
        task_id: Unique identifier of the task to retrieve.

    Returns:
        TaskResponse: The matching task.

    Raises:
        HTTPException: 404 if no task exists with the given ``task_id``.
    """
    task = storage.get_task_by_id(task_id)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail=f"Task with id {task_id} not found",
        )

    return task


@app.get(
    "/tasks",
    response_model=list[TaskResponse],
    tags=["tasks"],
)
def list_tasks(
    status: TaskStatus | None = None,
    priority: TaskPriority | None = None,
    overdue: bool | None = None,
    tag: str | None = None,
) -> list[TaskResponse]:
    """List tasks, optionally filtered by status, priority, overdue state, and tag.

    Route:
        GET /tasks

    Filters are combined with AND semantics; a task must match every
    provided filter to be included in the result.

    Args:
        status: If provided, only return tasks with this status.
        priority: If provided, only return tasks with this priority.
        overdue: If True, only return tasks whose ``due_date`` is earlier
            than the current UTC time. If False, only return tasks with
            no due date or a due date at/after the current UTC time. If
            None, no filtering is applied on due date.
        tag: If provided, only return tasks containing this tag (compared
            after stripping whitespace). Passing an empty or
            whitespace-only string returns an empty list rather than
            skipping the filter (see ``storage.get_all_tasks``).

    Returns:
        list[TaskResponse]: Tasks matching all provided filters, or an
        empty list if none match.

    Raises:
        HTTPException: 422, raised by FastAPI's automatic request
            validation (not by this function), if ``status`` or
            ``priority`` is supplied but does not match a valid
            ``TaskStatus``/``TaskPriority`` value.
    """
    return storage.get_all_tasks(
        status=status,
        priority=priority,
        overdue=overdue,
        tag=tag,
    )


@app.patch(
    "/tasks/{task_id}",
    response_model=TaskResponse,
    tags=["tasks"],
)
def update_task(task_id: str, payload: TaskUpdate) -> TaskResponse:
    """Partially update an existing task.

    Route:
        PATCH /tasks/{task_id}

    Only fields explicitly present on ``payload`` are applied; fields
    left unset are unchanged. If ``payload.status`` is provided, the
    transition from the task's current status to the new status is
    validated before the update is applied. If ``payload`` has no
    fields set (e.g. an empty JSON object), the task is returned
    unchanged and ``updated_at`` is not modified.

    Args:
        task_id: Unique identifier of the task to update.
        payload: Partial update data; unset fields are ignored.

    Returns:
        TaskResponse: The updated task, or the existing task unchanged
        if ``payload`` has no fields set.

    Raises:
        HTTPException: 422, raised by FastAPI's automatic request
            validation (not by this function) if ``payload`` fails
            ``TaskUpdate`` validation — e.g. a blank title, an unknown
            field, or an invalid ``status``/``priority`` value. This
            happens before the route body runs.
        HTTPException: 404 if no task exists with the given ``task_id``.
        HTTPException: 422 if ``payload.status`` is set and the
            transition from the task's current status is not allowed
            (see ``business_rules.validate_status_transition``).
    """
    # If status is provided, validate transition against existing task
    if payload.status is not None:
        existing = storage.get_task_by_id(task_id)
        if existing is None:
            raise HTTPException(
                status_code=404,
                detail=f"Task with id {task_id} not found",
            )
        validate_status_transition(existing.status, payload.status)

    task = storage.update_task(task_id, payload)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail=f"Task with id {task_id} not found",
        )

    return task


@app.delete(
    "/tasks/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["tasks"],
)
def delete_task(task_id: str):
    """Delete a task by its ID.

    Route:
        DELETE /tasks/{task_id} -> 204 No Content

    Args:
        task_id: Unique identifier of the task to delete.

    Returns:
        None.

    Raises:
        HTTPException: 404 if no task exists with the given ``task_id``.
    """
    deleted = storage.delete_task(task_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail=f"Task with id {task_id} not found",
        )

    return None


app.include_router(health.router)