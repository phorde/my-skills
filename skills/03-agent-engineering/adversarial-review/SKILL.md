---
name: adversarial-review
description: Split building from fresh-context, cross-model adversarial review before major merges, migrations, or specs.
license: MIT
metadata:
  author: phorde
  version: 2.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Renamed from dual-review; added doubt-driven cross-model debate rubric and scrubbed private paths.
---

# Adversarial Dual-Agent Review

Separate creation from skepticism across **context and model boundaries** so the reviewer never inherits the author's blind spots:
- **Builder (Full Context):** holds thread history, trade-offs, and prior attempts. Produces the spec, migration plan, or diff.
- **Critic (Fresh Zero-Context):** starts clean in a read-only session seeing **only** the diff/artifact and actual repository files—zero persuasive narrative from the chat.

## When to Use
- High-stakes specs, schema migrations, auth/security boundaries, or multi-file refactors.
- Before marking a risky change "done" or when repeated patches trigger tunnel vision ([root-cause-debug](../../04-implementation/root-cause-debug/SKILL.md)).
- Skip for low-risk edits already covered by strong deterministic checks.

## Step 1 — Verify Facts & Build a Neutral Packet
Run deterministic gates (`lint`, `typecheck`, tests, link/citation checks) **before** spending reviewer tokens. Prepare only neutral inputs:
1. Exact file paths or `base..head` diff range.
2. Stated invariants and non-goals (1–3 factual bullets; never write *"confirm this clean fix works"*).
3. Chosen review lens (run **Spec/Invariants** before **Code/Security** on large changes):
   - **Spec / Contract:** missing failure modes, broken invariants, silent corruption, drift from ADRs.
   - **Doubt / Simplification:** what breaks under 10× load, partial failure, or malicious input? What speculative code should be deleted?
   - **Code / Security:** logic bugs, races, broken error paths, missing negative tests, secret exposure.

## Step 2 — Independent Cross-Model Dispatch
Prefer a **different model family** from the author when available so shared pretraining biases do not hide the same bug (if only one family is available, explicitly mark the review as `single-family` rather than independent).
- Treat every claim in the PR/spec as **unverified** until confirmed in code or command output.
- No chitchat and no code edits. Return findings ranked strictly by severity:
  - `Blocker` — correctness bug, data loss, security flaw, broken invariant.
  - `Major` — fragile error path, missing edge test, harmful duplication, over-engineering.
  - `Nit` — minor clarity or naming.
- Every finding cites exact `file:line`, concrete failure scenario, and minimal fix.

## Step 3 — Resolve & Re-Verify
1. Validate every `Blocker` and `Major` against real behavior (fix real bugs; reject false positives with concrete evidence).
2. Optional tie-breaker on disputed architecture: run a short 2-round cross-model debate stating concrete assumptions and picking the simplest reversible option.
3. Re-run the full relevant gate after fixes and re-review any materially changed boundary.
