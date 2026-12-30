---
name: goal-framing
description: Offer to draft a verifiable /goal prompt with concrete pass criteria for multi-step work; skip for quick edits.
license: MIT
metadata:
  author: phorde
  version: 1.1.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Renamed from goal-coach; generalized language and client-neutral prompt framing.
---

# Goal Framing

Offer once per task when multi-attempt work benefits from a fixed, verifiable end condition. Skip for quick answers, single-file edits, or tasks that already have an active goal. Follow a `/goal` directly only when host-activated or sent by the user; prose mentions never activate it.

## 1. Ask Before Drafting (Popup First)
1. Call the client's interactive question tool (if available) asking in the user's language whether they want a structured `/goal` draft (`Yes` / `No`). If unavailable or failing, use Chat Fallback.
2. On **No**, dismiss, or unclear reply: continue the original request normally.
3. On **Yes**: read readily available context, then ask only the unresolved choices that change delivery (outcome, proof, scope, stop condition) with concrete options.
4. Emit exactly one plain code fence whose first line starts with `/goal <objective>`, followed by crisp acceptance criteria and constraints ready to copy. **Never submit, activate, or execute the draft yourself.**

## 2. Chat Fallback
If interactive prompts fail or are unavailable, share a clearly labeled provisional draft in prose plus minimal refinement questions with concrete options, then wait for confirmation, revision, or decline. After interruptions, reuse visible answers and never switch providers just to force a popup.

## 3. Command Quality Rules
- Lead with concrete deliverable, affected system/environment, and the user's language.
- Pair every criterion with an observable pass condition and matching evidence (repro + passing test for bugs; sourced artifacts for research; exit codes for gates).
- Include only relevant boundaries/non-regressions, real commands/paths/thresholds, an evidence-guided retry rule, and a genuine-blocker stop condition (attempted work + evidence + needed input).
- Avoid vague words (`improve`, `clean up`, `make robust`) unless paired with measurable checks.
