---
name: root-cause-debug
description: Diagnose bugs and regressions by reproducing minimally, tracing root cause, and verifying a focused fix.
license: MIT
metadata:
  author: phorde
  version: 1.1.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Renamed from root-debug; aligned cross-links and kept strict 2-3 attempt circuit breaker.
---

# Root-Cause Debugging

Solve bugs at their invariant—never pile speculative patches on top of symptoms.

## 4-Phase Investigation Loop
1. **Reproduce minimally:** capture the smallest input, environment, expected result, and actual result. Check recent git diffs (`git log -n 10`, `git bisect` for regressions) and trace the **first** invalid state.
2. **Isolate the violated invariant:** compare against a working sibling path. Test **one falsifiable hypothesis at a time** with targeted reads or temporary probes (remove all probes afterward).
3. **Fix at the source:** patch the cause, not the downstream caller. When the regression deserves protection, write a failing check first and prove the fix turns it green ([test-harness](../test-harness/SKILL.md)).
4. **Verify proportionally:** re-run the exact reproduction case, then the focused suite covering the affected surface, then any relevant repo gate. Report exact commands, outputs, and remaining risks.

## Circuit Breaker (Stop Retry Loops)
If **2–3 hypotheses or patch attempts fail** on the same symptom, or symptoms shift around:
1. Stop patching immediately and revert speculative edits.
2. Step back and restate the underlying invariant, assumptions, and competing causes.
3. Either collect fresh runtime evidence, escalate to a higher tier ([model-tiering](../../02-token-economy/model-tiering/SKILL.md)), or report the concrete blocker with what was eliminated.

## Guardrails
- Treat one example as evidence of a constraint class—grep sibling callers to avoid leaving identical bugs behind.
- Ask the user only when workspace evidence cannot resolve a material requirement or permission.
- After resolving a painful recurring bug, feed the lesson into [workflow-retro](../../03-agent-engineering/workflow-retro/SKILL.md) to add a durable check.
