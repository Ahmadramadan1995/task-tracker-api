# Task Tracker API — Architecture (Strategy C: Targeted Context)

*Built from exactly 3 files: app/main.py, app/models.py, app/storage.py. Nothing else was consulted.*

## 1. What the app does
A REST API for creating, retrieving, filtering, partially updating, and deleting "tasks," each with a title,
description, status, priority, optional assignee/due date/tags. Storage is in-memory (a plain Python dict). CORS
is configured for a specific set of origins. No authentication mechanism appears in any route handler in
`app/main.py`.

## 2. Data model
**Task** (`app/models.py`): `id` (str), `title` (str, 1–200 chars after trim, blank rejected), `description`
(str, default `""`), `status` (enum: `ToDo`/`InProgress`/`Done`), `priority` (enum: `Low`/`Medium`/`High`),
`assignee` (optional str), `due_date` (optional datetime), `tags` (list of trimmed, non-blank strings),
`created_at`/`updated_at` (datetimes). `TaskCreate`/`TaskUpdate`/`TaskResponse` are separate models;
`TaskCreate`/`TaskUpdate` set `extra="forbid"`.

## 3. Request flow — creating a task
`POST /tasks` receives a body validated against `TaskCreate` by FastAPI/Pydantic (automatic — rejects blank
title, unknown fields, bad enum values with `422` before the handler body runs). The `create_task` handler calls
`storage.add_task(payload)`, which generates a `uuid.uuid4().hex` id and a UTC `created_at`/`updated_at`
timestamp, stores a `TaskResponse` in the in-memory `_tasks` dict, and returns it. The handler returns this with
`201 Created`. Note (visible directly in `app/main.py`'s docstring): status-transition validation is **not**
applied on create — only on `PATCH`.

## 4. Key files
Read directly:
- `app/main.py` — FastAPI app, CORS middleware, `/tasks` route handlers (`POST`/`GET`/`PATCH`/`DELETE`).
- `app/models.py` — Pydantic models: `TaskCreate`, `TaskUpdate`, `TaskResponse`, `TaskStatus`, `TaskPriority`.
- `app/storage.py` — in-memory dict-backed CRUD functions (`add_task`, `get_all_tasks`, `get_task_by_id`,
  `update_task`, `delete_task`, `_reset`).

Referenced by import in the files above, but **not read** — existence confirmed, content not visible:
- `app/business_rules.py` — imported as `validate_status_transition`, called in the `PATCH` handler before
  applying a status change. What it actually validates is not visible from the 3 files read.
- `app/core/config.py` — imported as `settings`; only `settings.app_name` and `settings.version` are used
  (in the `FastAPI(...)` constructor). Other settings content not visible.
- `app.api.routes.health` — mounted via `app.include_router(health.router)`. Its routes/behavior not visible.

## 5. Conventions
- **Validation**: Pydantic v2 models with `extra="forbid"`; `title` is trimmed and length/blank-checked; `tags`
  are trimmed and blank-rejected (all visible in `app/models.py`).
- **Storage**: a single in-memory `dict` (`_tasks`) in `app/storage.py`; no persistence layer of any kind is
  visible in these files.
- **Error handling**: `HTTPException` raised directly in `app/main.py` for `404` (task not found); `422` for
  request-body validation is automatic (raised by FastAPI/Pydantic, not application code) — both documented in
  the route docstrings themselves.
- **Frontend/backend interaction**: not visible from the files I read.

## 6. Not visible or assumptions
- The actual status-transition rules (which transitions are allowed) — **not visible from the files I read**;
  only that `validate_status_transition(existing.status, payload.status)` is called.
- Why `"null"` and specific localhost ports appear in the CORS `allow_origins` list — the list itself is visible
  in `app/main.py`, but the reasoning (e.g. a frontend served as a local file) is **not visible from the files I
  read**.
- Contents of `app/core/config.py` beyond `app_name`/`version` — **not visible from the files I read**.
- The `/health` endpoint's path, response shape, and behavior — **not visible from the files I read**.
- Any frontend code, test conventions, dependency versions, or CI/deployment setup — **not visible from the
  files I read**; none of those files were part of this task's approved reading list.
