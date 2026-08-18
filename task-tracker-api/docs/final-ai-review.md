# Final AI Review and Ownership Evidence

## Human ownership

* I reviewed the AI-assisted work against the actual repository evidence before accepting it.
* I did not treat AI claims as confirmed without checking the relevant files, diffs, test results, or runtime evidence.
* I kept the Module 5 governance and review work in `docs/` and did not make application-code changes as part of the documentation/governance work.
* I remain responsible for the final decisions about the AI-assisted work and the evidence reported in this document.

## AI-assisted review evidence

* `AGENTS.md` documents the repository scope, business rules, run/test commands, and Module 5 guardrails.
* `docs/architecture.md` records the comparison and decision between the proposed architecture strategies.
* `docs/ai-playbook.md` records my personal rules for using and reviewing AI-assisted coding.
* `docs/module5/ai-governance-playbook.md` records the Module 5 governance rules and ownership decision card.
* `docs/release-evidence.md` records the evidence collected for local testing, CI, Docker, and release claims.
* The final code-review target was the real changed file `.github/workflows/ci.yml`, which was modified in commit `79d7079` (`Fix CI workflow for final project`).

## Verification performed

* Local application `/health` returned HTTP 200 OK.
* The frontend Kanban board and create/edit flow were opened and confirmed visible and working.
* The local pytest suite completed with `27 passed in 3.24s`.
* The CI workflow was inspected and confirmed to run `python -m pytest -v` on push and pull request.
* `.env` was confirmed not to be tracked.
* `frontend/index.html` was inspected at the `innerHTML` locations relevant to the stored-XSS security review.
* Docker image `task-tracker:dev` was successfully built.
* Docker container `tt-dev` started successfully with port `8000` mapped.
* Docker `/health` returned HTTP 200 OK with the recorded response in `docs/release-evidence.md`.
* Docker verification was therefore completed for the image build, container startup, port mapping, and `/health` endpoint.
* A separate runtime `id` check inside the final container was not performed.
* A separate final-image secret scan was not performed; repository-level `.dockerignore` evidence was checked instead.

## AI code-review mini-log

The code-review target was the real changed file `.github/workflows/ci.yml`. The review focused on the CI workflow's correctness, test execution, and reproducibility.

| Finding | AI review comment                                                                                                                          | Grade    | Human verification / decision                                                                                                                               |   |                                   |
| ------- | ------------------------------------------------------------------------------------------------------------------------------------------ | -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- | - | --------------------------------- |
| C1      | The workflow should pin the Python version used by CI so that the test environment matches the project's Python requirement.               | Accepted | The workflow uses `actions/setup-python@v5` with `python-version: "3.11"`. This matches the project's Python 3.11 requirement.                              |   |                                   |
| C2      | The CI job should install the repository dependencies before running pytest rather than relying on packages already present on the runner. | Accepted | The workflow runs `python -m pip install -r requirements.txt` before `python -m pytest -v`. Dependency installation is therefore explicit and reproducible. |   |                                   |
| C3      | The test command should fail the workflow when tests fail and should not suppress errors or skip the test suite.                           | Accepted | The workflow directly runs `python -m pytest -v`. There is no `continue-on-error`, `                                                                        |   | true`, or skipped pytest command. |

### Code-review decision

The three AI-assisted code-review comments were checked against the actual `.github/workflows/ci.yml` file and the repository's CI evidence. The final workflow keeps Python 3.11 explicit, installs dependencies from `requirements.txt`, and runs pytest directly. No unrelated application-code change was accepted as part of this review.

## Separate AI security mini-review

The security review was kept separate from the CI code review. It did not reuse the code-review findings as security findings.

