# Task Tracker API — Architecture

*Canonical architecture doc, chosen from a Module 5 context-engineering comparison (see log below). Content is
Strategy B's draft (structured context via AGENTS.md + direct inspection) — see the verdict in the comparison
log for why.*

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
- `AGENTS.md` — this repo's governing context document for AI coding agents.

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
- No file-summary list was supplied when this draft was produced — "Key files" and two "Conventions" bullets
  above rely on direct file inspection rather than a provided summary.
- AGENTS.md doesn't document a request-flow walkthrough or a file-by-file breakdown — both were reconstructed,
  not sourced from AGENTS.md directly, and are flagged as such above.
- Whether `tests/verify_a.py` runs routinely, and whether `settings.port`/`settings.app_env` are truly unused
  anywhere in the repo, remain unconfirmed across every file.

---

## Context-Engineering Comparison Log

Three context strategies were run against the same architecture-doc task and compared: **Strategy A** (minimal
task description, self-directed inspection — `docs/architecture-A.md`), **Strategy B** (structured context via
AGENTS.md + direct inspection — `docs/architecture-B.md`, adopted above), **Strategy C** (targeted read of exactly
`app/main.py`, `app/models.py`, `app/storage.py` — `docs/architecture-C.md`).

| Strategy | What it got right | What it got wrong, missed, or invented | Best suited for |
|---|---|---|---|
| **A — Minimal context** | Most complete of the three: correctly covered all 6 required sections with concrete detail (field-level data model, full request flow, 9 key files, 4 real caveats — settings unused, `app/models/__init__.py` collision, `verify_a.py` status, absent `pyproject.toml`). No invented claims. | Nothing invented, but least traceable — claims aren't tied to specific evidence sources the way B (AGENTS.md citations) or C (file-by-file citations) are. | A brand-new repo with no existing governance artifact, or a one-time deep first-pass audit where completeness matters more than process speed. |
| **B — Structured context (AGENTS.md)** | Reached the same factual completeness as A for §1/§2/§5 at lower effort, by citing AGENTS.md directly. Explicitly separated "from AGENTS.md" vs. "from direct inspection" per claim — the strongest provenance trail of the three. | The promised file-summary list was never supplied, so §3/§4 fell back to the same direct-inspection work Strategy A did anyway. Trusted AGENTS.md at face value rather than re-verifying it against source files (safe here since AGENTS.md was freshly grounded, but a real risk if AGENTS.md drifts from the code over time). | Iterating on documentation once a trustworthy structured artifact already exists and only needs light supplementation — not a good fit for the first pass on a repo. |
| **C — Targeted context (3 anchor files)** | Most disciplined about scope: used "not visible from the files I read" accurately and often, zero invented claims. | Missed real facts by design: actual `VALID_TRANSITIONS` content, the frontend's `innerHTML`/XSS-prone rendering pattern, `/health` endpoint behavior, test conventions, the models/package collision. | A narrow, single-subsystem question where speed/cost matters more than completeness. |

**Verdict**: Strategy B's draft was adopted as this canonical `docs/architecture.md`. It matched Strategy A's
factual completeness in every section AGENTS.md actually covers, at lower investigation cost, and — specifically
relevant for Module 5 governance — leaves an explicit trail of which claims trace back to a maintained, citable
artifact (AGENTS.md) versus ad hoc inspection in one session. Strategy A is a close second and isn't wrong
anywhere, but doesn't distinguish those two evidence sources. Strategy C was disqualified as the final doc: its
scope discipline suits narrow questions, but it's missing too much (transition rules, frontend behavior, test
conventions) to serve as the repo's primary architecture reference.

**Context-engineering rule**: For task shape "write or refresh a governance/architecture doc on a repo that
already has a maintained AGENTS.md," use Strategy B because it reaches the same completeness as full exploration
at lower cost and keeps an explicit citation trail between "AGENTS.md said this" and "I verified this myself."
For task shape "answer one narrow question about a specific subsystem," use Strategy C because two or three
anchor files are enough to answer precisely, and its strict "not visible from the files I read" discipline keeps
it from overclaiming beyond that narrow scope.
