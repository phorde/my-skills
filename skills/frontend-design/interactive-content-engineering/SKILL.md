---
name: interactive-content-engineering
description: Design accessible documents, lessons, reports and conversational interfaces combining prose with interactive charts, diagrams, simulations, notation, animation or audio. Use for component-backed Markdown, generative UI, scientific visualization, interactive publishing and reusable educational widgets; not for ordinary static prose or decorative motion.
license: MIT
metadata:
  author: phorde
  version: 1.1.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-12'
  local_changes: Imported from phorde/my-skills e868fc1 into frontend-design; aligned cross-skill links to Marvin catalog IDs.
---

# Interactive content engineering

## 1. Choose the representation by purpose

Identify audience, intended insight or decision, source data, constraints and publication surfaces. Use the simplest medium that makes the concept intelligible.

- Prose for definitions and qualifications; tables for precise comparisons; static diagrams for stable relationships.
- Animation for temporal evolution or causality; interaction for meaningful parameter exploration, comparison or practice.
- Audio for audible phenomena, with appropriate visual/text alternatives.
- Place the representation beside the explanation it supports. Explain controls, units, assumptions and interpretation. Avoid gratuitous dashboards, decorative motion and repeated cards.
- For clinical or financial use, distinguish exploratory education from validated decision support.

## 1A. Make understanding perceptible

For high-ambition editorial and educational surfaces, design figures as authored experiences within the reading flow. Begin with a beautiful, meaningful initial state; do not require interaction to understand the basic claim. Design the sequence explanation → prediction → manipulation → observation → interpretation → application. Use continuous object transformations to expose invariants, synchronized multiple views, causal feedback, annotated comparisons and audio where meaningful. Controls belong near the affected representation; offer reset, stepping, accessible alternatives to drag and progressive disclosure of advanced parameters. A static figure may be the best solution; decide by pedagogical value, not widget count.

For a major redesign inventory visual occurrences in source and rendered DOM, classify keep/refine/replace/merge/remove with reasons, record before/after states and test each reusable family plus representative occurrences. Reconcile coverage; do not treat an asset count as quality. Use the [creative-direction reference](../ui-craft/references/creative-direction.md) in `ui-craft` to evaluate composition and signature moments. Art-directed, optional immersive chapter openings or spatial experiments may provide emotional engagement; distinguish artistic representations from scientific models where confusion is possible. Preserve reading, precision, and evaluation answer isolation.

## 2. Model once, render many times

Separate canonical content and domain mathematics from presentation and transport. Use typed, unit-aware inputs, stable IDs, explicit assumptions, schema versions, deterministic calculations and testable outputs. Represent examples as parameters instead of individual hardcoded implementations.

Reuse validated components and mature libraries. For recurring visualizations, implement a reusable component plus fixtures; do not generate fresh JavaScript or spend inference tokens for each instance. Invoke [deterministic-pipelines](../../core-workflow/deterministic-pipelines/SKILL.md) for build, caching, batch generation and export.

For mixed documents, use constrained semantic blocks (Markdown directives or structured JSON) with text, component ID, version, props, optional initial state and accessible fallback. Validate at authoring/build and runtime boundaries. Separate data, actions and view state. Maintain a registry of reviewed components and fallback renderers. Derive schema, component docs and agent-facing catalog from one contract where practical.

Read [references/architecture.md](references/architecture.md) for example contracts, technology choices and evaluation cases.

## 3. Select rendering technologies by need

- SVG/native DOM for semantic vector diagrams; modular D3 or Observable Plot for charts; JSXGraph for manipulable geometry. Use Canvas 2D for dense/continuous plots; WebGL only when justified.
- CSS/WAAPI or framework motion for simple transitions; one maintained animation library for complex sequencing if necessary. Drive continuous simulations from elapsed time, not frame count.
- Web Audio API for synthesis/analysis. Schedule audio events against its clock and derive visual state from the same timeline; AudioWorklet only when warranted.
- Specialized libraries for music notation, instruments, scientific units or graphs. Verify licensing, accuracy, accessibility, bundle size and maintenance.
- For agent-driven interfaces, evaluate json-render, A2UI or MCP Apps by host, compatibility and trust boundary. For authored lessons, a small directive/registry may suffice; avoid introducing a chat runtime solely to embed widgets.

Respect the project's design system and existing stack; do not mandate React, Svelte or any framework universally.

## 4. Safety, accessibility and performance

Treat model-generated descriptors, external data and HTML as untrusted. Permit only registered components, bounded parameters and authorized actions. Never evaluate generated JS, arbitrary expressions, HTML or shell code in the application origin. Sanitize markup; reject unknown components, unsafe URLs, invalid values, excessive nesting and resource-exhaustion inputs. Authorize mutations server-side; require confirmation when appropriate. Do not send secrets or patient data to external services without authorization.

Provide keyboard/touch operation, semantic labels, visible focus, non-color cues, textual summaries and reduced-motion support. Offer play/pause, reset, speed or stepping when useful. Never autoplay sound. State whether time is slowed, simulated or synchronized. Provide meaningful static/no-JS alternatives; do not claim accessibility without testing.

Lazy-load expensive widgets, suspend inactive animation/audio, dispose of listeners and resources, bound work per frame and test on representative mobile hardware. Set performance budgets from measurements. Preserve scientific accuracy.

## 5. Publish and verify

Use the same model for interactive web, static SVG/PNG, print/PDF (Typst where appropriate) and optional agent interfaces. Static fallbacks must contain necessary parameters, units, legend and explanation. Keep content portable, offline-capable when required and versioned independently of the host.

- Validate schemas and rejection paths; test formulas, units, boundary values and properties against independent fixtures.
- Test control state, reset, audio timing/cleanup, reduced motion, keyboard, fallback and relevant visual regression.
- Verify source and rights; distinguish observed data from simulations. For consequential clinical/financial use require validated models, provenance and independent review.
- Measure bundle cost, frame timing, memory and generation/runtime model use as applicable. Report actual evidence, limitations and untested cases.

Use [ui-craft](../ui-craft/SKILL.md) for component construction, [a11y-audit](../a11y-audit/SKILL.md) for audits, [security-audit](../../security-verify/security-audit/SKILL.md) for trust boundaries and [verify-gate](../../security-verify/verify-gate/SKILL.md) for scoped evidence. Do not load adjacent skills indiscriminately.
