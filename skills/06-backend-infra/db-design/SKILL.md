---
name: db-design
description: 'Storage engineering for Postgres, SQLite (WAL/FTS5), and Redis: modeling, ACID, indexing, backups.'
license: MIT
metadata:
  author: phorde
  version: 1.1.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Scrubbed private handbook/project references; generalized engine guidance.
---

# Database & Storage Design

Apply durable relational and storage invariants whenever modeling schemas, writing queries, tuning latency, or configuring persistence across PostgreSQL, SQLite, and Redis.

## 1. Data Modeling & Normalization
- **Default to 3NF / BCNF:** store each canonical fact once with intentional foreign keys (`ON DELETE` explicit), `NOT NULL`, and `CHECK` constraints so invalid states cannot persist.
- **Denormalize only with measured need:** duplicate derived counters or snapshots only after profiling, paired with an explicit consistency mechanism (trigger, transaction, or rebuild job).
- **Exact data types:** `timestamptz` (UTC/ISO-8601) over naive timestamps; `bigint` or `uuid` v7 for distributed IDs; `numeric(p, s)` for money/clinical doses (never `float`); `jsonb` only for genuinely semi-structured attributes.

## 2. Transactions, ACID & Concurrency
- **Keep transactions short:** never hold DB transactions open across external HTTP calls, LLM inference, or file uploads.
- **Isolation & locking:** know `READ COMMITTED` vs `SERIALIZABLE` (and SQLite `BEGIN IMMEDIATE`). Lock multi-row updates in deterministic ID order to avoid deadlocks.
- **Atomic writes:** use `INSERT ... ON CONFLICT DO UPDATE/NOTHING` or unique constraints instead of `SELECT` followed by `INSERT`.

## 3. Indexing & Query Diagnostics
- **B-tree column order:** equality predicates with high selectivity first, then range/sort columns (`(tenant_id, status, created_at DESC)`). Drop redundant indexes shadowed by composite prefixes.
- **Specialized indexes:** partial indexes (`WHERE deleted_at IS NULL`) for hot subsets, `GIN` for `jsonb`/`tsvector`/arrays (Postgres), `FTS5` virtual tables (`porter unicode61`) for SQLite search.
- **Measure before tuning:** inspect `EXPLAIN (ANALYZE, BUFFERS)` (Postgres) or `EXPLAIN QUERY PLAN` (SQLite); prefer keyset pagination (`WHERE (created_at, id) < (...)`) over deep `OFFSET`.

## 4. Runtime Engines & Verified Backups
- **PostgreSQL:** bound connection pools (`PgBouncer`/transaction pooling with prepared-statement awareness), set statement timeouts, and test Row-Level Security (`RLS`) with negative cross-tenant cases ([pg-tuning](../pg-tuning/SKILL.md)).
- **SQLite (local-first):** enable `PRAGMA journal_mode=WAL` and `busy_timeout`, coordinate multi-process writers with file locks, and snapshot via the online `.backup` API—never raw `cp` during writes.
- **Backup verification:** run `PRAGMA quick_check` (SQLite) or periodic `pg_restore` smoke tests into scratch DBs. Use [db-migrate](../db-migrate/SKILL.md) for zero-downtime DDL changes.
