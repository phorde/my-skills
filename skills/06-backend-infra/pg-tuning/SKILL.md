---
name: pg-tuning
description: PostgreSQL schemas, RLS, indexes, EXPLAIN plans, locking, pgvector, and pooling; load before PG edits.
license: MIT
metadata:
  author: phorde
  version: 1.2.0
  upstream: UPSTREAM.json (c9be0e9)
  last_synced: '2026-12-30'
  local_changes: Normalized public cross-links and crisp discovery description.
---

# PostgreSQL Tuning & Best Practices

Adapted from `supabase/agent-skills` (`supabase-postgres-best-practices`). Prioritize PostgreSQL schema, query, security, and pooling work using the eight categories below.

## When to Apply
- Writing SQL queries, views, functions, or schema definitions.
- Designing indexes or diagnosing slow `EXPLAIN (ANALYZE, BUFFERS)` plans.
- Configuring connection pooling, lock timeouts, or scaling limits.
- Authoring or auditing Row-Level Security (`RLS`) policies.

## Rule Categories by Priority
| Priority | Category | Impact | Prefix |
|---|---|---|---|
| 1 | Query Performance | CRITICAL | `query-` |
| 2 | Connection Management | CRITICAL | `conn-` |
| 3 | Security & RLS | CRITICAL | `security-` |
| 4 | Schema Design | HIGH | `schema-` |
| 5 | Concurrency & Locking | MEDIUM-HIGH | `lock-` |
| 6 | Data Access Patterns | MEDIUM | `data-` |
| 7 | Monitoring & Diagnostics | LOW-MEDIUM | `monitor-` |
| 8 | Advanced Features | LOW | `advanced-` |

## How to Use
Load only the matching reference files under `references/` (for example `references/query-missing-indexes.md` or `references/query-partial-indexes.md`). Each file provides rationale, incorrect vs correct SQL, optional `EXPLAIN` output, and context notes.

## Related Skills
- [db-design](../db-design/SKILL.md) — normalization, ACID, indexing theory, SQLite WAL/FTS5, backups.
- [db-migrate](../db-migrate/SKILL.md) — zero-downtime DDL expand-and-contract.
- [clinical-data-guard](../../07-security-quality/clinical-data-guard/SKILL.md) — RLS isolation and audit trails for sensitive data.

## Docs
- https://www.postgresql.org/docs/current/
- https://wiki.postgresql.org/wiki/Performance_Optimization
- https://supabase.com/docs/guides/auth/row-level-security
