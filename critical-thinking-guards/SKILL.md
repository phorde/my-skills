---
name: critical-thinking-guards
description: Step-back and de-anchoring guards for engineering decisions. Use when a task accumulates patches/workarounds or when a request includes examples, templates, or reference outputs that risk narrowing exploration or inducing shallow imitation.
license: MIT
metadata:
  author: alvinunreal
  version: 1.0.0
  upstream: alvinunreal/oh-my-opencode-slim (d78adce)
  last_synced: '2026-11-29'
  local_changes: Merged step-back and deanchor into one compact skill with cross-links to deep-modules and simplify.
---

# Critical Thinking Guards

Apply two lightweight cognitive circuit breakers before implementing non-trivial changes or repeating a failing approach.

## 1. Step-Back Guard (Anti-Patch Accumulation)

Momentum is a poor architect. Each local fix or compatibility shim looks harmless alone, yet stacked patches create accidental complexity no one would design intentionally.

Trigger conditions:
- Two or more workarounds, fallback flags, or compatibility shims added onto one flow.
- A parallel legacy/new code path built instead of fixing the core abstraction.
- Tests repeatedly failing for shifting symptoms around the same invariant.

Protocol:
1. Pause implementation and inspect the original goal plus current constraints from disk/logs.
2. Ask: *"If starting clean with what is known now, would this design look like this?"*
3. If no: summarize (a) where the current path drifts, (b) why patch stacking increases risk, and (c) the cleaner minimal redesign. Propose or apply the root fix rather than adding a third workaround.
4. If yes: continue directly with explicit boundary checks.

## 2. De-Anchoring Guard (Examples as Evidence, Not Templates)

Examples, mockups, and sample outputs pull strongly toward shallow rewording instead of genuine problem-solving.

Trigger conditions:
- The prompt includes reference code, template layouts, or sample prose without demanding verbatim format compliance.
- A draft output reads like a thin edit of the example.

Protocol:
1. Separate **invariants** (user intent, quality bar, constraints, audience, domain rules) from **incidentals** (specific sample names, phrasing, ordering, decorative choices).
2. Discard incidentals; design directly from the inferred invariants and local codebase architecture.
3. Verify the result against domain rules (`AGENTS.md`, `PRD.md`, schema contracts) — copy an example's exact structure only when strictly mandated (e.g., legal/clinical templates or explicit schema tests).

## Cross-Links
- `../deep-modules/SKILL.md` for structural redesign when abstraction boundaries fail.
- `../simplify/SKILL.md` for safe post-implementation complexity reduction.
