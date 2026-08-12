# My Personal AI Coding Playbook

## When I reach for AI first

- For planning and reviewing repository work, I reach for Codex App because it can work with project context and helps me review and govern AI-assisted work.
- For terminal-based coding and delivery work, I reach for Claude Code.
- For reasoning, drafting, or reflection without repository access, I reach for general chat.

## When I do not reach for AI first

- I do not let an AI tool make the final decision about whether a security finding is valid.
- I do not accept an AI-generated change without checking the actual repository evidence.
- I do not give an AI tool information that should not be shared.

## My non-negotiables

- I will never paste `.env` contents, real credentials, API keys or tokens, or production configuration values into an AI coding tool.
- I will not allow AI changes to `app/` during a docs or governance task unless I explicitly approve the specific change.
- I will not treat an AI claim as confirmed when it cannot provide evidence from the repository.

## My review rules

- Before accepting an AI-generated change, I check the actual diff against the task or finding that caused the change.
- I check the cited file and line evidence instead of relying only on the AI's explanation.
- If a security finding does not have enough repo-specific evidence, I mark it as needing evidence or as Noise rather than accepting it without proof.
- I verify tests, CI, Docker, and other release claims before describing them as completed.

## What I am still figuring out

- Which AI tool is most useful for different types of coding work as my projects become larger.
- How much repository context is enough before giving an AI tool a task.
- When a targeted context strategy is sufficient and when broader structured context is needed.

## Decision Card

- **New feature:** Claude Code
- **Code review:** Codex App
- **Debugging:** Claude Code
- **Infrastructure:** Claude Code
- **Never-paste:** `.env` contents, credentials, API keys/tokens, or production configuration.
- **One rule:** I make the final decision by checking the AI's work against actual evidence rather than trusting the AI's answer by itself.

