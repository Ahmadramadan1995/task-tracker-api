# My Module 5 AI Governance Playbook

## What I will never paste

I will never paste `.env` contents, real credentials, API keys or tokens, or production configuration values into an AI coding tool. During the course, I saw that even a local `.env` file can contain information that should not be shared. The security review also showed me that I should not treat something as safe just because it looks harmless.

## What I will always verify before accepting

Before accepting an AI-proposed diff, I will check that it changes only what the finding or task actually requires. For the stored-XSS finding (F1) in `frontend/index.html`, I checked the proposed diff against the cited lines myself and confirmed that it changed only the three unsafe `innerHTML` interpolations.

## How I will record AI contributions

I will keep AI-generated documentation and findings in `docs/` rather than mixing them with application code, and I will require file and line evidence before treating an AI claim as confirmed. During the Module 5 security review, I downgraded F5 and F2 to Noise because they did not have enough repo-specific evidence to support them as action items.

## Decision Card

| Field       | Entry                                                                                        |
| ----------- | -------------------------------------------------------------------------------------------- |
| Trigger     | Before merging any AI-proposed change to `app/`                                              |
| Check       | Does the diff match the finding's cited file/line evidence, with no unrelated edits?         |
| Owner       | Me — not the AI tool                                                                         |
| Escalation  | If the AI cannot provide file/line evidence, I mark it "needs evidence" and do not act on it |
| Reviewed by | Self-review against `docs/architecture.md` and `AGENTS.md` before accepting                  |

## 30-day re-read commitment

I will re-read this playbook on **2026-09-10** and check whether my never-paste and always-verify rules still match how I am actually using AI tools.
