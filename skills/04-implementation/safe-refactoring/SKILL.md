---
name: safe-refactoring
description: 'Execute behavior-preserving refactors: deepen shallow modules, drop leaky wrappers, break cycles, with safety tests.'
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Initial community-ready safe refactoring and architecture-deepening workflow.
---

# Safe Refactoring

Improve structure **without changing observable behavior**. Never mix functional features and large structural refactors inside the same commit or PR.

## 1. Safety Net First
Before touching structure:
1. Confirm characterization/integration tests pin existing public outputs, errors, ordering, and side effects at the module's outer boundary.
2. If coverage is missing, add minimal black-box pinning tests first—and verify they pass against the **untouched** code.
3. Map callers with [blast-radius](../../01-planning/blast-radius/SKILL.md) and confirm the change is genuinely justified by real friction (repeated bugs, painful edits, slow tests), not aesthetic perfectionism.

## 2. High-Leverage Refactor Moves
- **Deepen shallow modules:** collapse chains of pass-through helpers/wrappers that leak internal types across 5 files into one cohesive module with a narrow interface.
- **Extract pure core:** pull business rules and branching math out of HTTP handlers, React effects, or CLI commands into testable pure functions ([minimal-change](../minimal-change/SKILL.md)).
- **Break circular dependencies:** move shared value types or interfaces to a clean leaf module; invert callbacks or events where needed.
- **Replace conditionals with lookup tables/polymorphism:** collapse duplicated `switch`/`if-elif` ladders spanning multiple files into one declarative table.
- **Dead-code sweep:** delete unreachable branches, retired feature flags, and unused exports once zero callers remain.

## 3. Small Reversible Steps
Work in tiny green-to-green steps (rename -> extract -> inline -> move -> delete):
- Run focused tests after **each** step so any break points to a 10-line diff.
- Preserve public API contracts, serialization formats, and error shapes unless an explicit breaking change was authorized ([release-lifecycle](../../06-backend-infra/release-lifecycle/SKILL.md)).
- Finish by running the full relevant suite plus `git diff --stat` to confirm scope stayed purely structural.

## Red Flags
- Refactoring untouched files during an urgent bug fix.
- Updating test expectations to "match the new refactor" (if behavior changed, it wasn't a refactor).
- Rewriting a working module from scratch without parity tests or measurable payoff.
