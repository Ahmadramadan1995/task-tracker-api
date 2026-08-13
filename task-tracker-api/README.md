# Task Tracker API

A minimal REST API built with **Python**, **FastAPI**, and **Pydantic**, developed as the Module 4 mid-course project in an AI-assisted coding course.

This project implements a Task Tracker application with:

* Task CRUD operations
* Optional due dates
* Optional task tags
* In-memory storage
* Automated testing with pytest
* Simple HTML frontend
* Health check endpoint

The project was developed using an AI-assisted workflow, with generated suggestions reviewed and verified through repository inspection, testing, documentation review, and manual checks.

This repo is a learning project. It intentionally does **not** include authentication, a persistent database, or any deployment/production configuration.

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
10. [Additional documentation and decisions](#10-additional-documentation-and-decisions)
11. [Final Project](#final-project)

## 1. Project overview

Tasks are managed through a FastAPI REST API and stored in an in-memory dictionary (`app/storage.py`). The application supports creating, retrieving, filtering, partially updating, and deleting tasks, with validation enforced through Pydantic models and business rules for status transitions.

Feature set:

* Task CRUD (`POST`, `GET`, `PATCH`, `DELETE` on `/tasks`)
* Optional `due_date` field, with `overdue` filtering on list
* Optional `tags` field, with single-tag filtering on list
* Restricted status transitions (`ToDo` → `InProgress` → `Done` → `InProgress`)
* A minimal vanilla-JS frontend (`frontend/index.html`) that talks to the API
* Automated tests with pytest
* Health endpoint at `/health`

**Not included** by design at this stage of the course:

* Authentication
* Authorization
* Database persistence
* Cloud or production deployment
* Real-time notifications
* Production orchestration

## 2. Prerequisites

* Python 3.11
* `pip`
* Docker Desktop — only needed for the Docker section

Python 3.11 matches the version used by the CI workflow and Docker configuration.

## 3. Local setup

Run these commands from the repo root (`task-tracker-api/`).

### Windows PowerShell

Create a virtual environment:

    python -m venv venv

Activate it:

    venv\Scripts\Activate.ps1

Install dependencies:

    pip install -r requirements.txt

### Linux/macOS

Create a virtual environment:

    python3 -m venv venv

Activate it:

    source venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

## 4. Run the app locally

Start the FastAPI server:

    uvicorn app.main:app --reload --port 8000

The API is available at:

    http://127.0.0.1:8000

### Interactive API documentation

With the server running, open:

    http://127.0.0.1:8000/docs

### Health check

Open:

    http://127.0.0.1:8000/health

The endpoint should return HTTP 200 and a JSON response containing:

    {
      "status": "ok",
      "timestamp": "..."
    }

The `/health` endpoint was successfully verified during the final project review.

### Frontend

With the backend running, open:

    frontend/index.html

directly in a browser.

The frontend is a simple vanilla-JavaScript Kanban-style interface that communicates with the API. The frontend was manually checked during the final project review, including the visible board and create/edit flow.

## 5. Run tests

Run the full pytest suite:

    .\venv\Scripts\python.exe -m pytest -v

The verified local result was:

    27 passed in 3.24s

The project also contains a standalone validation script:

    python -m tests.verify_a

This script is not collected as part of the normal pytest suite because it is a manual/print-based validation script rather than a standard `test_*.py` pytest module.

## 6. Run with Docker

The repository contains a two-stage Dockerfile.

The runtime image uses a slim Python base image and runs the application as a non-root `app` user.

### Build the image

From the repo root:

    docker build -t task-tracker:dev .

The final project review confirmed that the image `task-tracker:dev` was successfully built after Docker BuildKit/buildx became available.

### Run the container

    docker run -d --name tt-dev -p 8000:8000 task-tracker:dev

### Check that the container is running

    docker ps

The expected container is named:

    tt-dev

and port `8000` is mapped to the host.

### Check the health endpoint

    curl.exe -i http://localhost:8000/health

The final Docker verification returned HTTP 200 OK.

The verified response was:

    {
      "status": "ok",
      "timestamp": "2026-08-13T16:46:39.264001+00:00"
    }

### Stop the container

    docker stop tt-dev

### Docker verification notes

The final verification confirmed:

* The Docker image `task-tracker:dev` was successfully built.
* The `tt-dev` container started successfully.
* Port `8000` was exposed and mapped correctly.
* `/health` returned HTTP 200 OK.
* The Dockerfile defines an `app` user and uses `USER app`.
* `.dockerignore` excludes `.env` and `.env.*` from the Docker build context.
* The runtime image contains the application code required to run the API and does not copy the repository's tests, frontend, or documentation into the runtime image.
* The container was stopped after verification.

The verification did **not** include a separate runtime `id` check to independently confirm the active container user.

The verification also did **not** include a separate final-image secret scan. The repository-level check confirmed that `.dockerignore` excludes `.env` and `.env.*`.

This Docker configuration is intended for local/manual container verification only. It does not represent a production deployment configuration.

## 7. CI workflow summary

The workflow file is:

    .github/workflows/ci.yml

The workflow is part of the repository's GitHub Actions configuration.

The workflow:

* Runs on `push`
* Runs on `pull_request`
* Uses `ubuntu-latest`
* Sets up Python 3.11
* Installs dependencies from `requirements.txt`
* Runs the pytest suite

The test command used by CI is:

    python -m pytest -v

The workflow does not use:

* `continue-on-error`
* `|| true`
* skipped pytest execution

The `final-project` branch was pushed to GitHub and the resulting GitHub Actions CI run was confirmed green and successful.

CI intentionally focuses on the project's automated test suite. It does not perform Docker deployment, production deployment, or infrastructure orchestration.

## 8. Project structure

    task-tracker-api/
    ├── .dockerignore
    ├── .env.example
    ├── Dockerfile
    ├── README.md
    ├── requirements.txt
    ├── app/
    │   ├── main.py
    │   ├── models.py
    │   ├── models/
    │   │   └── __init__.py
    │   ├── business_rules.py
    │   ├── storage.py
    │   ├── storage/
    │   │   └── .gitkeep
    │   ├── core/
    │   │   └── config.py
    │   ├── api/
    │   │   └── routes/
    │   │       └── health.py
    │   └── schemas/
    │       └── health.py
    ├── frontend/
    │   └── index.html
    ├── tests/
    │   ├── conftest.py
    │   ├── test_tasks.py
    │   └── verify_a.py
    └── docs/
        ├── ai-playbook.md
        ├── final-ai-review.md
        ├── release-evidence.md
        └── midcourse/

## 9. Project conventions and current limitations

### Conventions

* Storage is an in-memory `dict`; there is no database or file-backed persistence.
* Tasks are lost when the application process restarts.
* Status transitions are restricted to:
  * `ToDo` → `InProgress`
  * `InProgress` → `Done`
  * `Done` → `InProgress`
* Invalid status transitions are rejected by the business-rule validation.
* `TaskCreate` and `TaskUpdate` reject unknown request fields.
* Title and tag values are validated and trimmed before storage.
* CORS is restricted to the configured local development origins.
* A PATCH request with no fields set leaves the task unchanged.
* FastAPI/Pydantic validation errors and custom business-rule errors can both return HTTP 422, but their response details differ.

### Current limitations

This repository intentionally does not claim to provide:

* Authentication
* Authorization
* Database persistence
* Cloud deployment
* Production orchestration
* Production infrastructure
* Real-time notifications

The Dockerfile is intended for local/manual container verification.

Environment configuration exists in `app/core/config.py`, but the current application startup command and Docker command explicitly control the runtime port.

## 10. Additional documentation and decisions

The repository contains additional course and governance documentation under `docs/`.

Important final-project evidence files include:

* `docs/release-evidence.md`
* `docs/final-ai-review.md`
* `docs/ai-playbook.md`
* `docs/module5/ai-governance-playbook.md`

Additional course documentation may be found under:

    docs/midcourse/

These documents record design decisions, AI-assisted development work, verification activities, security review, release evidence, and responsible AI-use practices.

`AGENTS.md` contains repository-specific guidance and AI-assisted coding guardrails.

## Final Project

Branch reviewed:

    final-project

### What this submission demonstrates

* The existing Task Tracker application remains within the intended course scope.
* The local application runs successfully.
* The `/health` endpoint was verified successfully.
* The frontend was manually checked.
* The full local pytest suite passed with 27 tests.
* CI runs the pytest suite on push and pull request.
* The final `final-project` GitHub Actions run was confirmed green.
* Docker was successfully built and run during final verification.
* The Docker `/health` endpoint returned HTTP 200.
* The Dockerfile defines a non-root `app` user.
* `.dockerignore` excludes `.env` and `.env.*`.
* AI review, security review, ownership, and release evidence are documented in `docs/`.
* The repository was reviewed for unnecessary changes and secrets before finalization.

### How to run locally

    uvicorn app.main:app --reload --port 8000

### How to run tests

    .\venv\Scripts\python.exe -m pytest -v

Verified result:

    27 passed in 3.24s

### How to run with Docker

    docker build -t task-tracker:dev .
    docker run -d --name tt-dev -p 8000:8000 task-tracker:dev
    curl.exe -i http://localhost:8000/health
    docker stop tt-dev

The final Docker verification produced HTTP 200 from `/health`.

### Evidence files

* `docs/release-evidence.md`
* `docs/final-ai-review.md`
* `docs/ai-playbook.md`
* `docs/module5/ai-governance-playbook.md`

### AI assistance summary

AI assisted with documentation, architecture review, security review, CI review, Docker troubleshooting, and governance documentation.

The work was reviewed through repository inspection, local testing, `/health` verification, frontend checking, Docker verification, Git diff review, CI verification, and manual security checks.

AI suggestions were not accepted blindly. Suggestions were graded, verified against repository evidence, corrected when necessary, or rejected when they lacked sufficient evidence.

The final repository reflects human review and ownership of the submitted work.