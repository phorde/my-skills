---
name: instruction-craft
description: Write and audit concise SKILL.md, AGENTS.md, and CLAUDE.md files with conditional triggers and token budgets.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Initial distilled authoring and stocktake protocol for agent steering docs and skills.
---

# Instruction Craft

Write documents optimized for how coding agents actually load, attend to, and follow instructions—never human blog essays. Every unnecessary line in a steering file taxes **every single turn**.

## 1. Progressive Disclosure Layout
1. **Always-loaded tier (tiny):** `AGENTS.md` / `CLAUDE.md` (`<= 120` lines) and skill `description` frontmatter (`<= 150` chars, stating *when to use* and *when to skip*).
2. **Triggered tier (lean):** `SKILL.md` body (`<= 150` lines, `<= 10 KiB`) containing numbered workflows, hard constraints, and decision tables.
3. **Reference tier (on demand):** deep checklists, SQL recipes, and worked examples moved into `references/` and linked explicitly by condition.

## 2. High-Adherence Rule Patterns
- **Use conditional emphasis sparingly:** wrap fragile, easily ignored invariants in explicit condition blocks so agents know *when* the rule fires:
  ```xml
  <important if="editing database migrations or production schemas">
  Separate DDL from large data backfills; use expand-and-contract.
  </important>
  ```
- **Imperative, verifiable verbs:** *"Run `pytest -q` before finishing"* beats *"Always make sure code quality is high."*
- **Point, don't paste:** link authoritative files (`docs/adr/0003.md`) or scripts (`scripts/check.py`) instead of duplicating rules that drift stale.
- **One source of truth:** never repeat the same policy across `AGENTS.md`, `CONTRIBUTING.md`, and 4 skills.

## 3. Skill & Steering Stocktake Audit
Run periodically alongside [workflow-retro](../workflow-retro/SKILL.md):
- Flag skills with bloated descriptions (`> 160 B`), overlapping triggers, or zero real-world usage over 30 days.
- Delete generic truisms the model already knows ("write clean code", "add comments"). Keep only repo-specific facts, non-obvious pitfalls, and observed failure fixes.
- Test every relative link, frontmatter key, and CLI example deterministically ([script-first-ops](../../02-token-economy/script-first-ops/SKILL.md)).
- Validate that no private secrets, internal hostnames, or ephemeral model snapshot IDs crept into shared instructions.

## Red Flags
- Copying an entire framework manual into `SKILL.md`.
- Vague trigger descriptions (*"Helps with frontend tasks"*) that fire on every prompt.
- Stacking ALL-CAPS threats (`NEVER EVER!`) instead of clear conditional rules + automated lint gates.
