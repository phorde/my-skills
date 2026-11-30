---
name: performance-optimization
description: Optimizes application performance across frontend, backend, queries, and databases. Use when performance requirements exist, when you suspect performance regressions, when Core Web Vitals or load times need improvement, when N+1 query patterns need fixing, or when profiling reveals bottlenecks.
license: MIT
metadata:
  author: phorde
  version: 2.0.0
  upstream: addyosmani/agent-skills (e997ac5)
  last_synced: '2026-11-29'
  local_changes: Split diagnostic trees/budgets/rationalizations to references/measurement-and-triage.md; cross-linked vercel-react-best-practices and database-fundamentals.
---

# Performance Optimization

Measure before optimizing. Performance work without measurement is guessing and adds complexity without improving what users feel.

Read [references/measurement-and-triage.md](references/measurement-and-triage.md) for diagnostic trees, budgets, and anti-rationalization tables; open [references/optimization-patterns.md](references/optimization-patterns.md) and [references/shared/performance-checklist.md](references/shared/performance-checklist.md) only for the specific bottleneck Step 2 identifies.

## Core Web Vitals Targets

| Metric | Good | Needs Improvement | Poor |
|---|---|---|---|
| **LCP** (Largest Contentful Paint) | <= 2.5s | <= 4.0s | > 4.0s |
| **INP** (Interaction to Next Paint) | <= 200ms | <= 500ms | > 500ms |
| **CLS** (Cumulative Layout Shift) | <= 0.1 | <= 0.25 | > 0.25 |

## The 5-Step Optimization Workflow

1. **MEASURE:** Establish baseline using both synthetic traces (Lighthouse/DevTools) and RUM (`web-vitals` / backend query timings).
2. **IDENTIFY:** Locate the true bottleneck via waterfall, long tasks (`> 50ms`), or `EXPLAIN ANALYZE`—never assume.
3. **FIX (Targeted):** Fix the one bottleneck identified:
   - *Backend:* eliminate N+1 queries (join/include), paginate unbounded lists, tune indexes via `EXPLAIN ANALYZE` (equality columns first, partial/expression indexes where justified), size DB pools (`instances * max < db_limit` or multiplex via PgBouncer), and cache only expensive high-read paths with explicit viewer/tenant keys + stampede guards.
   - *Frontend:* declare `width`/`height` + `fetchpriority="high"` on LCP images (`loading="lazy"` below fold), avoid inline objects/callbacks causing child re-renders, and split heavy routes behind `Suspense`.
4. **VERIFY (Keep or Revert):** Re-measure under identical conditions (cold vs warm parity), changing one variable at a time, and beat run-to-run variance:
   - Faster beyond noise + tests green -> **Keep** (record before/after numbers + ledger).
   - Neutral (within noise), worse, or breaks any test -> **Revert** immediately. Correctness gates the metric.
5. **GUARD:** Add synthetic CI budgets (`bundlesize`, `@lhci/cli`) and RUM alerts on the user-facing metric, plus log both kept and reverted experiments so dead ideas are never retried.

## Verification Checklist

- [ ] Before/after numbers captured under matching conditions and beat run-to-run variance
- [ ] Neutral or failing changes reverted; attempt logged in ledger
- [ ] Zero N+1 queries, unbounded list endpoints, or unindexed query regressions (`EXPLAIN ANALYZE` verified)
- [ ] Any new cache defines key scope (tenant/locale/permissions), invalidation/TTL, and stampede protection
- [ ] Existing test suite passes with zero relaxed assertions

## Cross-Links

- `../vercel-react-best-practices/SKILL.md` for React 19 / Next.js App Router RSC, waterfall, and bundle rules.
- `../database-fundamentals/SKILL.md` and `../postgres-best-practices/SKILL.md` for indexing theory, SQLite WAL, and Postgres pooling.
