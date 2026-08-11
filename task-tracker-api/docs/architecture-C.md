# Task Tracker API — Architecture (Strategy C: Targeted Context)

*Built from exactly three files: `app/main.py`, `app/models.py`, and `app/storage.py`. No other files were read for this strategy.*

## 1. What the app does

The inspected files show a REST API for creating, retrieving, filtering, partially updating, and deleting tasks. Tasks contain fields such as title, description, status, priority, optional assignee, due date, and tags, and are stored in an in-memory dictionary.

## 2. Data model

**Task** (`app/models.py`) includes:

* `id` — string identifier
* `title` — string with visible length and whitespace validation
* `description` — string
* `status` — `ToDo`, `InProgress`, or `Done`
* `priority` — `Low`, `Medium`, or `High`
* `assignee` — optional string
* `due_date` — optional datetime
* `tags` — list of trimmed, non-blank strings
* `created_at` / `updated_at` — datetime values

`TaskCreate`, `TaskUpdate`, and `TaskResponse` are separate models. `TaskCreate` and `TaskUpdate` use `extra="forbid"`.

## 3. Request flow — creating a task

`POST /tasks` receives a request body using the `TaskCreate` model. The route handler calls `storage.add_task(payload)`. The storage layer generates the task ID and UTC timestamps, stores a `TaskResponse` in the in-memory `_tasks` dictionary, and returns it. The route then returns the created task with `201 Created`.

The inspected `app/main.py` also shows that status-transition validation is not applied when creating a task and is instead involved in the `PATCH` flow.

## 4. Key files

Read directly:

* `app/main.py` — FastAPI application, CORS configuration, and task route handlers.
* `app/models.py` — Pydantic task models and status/priority enums.
* `app/storage.py` — in-memory task storage and CRUD functions.

Referenced by the inspected files but not read:

* `app/business_rules.py` — provides the status-transition validation used by the `PATCH` route; the actual rules are **not visible from the files I read**.
* `app/core/config.py` — provides imported application settings; its full contents are **not visible from the files I read**.
* `app.api.routes.health` — health router mounted by the application; its behavior is **not visible from the files I read**.

## 5. Conventions

* **Validation:** `app/models.py` uses Pydantic models, including `extra="forbid"`, title validation, and tag validation.
* **Storage:** `app/storage.py` uses a single in-memory dictionary for tasks. No persistence mechanism is visible from the files I read.
* **Error handling:** `app/main.py` visibly raises `HTTPException` for task-not-found cases. Request validation behavior is defined through the Pydantic models.
* **Frontend/backend interaction:** **not visible from the files I read**.

## 6. Not visible or assumptions

* The exact status-transition rules are **not visible from the files I read**; only the call to the validation function is visible.
* The reason for the specific CORS origins is **not visible from the files I read**.
* The contents and behavior of `app/core/config.py` beyond what is referenced are **not visible from the files I read**.
* The behavior of the health router is **not visible from the files I read**.
* Frontend implementation, tests, dependency versions, CI, and deployment configuration are **not visible from the files I read**.
