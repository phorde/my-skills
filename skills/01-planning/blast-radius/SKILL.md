---
name: blast-radius
description: Map callers, contracts, migrations, tests, and docs before risky edits; reconcile every consumer after the diff.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Initial distilled pre-edit blast-radius and post-diff reconciliation protocol.
---

# Blast Radius Analysis

Prevent cascading rework by mapping everything a change can break **before** editing, then reconciling every affected surface **after** the diff. Skip for isolated leaf edits with zero external callers.

## 1. Pre-Edit Impact Map
Trace five concentric rings outward from the change site:
1. **Direct callers & types:** grep symbol definitions, re-exports, barrel files, route handlers, CLI flags, and generated clients.
2. **Data & persistence:** schemas, ORM models, migrations, caches, queues, event payloads, enum values, and serialized fixtures.
3. **Runtime & infra:** env vars, Dockerfiles, Compose files, CI workflows, cron/timers, reverse-proxy routes, and permission policies.
4. **Tests & evals:** unit, integration, contract, snapshot, E2E specs, and regression fixtures referencing old shapes or error text.
5. **Docs & public contracts:** READMEs, OpenAPI/GraphQL specs, ADRs, runbooks, changelogs, and localized variants.

Classify risk before editing:
- **Reversible / local** (two-way door): proceed immediately once tests cover the seam.
- **Cross-boundary / destructive** (one-way door): switch to expand-and-contract ([db-migrate](../../06-backend-infra/db-migrate/SKILL.md)) or confirm with the user first.

## 2. Compact Impact Table
Produce this quick table for nontrivial edits:
| Surface | Exact Path / Symbol | Impact | Planned Action |
|---|---|---|---|
| Caller | `src/api/orders.ts` | Breaks on renamed field | Update + typecheck |
| Contract | `openapi.yaml` | Optional additive field | Regenerate + verify |
| Test | `tests/orders.test.ts` | Asserts old envelope | Update assertions honestly |

## 3. Post-Diff Reconciliation
After implementing, run a zero-guess sweep:
1. Check `git diff --name-only` against the impact table; investigate any unplanned file touched.
2. Re-grep removed or renamed identifiers, env vars, flags, and routes to verify zero stale references remain.
3. Verify docs, schemas, mocks, and CI configs match the new contract.
4. Hand off to [delivery-gate](../../07-security-quality/delivery-gate/SKILL.md) with the exact checks proving each ring still passes.

## Red Flags
- Renaming a JSON field, DB column, or CLI flag without checking producers, consumers, and stored data.
- Updating code while leaving README examples, env templates, or CI scripts pointing to old paths.
- Discovering breaking callers only after opening a PR or deploying.
