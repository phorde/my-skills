---
name: db-migrate
description: Zero-downtime schema migrations (expand-contract, concurrent indexes, batched backfills) across SQL engines.
license: MIT
metadata:
  author: phorde
  version: 1.1.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Scrubbed private handbook reference; added cross-link to blast-radius and release-lifecycle.
---

# Zero-Downtime Database Migrations

Evolve production schemas safely and reversibly without locking live traffic or corrupting rows. Map affected consumers first with [blast-radius](../../01-planning/blast-radius/SKILL.md).

## 1. Core Principles
1. **Schema is code:** never mutate production structures by hand; every change is an automated, version-controlled migration file.
2. **Forward-only in production:** recover from live failures via new forward migrations, never destructive rollbacks over customer writes.
3. **Separate DDL and DML:** never combine schema changes (`CREATE`/`ALTER TABLE`) with large data backfills (`UPDATE ...`) inside one transaction.
4. **Expand -> Backfill -> Contract:**
   - **Expand:** add nullable columns/tables; deploy code that dual-writes.
   - **Backfill:** populate historical rows asynchronously in small indexed batches.
   - **Contract:** switch reads to the new shape, stop old writes, drop legacy columns in a subsequent release ([release-lifecycle](../release-lifecycle/SKILL.md)).

## 2. PostgreSQL Safety Checklist
- [ ] New columns are nullable or carry constant metadata-only `DEFAULT` values (avoid table rewrites).
- [ ] Always run `CREATE INDEX CONCURRENTLY` outside transaction blocks on live tables.
- [ ] Drop columns **only** after every running service version stops referencing them.
- [ ] Add foreign keys with `NOT VALID` first, then run `VALIDATE CONSTRAINT` to avoid long locks.
- [ ] Set a short `lock_timeout` and `statement_timeout` on migration sessions so blocked DDL fails fast instead of queueing traffic.

## 3. SQLite / Embedded DB Safety
- For alterations unsupported by `ALTER TABLE` (dropping constraints, changing column types):
  1. Create `new_t` with the target schema.
  2. Copy rows: `INSERT INTO new_t SELECT ... FROM t`.
  3. Rebuild dependent indexes/triggers/FKs (`PRAGMA foreign_keys=OFF` carefully, verify `foreign_key_check`).
  4. Drop `t`, rename `new_t -> t` inside an explicit transaction.
- Keep `PRAGMA journal_mode=WAL` enabled for concurrent readers/writers.

## 4. Batched Backfills (> 10,000 rows)
Process deterministic keyset batches (500–1,000 rows by PK), pause briefly to let replication lag and I/O settle, and record resumable progress:
```sql
UPDATE orders
SET status_code = 1
WHERE id IN (
  SELECT id FROM orders
  WHERE status_code IS NULL
  ORDER BY id ASC
  LIMIT 1000
);
```
