---
name: worktrees
description: Isolate independent or risky Git changes in worktrees with explicit ownership, safe integration and cleanup. Use for concurrent writers, experiments and material changes; avoid extra lanes for trivial sequential work.
license: MIT
metadata:
  author: alvinunreal
  version: 1.1.0
  upstream: alvinunreal/oh-my-opencode-slim (d78adce)
  last_synced: '2026-12-12'
  local_changes: Portable worktree protocol honoring existing scheduler ownership and authorized autonomy.
---

# Isolated Git worktrees

## Choose ownership and scope

Reuse the harness or scheduler's existing isolated lane when available. Do not create a second worktree or controller around it. The mission owner assigns a unique path, base commit, branch, writer, file ownership and acceptance criteria. Independent read-only workers need no separate checkout unless isolation is necessary. Trivial sequential work needs no extra lane.

## Prepare

- Inspect git status, current HEAD, worktree list, branch names and project instructions. Preserve uncommitted work and concurrent changes.
- Prefer the project's canonical worktree directory and naming. When using the legacy Slim layout, use `.slim/worktrees/<slug>` and its local metadata only if Slim owns that lane. Do not expose nested worktrees to broad repo discovery.
- Use an exact base commit; create a uniquely named branch and path. Register ownership and state in the existing mission record. Avoid duplicate manifests.
- Respect repository authorization. Reversible setup, local commits and integration within an authorized mission need no repeated approval. Never infer authorization to discard unknown or uncommitted work, force-push, rewrite shared history, or delete another owner's lane.

## Execute and integrate

Each writer works only in its assigned checkout. Keep instructions, tests and artifact paths scoped. Commit bounded increments and record commit IDs. Verify diff, acceptance criteria and applicable release gates; integrate with an authorized merge/cherry-pick strategy only after checking current target and conflicts. Do not hide failed checks or overwrite concurrent edits. Run final checks against the integrated commit when needed.

## Cleanup

Verify work is integrated or durably archived, checkout clean and no active lease or dependent job remains. Remove only the owned, clean worktree with normal Git commands. Retain evidence and checkpoints; preserve unrelated branches. Escalate ambiguous ownership or destructive cleanup. Record unresolved lanes instead of force-removing them.

Use [verification-planning](../verification-planning/SKILL.md) for material integration checks.
