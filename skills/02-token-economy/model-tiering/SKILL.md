---
name: model-tiering
description: Route tasks across fast, standard, frontier, and local models using complexity, cost/quota tier, and privacy bounds.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Public vendor-agnostic generalization of quota-aware multi-model routing.
---

# Model Tiering & Routing

Match every task to the **cheapest model tier that meets its accuracy and safety bar**. Reserve frontier reasoning models for architecture, hard debugging, and adversarial review—never bulk reading or boilerplate.

## 1. Four-Tier Capability Ladder
| Tier | Best For | Avoid Using For |
|---|---|---|
| **0 · Deterministic** | Parsing, linting, SQL checks, PDF compilation, hash diffs, regex | Open-ended ambiguity (use [script-first-ops](../script-first-ops/SKILL.md)) |
| **1 · Fast / Cheap / Local** | Bulk file summarization, classification, boilerplate, test scaffolding, translation drafts | High-stakes architecture, security sign-off, subtle concurrency bugs |
| **2 · Standard** | Feature slices, scoped bug fixes, refactors with tests, UI implementation | Unbounded multi-repo specs or novel threat modeling |
| **3 · Frontier / Reasoning** | System design, ambiguous root-cause analysis, security audits, independent review | Reading 10 raw logs, renaming symbols, routine formatting |

## 2. Routing Decision Rules
1. **Privacy gate first:** regulated, confidential, or secret-bearing inputs must stay within approved enterprise/local endpoints—never route sensitive payloads to unvetted free tiers.
2. **Quota & latency awareness:** check live usage/rate limits before fanning out parallel subagents; remember parallel sessions on one provider share the same rate-limit pool.
3. **Seat affinity & cache reuse:** keep tightly coupled turns on the same model to preserve prompt caches ([context-budget](../context-budget/SKILL.md)). Switch tiers at clean task boundaries via [session-handoff](../session-handoff/SKILL.md).
4. **Independence for review:** pair authors with a reviewer from a **different model family** when risk warrants it ([adversarial-review](../../03-agent-engineering/adversarial-review/SKILL.md)).
5. **Escalation circuit breaker:** promote up one tier only after concrete failure evidence (failing test, missed invariant)—never retry the same prompt blindly in a loop.

## 3. Keep Routing Honest
- Measure acceptance rate, rework loops, and cost per merged task via [model-evals](../../03-agent-engineering/model-evals/SKILL.md) before promoting a cheaper model into a default lane.
- Store live model IDs in a single config/registry file—never hardcode ephemeral snapshot names across skills or prompts.
- Fail closed when no compliant tier is available for a privacy-restricted task.
