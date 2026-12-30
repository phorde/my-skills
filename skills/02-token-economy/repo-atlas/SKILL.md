---
name: repo-atlas
description: Generate or incrementally refresh hierarchical repository maps for unfamiliar codebases; use scoped search for small edits.
license: MIT
metadata:
  author: phorde
  version: 1.2.0
  upstream: alvinunreal/oh-my-opencode-slim (d78adce)
  last_synced: '2026-12-30'
  local_changes: Renamed from codemap; Bun-first execution with Node fallback and clean public cross-links.
---

# Repo Atlas

Create or incrementally refresh hierarchical `codemap.md` maps when unfamiliar architecture makes repeated discovery expensive, or on explicit request. Prefer direct scoped search (`rg`, symbols) for focused edits.

## 1. Check Existing State
- If `.slim/codemap.json` exists -> jump to Step 3 (Detect Changes).
- If legacy `.slim/cartography.json` exists -> rename to `.slim/codemap.json`, then Step 3.
- Otherwise -> Step 2 (Initialize).

## 2. Initialize
Run `scripts/codemap.mjs` (relative to this skill directory) targeting **core code and config only** (exclude tests, docs, `node_modules`, `dist`, `build`, minified bundles; respects `.gitignore`):
```bash
bun "<skill-dir>/scripts/codemap.mjs" init --root ./ \
  --include "src/**/*.ts" \
  --exclude "**/*.test.ts" --exclude "dist/**" --exclude "node_modules/**"
```
(`node` works cleanly when `bun` is unavailable.) Map only high-signal directories using manifests and exported symbols first; split large repos across bounded sub-tasks only when directory size justifies delegation.

## 3. Detect Changes & Update
```bash
bun "<skill-dir>/scripts/codemap.mjs" changes --root ./
# Refresh only affected codemap.md files, then persist updated hashes:
bun "<skill-dir>/scripts/codemap.mjs" update --root ./
```

## 4. Root Atlas & AGENTS.md Link
Aggregate root entrypoints plus a compact directory table (`| Directory | Responsibility | Link |`) in root `codemap.md`.
If `AGENTS.md` lacks a `## Repository Map` section, append one short idempotent block pointing agents to `codemap.md` for broad orientation (scoped search first for focused edits).

## Sub-Map Skeleton
```markdown
# src/<dir>/
## Responsibility
<1–2 lines describing owned capability.>
## Design / ## Flow / ## Integration
```
Record patterns/abstractions, main call flow (`in -> calls -> out`), and upstream/downstream consumers. Pair with [context-budget](../context-budget/SKILL.md) to avoid re-scanning unchanged folders.
