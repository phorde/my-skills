# Measurement, Triage & Guardrails Reference

Detailed diagnostic workflows, performance budgets, rationalizations, and red flags for `performance-optimization`.

## Step 1: Synthetic & RUM Measurement

```javascript
// RUM: Web Vitals shipped to telemetry beacon (not console-only)
import { onLCP, onINP, onCLS } from 'web-vitals';
const sendMetric = (m) => navigator.sendBeacon('/api/vitals', JSON.stringify(m));
onLCP(sendMetric);
onINP(sendMetric);
onCLS(sendMetric);

// Backend query timing
console.time('db-query');
const result = await db.query(...);
console.timeEnd('db-query');
```

## Diagnostic Decision Tree

```
What is slow?
├── First page load
│   ├── Large bundle? --> Measure bundle size, check route code splitting
│   ├── Slow server TTFB? --> Check DNS/TLS, DB queries, caching
│   └── Render-blocking resources? --> Check network waterfall for CSS/JS blocking
├── Interaction feels sluggish
│   ├── UI freezes on click? --> Profile main thread for long tasks (>50ms)
│   ├── Input lag? --> Check unnecessary React re-renders
│   └── Animation jank? --> Check layout thrashing, forced reflows
├── Page after navigation
│   ├── Data loading? --> Measure API response times, check waterfalls
│   └── Client rendering? --> Profile component render time, check N+1 fetches
└── Backend / API
    ├── Single endpoint slow? --> Run EXPLAIN ANALYZE on queries, check indexes
    ├── All endpoints slow? --> Check connection pool saturation, memory, CPU
    └── Intermittent slowness? --> Check lock contention, GC pauses, external deps
```

## Symptom-to-Investigation Matrix

| Layer | Symptom | Likely Cause | Investigation |
|---|---|---|---|
| Frontend | Slow LCP | Oversized hero images, render-blocking assets, slow TTFB | Network waterfall + asset sizes |
| Frontend | High CLS | Unsized images, late-loading UI, font shifts | Layout shift attribution |
| Frontend | Poor INP | Heavy JS main-thread tasks, huge DOM updates | Performance trace long tasks |
| Backend | Slow endpoints | N+1 queries, missing composite/partial index, unpaginated lists | Query logs + `EXPLAIN ANALYZE` |
| Backend | Memory growth | Unbounded caches, leaked refs, huge payloads | Heap snapshot |
| Backend | CPU spikes | Sync heavy compute, regex backtracking | CPU profile |

## Default Budgets & CI Enforcement

- JavaScript initial bundle: `< 200KB` gzipped; CSS `< 50KB` gzipped; Fonts `< 100KB` total.
- Above-the-fold images: `< 200KB` per image.
- API p95 response time: `< 200ms`; Lighthouse Performance score `>= 90`.
- Enforce in CI with `bunx bundlesize --config bundlesize.config.json` and `bunx --package=@lhci/cli lhci autorun` (`npx` fallback when `bunx` unavailable).

## Attempt Ledger Template

Log kept and reverted experiments in PR descriptions or `PERF.md` so dead ideas are never retried:

| Idea | Baseline -> Result | Verdict | Why |
|---|---|---|---|
| Memoize row component | INP 240ms -> 235ms | reverted | Inside ±15ms noise; rows were not the bottleneck. |
| Virtualize table | INP 240ms -> 90ms | kept | Eliminated long tasks in trace. |

## Common Rationalizations vs. Reality

| Rationalization | Reality |
|---|---|
| "This optimization is obvious" | Without measurement you are guessing. Profile first. |
| "The query is slow, add an index" | Read `EXPLAIN ANALYZE` first; every index taxes writes forever. |
| "Just cache it" | Caching fast calls adds staleness bugs; state key dimensions, TTL/invalidation, and stampede guard. |
| "Raise pool size on exhaustion" | Oversized pools move queues into the DB. Find what holds connections open. |
| "Neutral changes don't hurt" | Unmeasured code still costs maintenance forever. Revert neutral changes. |

## Red Flags

- Optimizing without profiling data or re-measuring under identical cold/warm conditions.
- Bundling multiple optimizations into one measurement (no attribution).
- Cache keys omitting viewer/tenant/locale/permissions.
- Missing pagination on list endpoints, or `React.memo`/`useMemo` sprayed blindly.
- Weakening, skipping, or deleting tests to claim a speedup.
