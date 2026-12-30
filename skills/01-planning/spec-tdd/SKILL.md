---
name: spec-tdd
description: Define requirements, domain glossaries, throwaway prototypes, ADRs, and slice tests before nontrivial features.
license: MIT
metadata:
  author: phorde
  version: 2.2.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Added ubiquitous GLOSSARY.md domain modeling and throwaway prototype spikes; normalized public cross-links.
---

# Specification-Driven Engineering

Align on behavior, language, and acceptance evidence before writing production code. Skip ceremony for trivial edits; use [root-cause-debug](../../04-implementation/root-cause-debug/SKILL.md) for isolated bugs.

## 1. Establish the Contract & Shared Language
- Inspect code, specs, tests, toolchain, and constraints before asking questions; never ask for facts already on disk.
- Maintain a concise `GLOSSARY.md` (ubiquitous domain terms, exact nouns, forbidden synonyms) so variables, tests, docs, and prompts share one vocabulary and waste fewer tokens.
- Separate binding requirements, preferences, assumptions, examples, and open questions. Parameterize entities; examples are seeds, not hardcoded branches.
- Define scope, non-goals, invariants, interfaces/state transitions, failure modes, measurable acceptance criteria, and NFRs.
- Resolve reversible choices autonomously within scope; never infer consent for new costs or irreversible external actions.

### Decision Interview (when consequential choices remain)
1. Check existing evidence first.
2. Lead with the highest-leverage unresolved choice; list concrete options, recommend one, and state trade-offs.
3. Update remaining questions after each answer; continue independent work; record binding decisions once in a spec or ADR ([decision-records](../decision-records/SKILL.md)).

### Throwaway Spike (when architecture or UX is uncertain)
Build a disposable prototype to answer one design question before locking the contract:
- State/logic uncertainty: a single self-contained HTML or script probe.
- UI/flow uncertainty: 2–3 radically different layouts toggleable on one throwaway route.
- Extract validated invariants into the spec, then delete the spike before production implementation.

## 2. Spec Architecture (One Source per Contract)
- Small cohesive project: compact brief (`docs/product-brief.md`, `<= 2` pages).
- Multi-domain product: brief + modular specs (`docs/specs/<domain>.md`) + ADRs (`docs/adr/`).
- Incremental change: `docs/changes/<slug>/{proposal,spec-delta,tasks}.md` archived after merge.
- Do not stack overlapping heavy frameworks. Keep documentation proportional to change risk.

## 3. Vertical Slices & Completion
Per slice: specify behavior and acceptance -> write edge/negative tests -> implement -> verify -> reconcile specs/docs -> ship if authorized.
- Behavioral changes: Red (expected behavioral failure) -> minimal Green -> Refactor. Never weaken tests to pass broken code.
- Non-code, UI, ops, or migration changes: attach contract, integration, property, visual, or restore evidence instead of synthetic red tests.
- Route blast-radius mapping to [blast-radius](../blast-radius/SKILL.md), boundaries to [minimal-change](../../04-implementation/minimal-change/SKILL.md), tests to [test-harness](../../04-implementation/test-harness/SKILL.md), verification to [delivery-gate](../../07-security-quality/delivery-gate/SKILL.md), and recurring transforms to [script-first-ops](../../02-token-economy/script-first-ops/SKILL.md).
- Report met criteria, actual evidence, regressions checked, deviations, and open blockers honestly.
