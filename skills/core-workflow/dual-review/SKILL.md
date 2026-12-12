---
name: dual-review
description: Dual-agent Elephant (full-context architect/builder) and Goldfish (zero-context independent critic) review workflow. Use before implementing complex changes or before merging significant diffs to eliminate tunnel vision and confirmation bias.
license: MIT
metadata:
  version: 1.1.0
  upstream: Local
  last_synced: '2026-12-08'
  local_changes: Portable dual-agent review with deterministic evidence pre-check and asymmetric Goldfish contract.
---

# Elephant–Goldfish Review Protocol

Split creation from adversarial review across **context boundaries** so the reviewer never shares the author's blind spots:

- **Elephant (Orchestrator / Author):** Holds full thread history, constraints, trade-offs, and prior attempts. Produces the specification, architecture plan, or code diff.
- **Goldfish (Fresh-Context Reviewer):** Runs in a clean, zero-history subagent (`invoke_subagent`, `delegate_task`, or `Agent` depending on harness) with **read-only expectations** and sees **only** the target artifact/diff plus the actual files on disk—zero persuasive narrative from the conversation.

## When to Use

- High-stakes specs, database migrations, security boundaries, or multi-file refactors.
- Before calling a complex implementation "done" or opening/merging a PR.
- Whenever you notice tunnel vision or repeated patches (use `root-debug` to reassess the invariant). Skip a separate review for low-risk increments with sufficient deterministic evidence.

## Step 1 — Frame & Deterministically Verify Packet (Elephant)

Before invoking Goldfish, run the zero-token evidence & hygiene check on the target doc or `.marvin/board/<slug>/`:

```bash
python3 /home/ubuntu/scripts/marvin-verify-evidence.py --board-dir <dir> --repo-root <repo>
```

Then prepare a brief, neutral packet naming ONLY objective inputs:
1. Exact file paths or git commit/diff range to inspect.
2. Stated invariants and non-goals (1–3 bullets, no persuasive framing like "verify this clean fix works").
3. Review lens to apply (choose 1–3 based on risk):
   - **Zoom-Out / YAGNI:** Over-engineering, reinvented local utilities, premature optimization, wrong abstraction altitude.
   - **Spec / Design Critic:** Missing failure modes, edge cases, silent state corruption, unverified assumptions.
   - **Implementation / Code Quality:** Logic bugs, race conditions, broken error paths, missing tests, security/secret hygiene.

## Step 2 — Dispatch Asymmetric Goldfish Subagent

Launch a fresh-context review subagent via your harness tool (`invoke_subagent`, `delegate_task`, or `Agent`, `role: "review"`). **Asymmetric rule:** prefer a stronger or distinct model family for Goldfish (`gpt-6.2-sol`, Claude, or Neon) rather than having a lightweight worker model critique itself:
- **Zero assumptions:** Treat every claim in the document/PR description as unverified until confirmed directly in workspace files or test commands.
- **No chitchat / no code edits:** Report findings ranked strictly by severity:
  - `Blocker` — correctness, data loss, security flaw, broken invariant, or blocking gap.
  - `Major` — fragile error handling, missing edge-case test, harmful duplication, or YAGNI bloat.
  - `Nit` — naming, minor clarity, or polish.
- Each finding MUST cite exact `file:line`, concrete failure scenario, and minimal fix.

## Step 3 — Triage & Close Loop (Elephant)

1. Verify every `Blocker` and `Major` directly against code/behavior (reject false positives with evidence; fix genuine issues).
2. Re-run the project verification gate (`tests`, `lint`, `typecheck`).
3. Re-review materially changed findings or boundaries. Record unresolved critical decisions with their affected acceptance criteria, and continue independent work.
