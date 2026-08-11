# Task Tracker API — Architecture (Strategy B: Structured Context)

## 1. What the app does
Task Tracker API — a minimal REST API for managing tasks (CRUD, status transitions, due dates, tags), built with
FastAPI + Pydantic v2 and backed by in-memory storage. A Module 4 learning project now under Module 5 governance;
no auth, no database, no deployment config. *(Source: AGENTS.md § Project summary.)*

## 2. Data model
Per AGENTS.md § Business rules: **Task status** (`ToDo`, `InProgress`, `Done`), **Task priority** (`Low`, `Medium`,
`High`). Per direct inspection of `app/models.py` (not itself summarized in AGENTS.md's business-rules section,
but confirmed by reading the file): `id`, `title` (1–200 chars, trimmed, blank rejected), `description`,
`status`, `priority`, `assignee`, `due_date` (UTC datetime), `tags` (trimmed, non-blank strings),
`created_at`/`updated_at`. `TaskCreate`/`TaskUpdate` use `extra="forbid"` — unknown request fields rejected.
*(AGENTS.md + direct file read.)*

## 3. Request flow — creating a task
Not covered by AGENTS.md as a walkthrough — reconstructed from AGENTS.md's business-rules bullets plus direct
inspection of `app/main.py`/`app/storage.py`: `POST /tasks` → Pydantic validates the body against `TaskCreate` →
`create_task` calls `storage.add_task` → a UUID4 id and UTC timestamps are generated → task stored in the
in-memory dict → `201 Created` response. AGENTS.md explicitly notes status-transition rules are enforced only on
`PATCH`, not on creation — confirmed against `app/main.py`.

## 4. Key files
AGENTS.md's "Architecture summary"-style content (tech stack/commands) doesn't enumerate files with one-line
descriptions, so this list is built from direct inspection, cross-checked against AGENTS.md's business-rules
citations (which reference these same files):
- `app/main.py` — FastAPI app, CORS config, `/tasks` route handlers.
- `app/models.py` — Pydantic models (`TaskCreate`, `TaskUpdate`, `TaskResponse`, enums).
- `app/storage.py` — in-memory dict-backed CRUD helpers.
- `app/business_rules.py` — `VALID_TRANSITIONS` allow-list, enforced on `PATCH` only.
- `app/core/config.py` — `.env`-loaded settings, not currently consumed elsewhere.
- `app/api/routes/health.py` — `GET /health`.
- `frontend/index.html` — vanilla-JS Kanban UI.
- `AGENTS.md` — this session's governing context document itself.

## 5. Conventions
Directly from AGENTS.md § Business rules:
- **Validation**: `extra="forbid"`; title/tags trimmed, blank values rejected.
- **Storage**: plain in-memory `dict`, no persistence.
- **CORS**: allow-list of `localhost:5500`, `127.0.0.1:5500`, `localhost:5173`, `null`; `allow_credentials=False`.
- **Error handling**: not itself a AGENTS.md bullet — confirmed by direct inspection: `HTTPException` (`404`/`422`),
  no custom handlers, no `debug=True`.
- **Frontend/backend interaction**: not in AGENTS.md — confirmed by direct inspection: `fetch` calls to a
  hardcoded `API_BASE`, matching the CORS allow-list above.

## 6. Not visible or assumptions
- No file-summary list was supplied for this run — "Key files" and two "Conventions" bullets above rely on this
  session's earlier direct file inspection rather than a provided summary, per the task's own fallback rule.
- AGENTS.md doesn't document a request-flow walkthrough or a file-by-file breakdown — both were reconstructed,
  not sourced from AGENTS.md directly, and are flagged as such above.
- AGENTS.md's own `[VERIFY]`-equivalent gaps carry over unresolved: whether `tests/verify_a.py` runs routinely,
  and whether `settings.port`/`settings.app_env` are truly unused anywhere in the repo (checked only a subset of
  files, per AGENTS.md's own caveat).
