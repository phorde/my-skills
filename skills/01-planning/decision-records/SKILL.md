---
name: decision-records
description: Write concise Architecture Decision Records capturing context, rejected options, trade-offs, and reversibility.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Initial lightweight ADR authoring and lifecycle workflow.
---

# Architecture Decision Records (ADRs)

Record consequential technical choices once so future engineers and agents stop relitigating settled debates or undoing hidden invariants. Skip ADRs for trivial formatting, reversible local refactors, or obvious library defaults.

## 1. When to Write an ADR
Trigger when a decision is:
- **Hard to reverse** (one-way door: storage engine, auth model, public API contract, tenancy isolation, license).
- **Surprising without context** (choosing SQLite over Postgres, banning a popular dependency, custom protocol).
- **Cross-cutting** (conventions affecting multiple packages, repos, or teams).

## 2. File Naming & Immutability
Store at `docs/adr/NNNN-short-kebab-title.md` (zero-padded sequence).
- Never silently rewrite an accepted ADR's history.
- When circumstances change, write a **new** ADR and flip the old one's status to `Superseded by NNNN`.
- Keep each ADR under 1 page (~60–100 lines). Link to benchmarks, specs, or PRs instead of pasting dumps.

## 3. Compact Template
```markdown
# ADR-NNNN: <Decision Title>

- **Status:** Proposed | Accepted | Superseded by ADR-MMMM | Deprecated
- **Date:** YYYY-MM-DD
- **Reversibility:** One-way door | Two-way door
- **Deciders:** <team/role>

## Context
Facts, constraints, and forces driving this choice (3–6 lines, zero fluff).

## Decision
The single clear choice in active voice ("We will use ...").

## Alternatives Considered
| Option | Why Considered | Why Rejected |
|---|---|---|
| Option A | ... | ... |
| Option B | ... | ... |

## Consequences
- **Positive:** ...
- **Negative / Accepted Debt:** ...
- **Follow-up / Verification:** concrete check or metric that confirms this decision holds.
```

## 4. Quality Gate
- Every rejected alternative cites a real constraint (cost, lock-in, latency, ops burden, ARM64 support), never a strawman.
- Separate measured facts from assumptions; note when a decision should be revisited.
- Reference the ADR from affected code comments or [spec-tdd](../spec-tdd/SKILL.md) contracts and update [blast-radius](../blast-radius/SKILL.md) if changing an existing contract.
