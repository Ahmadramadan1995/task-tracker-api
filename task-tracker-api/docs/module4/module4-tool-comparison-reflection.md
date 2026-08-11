# Module 4 Reflection: Copilot vs. Cursor vs. Claude Code

**Status:** DRAFT — generic skeleton, not yet filled in with my own specific usage examples.

> Note: I don't have documented evidence of exactly how I used GitHub Copilot or Cursor on
> this project, so the paragraphs below are written at the level of general, well-known tool
> characteristics. Replace each paragraph with my own observed examples from this course
> before treating this as a finished reflection. This is distinct from
> [`docs/midcourse/reflection.md`](../midcourse/reflection.md), which covers the earlier Copilot/ChatGPT-assisted
> due-date/tags feature work.

## Goal

Compare Copilot, Cursor, and Claude Code for different engineering task types on this
project, without declaring a single overall winner — the point is to match workflow to
task type, not to rank the tools.

## GitHub Copilot

Copilot's strength is tight, low-friction inline completion inside the editor — it's
fastest for small, local, pattern-continuation work: filling out a repetitive test case,
extending an existing function signature, or writing boilerplate that matches surrounding
code. It has weaker visibility into the whole repo and no native multi-file planning, so
it's a poor fit for anything that requires reasoning across several files at once (e.g.
reconciling a docstring claim against three source files and a README, as done in this
project's documentation audit).

*[Replace with: specific examples of where I used Copilot on this project, and how well it
performed.]*

## Cursor

Cursor sits between the two — full-repo context and chat-driven multi-file edits inside a
familiar editor, good for medium-sized refactors where I want to stay hands-on and review
each diff as it lands. It's a reasonable fit for iterative feature work (e.g. adding the
`due_date`/`tags` fields across `models.py`/`storage.py`/`main.py` together) where I want
tight feedback loops but still want an IDE-centric flow.

*[Replace with: specific examples of where I used Cursor on this project, and how well it
performed.]*

## Claude Code

Claude Code's strength in this session was sustained, evidence-gathering work across the
whole repo and its git history — diffing branches, running the actual test suite and live
API calls to *prove* a bug rather than guess at one, and holding a long chain of context
(docstrings → README → ADR → review triage → decision note) coherently across many turns.
It's the better fit for audit-style, cross-file verification work and for tasks where
"don't invent, cite evidence" matters more than raw completion speed — this session's
found 500-crash bugs (`tags: null` and a naive `due_date` in the `overdue` filter) and
the doc-vs-ADR mismatch are concrete examples. It's overkill for a single-line autocomplete.

## Takeaway

No single tool wins across all task types on this project:
- **Copilot** → small, local, in-the-flow completions.
- **Cursor** → medium multi-file refactors with an IDE-centric review loop.
- **Claude Code** → repo-wide audits, evidence-driven bug-finding, and long-context
  documentation/decision work.

*[Add my own concluding paragraph once the tool-specific sections above are filled in with
real examples.]*
