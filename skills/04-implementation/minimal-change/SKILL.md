---
name: minimal-change
description: 'Core engineering invariants: reuse first, smallest complete change, pure core/I-O shell, explicit errors, debt ledger.'
license: MIT
metadata:
  author: phorde
  version: 2.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Renamed from eng-invariants; added reuse-first/smallest-complete-change discipline, shortcut ledger, and scrubbed private paths.
---

# Minimal Change & Engineering Invariants

Prevent rework and bloat before writing a line of code. Apply across Python, TypeScript/Bun, Go, SQL, and shell.

## 1. Reuse First, Smallest Complete Change
1. **Search before building:** inspect existing helpers, components, config primitives, and stdlib modules before inventing new files or wrappers.
2. **Smallest complete change:** edit only what the contract requires—no speculative hooks, unused abstraction layers, drive-by reformatting, or unrequested refactors.
3. **Track deliberate shortcuts:** when a tight deadline requires a pragmatic shortcut, tag it clearly (`# shortcut: <why> | remove when <trigger>`) so debt stays visible and searchable instead of silent rot.
4. **Constraint-driven boundaries:** enforce hard limits (types, schemas, DB constraints, timeouts, rate caps) in code rather than hoping callers behave.
5. **Post-merge cleanup sweep:** after structural PRs land, remove now-dead flags, shims, and stale wrappers in a tiny follow-up ([safe-refactoring](../safe-refactoring/SKILL.md)).

## 2. Cohesion & Dependency Direction
- **Functional Core, Imperative Shell:** keep parsing, state transitions, pricing, and domain rules in pure deterministic functions; isolate network, DB, clock, and filesystem I/O in thin outer adapters.
- **One Direction of Dependencies:** domain logic must never import transport frameworks, UI components, or CLI parsers.
- **Deep, Small Surfaces:** group code that changes together; delete pass-through layers that add indirection without hiding complexity.

## 3. Correctness & Failure Modes
- **Validate Once at Trust Boundaries:** parse HTTP payloads, webhooks, CLI flags, env vars, and external JSON into typed schemas (`zod`, `pydantic`, `dataclass`, structs); trust typed values inside.
- **Fail Loudly:** preserve error context (`raise ... from exc`), ban empty `catch`/`except: pass`, and return explicit exit codes or typed errors.
- **Discriminated States over Boolean Soup:** replace `isLoading && !isError && isDone` with one explicit state enum (`"idle" | "running" | "healthy" | "failed"`).
- **Idempotency & Atomicity:** write shared files via `temp + fsync + replace`, guard multi-writer state with locks or DB unique constraints—never TOCTOU check-then-act.

## 4. Dependency & Static Gate Discipline
- Prefer standard libraries (`sqlite3`, `fcntl`, `hashlib`, `node:crypto`) over thin third-party packages.
- Run the included static DB/boundary check where relevant: `python3 scripts/engineering-db-gate.py <repo>` (flags unparameterized SQL, `SELECT *`, unguarded DDL, empty error swallows, and unindexed FKs).
- Pair nontrivial edits with [blast-radius](../../01-planning/blast-radius/SKILL.md), [test-harness](../test-harness/SKILL.md), and [delivery-gate](../../07-security-quality/delivery-gate/SKILL.md).
