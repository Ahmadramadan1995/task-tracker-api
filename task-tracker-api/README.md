# Task Tracker API

A minimal REST API built with **Python**, **FastAPI**, and **Pydantic**, developed as the Module 4 mid-course project in an AI-assisted coding course.

This project implements a Task Tracker application with:

* Task CRUD operations
* Optional due dates
* Optional task tags
* In-memory storage
* Automated testing with pytest
* Simple HTML frontend

The project was developed using an AI-assisted workflow, with all generated suggestions reviewed and verified through testing.

This repo is a learning project. It intentionally does **not** include authentication, a persistent database, or any deployment/production configuration — see [Project conventions and current limitations](#9-project-conventions-and-current-limitations).

> All commands in this README are copy-pasteable from the repo root, i.e. this `task-tracker-api/` directory (where this `README.md` lives).

## Table of contents

1. [Project overview](#1-project-overview)
2. [Prerequisites](#2-prerequisites)
3. [Local setup](#3-local-setup)
4. [Run the app locally](#4-run-the-app-locally)
5. [Run tests](#5-run-tests)
6. [Run with Docker](#6-run-with-docker)
7. [CI workflow summary](#7-ci-workflow-summary)
8. [Project structure](#8-project-structure)
9. [Project conventions and current limitations](#9-project-conventions-and-current-limitations)
10. [Additional documentation / decisions](#10-additional-documentation--decisions)
11. [Final Project](#final-project)

## 1. Project overview

Tasks are managed through a FastAPI REST API and stored in an in-memory dictionary (`app/storage.py`). The application supports creating, retrieving, filtering, partially updating, and deleting tasks, with validation enforced through Pydantic v2 models (`app/models.py`) and a small set of business rules for status transitions (`app/business_rules.py`).

Feature set:

* Task CRUD (`POST`, `GET`, `PATCH`, `DELETE` on `/tasks`)
* Optional `due_date` field, with `overdue` filtering on list
* Optional `tags` field, with single-tag filtering on list
* Restricted status transitions (`ToDo` → `InProgress` → `Done` → `InProgress`)
* A minimal vanilla-JS frontend (`frontend/index.html`) that talks to the API
* Automated tests with pytest

**Not included** (by design, at this stage of the course): authentication, database persistence, cloud/production deployment, real-time notifications. See section 9.

## 2. Prerequisites

* Python 3.11 (matches the version used in CI and the Dockerfile; see CLAUDE.md)
* `pip`
* Docker Desktop — only needed for [section 6](#6-run-with-docker)

## 3. Local setup

Run these from the repo root (`task-tracker-api/`).

1. Create and activate a virtual environment:

   Linux/macOS:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

   Windows PowerShell:

   ```powershell
   python -m venv venv
   venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. (Optional) Copy the example environment file:

   ```bash
   cp .env.example .env
   ```

   This sets `PORT` and `APP_ENV` for `app/core/config.py`. **[VERIFY]** Neither value is currently read anywhere else in the app (confirmed via search) — changing `PORT` here does **not** change the port the server actually binds to; that's controlled by the `--port` flag passed to `uvicorn` (see section 4) or the hardcoded port in the Dockerfile `CMD` (see section 6).

## 4. Run the app locally

Start the FastAPI server (course command):

```bash
uvicorn app.main:app --reload --port 8000
```

The API is available at `http://127.0.0.1:8000`.

**Interactive API docs** (Swagger UI), with the server running:

```
http://127.0.0.1:8000/docs
```

**Health check:**

```
http://127.0.0.1:8000/health
```

**Frontend:** with the backend running, open `frontend/index.html` directly in a browser (no separate server needed). It calls the API at `http://localhost:8000` by default. Because it's opened as a local file, the browser typically sends `Origin: null` for its fetch requests, which is explicitly allowed by the CORS config in `app/main.py` alongside `http://localhost:5500`, `http://127.0.0.1:5500`, and `http://localhost:5173` (`allow_credentials=False`). **[VERIFY]** Confirm this in your actual target browser(s) — exact `Origin` handling for `file://` pages can vary by browser/version.

## 5. Run tests

Run the full suite (course command):

```bash
pytest -v
```

At the time of writing this passes:

```
27 passed
```

There is also a standalone, print-based validation script, `tests/verify_a.py`, which is **not** collected by pytest (it isn't named `test_*` and uses `print`/manual asserts rather than pytest assertions). Run it explicitly if needed:

```bash
python -m tests.verify_a
```

**[VERIFY]**: it's a manual/ad-hoc script for reviewing Pydantic validation behavior; I couldn't confirm whether it's expected to be run routinely as part of the workflow.

## 6. Run with Docker

The `Dockerfile` in this directory builds a two-stage image (dependency build stage + slim runtime stage running as a non-root `app` user).

Build the image (from the repo root):

```bash
docker build -t task-tracker-api .
```

Run the container:

```bash
docker run --rm -p 8000:8000 task-tracker-api
```

The API is then available at `http://localhost:8000` (same routes as section 4).

Notes:

* Only the `app/` directory is copied into the image (see `COPY app ./app` in the `Dockerfile`) — `frontend/`, `tests/`, and `docs/` are not part of the built image.
* `.dockerignore` excludes VCS files, virtual envs, caches, and editor/OS files from the build context.
* The container's `CMD` hardcodes `--port 8000`; this is unrelated to the `PORT` value in `.env` (see the `[VERIFY]` note in section 3).
* This Dockerfile is for local/manual container runs only — this repo does not include or imply any deployment, orchestration, or production configuration.

## 7. CI workflow summary

The workflow file is at `.github/workflows/ci.yml`, **one directory above** `task-tracker-api/` (the outer git repo root), since this project was nested under `task-tracker-api/` within a larger repo.

Summary of `ci.yml`:

* **Triggers:** every `push` and every `pull_request`.
* **Runner:** `ubuntu-latest`.
* **Working directory:** `task-tracker-api` (all steps below run relative to this folder).
* **Steps:**

  1. Checkout code (`actions/checkout@v4`)
  2. Set up Python 3.11 (`actions/setup-python@v5`)
  3. Install dependencies: `pip install -r requirements.txt` (plus `pip list` for visibility in logs)
  4. Run tests: `python -m pytest -v`

**[VERIFY]**: the workflow currently only runs tests — it does not lint, type-check, build/push a Docker image, or deploy anything. Flagging in case any of that is planned for a later module.

## 8. Project structure

```text
task-tracker-api/
├── .dockerignore
├── .env.example
├── Dockerfile
├── README.md
├── requirements.txt
├── app/
│   ├── main.py                 # FastAPI app, CORS config, /tasks route handlers
│   ├── models.py                # Pydantic models: TaskCreate, TaskUpdate, TaskResponse, TaskStatus, TaskPriority
│   ├── models/__init__.py       # [VERIFY] Re-loads app/models.py via importlib — looks like a workaround for the models.py/models/ name collision
│   ├── business_rules.py        # Status transition validation (VALID_TRANSITIONS)
│   ├── storage.py               # In-memory task storage (dict-backed CRUD helpers)
│   ├── storage/.gitkeep         # [VERIFY] Empty placeholder dir alongside storage.py; purpose unclear
│   ├── core/
│   │   └── config.py             # Settings loaded from environment (.env) via python-dotenv
│   ├── api/routes/
│   │   └── health.py             # GET /health
│   └── schemas/
│       └── health.py             # HealthResponse schema
├── frontend/
│   └── index.html                # Vanilla JS Kanban-style UI (no build step)
├── tests/
│   ├── conftest.py                # Shared fixtures: client, created_task, storage reset
│   ├── test_tasks.py              # pytest suite (27 tests)
│   └── verify_a.py                # Manual validation script, not collected by pytest
└── docs/
    └── midcourse/                 # Course deliverables and decision records (see section 10)
```

## 9. Project conventions and current limitations

**Conventions:**

* Storage is a plain in-memory `dict`; there is no database or file-backed persistence — all tasks are lost on process restart.
* Status transitions are restricted to: `ToDo` → `InProgress`, `InProgress` → `Done`, `Done` → `InProgress`. Any other pair — including a status "transitioning" to itself (e.g. `ToDo` → `ToDo`) — is rejected with `422 Unprocessable Entity`. **This restriction applies only to** **`PATCH /tasks/{task_id}`** — `POST /tasks` can create a task directly in any status, since there is no prior status to transition from.
* `TaskCreate`/`TaskUpdate` use `extra="forbid"`, so unknown fields in request bodies are rejected.
* Title and tag values are trimmed of surrounding whitespace by Pydantic validators before storage; blank titles and blank tags are rejected.
* CORS is restricted to a fixed allow-list of local dev origins (`http://localhost:5500`, `http://127.0.0.1:5500`, `http://localhost:5173`, and `null` for local file pages), with `allow_credentials=False`.
* A `PATCH` request with no fields set (e.g. `{}`) returns `200` with the task unchanged; `updated_at` is **not** modified in that case.
* Two distinct things produce `422 Unprocessable Entity`, with different `detail` shapes: (a) FastAPI/Pydantic's automatic request validation on `POST`/`PATCH` (e.g. blank title, unknown field, invalid enum value), and (b) the custom status-transition check in `app/business_rules.py` on `PATCH`.

**Current limitations (this repo does not claim any of the following):**

* No authentication or authorization of any kind.
* No database — all data is in-memory and non-persistent.
* No deployment, container orchestration, or production configuration; the Dockerfile is for local/manual container runs only.
* `settings.port` / `settings.app_env` (`app/core/config.py`) are loaded from `.env` but not currently consumed by `app/main.py` or the Dockerfile — changing them has no effect on runtime behavior today. **[VERIFY]**
* `app/models/__init__.py` and `app/storage/.gitkeep` appear to be artifacts of an in-progress package refactor rather than intentional structure. **[VERIFY]**

## 10. Additional documentation / decisions

Design/decision notes for this project live under `docs/midcourse/`:

* `docs/midcourse/mini-adr.md` — ADR covering the due-date and tags feature additions, alternatives considered, and AI suggestions that were rejected.
* `docs/midcourse/user-stories.md` — user stories for this project phase.
* `docs/midcourse/prompt-log.md` — log of AI prompts used during development.
* `docs/midcourse/verification.md` — verification notes.
* `docs/midcourse/reflection.md` — reflection write-up.

See also `CLAUDE.md` for the canonical summary of stack, run/test commands, business rules, and do-not rules used when making AI-assisted edits to this repo.

## Final Project

Branch reviewed: `final-project`

### What this submission demonstrates

* The existing Task Tracker app runs within the intended course scope.
* The local test suite passes with `27 passed in 3.24s`.
* CI is configured to run the pytest suite on push and pull request.
* AI review, security, ownership, and release evidence are documented in `docs/`.
* Final Docker verification was attempted but was blocked by Docker Desktop/WSL/BuildKit infrastructure errors; this is recorded in `docs/release-evidence.md`.

### How to run locally

```bash
uvicorn app.main:app --reload --port 8000
```

### How to run tests

```powershell
.\venv\Scripts\python.exe -m pytest -v
```

Expected result from the verified local run:

```text
27 passed in 3.24s
```

### How to run with Docker

```bash
docker build -t task-tracker-api .
docker run --rm -p 8000:8000 task-tracker-api
```

The final Docker build/run verification was attempted but was blocked by Docker Desktop/WSL/BuildKit infrastructure errors. Therefore, no successful final Docker `/health` result is claimed.

### Evidence files

* `docs/release-evidence.md`
* `docs/final-ai-review.md`
* `docs/ai-playbook.md`
* `docs/module5/ai-governance-playbook.md`

### AI assistance summary

AI assisted with documentation, architecture and security review, CI review, Docker review, and governance work. I verified the work using repository inspection, local tests, `/health`, frontend checks, diff review, and manual security checks. One AI security suggestion was rejected/downgraded when it lacked sufficient repository-specific evidence, while the F1 stored-XSS finding was manually verified.
