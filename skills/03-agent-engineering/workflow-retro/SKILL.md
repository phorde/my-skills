---
name: workflow-retro
description: Review finished agent sessions to spot wasted loops and rank fixes to steering docs, lint gates, or skills.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Initial post-session retrospective workflow turning friction into durable harness fixes.
---

# Agent Workflow Retrospective

Turn painful sessions into permanent compounding improvements—without bloating `AGENTS.md` with knee-jerk rules. Run after a frustrating loop, expensive task, or periodically across a sprint.

## 1. Gather Objective Evidence First
Inspect the concrete record before proposing changes:
- Git diff / revert history, failed test outputs, retry counts, and files read repeatedly.
- Which commands timed out, which tool permissions blocked progress, and which assumptions caused rework.
- Where the agent lacked fast feedback (missing typecheck, test script, schema, or glossary term).

## 2. Diagnose Root Leverage Point
Classify each failure by the **cheapest durable layer** that prevents recurrence:
| Failure Type | Best Fix Layer (Prefer Top -> Bottom) |
|---|---|
| Mechanical syntax, formatting, banned pattern, link drift | **Automated check / CI lint gate** (`$0`, never ignored) |
| Ambiguous repeated command or brittle setup | **Small script / Makefile / package script** ([script-first-ops](../../02-token-economy/script-first-ops/SKILL.md)) |
| Conflicting domain vocabulary or naming churn | **`GLOSSARY.md` entry** ([spec-tdd](../../01-planning/spec-tdd/SKILL.md)) |
| Missing repo-specific workflow or pitfall | **1–3 line conditional rule in `AGENTS.md`** ([instruction-craft](../instruction-craft/SKILL.md)) |
| Repeatable multi-step judgment workflow | **New or sharpened `SKILL.md`** |
| One-off human typo or external outage | **No change** (avoid rule bloat) |

## 3. Ranked Output Format
Emit at most **5 ranked improvements** (highest recurring cost/risk first):
1. **[Layer] Short Title** — *Observed failure:* exact symptom & wasted cost. *Fix:* minimal diff or script. *Proof:* command or metric confirming the issue cannot recur.

## 4. Prune While You Add
Every time you add a steering rule, check for an obsolete or redundant rule to delete or convert into a deterministic check. Pair with [model-evals](../model-evals/SKILL.md) to turn the worst observed failure into a permanent regression case.
