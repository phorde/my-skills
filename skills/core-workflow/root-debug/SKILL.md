---
name: root-debug
description: Diagnose bugs and regressions by reproducing the failure, tracing its cause and verifying a focused fix.
license: MIT
metadata:
  version: 1.0.0
  upstream: Local
  last_synced: '2026-11-29'
  local_changes: Four-phase scientific root-cause investigation protocol.
---

# Root-cause debugging

1. Reproduce the smallest failure and record the input, expected result and actual result. Check recent changes and trace the first invalid state.
2. Identify the violated invariant and compare similar working code. Test one falsifiable hypothesis at a time. Remove temporary probes after use.
3. Fix the cause at its source. When the regression needs coverage, reproduce it with a failing check first and prove that the fix passes it.
4. Repeat the original case and run focused checks first. Extend to the applicable suite for the affected surface and risk. Report verified evidence and any remaining blocker.

If workarounds accumulate or symptoms shift, restate the invariant and compare competing causes. Treat an example as evidence of a constraint. Ask for a user decision only when evidence cannot resolve a material requirement or permission. Continue independent checks while it is pending. When asked for a workflow review, propose one change tied to an observed failure and a check that can confirm improvement.
