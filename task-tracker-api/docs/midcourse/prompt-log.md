# AI-Assisted Prompt Log

## Feature: Due dates

### Prompt 1: Add due-date support to task model

- Prompt used:
  - "Modify ONLY this file. Add support for due_date. Keep existing validation and preserve the current task model structure."

- AI response summary:
  - Suggested adding an optional `due_date` field to the task schemas and keeping compatibility with existing task creation and update behavior.

- What I accepted:
  - Adding an optional due date field.
  - Keeping existing task fields unchanged.
  - Allowing tasks without a due date.

- What I edited:
  - Reviewed the generated changes and kept the implementation consistent with the existing Pydantic models.

- What I rejected:
  - More complex date handling features that were not required for the project.

---

### Prompt 2: Preserve due_date in storage

- Prompt used:
  - "Modify ONLY app/storage.py. Preserve due_date when creating and updating tasks while keeping the existing in-memory storage design."

- AI response summary:
  - Suggested updating storage handling so new task fields are retained when tasks are saved.

- What I accepted:
  - Keeping the existing dictionary-based storage.
  - Saving and returning the new due_date field.

- What I edited:
  - Verified that the changes matched the current storage implementation.

- What I rejected:
  - Replacing the in-memory storage with a database solution.

---

## Feature: Tags / labels

### Prompt 1: Add tags to tasks

- Prompt used:
  - "Modify ONLY this file. Add support for tags. Keep existing validation and preserve the current task model structure."

- AI response summary:
  - Suggested adding a tags field to the task schemas and allowing tasks to store a list of labels.

- What I accepted:
  - Adding tags as an optional field.
  - Keeping tags directly attached to tasks.

- What I edited:
  - Kept the design simple by avoiding a separate tag management system.

- What I rejected:
  - Creating separate tag models, database tables, or tag management endpoints.

---

### Prompt 2: Preserve tags in storage

- Prompt used:
  - "Modify ONLY app/storage.py. Preserve tags when creating and updating tasks while keeping the existing in-memory storage design."

- AI response summary:
  - Suggested updating storage operations to keep the new tags field when tasks are created or updated.

- What I accepted:
  - Maintaining the current storage approach.
  - Saving tags together with the task object.

- What I edited:
  - Verified compatibility with the existing update mechanism.

- What I rejected:
  - More advanced tagging systems that were outside the project scope.

---

## Prompt quality improvement example

### Weak prompt:
- "Add new task features."

### Strong prompt:
- "Update the FastAPI task API to support optional `due_date` and `tags` fields while preserving existing behavior. Keep the current Pydantic models, in-memory storage, and existing tests working."

### AI response summary:
- Provided clearer implementation steps because the requirements, constraints, and existing architecture were specified.

### What I accepted:
- The minimal changes needed to extend the existing application.

### What I edited:
- Adjusted suggestions to match the current project structure.

### What I rejected:
- Suggestions that introduced unnecessary complexity.

---

## Prompt documentation requirements

For each AI-assisted coding prompt, record:

- Prompt used
- AI response summary
- What I accepted
- What I edited
- What I rejected
