---
name: marvin-finish
description: Gate a Marvin merge on clean scope, intact tests and verify:all evidence for the candidate SHA.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-02'
  local_changes: Original Marvin workflow inspired by akitaonrails/my-skills.
---

# Finish a Marvin change

1. Record the candidate with `git rev-parse HEAD`. Check `git status --porcelain` and
   inspect the diff against the target branch, including test, CI and lockfile changes.
2. Reject unfinished work. Check added lines for TODOs, placeholders, commented-out
   implementations and debug output. Reject speculative interfaces and generic
   wrappers whose only caller forwards the same inputs.
3. Reject weakened coverage. Check removed assertions, broader mocks, skips,
   quarantines and relaxed timeouts. Exercise changed business rules with real
   contracts or disposable integration dependencies.
4. Run the project `verify:all` from the clean candidate checkout. Record the SHA,
   commands and exit codes. Check that HEAD and the tracked tree still match the
   candidate afterward. Include CI evidence only when it identifies this same SHA.
5. Block on a finding, a skipped required stage, or an unresolved review. After any
   change to the candidate, verify the new SHA before merge.
