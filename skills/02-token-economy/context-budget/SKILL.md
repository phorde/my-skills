---
name: context-budget
description: Cut repeated input tokens, tool bloat, and cache misses in long or quota-bound sessions; skip for tiny edits.
license: MIT
metadata:
  author: phorde
  version: 2.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Renamed from context-economy; added prefix-cache discipline and vendor-neutral local-shunt offload pattern.
---

# Context Budget

Maximize accepted engineering work per quota and latency dollar—not raw token counts alone. Pair with [terse-output](../terse-output/SKILL.md) to trim output verbosity and [session-handoff](../session-handoff/SKILL.md) for clean thread transitions.

## 1. Retrieve Only What the Task Needs
1. State active intent, target files, constraints, and acceptance tests before reading.
2. For known paths, read exact line ranges. For unknown paths, search symbols, manifests, and scoped text first.
3. **Offload heavy reads (> 350 lines) & boilerplate:** when a local cheap-model CLI helper is configured (e.g., `$SHUNT_CMD bulk-read --question "<exact question>" --paths <files...>`), delegate whole-file extraction to return compact `file:line` bullets instead of loading raw files into your expensive primary window. Keep secret/credential paths on a strict denylist.
4. Use [repo-atlas](../repo-atlas/SKILL.md) on large unfamiliar repos instead of scanning every folder repeatedly.
5. Filter verbose command outputs deterministically (`tail`, `grep`, `--quiet`, JSON field projection); keep full logs on disk and read only failure excerpts.

## 2. Protect Prompt Prefix Caches
Prompt caching cuts repeated input cost dramatically when prefixes stay byte-identical:
- Keep system instructions, tool schemas, and `AGENTS.md` stably ordered; avoid injecting volatile timestamps, random IDs, or dynamic lists near the top of the prompt.
- Load skills, MCP servers, and reference docs **on demand** only when triggered; disable unused MCP tools before long sessions.
- Prefer deferred tool search/discovery over preloading dozens of tool definitions every turn.
- Avoid switching models mid-session on long threads unless cache rebuild cost is outweighed by task tiering ([model-tiering](../model-tiering/SKILL.md)).

## 3. Reuse, Don't Re-Read
- Do not re-read unchanged files already in context; invalidate only after edits.
- Cache deterministic build/analysis outputs by input hash ([script-first-ops](../script-first-ops/SKILL.md)).
- Reuse the current session for tightly coupled follow-ups; move unrelated tasks to a fresh session via [session-handoff](../session-handoff/SKILL.md).

## 4. Subagent Return Envelope
When returning results to a parent agent, skip prose wrappers:
```text
STATUS: ok|blocked|partial
FINDINGS:
- [Blocker|Major|Nit] file:line | cause | minimal fix
CHANGED: path1, path2
CHECKS: cmd -> exit=0 (1 line)
```
Write outputs exceeding 10 findings to a file and return `STATUS`, `COUNT`, and `REPORT: <path>`.

## 5. Verify Savings Honestly
Compare paired tasks (same inputs, checks, effort) tracking uncached input, cache reads/writes, output, tool overhead, wall time, and rework. Report real quota deltas separately from API-equivalent estimates.
