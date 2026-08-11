# Technical Decision Note: Status Transition Rules

**Project:** Module 4 Task Tracker
**Status:** DRAFT
**Scope:** `app/business_rules.py`, `app/models.py::TaskStatus`, `app/main.py::update_task` / `create_task`

## 1. Context

The Task Tracker models task status as a three-value enum (`app/models.py::TaskStatus`): `ToDo`, `InProgress`, `Done`. Rather than allowing a task's status to be set to any value at any time, the project restricts which status-to-status changes are allowed when a task is updated.

This is implemented as a small, standalone module, `app/business_rules.py`, containing a single frozenset of allowed `(current, new)` pairs (`VALID_TRANSITIONS`) and a single function, `validate_status_transition(current, new)`, that raises an `HTTPException(422)` if the requested pair isn't in that set. The allowed pairs are:

- `ToDo → InProgress`
- `InProgress → Done`
- `Done → InProgress`

Any other pair — including a status "changing" to itself (e.g. `ToDo → ToDo`) — is rejected, since same-status pairs are not present in `VALID_TRANSITIONS`.

This check is invoked from exactly one place: `app/main.py::update_task` (the `PATCH /tasks/{task_id}` handler), and only when the request body includes a `status` field. `app/main.py::create_task` (`POST /tasks`) never calls it — a new task can be created with any `TaskStatus` value directly, since there is no "current status" to transition from. This scoping is documented in `CLAUDE.md` and `README.md` §9.

## 2. Decision

Status transitions are enforced as an explicit, hardcoded allow-list (`VALID_TRANSITIONS`), checked in a dedicated `business_rules.py` module, invoked only on `PATCH /tasks/{task_id}` when `status` is present in the request body. `POST /tasks` is exempt — task creation may set any status directly. Invalid transitions return `422 Unprocessable Entity` with a `detail` message listing the allowed transitions.

## 3. Alternatives Considered

- **A general finite-state-machine (FSM) library.** Rejected as overkill for a 3-state, 3-transition graph in a learning project.
- **Putting the allowed-transitions logic on the `TaskStatus` enum itself** (e.g. a `next_states()` method). Rejected to keep the enum a plain value type and keep business/workflow logic out of the data model.
- **Enforcing the check as a Pydantic validator on `TaskUpdate`.** Rejected: a Pydantic validator only sees the incoming payload, not the task's currently stored status, so the "current" side of the transition isn't available without extra plumbing (e.g. Pydantic v2 validation context). [VERIFY] whether this was actually evaluated and rejected for that reason, or simply not considered.
- **Enforcing transition rules at creation time too** (e.g. forbidding `POST /tasks` with `status: "Done"`). Not adopted — creation is currently unrestricted with respect to status.
- **Returning a different HTTP status for invalid transitions** (e.g. `409 Conflict`) instead of reusing `422`. Not adopted. [VERIFY] the actual reason `422` was chosen over `409` — I don't have evidence of the original rationale; do not treat this as a documented decision.

## 4. Trade-offs

DRAFT - REWRITE IN MY OWN WORDS

- The allow-list is simple, has no external dependency, and is exhaustively testable (only 9 possible `(current, new)` pairs total, 3 of which are valid).
- The "same status is invalid" rule is implicit — it holds only because no `(X, X)` pair appears in `VALID_TRANSITIONS` — rather than being stated as its own rule. A future maintainer editing the set could reintroduce a same-status pair without realizing it changes behavior.
- Transition validation is asymmetric between `POST` and `PATCH` (enforced only on the latter). This is intentional per the current design but is easy for a new contributor to miss or "fix" unintentionally.
- Reusing `422` for both malformed-request errors (from Pydantic) and business-rule violations (from `business_rules.py`) means a client can only tell them apart by reading the `detail` text, not by status code. [VERIFY] whether this ambiguity has caused any real friction for frontend/test consumers.

## 5. Consequences

- Adding a new status value or transition requires edits in at least two places: `TaskStatus` in `app/models.py` and `VALID_TRANSITIONS` in `app/business_rules.py`, plus corresponding tests.
- Because the check lives in one pure function, it can be unit-tested directly without going through the HTTP layer. `tests/test_tasks.py` already exercises the main transition paths, confirmed by name: `test_patch_valid_transition_todo_to_InProgress_returns_200`, `test_patch_done_to_InProgress_transition_returns_200`, `test_patch_invalid_transition_todo_to_done_returns_422`, and `test_patch_same_status_returns_422`.
- There is no persistence layer (in-memory `dict` only) and no authentication, so this decision has no bearing on audit trails or on who is allowed to trigger a transition — anyone able to reach `PATCH /tasks/{task_id}` can drive any valid transition.
- This app does not implement auth, a database, deployment, or production hardening of any kind; this decision does not change that.

## 6. Open Questions

DRAFT - REWRITE IN MY OWN WORDS

- Should `POST /tasks` be restricted so new tasks can only be created in `ToDo`, so no task ever enters the system in `Done`/`InProgress` without passing through a validated transition?
- Should invalid transitions return `409 Conflict` instead of `422`, to distinguish "malformed request" from "well-formed request that violates a state rule"? [VERIFY]
- Is a transition audit trail (who changed status, when) needed, given there's currently no persistence at all?
- Should the transition set become data-driven/configurable instead of hardcoded, if more statuses or workflows are anticipated later in the course?

I would do this differently by...
