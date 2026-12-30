---
name: ci-pipelines
description: Build fast, secure CI/CD workflows with SHA-pinned actions, minimal permissions, caching, and fast-fail gates.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Initial community-ready CI/CD security, speed, and reliability standard.
---

# CI/CD Pipelines

Keep pipelines **fast enough that nobody skips them** and **strict enough that forks cannot steal secrets**.

## 1. Security Defaults (Non-Negotiable)
- **Minimal `GITHUB_TOKEN` permissions:** set `permissions: contents: read` at workflow top level; grant `packages: write` or `pull-requests: write` only on the single job that needs it.
- **Pin third-party actions by full commit SHA:** `uses: actions/checkout@<40-char-sha> # vX.Y.Z`—never floating `@main` or `@v4` tags.
- **Never use `pull_request_target`** with checkout of untrusted fork head code (classic secret-exfiltration path).
- **Guard shell injection:** pass `${{ github.event.* }}` strings through `env:` variables rather than interpolating directly inside `run:` scripts.
- **Lockfile-only installs:** use `bun install --frozen-lockfile`, `npm ci`, or `uv sync --frozen` with lifecycle hooks reviewed ([supply-chain-audit](../../07-security-quality/supply-chain-audit/SKILL.md)).

## 2. Speed & Signal Layout
1. **Cancel stale runs:** enable `concurrency: { group: "${{ github.workflow }}-${{ github.ref }}", cancel-in-progress: true }` on PR branches.
2. **Fail fast in order:** run cheapest deterministic gates first (`lint` / frontmatter / schema -> `typecheck` -> unit tests -> integration/build -> E2E/container scan).
3. **Cache safely:** cache package manager stores keyed on lockfile hashes; never restore PR caches into release jobs without scoping.
4. **Explicit timeouts:** set `timeout-minutes: 10` (or smallest realistic bound) on every job so hung processes never burn billing minutes.
5. **Reproducible local parity:** every CI step should invoke one documented script (`scripts/verify.sh`, `bun run check`, `uv run ...`) runnable identically on a developer laptop.

## 3. Supply-Chain & Release Integration
- Build release container images once, sign/attest, and promote the **exact immutable `@sha256` digest** across staging -> production ([gitops-deploy](../gitops-deploy/SKILL.md)).
- Keep zero production secrets in PR validation workflows; use OIDC federation over long-lived cloud keys where supported.
- Never silence a failing job with `continue-on-error: true` unless the step is explicitly informational and non-gating.

## Verification
- Confirm workflow syntax (`actionlint` if installed), pinned SHAs, top-level read permissions, and one green run from a clean checkout.
- Pair with [delivery-gate](../../07-security-quality/delivery-gate/SKILL.md) and [pr-audit](../../07-security-quality/pr-audit/SKILL.md).
