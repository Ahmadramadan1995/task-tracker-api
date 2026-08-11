# Task Tracker API — Architecture (Strategy A: Minimal Context)

## 1. What the app does
A minimal REST API for tracking tasks through a small workflow (`ToDo` → `InProgress` → `Done`), with optional
due dates and tags. Built with FastAPI + Pydantic v2, backed by in-memory storage (no database), with a vanilla-JS
single-file frontend. Originally a Module 4 learning project; no auth, no persistence, no deployment config by design.

## 2. Data model
**Task** (`app/models.py`): `id` (UUID4 hex, server-generated), `title` (str, 1–200 chars, trimmed), `description`
(str, default `""`), `status` (enum: `ToDo`/`InProgress`/`Done`), `priority` (enum: `Low`/`Medium`/`High`),
`assignee` (optional str), `due_date` (optional UTC datetime), `tags` (list of trimmed non-blank strings),
`created_at` / `updated_at` (UTC datetimes, server-generated). No other entities exist.

## 3. Request flow — creating a task
Client sends `POST /tasks` with a JSON body → FastAPI parses it against `TaskCreate` (Pydantic validates types,
enum values, rejects unknown fields via `extra="forbid"`, strips/rejects blank `title`/`tags`) → on success, the
`create_task` handler (`app/main.py`) calls `storage.add_task(payload)` → `storage.py` generates a `uuid4().hex`
id and UTC timestamps, stores a `TaskResponse` in an in-memory `dict`, and returns it → FastAPI serializes it as
JSON with `201 Created`. Status-transition rules (`app/business_rules.py`) are **not** checked on create — only
on `PATCH`, since there's no prior status to transition from.

## 4. Key files
- `app/main.py` — FastAPI app, CORS config, all `/tasks` route handlers.
- `app/models.py` — Pydantic models: `TaskCreate`, `TaskUpdate`, `TaskResponse`, `TaskStatus`, `TaskPriority`.
- `app/storage.py` — in-memory dict-backed CRUD helpers; source of truth for stored tasks.
- `app/business_rules.py` — `VALID_TRANSITIONS` and `validate_status_transition`, enforced only on `PATCH`.
- `app/core/config.py` — `.env`-loaded settings (`port`, `app_env`); not currently consumed elsewhere.
- `app/api/routes/health.py` — `GET /health` endpoint.
- `frontend/index.html` — single-file vanilla-JS Kanban board UI, calls the API at hardcoded `localhost:8000`.
- `tests/conftest.py` — `client` fixture, per-test storage reset, `created_task` fixture.
- `tests/test_tasks.py` — 26+ pytest tests covering CRUD, validation, and transition rules.

## 5. Conventions
- **Validation**: Pydantic v2 field validators; whitespace-trim + blank-rejection on `title`/`tags`; unknown
  request fields rejected (`extra="forbid"`) on both create and update.
- **Storage**: plain in-memory `dict`, no persistence — all data lost on process restart; no database of any kind.
- **Error handling**: `HTTPException` with `404`/`422`; no custom exception handlers or `debug=True`, so uncaught
  errors fall through to FastAPI's default generic response (no stack traces exposed).
- **Frontend/backend interaction**: frontend calls the API via `fetch` at a hardcoded `API_BASE`; CORS allow-list
  is a fixed set of local dev origins (`:5500`, `:5173`, `null` for `file://` pages), `allow_credentials=False`.

## 6. Not visible or assumptions
- `settings.port`/`settings.app_env` are loaded from `.env` but not referenced in `app/main.py` or elsewhere I
  inspected — likely inert, not fully proven across every file.
- Purpose of `app/models/__init__.py` (an `importlib`-based workaround re-exporting `app/models.py`) is unclear —
  looks like an unfinished refactor artifact, not confirmed intentional.
- `tests/verify_a.py` exists but isn't collected by pytest; whether it's run routinely is unconfirmed.
- No `pyproject.toml` in the repo (confirmed absent) — `requirements.txt` is the sole dependency source.
