---
name: react-audit
description: Audit React and Next.js code for waterfalls, bundle cost and unnecessary rendering.
license: MIT
metadata:
  version: 1.0.0
  upstream: UPSTREAM.json (5a37a63)
  last_synced: '2026-11-29'
  local_changes: Pointed references to rules/ directory instead of compiled AGENTS.md; standardized metadata.
---

# React and Next.js performance audit

Use the 70 rules across eight categories to prioritize React and Next.js performance fixes.

## When to Apply

Reference these guidelines when:
- Writing new React components or Next.js pages
- Implementing data fetching (client or server-side)
- Reviewing code for performance issues
- Refactoring existing React/Next.js code
- Optimizing bundle size or load times

## Rule Categories by Priority

| Priority | Category | Impact | Prefix |
|----------|----------|--------|--------|
| 1 | Eliminating Waterfalls | CRITICAL | `async-` |
| 2 | Bundle Size Optimization | CRITICAL | `bundle-` |
| 3 | Server-Side Performance | HIGH | `server-` |
| 4 | Client-Side Data Fetching | MEDIUM-HIGH | `client-` |
| 5 | Re-render Optimization | MEDIUM | `rerender-` |
| 6 | Rendering Performance | MEDIUM | `rendering-` |
| 7 | JavaScript Performance | LOW-MEDIUM | `js-` |
| 8 | Advanced Patterns | LOW | `advanced-` |

## Select rules

Use the [rule index](references/rule-index.md) to select individual rules for the observed symptom or code path.

## How to Use

Read individual rule files for detailed explanations and code examples:

```
rules/async-parallel.md
rules/bundle-barrel-imports.md
```

Each rule file contains:
- Brief explanation of why it matters
- Incorrect code example with explanation
- Correct code example with explanation
- Additional context and references

## Rule Details

Read individual rule files in `rules/` (organized by priority prefix) for focused examples and rationale.
