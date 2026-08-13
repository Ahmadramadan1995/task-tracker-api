# Release Evidence

## Baseline

- Branch: `final-project`
- Date: 2026-08-13
- Local app run command: `uvicorn app.main:app --reload --port 8000`
- `/health` result: HTTP 200 OK; the endpoint was successfully verified during final project review.
- Frontend check: `frontend/index.html` was opened and the Kanban board/create-edit flow was confirmed visible and working.
- Test command: `.\venv\Scripts\python.exe -m pytest -v`
- Test result: `27 passed in 3.24s`

## CI evidence

- Workflow file: `.github/workflows/ci.yml`
- Latest run: GitHub Actions on `final-project` completed successfully with a green status.
- Test command used by CI: `python -m pytest -v`
- Shortcut check: No `continue-on-error`, no `|| true`, and pytest is not skipped.

## Docker evidence

- Build result: Docker image `task-tracker:dev` was successfully built using the Docker BuildKit/buildx workflow after the initial Docker build issue was resolved.
- Run command: `docker run -d --name tt-dev -p 8000:8000 task-tracker:dev`
- Container result: Container `tt-dev` started successfully and exposed port `8000`.
- `/health` check: HTTP 200 OK; response was `{"status":"ok","timestamp":"2026-08-13T16:46:39.264001+00:00"}`.
- Non-root configuration check: The Dockerfile defines the `app` user and uses `USER app`. A separate runtime `id` check was not performed.
- No-baked-secrets check: `.dockerignore` excludes `.env` and `.env.*`. A separate final-image secret scan was not performed.
- Runtime contents check: The Dockerfile copies the application code required to run the API and does not copy the repository's tests, frontend, or documentation into the runtime image.
- Cleanup: Container `tt-dev` was stopped after verification.

## Documentation claim-vs-reality log

| Claim checked | Evidence used | Result | Change made, if any |
| ------------- | ------------- | ------ | ------------------- |
| CI runs the test suite from the nested project directory | `.github/workflows/ci.yml` | Confirmed | None |
| Local test suite passes | Pytest result | Confirmed: 27 passed in 3.24s | None |
| `.env` is not tracked | `git ls-files .env` and `.gitignore` | Confirmed | None |
| Docker image builds successfully | Docker build output | Confirmed | README/release evidence updated to reflect successful final build |
| Docker container starts successfully | `docker ps` and container verification | Confirmed | README/release evidence updated to reflect successful final run |
| Docker `/health` works | `curl.exe -i http://localhost:8000/health` | Confirmed: HTTP 200 OK | README/release evidence updated with final verification |
| Dockerfile configures non-root execution | `Dockerfile` contains `USER app` | Confirmed as configuration | No separate runtime `id` check claimed |
| Docker build context excludes environment files | `.dockerignore` | Confirmed | No separate final-image secret scan claimed |

## Final verification status

The final project verification confirmed successful local application testing, frontend checking, CI verification, Docker image build, Docker container startup, and Docker `/health` verification.

The Docker verification was therefore completed for the build, run, port mapping, and health endpoint.

Two additional checks were not performed separately:

1. A runtime `id` command inside the final container was not performed, so non-root execution is documented as a Dockerfile configuration fact rather than an independently observed runtime result.
2. A separate final-image secret scan was not performed. The repository-level `.dockerignore` check confirmed that `.env` and `.env.*` are excluded from the Docker build context.

These limitations are intentionally stated rather than presented as completed checks.

## Release decision

The `final-project` branch contains the verified project and supporting evidence for the course submission.

The release evidence supports the following verified claims:

- Local application startup works.
- `/health` returns HTTP 200.
- The frontend was manually checked.
- The local pytest suite passes with 27 tests.
- GitHub Actions CI completes successfully.
- The Docker image builds successfully.
- The Docker container starts successfully.
- Port `8000` is mapped correctly.
- Docker `/health` returns HTTP 200.
- The Dockerfile configures the application to use the non-root `app` user.
- `.dockerignore` excludes `.env` and `.env.*`.

Claims that were not independently tested, such as a runtime `id` check or a final-image secret scan, are not presented as completed verification.