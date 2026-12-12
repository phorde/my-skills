---
name: elephant-goldfish
description: Dual-agent Elephant (full-context architect/builder) and Goldfish (zero-context independent critic) review workflow. Use before implementing complex changes or before merging significant diffs to eliminate tunnel vision and confirmation bias.
license: MIT
metadata:
  author: phorde
  version: 1.1.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-12'
  local_changes: Risk-triggered independent review, bounded handoff, and nonblocking critical decisions.
---

# Elephant–Goldfish Review Protocol

Split creation from adversarial review across **context boundaries** so the reviewer never shares the author's blind spots:

- **Elephant (Orchestrator / Author):** Holds full thread history, constraints, trade-offs, and prior attempts. Produces the specification, architecture plan, or code diff.
- **Goldfish (Fresh-Context Reviewer):** Runs in a clean, zero-history subagent (`invoke_subagent`, `delegate_task`, or `Agent` depending on harness) with **enforced read-only permissions where available** and sees **only** the target artifact/diff plus the actual files on disk—zero persuasive narrative from the conversation.

## When to Use

- High-stakes specs, data migrations, security boundaries, or materially risky refactors. Skip separate review for low-risk changes with sufficient deterministic evidence.
- Before calling a complex implementation "done" or opening/merging a PR.
- Whenever you notice tunnel vision or repeated patches (pair with `../critical-thinking-guards/SKILL.md`).

## Step 1 — Frame the Review Packet (Elephant)

Prepare a brief, neutral packet naming ONLY objective inputs:
1. Exact file paths or git commit/diff range to inspect.
2. Stated invariants and non-goals (1–3 bullets, no persuasive framing like "verify this clean fix works").
3. Review lens to apply (choose 1–3 based on risk):
   - **Zoom-Out / YAGNI:** Over-engineering, reinvented local utilities, premature optimization, wrong abstraction altitude.
   - **Spec / Design Critic:** Missing failure modes, edge cases, silent state corruption, unverified assumptions.
   - **Implementation / Code Quality:** Logic bugs, race conditions, broken error paths, missing tests, security/secret hygiene.

## Step 2 — Dispatch Independent Goldfish Subagent

Launch a fresh-context review subagent only when independent review is justified, via your harness tool (`invoke_subagent`, `delegate_task`, or `Agent`, `role: "review"`) with explicit instructions:
- **Zero assumptions:** Treat every claim in the document/PR description as unverified until confirmed directly in workspace files or test commands.
- **No chitchat / no code edits:** Report findings ranked strictly by severity:
  - `Blocker` — correctness, data loss, security flaw, broken invariant, or blocking gap.
  - `Major` — fragile error handling, missing edge-case test, harmful duplication, or YAGNI bloat.
  - `Nit` — naming, minor clarity, or polish.
- Each finding MUST cite exact `file:line`, concrete failure scenario, and minimal fix.

## Step 3 — Triage & Close Loop (Elephant)

1. Verify every `Blocker` and `Major` directly against code/behavior (reject false positives with evidence; fix genuine issues).
2. Re-run the project verification gate (`tests`, `lint`, `typecheck`).
3. Re-review materially changed findings or boundaries (max 2 loops per increment unless new evidence warrants escalation). Record unresolved critical design decisions in the project decision queue; continue independent work. Do not weaken acceptance criteria to close the loop.
