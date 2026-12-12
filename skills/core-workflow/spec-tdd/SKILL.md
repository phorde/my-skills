---
name: spec-tdd
description: Translate scoped changes into observable acceptance criteria and verify implementation in small vertical slices.
license: MIT
metadata:
  version: 1.1.0
  upstream: Local
  last_synced: '2026-11-29'
  local_changes: Autonomous SDD + parametric modeling + strict Red-Green-Refactor loop.
---

# Spec-driven implementation

- Read the request, repository conventions and current behavior first. Prefer the existing stack and compare alternatives when the trade-off changes cost, risk or maintainability.
- Identify the domain rules and acceptance cases. Treat supplied examples as seeds when the model supports multiple instances. Ask only about decisions the available evidence cannot resolve.
- Use the repository’s spec anchors. In Marvin projects, keep goals and scope in docs/product-brief.md, invariants in docs/specs/<domain>.md and significant deltas in docs/changes/<slug>/. Record durable architecture decisions in docs/adr/. Keep the spec proportional: direct criteria for small edits, a delta and test mapping for features, and migration and rollback for material changes. Reuse the repository’s existing format.
- Deliver vertical slices. When tests are required or needed to catch a regression, establish a failing case, implement the smallest correct change, then confirm it passes and refactor within scope.
- Continue within authorization. Follow AGENTS.md for routing, delegation and Blackboard roles. Verify the normal entry point, error paths and applicable release checks before declaring completion. Record unresolved decisions and continue work outside their dependencies.
