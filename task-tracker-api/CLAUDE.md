# CLAUDE.md

This file provides guidance for AI-assisted edits and reviewers working on the Module 4 Task Tracker project. It summarizes the exact stack, run/test commands used in the course, architecture pointers, business rules, UI states, CORS notes, and non-goals.

1) Tech stack
- Python 3.11
- FastAPI (project dependency present)
- Pydantic v2 (project dependency: pydantic==2.9.2)
- Uvicorn (project dependency present)
- pytest (test framework used in this repo; not pinned in requirements.txt) [VERIFY]
- httpx (commonly used for FastAPI testing; not present in requirements.txt) [VERIFY]
- Vanilla JavaScript frontend present at frontend/index.html

2) Run command (exact, used in this course)
uvicorn app.main:app --reload --port 8000

3) Test command (exact, used in this course)
pytest -v

4) Architecture summary
- Backend entrypoint: app/main.py — FastAPI app and route registration.
- Pydantic models: app/models.py (TaskCreate, TaskUpdate, TaskResponse, TaskStatus, TaskPriority).
- Business rules and status transition validation: app/business_rules.py.
- In-memory storage and CRUD helpers: app/storage.py.
- Small router example: app/api/routes/health.py and app/schemas/health.py (included via app.include_router).
- Config loader: app/core/config.py.
- Frontend: frontend/index.html (single-file vanilla JS UI).
- Tests: tests/test_tasks.py, tests/conftest.py and tests/verify_a.py.

5) Business rules (exact as implemented)
- Task status values (from app/models.py): ToDo, InProgress, Done.
- Valid status transitions (from app/business_rules.py):
	- ToDo -> InProgress
	- InProgress -> Done
	- Done -> InProgress
- Same-status transitions are considered invalid by the implementation (the code rejects any (current, new) pair not in VALID_TRANSITIONS).

6) UI states and CORS notes
- Frontend UI states (from frontend/index.html): `boardState` uses the values "loading", "empty", "ready", and "error". The UI presents status columns for "ToDo", "InProgress", and "Done".
- Frontend uses a simple Kanban-style vanilla JavaScript single file at frontend/index.html. It calls the backend at http://localhost:8000 by default (`API_BASE`).
- CORS (from app/main.py): allowed origins are:
	- http://localhost:5500
	- http://127.0.0.1:5500
	- http://localhost:5173
	- null
	(methods/headers: all allowed; allow_credentials=False)

7) Do-not rules (project constraints)
- Do not add authentication to the app without prior agreement.
- Do not introduce a persistent database or change the in-memory storage model without explicit approval.
- Do not add deployment or cloud infrastructure steps to the repo without prior discussion.
- Do not perform major UI redesigns or add large frontend frameworks; the frontend is intentionally a minimal vanilla JS demo.

Notes and verification flags
- Pydantic is pinned in requirements.txt to 2.9.2 (v2); FastAPI, Uvicorn versions are present in requirements.txt. pytest and httpx are not pinned in requirements.txt; include them in dev deps if desired. Marked with [VERIFY] above where appropriate.

If you'd like, I can now apply this change to CLAUDE.md (write the file), or adjust wording/level of detail — tell me to "apply" or request edits.
