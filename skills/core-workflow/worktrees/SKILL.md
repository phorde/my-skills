---
name: worktrees
description: Use when isolating independent agent changes in Git worktrees under T3 Code.
license: MIT
metadata:
  version: 2.0.0
  upstream: Local
  last_synced: '2026-12-02'
  local_changes: Use T3-managed worktrees and read-only Brain access.
---

# Git Worktrees

## Delegate from T3 Code

- Inspect `git status --short`, the intended base and `git worktree list`. T3 worktrees start from a commit. Account for unpublished commits and working-tree changes before delegation.
- Call `delegate_task` with `isolation: "worktree"` for independent writers. T3 creates and binds the checkout. Pass a bounded spec, owned paths and runnable acceptance checks. Keep concurrent writers on disjoint paths. Reuse the scheduler’s existing worktree. Use the legacy `.slim/worktrees/<slug>` convention only when Slim owns the checkout.
- Use a read-only checkout or the parent workspace for scoped reviews that do not edit. All delegates and worktrees may read the Brain Vault. The parent applies any vault changes.
- Preserve configured provider, model and approval controls. Keep credentials out of prompts, test fixtures and worktrees.

## Verify and integrate

- Record the child commit and base. Inspect the diff for scope and run focused checks there before integration.
- Integrate authorized changes from the parent. Run the project gate on the integrated tree and record real output and exit codes.
- Use T3 to manage T3-owned checkouts. For ordinary Git worktrees outside T3, use the repository convention and verify the branch and checkout permissions. Preserve dirty or unpublished work until its owner authorizes removal. Before cleanup, verify integration or durable archival, no remaining lease, and no dependent job.
