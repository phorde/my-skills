---
name: perf-audit
description: Measure and optimize frontend, React/Next.js, backend, and DB performance (CWV, N+1, latency, bundles).
license: MIT
metadata:
  author: phorde
  version: 2.1.0
  upstream: UPSTREAM.json (e997ac5)
  last_synced: '2026-12-30'
  local_changes: Updated cross-links to 06-backend-infra skills; kept measurement-first optimization loop.
---

# Performance Optimization

Measure before optimizing. Performance tuning without baseline numbers adds complexity without proving user-visible gains.

Read [references/measurement-and-triage.md](references/measurement-and-triage.md) for diagnostic trees, budgets, and anti-rationalizations; load [references/optimization-patterns.md](references/optimization-patterns.md) and [references/shared/performance-checklist.md](references/shared/performance-checklist.md) only for the bottleneck Step 2 identifies.

## Core Web Vitals Targets
| Metric | Good | Needs Improvement | Poor |
|---|---|---|---|
| **LCP** (Largest Contentful Paint) | `<= 2.5s` | `<= 4.0s` | `> 4.0s` |
| **INP** (Interaction to Next Paint) | `<= 200ms` | `<= 500ms` | `> 500ms` |
| **CLS** (Cumulative Layout Shift) | `<= 0.1` | `<= 0.25` | `> 0.25` |

## 5-Step Optimization Loop
1. **MEASURE:** capture baseline via synthetic traces (Lighthouse/DevTools) and RUM (`web-vitals` / backend latency percentiles).
2. **IDENTIFY:** isolate the real bottleneck with waterfalls, long tasks (`> 50ms`), or `EXPLAIN ANALYZE`—never guess.
3. **FIX (Targeted):** address the single bottleneck:
   - *Backend:* eliminate N+1 queries, paginate unbounded lists, add targeted indexes, size connection pools properly, and cache expensive hot paths with explicit tenant/viewer keys + stampede guards.
   - *Frontend:* set explicit image dimensions + `fetchpriority="high"` on LCP media (`loading="lazy"` below fold), avoid needless re-renders, remove waterfalls, and split heavy routes behind `Suspense`.
4. **VERIFY (Keep or Revert):** re-measure under identical conditions (cold vs warm parity), one variable at a time:
   - Faster beyond run-to-run variance + tests green -> **Keep** (log before/after).
   - Neutral, worse, or breaks any test -> **Revert** immediately.
5. **GUARD:** enforce CI budgets (`bundlesize`, Lighthouse CI) and latency alerts; record dead experiments so nobody retries them.

## Verification Checklist
- [ ] Before/after metrics captured under matching conditions beyond noise
- [ ] Neutral or failing experiments reverted and logged
- [ ] Zero N+1 queries, unbounded list routes, or unindexed regressions
- [ ] New caches specify key scope, TTL/invalidation, and stampede protection
- [ ] Full test suite passes with zero relaxed assertions

## Cross-Links
- [React and Next.js checks](references/react-next/README.md) for RSC, Suspense, waterfalls, and bundle cost.
- [db-design](../../06-backend-infra/db-design/SKILL.md) and [pg-tuning](../../06-backend-infra/pg-tuning/SKILL.md) for indexing, SQLite WAL, and Postgres pooling.
