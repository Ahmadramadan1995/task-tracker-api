ADR: Task Tracker Feature Extension
Status
Accepted

Context
This FastAPI task tracker is being extended with two small, mid-course features:

1.Due dates with overdue detection/filtering
2.Tags/labels

Implementation decisions:
- Due dates will be added directly to the existing Task object.
- Tags will be stored with the task instead of creating a separate tag management system.
- Existing API behavior will remain unchanged for tasks without new fields.

Decision
Implement both features as lightweight task-level extensions rather than introducing new domain entities.

due_date is added as an optional ISO 8601 datetime field on tasks.
overdue is derived at runtime by comparing due_date against current UTC time.
Task listing supports overdue=true|false filtering and optional due-date sorting.
tags is added as an optional list of strings on tasks.
Task listing supports filtering by a single tag query parameter.

Implementation decisions
Keep the task model flat: store due dates and tags directly on tasks.
Use simple API query parameters for filtering rather than a complex search DSL.
Normalize date comparisons in UTC for consistent overdue detection.
Accept empty or missing tags, allowing tasks without labels.
Avoid separate tag management or persistence layers at this stage.

Alternatives considered
Creating a dedicated Tag model and many-to-many relationship.
Building a separate overdue-status resource or scheduler.
Adding full search/filter query syntax for tags and date ranges.
Supporting tag creation/listing endpoints first.

AI suggestions rejected
Generating a full tag entity with metadata and tag CRUD endpoints: rejected to keep scope small.
Using local timezone-aware overdue logic per user: rejected in favor of a consistent UTC comparison.
Adding advanced filtering like due_before, due_after, or multiple tag matching: rejected because it expands the feature beyond mid-course scope.
Implementing tag suggestions or automatic task classification: rejected as unnecessary complexity for the current project phase.

Reasons for keeping the design simple
Preserves the project's current minimal architecture and avoids over-engineering.
Makes the feature easy to implement, test, and review within a short course timeline.
Ensures the API stays lightweight and still supports the core task-tracking workflow.
Leaves room for a future iteration if tag management or richer date filtering is later required.
7:5