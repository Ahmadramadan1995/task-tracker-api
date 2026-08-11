# Task Tracker API — Architecture

*Canonical architecture document selected after the Module 5 context-engineering comparison. Strategy B was selected because it provided broad repo context through `AGENTS.md` while still allowing direct verification of important files.*

## 1. What the app does

Task Tracker is a minimal REST API for managing tasks, including CRUD operations, status transitions, due dates, and tags. It uses FastAPI and Pydantic v2 with in-memory storage and a vanilla-JavaScript frontend. The repository began as a Module 4 learning project and is now being used in Module 5 for grading and governing AI-assisted coding work.

## 2. Data model

The main entity is **Task** (`app/models.py`), with:

* `id` — server-generated UUID value
* `title` — string with visible length and whitespace validation
* `description` — string
* `status` — `ToDo`, `InProgress`, or `Done`
* `priority` — `Low`, `Medium`, or `High`
* `assignee` — optional string
* `due_date` — optional UTC datetime
* `tags` — list of trimmed, non-blank strings
* `created_at` / `updated_at` — server-generated timestamps

`TaskCreate` and `TaskUpdate` reject unknown request fields through `extra="forbid"`.

## 3. Request flow — creating a task

A client sends `POST /tasks` with a JSON body. The request is validated against `TaskCreate`. The task route then passes the validated data to `storage.add_task`.

The storage layer generates the task ID and timestamps, stores the task in the in-memory dictionary, and returns the created task. The API returns the created task with a `201 Created` response.

Status-transition validation is applied when changing an existing task through `PATCH`; the inspected code does not apply that transition check when initially creating a task.

## 4. Key files

* `app/main.py` — FastAPI application, CORS configuration, and task routes.
* `app/models.py` — Pydantic task models and status/priority enums.
* `app/storage.py` — in-memory task storage and CRUD operations.
* `app/business_rules.py` — allowed task status transitions.
* `app/core/config.py` — settings loaded from `.env`.
* `app/api/routes/health.py` — health endpoint.
* `frontend/index.html` — vanilla-JavaScript frontend and API calls.
* `AGENTS.md` — repository instructions and Module 5 guardrails.

## 5. Conventions

* **Validation:** Pydantic models reject unknown fields and apply the visible title and tag validation rules.
* **Storage:** Tasks are stored in an in-memory dictionary, so task data does not persist after the application process stops.
* **CORS:** The backend has a local-development allow-list for the frontend origins identified in `AGENTS.md`.
* **Error handling:** The inspected routes use `HTTPException` for visible `404` and `422` cases. No custom exception handlers were identified in the inspected files.
* **Frontend/backend interaction:** The frontend communicates with the API using JavaScript `fetch` calls.

## 6. Not visible or assumptions

* The normal role of `tests/verify_a.py` was not confirmed.
* The complete usage of the settings in `app/core/config.py` was not established across every repository file.
* Details not visible in the inspected files should not be inferred from framework conventions.

---

# Context-Engineering Comparison Log

Three context strategies were used for the same architecture-document task:

* **Strategy A:** minimal task description with self-directed repository inspection (`docs/architecture-A.md`).
* **Strategy B:** structured context using `AGENTS.md` with direct inspection where needed (`docs/architecture-B.md`).
* **Strategy C:** targeted reading of exactly `app/main.py`, `app/models.py`, and `app/storage.py` (`docs/architecture-C.md`).

| Strategy                   | What it got right                                                                                                                                                                                            | What it got wrong, missed, or invented                                                                                                                                                             | Best suited for                                                                                                              |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| **A — Minimal context**    | Produced a broad architecture view covering all six required sections, including the data model, request flow, key files, conventions, and assumptions.                                                      | The draft was less explicit about which information came from which evidence source.                                                                                                               | A first-pass architecture review when there is little existing structured context.                                           |
| **B — Structured context** | Used `AGENTS.md` as a structured source of repository facts and supplemented it with direct inspection. It clearly distinguished information from `AGENTS.md` from information confirmed by file inspection. | The planned file-summary context was not supplied, so some sections still required direct repository inspection. It also depends on `AGENTS.md` remaining accurate as the code changes.            | Maintaining or updating architecture/governance documentation when a trustworthy structured repository guide already exists. |
| **C — Targeted context**   | Was the most disciplined about its reading boundary and repeatedly identified information as “not visible from the files I read.”                                                                            | Its narrow scope meant it could not confirm information outside the three selected files, including the exact transition rules, frontend behavior, test conventions, and other repository details. | A narrow question focused on one subsystem where a small set of files is sufficient.                                         |

## Verdict

I chose **Strategy B** for the final architecture document. It provided structured repository context through `AGENTS.md` while still allowing important details to be checked directly in the source files. Strategy A was useful for broad exploration, while Strategy C was strongest at avoiding unsupported claims but did not provide enough repository coverage for the primary architecture document.

## Context-engineering rule

For a repo-level architecture or governance task where a maintained `AGENTS.md` is available, I use **Strategy B** because it gives me structured context while still letting me verify important claims against the source files.

For a narrow question about a specific subsystem, I use **Strategy C** because limiting the reading scope makes it clearer what I know and what is **not visible from the files I read**.
