# AGENTS.md

Instructions for AI coding agents (Codex App, Claude Code, etc.) working in this repository.

## Project summary

Task Tracker API — a minimal REST API for managing tasks, including CRUD operations, status transitions, due dates, and tags. It is built with FastAPI and Pydantic v2 and uses in-memory storage.

The repository started as a Module 4 learning project and is now being used in Module 5, where the focus is grading and governing AI-assisted coding work rather than adding new application features.

There is no authentication or database persistence in the current project. See `README.md` §9 for the documented project scope.

**Evidence inspected:** `README.md` §1 and §9, `app/main.py`, `app/models.py`, `app/storage.py`.

## Tech stack

* Python 3.11
* FastAPI 0.115.0
* Pydantic 2.9.2
* Uvicorn 0.30.6
* python-dotenv 1.0.1
* pytest 8.4.2
* httpx 0.28.1 (used by FastAPI's test client)
* Vanilla JavaScript frontend with no build step (`frontend/index.html`)

**Evidence:** `requirements.txt` for package versions and `frontend/index.html` for the frontend structure.

No `pyproject.toml` is present in the repository.

## Run / test commands

Run the API:

```text
uvicorn app.main:app --reload --port 8000
```

Run the tests:

```text
pytest -v
```

Run the standalone verification script:

```text
python -m tests.verify_a
```

Docker can also be used locally:

```text
docker build -t task-tracker-api .
docker run --rm -p 8000:8000 task-tracker-api
```

**Evidence:** `README.md` §4–§6, `requirements.txt`, and the repository's Docker configuration.

**Not confirmed:** whether `python -m tests.verify_a` is intended as a routine test command or only as an additional manual verification step. The README identifies it as a `[VERIFY]` item.

## Business rules visible in the code

* **Task status** (`app/models.py::TaskStatus`): `ToDo`, `InProgress`, `Done`.
* **Task priority** (`app/models.py::TaskPriority`): `Low`, `Medium`, `High`.
* **Status transitions** are defined in `app/business_rules.py::VALID_TRANSITIONS` and enforced on `PATCH /tasks/{id}`:

  * `ToDo -> InProgress`
  * `InProgress -> Done`
  * `Done -> InProgress`
  * Other transitions, including a status changing to itself, are rejected with `422 Unprocessable Entity` (`app/business_rules.py:32-37`).
* **Task creation and update validation** (`app/models.py`):

  * `extra="forbid"` rejects unknown request fields.
  * `title` is stripped of surrounding whitespace and rejected if blank or longer than 200 characters.
  * Tag values are stripped, and blank tags after stripping are rejected.
* **Task creation status:** `POST /tasks` can set the initial status directly. Transition validation applies to `PATCH`, where an existing status is being changed (`app/main.py:44-50`).
* **Empty task update:** `PATCH /tasks/{id}` with `{}` returns `200` with the task unchanged, and `updated_at` is not modified (`app/storage.py:151-153`).
* **CORS:** `app/main.py:18-29` allows `http://localhost:5500`, `http://127.0.0.1:5500`, `http://localhost:5173`, and `null` for local `file://` pages. All methods and headers are allowed, and credentials are disabled.
* **Storage:** `app/storage.py` uses an in-memory dictionary. Task data is therefore lost when the application restarts.
* **Settings:** `app/core/config.py` loads `app_env` and `port` from `.env` using `python-dotenv`. In the files inspected, these settings are not used elsewhere, so changing them does not currently change the application's runtime behavior.

## Module 5 guardrails

* **Docs-first and read-only by default.** Prefer analysis and documentation before code changes.
* **Do not modify `app/`** during Module 5 unless the user explicitly requests one specific, minimal fix.
* **One bounded task per thread.** Do not expand the task beyond what was requested.
* **Edit only the approved path.** During Module 5, use `docs/` unless the user explicitly approves another path. `AGENTS.md` itself may be edited when that is the specifically approved task.
* **State the plan before acting:** briefly state the task understood, the files to inspect, and whether edit permission is needed.

## Security and governance reminders

* Never paste, request, or expose secrets, API keys, `.env` contents, or credentials in output, commits, or logs.
* Do not run destructive commands such as force-pushes, history rewrites, mass deletion, or database-destructive operations.
* When making claims about the repository, cite the actual files inspected.
* If a file is not visible or a claim cannot be verified from the inspected files, say **"not confirmed"** rather than guessing.
* Do not fabricate findings, test results, commands, or business rules that are not supported by repository evidence.
