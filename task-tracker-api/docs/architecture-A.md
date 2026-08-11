# Task Tracker API — Architecture (Strategy A: Minimal Context)

## 1. What the app does

The Task Tracker is a minimal REST API for managing tasks through the statuses `ToDo`, `InProgress`, and `Done`, with support for due dates and tags. It uses FastAPI and Pydantic v2, stores tasks in memory, and has a vanilla-JavaScript frontend. The repository began as a Module 4 learning project and is now being used in Module 5 for grading and governing AI-assisted coding work.

## 2. Data model

**Task** (`app/models.py`) includes:

* `id` — server-generated UUID value
* `title` — string with validation
* `description` — string
* `status` — `ToDo`, `InProgress`, or `Done`
* `priority` — `Low`, `Medium`, or `High`
* `assignee` — optional string
* `due_date` — optional datetime
* `tags` — list of strings
* `created_at` / `updated_at` — server-generated timestamps

The files inspected for this strategy did not show another persistent entity used by the task workflow.

## 3. Request flow — creating a task

A client sends `POST /tasks` with a JSON request body. The request is validated through the Pydantic task model, including type validation, enum validation, unknown-field rejection, and the visible title/tag validation rules.

The route in `app/main.py` passes the validated task data to the storage layer. `app/storage.py` generates the task ID and timestamps, stores the task in the in-memory dictionary, and returns the created task. The API responds with the created task.

Status-transition validation is used when changing an existing task through `PATCH`; the inspected code does not apply the transition check when initially creating a task.

## 4. Key files

* `app/main.py` — FastAPI application and task route handlers.
* `app/models.py` — Pydantic task models and task status/priority enums.
* `app/storage.py` — in-memory task storage and CRUD operations.
* `app/business_rules.py` — status-transition rules.
* `app/core/config.py` — application settings loaded from `.env`.
* `app/api/routes/health.py` — health endpoint.
* `frontend/index.html` — frontend interface and API calls.
* `tests/conftest.py` — pytest fixtures and test setup.
* `tests/test_tasks.py` — task-related tests.

## 5. Conventions

* **Validation:** Pydantic models perform the visible request validation. Titles and tags are stripped and blank values are rejected, and unknown request fields are rejected.
* **Storage:** Tasks are stored in an in-memory dictionary, so the data does not persist after the application process stops.
* **Error handling:** The inspected routes use HTTP errors for visible `404` and `422` cases. No custom exception handling was identified in the inspected files.
* **Frontend/backend interaction:** The frontend uses JavaScript `fetch` calls to communicate with the API. The inspected backend contains a local-development CORS configuration.

## 6. Not visible or assumptions

* The exact effect of the settings loaded from `.env` was not fully established from the files inspected.
* The purpose of `app/models/__init__.py` was not confirmed.
* `tests/verify_a.py` exists, but whether it is part of the normal development workflow was not confirmed.
* The complete behavior of files not inspected for Strategy A is not assumed here.
* No `pyproject.toml` was found in the repository; dependency information is provided through `requirements.txt`.
