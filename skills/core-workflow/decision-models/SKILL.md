---
name: decision-models
description: Design and evaluate closed-choice semantic classifiers for routing, risk triage, tool selection, retrieval or progress detection. Use only for ambiguous bounded decisions that deterministic rules cannot resolve reliably.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-12'
  local_changes: Calibrated shadow-first semantic decisions with bounded input and fail-closed policy; pending runtime evaluation.
---

# Decision models

Use deterministic rules for quotas, permissions, test results, pricing and other known facts. Use a closed-choice model when semantic judgment is required; use a generative model for open-ended planning. A classifier advises policy; it never authorizes spending, access or destructive operations.

## Define the decision contract

- Specify mutually understandable labels, examples, prohibited actions and an explicit abstention path. Permit multi-label output only where the decision requires it.
- Provide only necessary sanitized context and allowed alternatives. Pin provider, model, adapter and rubric revision. Validate schema and scores; do not interpret a score as a calibrated probability by default.
- Use official supported APIs and eligible quotas. Keep all calls behind financial, privacy and entitlement checks. Fail closed when no authorized route exists.
- On timeout, malformed response, disagreement, drift or insufficient confidence, abstain or use the established conservative fallback. Bound retries and prevent recursive escalation.

## Qualification

Collect representative labeled cases with independent ground truth, including ambiguity, out-of-distribution input, prompt injection and high-risk false negatives. Split calibration and holdout data before tuning. Compare rules-only, classifier and generative baselines. Measure coverage/abstention, class-specific precision/recall, confusion matrix, calibration (when valid probabilities are available), latency, cost and downstream accepted work. Choose risk-specific thresholds on calibration data; evaluate on holdout. Run shadow mode before canary. Promote only with demonstrated benefit and no critical regressions; rollback on drift.

Candidate interfaces: Gemini Decisions, Jev/SystemOne and other provider-supported equivalents; verify actual catalog and contract. [Google discriminative models codelab](https://codelabs.developers.google.com/codelabs/discriminative-models) illustrates the architecture, not performance in Marvin.

Use [deterministic-pipelines](../deterministic-pipelines/SKILL.md) for the control boundary and [verification-planning](../../security-verify/verify-gate/SKILL.md) for evidence.
