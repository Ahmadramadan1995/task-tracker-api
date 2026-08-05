# AI-Assisted Project Reflection

## Project overview

- Project name: Task Tracker API
- Date: *(Enter date)*
- Feature area:
  - Adding due dates and tags to tasks using an AI-assisted workflow.
- AI tools used:
  - Tool 1: GitHub Copilot
  - Tool 2: ChatGPT
  - Tool 3: AI-assisted documentation support

- Goal of AI assistance:
  - The goal was to use AI to accelerate development while still reviewing and validating all generated changes. AI was used to help update models, storage, documentation, and test planning while keeping the existing FastAPI architecture unchanged.

---

## What worked well

One area where AI helped significantly was adding new fields to the existing task system. AI assisted with identifying the required changes in the Pydantic models and storage layer while preserving the existing project structure.

The most useful suggestions were related to adding optional `due_date` and `tags` fields without breaking existing task creation and update behavior. This helped reduce the time needed to understand where changes were required and allowed me to focus on reviewing whether the generated changes matched the project requirements.

AI also helped organize the documentation files, including the user stories, architecture decisions, verification notes, and prompt log. This improved the overall development workflow by providing a clear structure for recording decisions.

---

## Where AI slowed development

AI slowed development when some suggestions were more complex than the requirements needed. For example, some possible solutions introduced additional features or design ideas that were outside the project scope, such as more advanced filtering systems or separate tag management.

Extra time was required to review the suggestions, compare them with the existing codebase, and remove unnecessary complexity. A better approach in the future would be to provide AI with stricter instructions about the current architecture, required features, and limitations before asking for changes.

---

## Review-driven decision

One important decision where my review changed the AI output was keeping the task system simple.

AI suggestions included possibilities for more advanced solutions, but I decided to keep the implementation based on the existing in-memory dictionary storage and current Pydantic models. My review was important because adding unnecessary complexity could have introduced new bugs and made the project harder to maintain.

I also verified AI-generated changes by running tests instead of assuming the output was correct.

---

## Lessons learned

- What worked best with AI assistance:
  - Providing clear prompts with file-specific instructions and project constraints.
  - Using AI for suggestions while manually reviewing and testing every change.

- What to avoid next time:
  - Accepting generated code without checking how it fits the existing project.
  - Using vague prompts that allow unnecessary features to be introduced.

- How this experience changes my future AI-assisted workflow:
  - I will continue using AI as a development assistant, but I will provide more detailed context, review suggestions carefully, and rely on automated tests to confirm changes.

---

## Follow-up actions

- Next documentation updates:
  - Complete final verification notes and ensure all project documentation matches the final implementation.

- Tests or verification to add:
  - Continue investigating the remaining browser validation issue with tags and perform final regression testing.

- Process improvement ideas for future AI-assisted work:
  - Start with smaller, focused prompts, verify changes after each step, and maintain a clear record of accepted, edited, and rejected AI suggestions.
