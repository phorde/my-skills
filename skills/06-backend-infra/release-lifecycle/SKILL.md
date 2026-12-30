---
name: release-lifecycle
description: Manage semver releases, changelogs, deprecation windows, upgrade guides, and post-merge default-branch audits.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Initial distilled release management, deprecation policy, and post-merge audit guide.
---

# Release Lifecycle & Deprecations

Cut predictable, trustworthy releases where users know what changed, how to upgrade, and what will be removed next.

## 1. Semver & Changelog Discipline
- **Semantic versioning:** `MAJOR` = breaking public contract; `MINOR` = additive capability; `PATCH` = backwards-compatible fix. Match tags (`vX.Y.Z`) to package manifests.
- **Human-readable changelog** (`Keep a Changelog`): group under `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed`, `Security`. Write user impact—not raw commit subjects like `"wip fix lint"`.
- **Pre-cut checks:** clean git tree on default branch, green CI on exact release SHA, passing security/license checks, and reproducible artifact build ([delivery-gate](../../07-security-quality/delivery-gate/SKILL.md)).

## 2. Deprecation & Breaking-Change Window
Never delete a widely used endpoint, flag, or config key overnight:
1. **Warn early:** emit `Deprecation` + `Sunset` HTTP headers, CLI stderr warnings, or structured logs pointing directly to the replacement.
2. **Document migration:** ship exact before/after copy-paste snippets and automated codemods where practical.
3. **Hold a clear window:** wait at least one minor cycle (or published support SLA) while monitoring legacy usage metrics.
4. **Remove cleanly:** delete legacy paths in the planned major release and verify zero stale references with [blast-radius](../../01-planning/blast-radius/SKILL.md).

## 3. Release Smoke Test & Post-Merge Audit
- **Before announcing:** install/pull the published package or image in a **clean environment** (not the author's dev cache) and run a real end-to-end smoke check.
- **Post-merge default-branch audit:** after merging a wave of PRs, run one combined pass on `main` checking CI status on final SHA, orphaned flags/docs, changelog accuracy, and cross-PR regressions ([pr-audit](../../07-security-quality/pr-audit/SKILL.md)).
- Keep a crisp rollback note in every release body (previous known-good version/digest).
