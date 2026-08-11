# Task Tracker API — Architecture (Strategy B: Structured Context)

## 1. What the app does

Task Tracker is a minimal REST API for managing tasks, including CRUD operations, status transitions, due dates, and tags. It uses FastAPI and Pydantic v2 with in-memory storage and a vanilla-JavaScript frontend. The repository began as a Module 4 learning project and is now being used in Module 5 for grading and governing AI-assisted coding work.

## 2. Data model

The main entity is **Task** (`app/models.py`), with:

* `id` — server-generated UUID value
* `title` — required string with visible length and whitespace validation
* `description` — string
* `status` — `ToDo`, `InProgress`, or `Done`
* `priority` — `Low`, `Medium`, or `High`
* `assignee` — optional string
* `due_date` — optional UTC datetime
* `tags` — list of trimmed, non-blank strings
* `created_at` / `updated_at` — server-generated timestamps

`TaskCreate` and `TaskUpdate` reject unknown request fields through `extra="forbid"`.

## 3. Request flow — creating a task

A client sends `POST /tasks` with a JSON body. FastAPI/Pydantic validates the request against `TaskCreate`. The task route then passes the validated data to `storage.add_task`.

The storage layer generates the task ID and timestamps, stores the task in the in-memory dictionary, and returns the created task. The API then returns the created task with a `201 Created` response.

Status-transition validation is applied when changing an existing task through `PATCH`; the inspected code does not apply that transition check when initially creating a task.

## 4. Key files

* `app/main.py` — FastAPI application, CORS configuration, and task routes.
* `app/models.py` — Pydantic task models and status/priority enums.
* `app/storage.py` — in-memory task storage and CRUD operations.
* `app/business_rules.py` — allowed task status transitions.
* `app/core/config.py` — settings loaded from `.env`.
* `app/api/routes/health.py` — health endpoint.
* `frontend/index.html` — vanilla-JavaScript frontend.
* `AGENTS.md` — repository instructions and Module 5 guardrails.

## 5. Conventions

* **Validation:** Pydantic models reject unknown fields and apply the visible title and tag validation rules.
* **Storage:** Tasks are stored in an in-memory dictionary, so task data does not persist after the application process stops.
* **CORS:** The backend has a local-development allow-list for the frontend origins identified in `AGENTS.md`.
* **Error handling:** The inspected routes use `HTTPException` for visible `404` and `422` cases. No custom exception handlers were identified in the inspected files.
* **Frontend/backend interaction:** The frontend communicates with the API using JavaScript `fetch` calls.

## 6. Not visible or assumptions

* The supplied structured context did not contain a complete file-by-file summary, so some details above required direct inspection of the repository.
* The normal role of `tests/verify_a.py` was not confirmed.
* The complete usage of the settings in `app/core/config.py` was not established across every repository file.
* Details not visible in the supplied context or inspected files should not be inferred from FastAPI conventions.
