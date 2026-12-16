---
name: db-design
description: Core storage and database engineering fundamentals across PostgreSQL (Neon/Supabase), SQLite (WAL, FTS5, online .backup), and Redis. Covers normalization vs intentional denormalization, ACID transactions, isolation levels, B-Tree/GIN/partial indexing, EXPLAIN plans, locking, N+1 prevention, and backup restore verification.
license: MIT
metadata:
  version: 1.0.0
  upstream: Local
  last_synced: '2026-11-29'
  local_changes: Marvin Postgres/SQLite WAL+FTS5/Redis invariants.
---

# Database & Storage Fundamentals

Apply foundational relational and storage principles whenever modeling schemas, writing queries, tuning latency, or configuring persistence across PostgreSQL, SQLite, and Redis. Canonical cross-project backing standard: `/home/ubuntu/projects/engineering-handbook` (`languages/sql.md`, `standards/software-engineering-standard.md`).

## 1. Data Modeling & Normalization

- **Default to 3NF / BCNF:** Store each canonical fact once with proper foreign keys (`ON DELETE` intentionally chosen), `NOT NULL`, and `CHECK` constraints so invalid states cannot persist.
- **Denormalize Only with Measured Need:** Duplicate derived counters or snapshots only when read profiling demands it, paired with an explicit consistency update mechanism (trigger, transactional write, or periodic rebuild like FTS5).
- **Choose Exact Types:** Use `timestamptz` (UTC/ISO-8601) rather than naive timestamps; `bigint` / `uuid` v7 for distributed IDs; `numeric(p, s)` for money/clinical doses (never `float`); `jsonb` only for genuinely semi-structured attributes.

## 2. Transactions, ACID & Concurrency Control

- **Keep Transactions Short:** Never hold an open DB transaction across external HTTP calls, LLM inference, or file uploads (exhausts connection pools and widens lock windows).
- **Isolation & Locking Awareness:** Understand `READ COMMITTED` vs `SERIALIZABLE` (and SQLite `BEGIN IMMEDIATE` writer lock). Prevent deadlocks by locking multi-row updates in deterministic ID order.
- **Atomic Check-and-Write:** Use `INSERT ... ON CONFLICT DO UPDATE/NOTHING` (`UPSERT`) or unique constraints instead of `SELECT` followed by `INSERT`.

## 3. Indexing Theory & Query Diagnostics

- **B-Tree Column Ordering:** Place high-selectivity equality predicates first, then range/sort columns (`(tenant_id, status, created_at DESC)`). Avoid redundant single-column indexes shadowed by composite prefixes.
- **Specialized Indexes:** Use partial indexes (`WHERE deleted_at IS NULL`) for hot subsets, `GIN` for `jsonb`/`tsvector`/arrays (Postgres), and `FTS5` virtual tables (`porter unicode61`) for SQLite full-text retrieval.
- **Inspect Before Guessing:** Run `EXPLAIN (ANALYZE, BUFFERS)` (Postgres) or `EXPLAIN QUERY PLAN` (SQLite) to detect `Seq Scan` regressions, sort spills, and N+1 loops; paginate lists via keyset cursors (`WHERE (created_at, id) < (...)`) instead of deep `OFFSET`.

## 4. Runtime Engines & Verified Backups

- **PostgreSQL (Neon / Supabase):** Enforce pool limits (`PgBouncer`/transaction pooling with prepared-statement awareness), statement timeouts, and Row-Level Security (`RLS`) policies tested with negative cross-tenant cases (`../pg-tuning/SKILL.md`).
- **SQLite (Local-First / `brain-engine`):** Enable `PRAGMA journal_mode=WAL` and `busy_timeout`, coordinate multi-process writers (`flock`), and copy snapshots via online `.backup` API — never raw `cp` during writes.
- **Backup Verification Gate:** Validate integrity regularly with `PRAGMA quick_check` (SQLite) or restore smoke tests (`pg_restore` into scratch DB) — see `../db-migrate/SKILL.md` for zero-downtime DDL changes.
