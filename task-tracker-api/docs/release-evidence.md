# Release Evidence

## Baseline

- Branch: `final-project`
- Date: 2026-08-11
- Local app run command: `uvicorn app.main:app --reload --port 8000`
- `/health` result: HTTP 200 OK; response included `{"status":"ok","timestamp":"2026-08-11T15:27:23.694469+00:00"}`
- Frontend check: `frontend/index.html` was opened and the Kanban board/create-edit flow was confirmed visible and working.
- Test command: `.\venv\Scripts\python.exe -m pytest -v`
- Test result: `27 passed in 3.24s`

## CI evidence

- Workflow file: `.github/workflows/ci.yml`
- Latest run link or note: Pending GitHub Actions verification.
- Test command used by CI: `python -m pytest -v`
- Shortcut check: No `continue-on-error`, no `|| true`, and pytest is not skipped.

## Docker evidence

- Build command: `docker build -t task-tracker-api .` was attempted but final verification was blocked by a TLS handshake timeout while resolving `docker.io/docker/dockerfile:1`. An alternative BuildKit syntax attempt reached BuildKit but returned HTTP 500 from the Docker Desktop Linux engine.
- Run command: Not completed because the Docker Desktop Linux engine became unavailable after the build failures.
- `/health` check: Not performed against a final Docker container because the Docker engine was unavailable.
- Non-root check: Dockerfile uses the `app` user and `USER app`.
- No-baked-secrets check: `.dockerignore` excludes `.env` and `.env.*`; final image contents were not inspected because the final image could not be built.

## Documentation claim-vs-reality log

| Claim checked | Evidence used | Result | Change made, if any |
| ------------- | ------------- | ------ | ------------------- |
| CI runs the test suite from the nested project directory | `.github/workflows/ci.yml` | Confirmed | None |
| Local test suite passes | Pytest result | Confirmed: 27 passed in 3.24s | None |
| `.env` is not tracked | `git ls-files .env` and `.gitignore` | Confirmed | None |
| Docker release behavior | Docker build/run verification | Pending | None |


