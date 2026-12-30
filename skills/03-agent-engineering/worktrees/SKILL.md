---
name: worktrees
description: Isolate parallel or risky agent changes in dedicated Git worktrees without cross-branch interference.
license: MIT
metadata:
  author: phorde
  version: 2.1.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Generalized away from host-specific orchestrator wording; preserved quota-isolation warning and safe cleanup checks.
---

# Git Worktrees for Parallel Agents

Isolate concurrent writers, experimental spikes, or untrusted PR verification in separate Git worktrees sharing one repository object store.

## 1. Before Creating a Worktree
1. Check `git status --short --branch` and `git worktree list` in the main checkout.
2. Remember worktrees branch from a **commit**, not uncommitted edits. Account for WIP or unpushed commits explicitly before spawning parallel work.
3. Keep concurrent writers on **disjoint file paths** to avoid painful merge conflicts; use read-only views or the parent checkout for pure reviews.

## 2. Create & Scope Cleanly
- Use your orchestrator's built-in worktree isolation when available; otherwise create one under a clean git-ignored directory:
  ```bash
  git worktree add -b feat/<slug> ../worktrees/<slug> origin/main
  ```
- Give each worker a bounded brief: exact base SHA, owned paths, non-goals, and runnable acceptance commands.
- **Keep secrets out:** never copy production `.env` files, keys, or tokens into disposable worktrees unless explicitly required and isolated.
- **Quota isolation warning:** Git worktrees isolate *files*, **not** API rate limits or provider quotas. Parallel workers hitting the same provider share the same concurrency/window pool ([model-tiering](../../02-token-economy/model-tiering/SKILL.md)).

## 3. Verify, Integrate & Clean Up
1. Record the child branch, commit SHA, and base SHA.
2. Inspect `git diff <base>..<head>` for unintended edits and run focused tests inside the worktree before merging.
3. Integrate into the target branch from the parent checkout, then re-run the repository gate on the **integrated tree** and log real exit codes.
4. Remove a worktree (`git worktree remove <path>`) **only** after verifying its commits are merged or archived, no process still holds it, and no uncommitted WIP remains. Never force-delete dirty worktrees without explicit owner approval.
