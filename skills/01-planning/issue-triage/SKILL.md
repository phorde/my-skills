---
name: issue-triage
description: Turn vague bug reports or feature requests into scoped, prioritized tickets with repro clarity and pass criteria.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Initial community-ready issue triage and ticket-scoping workflow.
---

# Issue Triage & Ticket Scoping

Convert raw bug reports, user complaints, or vague feature ideas into crisp, actionable engineering tickets—or reject duplicates and non-issues before wasting coding quota.

## 1. Skeptical Verification First
Treat every issue claim as unverified until checked against the repo:
1. Search existing issues, PRs, and git history for duplicates, regressions, or deliberate design decisions.
2. For bugs: attempt to reproduce or locate the exact code path. Never patch based solely on speculation in the report.
3. For features: confirm the request aligns with repository scope (`SCOPE.md` / `AGENTS.md`) and does not duplicate an existing flag or primitive.

## 2. Classification Matrix
| Type | Required Proof | Priority Rule |
|---|---|---|
| `bug` | Minimal repro, expected vs actual, affected version/env | `P0` outage/security/data loss · `P1` broken core flow · `P2` workaround exists · `P3` minor/cosmetic |
| `feature` | Concrete user problem, non-goals, why existing primitives fail | Rank by frequency × leverage ÷ complexity |
| `chore/tech-debt` | Measured drag, failure risk, or recurring rework | Schedule only when tied to concrete payoff |
| `invalid/wontfix` | Evidence citing intended contract or out-of-scope policy | Close politely with explanation and link |

## 3. Output Ticket Shape
Keep tickets scannable and build-ready:
- **Title:** `<verb> <observable behavior>` (no vague labels like "Improve UX").
- **Context / Problem:** 2–3 sentences describing who hits what failure and when.
- **Evidence:** file/line references, stack trace excerpt, or minimal repro steps.
- **Scope & Non-Goals:** explicit in-scope seam and what stays untouched.
- **Acceptance Criteria:** observable pass conditions paired with concrete test/verification commands.
- **Dependencies & Risk:** blocking issues and one-way vs two-way door call.

## 4. Split Oversized Requests
When a ticket spans multiple independent behaviors or takes more than one vertical slice, split it into sequenced child tickets (contract/schema -> core behavior -> UI/docs) with clear dependency order. Hand off approved tickets to [spec-tdd](../spec-tdd/SKILL.md) or [blast-radius](../blast-radius/SKILL.md).

## Guardrails
- Never promise delivery dates, accept unvetted external patches blindly, or leak reporter PII/secrets in public issues.
- Ask at most 2 concise clarification questions when missing info actually blocks triage (`needs-info` label).
