# AGENTS.md

Instructions for AI coding agents (Codex App, Claude Code, etc.) working in this repository.

## Project summary

Task Tracker API — a minimal REST API for managing tasks (CRUD, status transitions,
due dates, tags), built with FastAPI + Pydantic v2 and backed by in-memory storage.
Originally a Module 4 mid-course learning project; this repo has since moved into
Module 5, whose purpose is grading and governing AI-assisted coding work, not adding
new app features. No auth, no database, no deployment config — see README.md §9.

Sources: README.md §1, §9; CLAUDE.md.

## Tech stack

- Python 3.11
- FastAPI 0.115.0
- Pydantic 2.9.2
- Uvicorn 0.30.6
- python-dotenv 1.0.1
- pytest 8.4.2
- httpx 0.28.1 (FastAPI `TestClient` dependency)
- Vanilla JS frontend, no build step (`frontend/index.html`)

Source: requirements.txt (all six packages and versions pinned there). No
pyproject.toml is present in this repo — confirmed absent.

## Run / test commands (verified against the repo)

Run the API:
```
uvicorn app.main:app --reload --port 8000
```

Run tests:
```
pytest -v
```

Run the standalone manual validation script (not collected by pytest):
```
python -m tests.verify_a
```

Docker (optional, local only):
```
docker build -t task-tracker-api .
docker run --rm -p 8000:8000 task-tracker-api
```

Sources: README.md §4–§6 (these are stated there as "the course command" / verified
working); requirements.txt for dependency versions.

**Not confirmed:** whether `python -m tests.verify_a` is expected to run routinely
as part of the workflow, or is purely ad hoc (README.md flags this itself as
`[VERIFY]`).

## Business rules visible in the code

- **Task status** (`app/models.py::TaskStatus`): `ToDo`, `InProgress`, `Done`.
- **Task priority** (`app/models.py::TaskPriority`): `Low`, `Medium`, `High`.
- **Status transitions** (`app/business_rules.py::VALID_TRANSITIONS`), enforced only
  on `PATCH /tasks/{id}`, not on `POST /tasks`:
  - `ToDo -> InProgress`
  - `InProgress -> Done`
  - `Done -> InProgress`
  - Any other pair, including a status transitioning to itself (e.g. `ToDo -> ToDo`),
    is rejected with `422 Unprocessable Entity` (`app/business_rules.py:32-37`).
- **Validation on `TaskCreate`/`TaskUpdate`** (`app/models.py`):
  - `extra="forbid"` — unknown request fields are rejected.
  - `title` is stripped of surrounding whitespace, then rejected if blank or over
    200 characters.
  - `tags` entries are stripped; blank tags after stripping are rejected.
- **`POST /tasks`** may set `status` to any value directly (no prior state to
  transition from) — transition validation applies only to `PATCH`
  (`app/main.py:44-50`).
- **`PATCH /tasks/{id}` with no fields set** (`{}`) returns `200` with the task
  unchanged; `updated_at` is not modified (`app/storage.py:151-153`).
- **CORS** (`app/main.py:18-29`): allowed origins are `http://localhost:5500`,
  `http://127.0.0.1:5500`, `http://localhost:5173`, and `null` (for local `file://`
  pages); all methods/headers allowed; `allow_credentials=False`.
- **Storage**: plain in-memory `dict` (`app/storage.py`) — no persistence, all data
  lost on restart.
- **Settings** (`app/core/config.py`): `app_env`/`port` are loaded from `.env` via
  `python-dotenv` but are not currently consumed anywhere else in the app — changing
  them has no effect on runtime behavior today (README.md §9 flags this as
  `[VERIFY]`; confirmed by inspection — `settings.port`/`settings.app_env` are
  defined but not referenced outside `config.py` in the files read for this task).

## Module 5 guardrails

- **Docs-first, read-only by default.** Prefer analysis and documentation over code
  changes.
- **Do not modify `app/`** during Module 5 unless the user explicitly asks for one
  specific, minimal fix in that exact request.
- **One bounded task per thread.** Do not expand scope beyond what was asked.
- **Edit files only in `docs/`** (or the single file explicitly named/approved for a
  given task, e.g. this `AGENTS.md`) unless the user explicitly approves a different
  path.
- **State your plan before acting**: the task you understand, the files you intend
  to inspect, and whether you need edit permission.

## Security and governance reminders

- Never paste, request, or expose secrets, API keys, `.env` contents, or credentials
  in output, commits, or logs.
- Do not run destructive commands (e.g. force-push, history rewrite, mass delete,
  `DROP`/`TRUNCATE`-equivalents) — this project has no database, but the principle
  extends to the filesystem and git history.
- When making claims about the repo, cite the actual file(s) inspected.
- If a file is not visible, not read, or a claim can't be verified from the code,
  say so explicitly (e.g. "not confirmed") rather than inventing behavior, commands,
  or rules.
- Do not fabricate findings, test results, or business rules that aren't backed by
  something actually read in this repo.