| Finding | Repository evidence                                                                                                                                                        | Grade          | Reason                                                                                                                                                                                                            | Next action                                                                                                       |
| ------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| S1      | `frontend/index.html` contains the three `innerHTML` locations reviewed at lines `708`, `838`, and `860`.                                                                  | Valid          | The finding is repository-specific and the cited locations were manually inspected. The review identified unsafe interpolation into `innerHTML`, making this a concrete stored-XSS concern.                       | Keep the verified finding and ensure the reviewed change remains limited to the identified unsafe interpolations. |
| S2      | `.github/workflows/ci.yml` installs dependencies from `requirements.txt` and runs pytest directly. No workflow step was found that intentionally suppresses test failures. | Noise          | The repository evidence does not support treating CI test execution itself as a security vulnerability. The workflow provides a normal dependency-install and test-execution path.                                | No security change required from this finding.                                                                    |
| S3      | `.dockerignore` excludes `.env` and `.env.*`; `docs/release-evidence.md` records that a separate final-image secret scan was not performed.                                | Needs evidence | Repository-level exclusion is useful evidence, but it does not independently prove that no secret exists in the final image. The evidence is therefore insufficient to claim a completed image-level secret scan. | Do not claim a final-image secret scan was completed. Keep the limitation explicitly documented.                  |

## Manual security check

I manually checked the repository evidence rather than accepting AI security findings on their own.

For the stored-XSS review, I inspected the cited `innerHTML` locations in `frontend/index.html` and checked that the proposed change was limited to the three unsafe interpolations identified by the review.

I also verified that:

* `.env` is not tracked by the repository.
* `.dockerignore` excludes `.env` and `.env.*`.
* The Dockerfile configures the application to use the non-root `app` user.
* The CI workflow does not suppress pytest failures.
* No claim of a separate final-image secret scan is made because that scan was not performed.

## Rejected or corrected AI output

During the Module 5 review, unsupported security concerns were not treated as confirmed vulnerabilities. Findings without sufficient repository-specific evidence were downgraded rather than converted into unnecessary code changes.

The stored-XSS finding was retained because its cited `frontend/index.html` locations could be inspected directly. The CI review was handled separately against the real `.github/workflows/ci.yml` change.

## Three AI usage rules

1. **Never paste:** `.env` contents, real credentials, API keys, tokens, or production configuration values.
2. **Always verify:** the AI-proposed diff against the actual repository files and cited evidence before accepting it.
3. **Record AI contributions by:** keeping AI-generated findings and documentation in `docs/` and requiring file/line evidence for repository claims.

## Final verification status

The project verification and supporting evidence were completed.

The verified evidence includes:

* Local application startup and `/health` verification.
* Frontend manual verification.
* `27 passed in 3.24s` from the local pytest suite.
* Successful GitHub Actions CI verification.
* Successful Docker image build.
* Successful Docker container startup.
* Correct port `8000` mapping.
* Successful Docker `/health` verification with HTTP 200.
* Dockerfile configuration using the non-root `app` user.
* `.dockerignore` exclusion of `.env` and `.env.*`.

Two checks were not independently performed and are therefore not claimed as completed:

1. A runtime `id` command inside the final Docker container was not performed. Non-root execution is therefore documented as a Dockerfile configuration fact rather than an independently observed runtime result.
2. A separate final-image secret scan was not performed. The repository-level `.dockerignore` check confirmed that `.env` and `.env.*` are excluded from the Docker build context.

These limitations are intentionally stated rather than presented as completed checks.

## Final ownership decision

I remain responsible for the final decision about whether the AI-assisted work is correct and acceptable.

AI suggestions are treated as review inputs rather than proof. I verify important claims against repository files, tests, diffs, CI results, and available runtime evidence. Unsupported AI findings are downgraded or rejected rather than turned into unnecessary changes.

The final submission is my responsibility, including the decision to report only the Docker checks that were actually verified and to explicitly document the two Docker checks that were not independently performed.

## Final submission status

The project verification and supporting evidence were completed, and this document was revised to resolve the evidence inconsistencies identified during grading.

The final branch contains the verified project and supporting documentation. The final evidence does not leave Docker verification marked as incomplete, and no outstanding verification checklist is presented as unfinished.
