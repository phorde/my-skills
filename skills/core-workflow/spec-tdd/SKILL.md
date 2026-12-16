---
name: spec-tdd
description: Define and evolve software requirements, architecture, domain contracts and acceptance tests before implementing nontrivial features or migrations. Use for new products, substantial changes, brownfield SDD, or choosing a specification workflow; use root-debug for isolated defects.
license: MIT
metadata:
  author: phorde
  version: 2.1.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-12'
  local_changes: Reconciled spec-driven-tdd v2.1.0 from phorde/my-skills e868fc1 into spec-tdd; preserved Marvin docs anchors, AGENTS.md/Blackboard routing, and Marvin catalog cross-links.
---

# Specification-driven engineering

Canonical cross-project backing standard: `/home/ubuntu/projects/engineering-handbook` (`standards/software-engineering-standard.md`, `standards/ai-native-development.md`, `docs/adr/`).

## 1. Establish the contract

- Inspect project instructions, actual code, existing specs, tests, runtime/toolchain and operational constraints before proposing changes. Do not ask for facts already available.
- Distinguish binding requirements, preferences, assumptions, examples and open questions. Parameterize domain entities; example instances are seeds, not hardcoded branches.
- Define scope, non-goals, domain invariants, interfaces/state transitions, failure cases, measurable acceptance criteria and relevant nonfunctional requirements. Assign stable identifiers when useful for traceability.
- Select a stack by evidence: team familiarity, domain fit, lifecycle, licenses, accessibility, security, deployment architecture, performance and total maintenance cost. Compare the existing stack with the simplest credible alternatives; spike uncertain choices before committing.
- Resolve reversible choices autonomously inside authorization. Record material unresolved decisions with alternatives, recommendation and blocked dependencies; continue independent work. Never infer consent for new costs or actions outside authorization.

## 2. Choose the specification architecture

There is no mandatory filename, repository layout, framework or single-document default. Maintain one authoritative source **per requirement or contract**, not necessarily one file for the project.

| Context | Suitable approach |
|---|---|
| Small, cohesive project | A compact PRD or equivalent, when it remains navigable |
| Growing product with distinct domains | Product brief plus modular versioned specs, contracts and ADRs |
| Existing system with incremental changes | Baseline specs plus change proposals/deltas (e.g. OpenSpec) |
| Long autonomous delivery | Durable task/context state with bounded slices (e.g. GSD), without duplicating normative requirements |
| Discovery-heavy initiative | Selective BMAD-style discovery; transition to testable specifications |

In Marvin projects, use the repository's spec anchors: keep goals and scope in `docs/product-brief.md` (at most two pages; never a monolithic `PRD.md`), invariants in `docs/specs/<domain>.md`, significant deltas in `docs/changes/<slug>/{proposal,spec-delta,tasks}.md` (archived after merge), and durable architecture decisions in `docs/adr/`. Keep the spec proportional: direct criteria for small edits, a delta and test mapping for features, and migration and rollback for material changes.

Honor existing project conventions unless an explicit revision is justified. Evaluate OpenSpec, Spec Kit, GSD, BMAD, Superpowers or local tooling by actual need; they solve different problems. Do not stack frameworks that own the same responsibility. A project may choose none.

Document authority, ownership, status, cross-links and synchronization rules. Resolve conflicts before implementing; archive or supersede obsolete requirements. Generated views should be deterministic, not independently maintained copies. Keep ADRs for consequential decisions, runbooks for operations, and evidence separate from normative statements. Do not introduce ceremony for trivial work.

## 3. Deliver vertical slices

For each bounded slice: specify behavior and acceptance -> identify negative/edge tests -> implement -> verify -> reconcile specs/code/evidence -> deploy if authorized and safe. Record acceptance IDs, commit, test evidence and rollback for material changes.

- For behavioral changes, prefer verified Red (fails for expected behavioral reason), minimal Green, then Refactor. Do not weaken tests to fit broken implementation; revise the requirement explicitly when necessary.
- For migrations, UI, operational, research or content changes, choose the appropriate executable or manual evidence instead of fabricating a red test. Use contract, integration, property, visual or restore tests as warranted.
- Prefer deterministic tools for repetitive work; invoke [deterministic-pipelines](../deterministic-pipelines/SKILL.md) when generation, validation or batch transformation recurs.
- Use independent review for material risk; use [verify-gate](../../security-verify/verify-gate/SKILL.md) for scope-specific checks, [root-debug](../root-debug/SKILL.md) for unexplained failures, and [eng-invariants](../eng-invariants/SKILL.md) for boundary design.
- Proceed within authorized scope without repetitive approvals. Follow AGENTS.md for routing, delegation and Blackboard roles. Stop before unapproved irreversible actions, production changes outside authorization, or consequential unresolved conflicts.

## Completion

Report criteria met, evidence actually obtained, regressions checked, deviations and unresolved blockers. Do not claim tests or independent review that were not performed. A slice is complete only when applicable acceptance criteria pass; report partial completion honestly. Avoid expanding scope to achieve an artificial 100% milestone. For explicitly continuous missions, review residual risks, feedback and improvement opportunities as a prioritized backlog after accepting each slice; do not reopen accepted work without new evidence.
