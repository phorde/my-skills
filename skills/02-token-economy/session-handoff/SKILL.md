---
name: session-handoff
description: Compact long sessions into a lossless handoff document so a fresh agent continues immediately without context rot.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Initial lossless session-handoff protocol for fresh-context continuation.
---

# Session Handoff

Transfer live work to a fresh session, teammate, or secondary model cleanly—preserving verified facts and cutting dead exploration so the next session starts fast with zero drift.

## 1. When to Hand Off
- Context window feels noisy, repetitive, or filled with superseded attempts.
- Switching roles (e.g., planner -> implementer, author -> fresh reviewer in [adversarial-review](../../03-agent-engineering/adversarial-review/SKILL.md)).
- Pausing overnight or transferring work across machines/branches.
- Conversation drifted away from the original task; park the new idea separately.

## 2. Lossless Handoff Template
Write only verified state (never secrets, tokens, or raw logs). Target `<= 80` lines:
```markdown
## Goal & Scope
<1–2 sentences: exact deliverable + explicit non-goals.>

## Current State
- Repo / Branch / Commit: `<path>` · `<branch>` · `<sha>` (clean|dirty)
- Completed: <bullet list with file paths>
- In progress / Remaining: <ordered list>

## Key Decisions & Constraints
- <decision> — <reason> (link ADR/spec if present)
- Hard rules: <safety boundaries, do-not-touch files, budget limits>

## Failed Attempts (Do Not Repeat)
- `<approach>` -> failed because `<exact error/constraint>`.

## Verification Status
- `<exact command>` -> `exit=0` (<key metric>) | NOT RUN (<why>)

## Exact Next Action
<First concrete command or edit the next session should execute.>
```

## 3. Hygiene Rules
- **Absolute or repo-relative paths everywhere**—never pronouns like "that file above."
- **Separate facts from hypotheses:** label unverified claims explicitly as `unverified`.
- **Save large outputs externally:** reference `/path/to/report.md` instead of pasting stack traces or huge diffs.
- **No secrets:** redact API keys, credentials, private URLs, cookies, and personal/patient identifiers before emitting the handoff.
- **Verify git reality:** run `git status --short` and `git diff --stat` right before finalizing so the next session never starts from stale assumptions.
- Pair with [context-budget](../context-budget/SKILL.md) to decide whether compacting beats starting fresh, and [workflow-retro](../../03-agent-engineering/workflow-retro/SKILL.md) if the session hit recurring friction.
