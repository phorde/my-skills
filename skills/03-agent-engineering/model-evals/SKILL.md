---
name: model-evals
description: Build regression eval harnesses comparing prompts, skills, and models on accuracy, cost, latency, and safety.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Initial distilled eval harness, rubric grading, and regression gate workflow.
---

# Model & Prompt Evals

Stop shipping prompt, skill, or model changes by vibes. Measure every material change against a small, representative task suite that catches silent regressions before rollout.

## 1. Build a Minimal High-Signal Dataset
Start with **15–30 real tasks** pulled from observed failures, bugs, and high-frequency user intents (never toy textbook riddles):
- Include **happy paths**, **edge cases**, **negative/abstention cases** (should refuse or skip), and **adversarial inputs** (prompt injection, missing files, malformed data).
- Freeze a **holdout split** untouched during prompt iteration so improvements reflect generalization, not overfitting.
- Store cases in version-controlled JSONL/YAML with explicit input fixtures, allowed tools, and expected pass criteria.

## 2. Grade Deterministically First
| Check Layer | Use For | Rule |
|---|---|---|
| **Deterministic graders (`$0`)** | Exit codes, unit tests, JSON schema, regex invariants, exact diffs, safety denylists | Default whenever possible; reproducible and instant |
| **Paired human spot-check** | Subtle prose, visual craft, architecture judgment | Calibrate 10–20 cases before trusting automated judges |
| **LLM-as-judge (secondary)** | Open-ended rubrics after deterministic checks pass | Use a pinned rubric + different model family; watch position/length bias |

## 3. Run Controlled Comparisons
Change **one variable at a time** (model *or* skill *or* prompt) while pinning temperature, tools, effort, and permissions:
- Track **pass@1 / pass^k** (consistency matters for production automation), **uncached/cached input tokens**, **output tokens**, **wall latency**, **tool errors**, and **rework turns**.
- Separate actual quota usage from estimated API-dollar equivalents.
- Record baselines as versioned artifacts so CI or nightly jobs flag accuracy drops or cost spikes immediately.

## 4. Promotion & Rollback Gate
Promote a cheaper model or edited skill ([model-tiering](../../02-token-economy/model-tiering/SKILL.md)) only when:
1. Holdout task pass rate meets or exceeds baseline on critical assertions.
2. Zero new safety/privacy/hallucination regressions appear.
3. Net cost/latency improvement beats run-to-run noise.

Pair with [semantic-routing](../semantic-routing/SKILL.md) for closed-choice classifiers and [workflow-retro](../workflow-retro/SKILL.md) to turn production misses into new regression cases.
