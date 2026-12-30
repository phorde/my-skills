---
name: delivery-gate
description: Pick and run end-to-end checks proving changes work through normal entry points before done, PR, or release.
license: MIT
metadata:
  author: phorde
  version: 1.1.0
  upstream: UPSTREAM.json (d78adce)
  last_synced: '2026-12-30'
  local_changes: Renamed from verify-gate; scrubbed private handbook reference and aligned cross-links.
---

# Delivery & Verification Gate

Prove a change works through its **real entry points** before calling it done, opening a PR, or cutting a release.

1. **State what must be proven:** list affected entry points, invariants, likely failure modes, and observable acceptance criteria.
2. **Choose minimum decisive checks:** reuse evidence only when tied to the exact same revision, environment, and inputs. Size verification depth to the boundary risk; rely on the repository's normal gates first (`verify:all`, CI script, test runner).
3. **Run through normal entry points:** execute applicable lint, typecheck, unit, integration, build, and E2E checks using disposable services and synthetic fixtures. Inspect UI flows visually when visual output changed ([interface-craft](../../05-design-ui/interface-craft/SKILL.md), [agent-browser](../../05-design-ui/agent-browser/SKILL.md)).
4. **Record exact evidence:** list every command run, exit code, key assertions, and any skipped or blocked required gate. **A skipped required gate blocks completion.**

## User-Facing Acceptance
When changing what users see or do, walk the affected journey through its normal entry point with representative test data for every impacted role. Record tested revision, environment, steps, expected outcome, and observed outcome. Attach screenshots/traces only when clarifying and free of sensitive data. Mark journeys explicitly as `unverified` when entry points are unavailable.

## Security & Database Reference Gates
Use [references/security-gate.md](references/security-gate.md) and the disposable Compose template [references/docker-compose.test.yml](references/docker-compose.test.yml) where applicable. Pin scanner versions and keep production data and credentials strictly outside the test stack.
