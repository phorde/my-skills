---
name: technical-clarity
description: Write crisp, active-voice technical docs, runbooks, and reports calibrated to ASD-STE100 with verifiable refs.
license: MIT
metadata:
  author: phorde
  version: 1.2.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Renamed from tech-write; generalized language routing and scrubbed private identifiers.
---

# Technical Clarity (ASD-STE100 ~80%)

Write unambiguous, verifiable engineering prose calibrated to Simplified Technical English principles (~80% ASD-STE100): easy to scan, impossible to misread, zero filler.

## 1. Sentence & Structure Rules
- **One idea per sentence:** target 15–25 words max. Split compound instructions into numbered steps or flat bullets.
- **Active voice & imperative steps:** lead procedures with concrete verbs (*"Run `pytest -q`"* rather than *"It is recommended that tests be executed"*).
- **One term, one meaning:** stick to canonical names from `GLOSSARY.md` or the codebase; never invent mid-document synonyms for variety.
- **Zero fluff:** skip greetings, praise, transition padding, and apologies. Lead with state, evidence, or the required decision.

## 2. Audience Language Routing
- Match the user's or project's stated language for human-facing replies, runbooks, and wiki notes; keep CLI flags, identifiers, and YAML keys untranslated.
- Default to terse technical English for `AGENTS.md`, code comments, docstrings, API specs, and Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`).
- For public prose and marketing pages, pair with [natural-prose](../natural-prose/SKILL.md) to avoid stiff robotic rhythm.

## 3. Explicit 6-State Reporting Taxonomy
Never claim test results or runtime status from memory. Label multi-track status clearly:
1. **`Implemented and verified`** — applied and confirmed green by live command/probe after the final edit.
2. **`Implemented, not yet verified`** — on disk, awaiting runtime/reboot/external check (name the missing step).
3. **`Proposed`** — designed or planned without mutating host state.
4. **`Investigating`** — root cause or trade-off still under measurement.
5. **`Blocked`** — halted by a concrete dependency, permission, or technical limit (cite exact blocker).
6. **`Awaiting approval`** — paused intentionally before irreversible, destructive, or external actions.

## 4. Citation & Safety Hygiene
- Link exact files and lines (for example, `[server.ts:42](<path/to/file>#L42)`) and report skipped or mocked checks honestly with exact scope.
- Never print secrets, API tokens, private emails, financial balances, or sensitive personal/patient data.
