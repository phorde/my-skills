---
name: semantic-routing
description: Design and evaluate closed-choice semantic classifiers for routing, triage, or retrieval when rules fall short.
license: MIT
metadata:
  author: phorde
  version: 1.2.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Renamed from decision-models; scrubbed private registry mentions into vendor-neutral contract guidance.
---

# Semantic Routing & Decision Models

Use deterministic rules for quotas, permissions, test results, pricing, and known facts. Use a closed-choice classifier only when semantic judgment is required; reserve generative models for open-ended planning. **A classifier advises policy—it never authorizes spending, access, or destructive actions.**

## 1. Define the Decision Contract
- Specify crisp, mutually distinguishable labels, boundary examples, forbidden actions, and an explicit **abstention path** (`unknown` / `escalate`). Allow multi-label output only when required.
- Send only the minimal sanitized context and valid alternatives. Pin provider, model ID, adapter, and rubric revision.
- Validate response schema and score ranges strictly; never treat a raw LLM score as a calibrated probability without calibration testing.
- Enforce privacy, entitlement, and spend gates on every call; **fail closed** when no authorized endpoint exists.
- On timeout, malformed output, disagreement, drift, or low confidence, abstain or trigger the conservative deterministic fallback. Bound retries and block recursive escalation loops.

## 2. Qualification & Rollout
1. Build a labeled dataset with independent ground truth covering ambiguity, out-of-distribution input, prompt injection, and high-risk false negatives.
2. Split **calibration** and **holdout** sets before tuning thresholds.
3. Compare three baselines: **rules-only**, **closed-choice classifier**, and **generative model** ([model-evals](../model-evals/SKILL.md)).
4. Track coverage/abstention, per-class precision/recall, confusion matrix, calibration error (when probabilities exist), latency, cost, and downstream accepted work.
5. Roll out **shadow mode -> canary -> default**; keep an instant rollback trigger on drift.

## 3. Vendor Contract Verification
Check the active provider's official documentation before adopting specialized classification/decision endpoints (for example, dedicated structured-decision APIs vs standard chat/tool endpoints). Confirm endpoint URL, auth mechanism, response schema, confidence semantics, data-retention controls, and quota eligibility—never assume generative flags carry over unchanged.

## 4. Boundary Hygiene
- Keep model annotations separate from deterministic scores, billing totals, or security policy truth.
- Never forward raw credentials, private account IDs, or unredacted sensitive payloads to classification APIs.
- Pair with [script-first-ops](../../02-token-economy/script-first-ops/SKILL.md) for deterministic boundaries and [delivery-gate](../../07-security-quality/delivery-gate/SKILL.md) for rollout evidence.
