# Module 3 Debugging Log

## Debugging Log
- What I intentionally broke or what failed: I temporarily introduced a bug by reversing the status-transition validator arguments in the PATCH implementation.
- Failing test name and one-line failure summary: `tests/test_tasks.py::test_patch_valid_transition_todo_to_inprogress_returns_200` failed with `AssertionError: assert 422 == 200`.
- Root cause: The PATCH implementation had the status-transition validator arguments reversed, which caused the transition validation to fail and return a 422 response instead of a 200 response.
- Fix applied and outcome: I restored the original PATCH implementation, and rerunning `pytest tests/test_tasks.py -v` produced 23 passed tests.

## Reflection
GitHub Copilot helped during development by assisting with test creation and implementation changes while I worked through the PATCH edge cases. One place I had to correct or constrain Copilot was making sure the validator arguments were kept in the correct order so the transition logic behaved properly. Inspecting pytest output and code diffs improved the result by making the failure and fix clear instead of relying on guesswork. One habit I will reuse in future modules is checking the failing test output first, then comparing the relevant code change against the original implementation before moving forward.
