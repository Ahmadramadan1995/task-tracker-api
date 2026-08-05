Due dates with overdue detection/filtering
1.As a user, I want to assign a due date to a task so I can track when it must be completed.

Acceptance criteria:
I can add or update a task with a due_date.
The API stores the due date in ISO 8601 format.
Returning task details includes the due date field.

2.As a user, I want to see whether a task is overdue so I know which tasks need immediate attention.

Acceptance criteria:
Tasks with due_date before the current date/time are marked as overdue.
Tasks with no due date are not considered overdue.
The API response exposes an overdue boolean for each task.

3.As a user, I want to filter tasks by overdue status so I can view only overdue or only current tasks.

Acceptance criteria:
The task list endpoint accepts a query parameter like overdue=true or overdue=false.
When overdue=true, only overdue tasks are returned.
When overdue=false, only tasks that are not overdue are returned.

4.As a user, I want to sort tasks by due date so I can see the soonest deadlines first.

Acceptance criteria:
The task list endpoint supports sorting by due date ascending.
Tasks without a due date appear after dated tasks when sorting ascending.
The task list still works when no sort parameter is provided.

AI assumption corrected:

I assume due dates are stored and compared in UTC or a consistent timezone format so overdue detection is reliable. If the existing project currently uses local time, the implementation should normalize due dates for comparison.



Tags/labels

1.As a user, I want to add one or more tags to a task so I can categorize tasks by topic or priority.

Acceptance criteria:
Tasks can include a tags array when created or updated.
The API persists tags along with the task.
Returned task details include the tags list.

2.As a user, I want to view tasks filtered by a tag so I can focus on related work items.

Acceptance criteria:
The task list endpoint accepts a query parameter like tag=home or tag=urgent.
When a valid tag is provided, only tasks containing that tag are returned.
Filtering by a tag does not remove tasks with other tags, only tasks that include the requested tag.

3.As a user, I want to update tags for an existing task so I can change its classification over time.

Acceptance criteria:
The update task endpoint allows replacing the tags array.
Existing tags are replaced or removed according to the request body.
The response reflects the updated tag set.

4.As a user, I want a task with no tags to be valid so I can still use the task tracker without labeling everything.

Acceptance criteria:
Creating or updating a task may omit the tags field or set it to an empty list.
Tasks without tags are accepted and stored.
The returned task details include tags: [] or omit tags consistently.


AI assumption corrected:

I assume the project does not require a separate tag management entity or tag hierarchy; tags are simple text labels attached directly to tasks. If the app later needs tag metadata, that should be handled in a follow-up feature.

AI initially assumed every task must have a due date.
I corrected this because the requirement says due_date should be optional, so existing tasks must continue working without dates.

AI suggested a complex database table for tags.
I chose a simpler implementation because this project does not need advanced tag management.
