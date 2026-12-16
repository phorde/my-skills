---
name: verify-gate
description: Choose and run checks that prove a change works through its normal entry points and satisfies release gates.
license: MIT
metadata:
  version: 1.0.0
  upstream: UPSTREAM.json (d78adce)
  last_synced: '2026-11-29'
  local_changes: Standardized frontmatter metadata.
---

# Verification gate

1. State what the change must prove. Identify the affected entry points, invariants, likely failure modes and observable acceptance criteria.
2. Choose focused checks with enough evidence to distinguish success from failure. Reuse evidence tied to the same revision, environment and criterion. Set a verification budget based on the affected boundary. Use the repository’s normal gates. For unclear behavior, inspect the local version or authoritative docs and add only the evidence needed.
3. Run the applicable lint, type, unit, integration, build and end-to-end checks through the project’s verify:all entry point when available. Use disposable services and synthetic fixtures. Follow the project convention for visually checking affected flows.
4. Record the exact commands, exit codes, observed assertions and any blocked or skipped required stage. A skipped required gate blocks completion. Record the affected criterion and carry on with independent checks.

Use the [security and PostgreSQL gate](references/security-gate.md) and [disposable Compose template](references/docker-compose.test.yml) where applicable. Pin scanners and keep production data and credentials outside the test stack. Canonical cross-project backing standard: `/home/ubuntu/projects/engineering-handbook` (`standards/security-and-observability.md`, `scripts/verify.sh`).
