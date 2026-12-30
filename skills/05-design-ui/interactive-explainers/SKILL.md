---
name: interactive-explainers
description: Build accessible prose with interactive charts, diagrams, simulations, notation, or audio; skip static prose.
license: MIT
metadata:
  author: phorde
  version: 1.2.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Renamed from interactive-content-engineering; aligned public cross-links to 8-domain catalog.
---

# Interactive Explainers

Pair concise prose with purposeful interactive media—only when manipulation or motion clarifies something static text cannot. Skip for static docs or decorative effects.

## 1. Choose Medium by Purpose
Match audience, data, and insight with the simplest effective medium: prose for definitions, tables for exact comparisons, static diagrams for stable structure, animation for causality/time, interaction for parameter exploration, audio for audible phenomena (with visual/text alternative). Place visuals directly beside their explanation with clear units, assumptions, and controls. Distinguish educational exploration from validated clinical or financial decision support.

For major educational pieces: open with a meaningful static state, follow **explanation -> prediction -> manipulation -> observation -> interpretation -> application**, and place controls near the figure (with reset, stepping, and non-drag alternatives). Consult [creative-direction](../interface-craft/references/creative-direction.md) on ambitious redesigns.

## 2. Model Once, Render Many
Separate domain math and data from rendering and transport using typed unit-aware inputs, stable IDs, schema versions, and deterministic calculations. Reuse validated components and fixtures instead of regenerating JS per instance; automate builds/exports via [script-first-ops](../../02-token-economy/script-first-ops/SKILL.md). Details: [references/architecture.md](references/architecture.md).

## 3. Rendering Stack
- SVG/DOM for crisp diagrams; D3/Observable Plot for charts; JSXGraph for geometry; Canvas 2D for dense plots; WebGL only when justified.
- CSS/WAAPI for simple transitions; drive simulations from elapsed time, never frame count.
- Web Audio API clock for audio/visual sync (`AudioWorklet` only when needed).
- Evaluate declarative agent UI schemas only when a trust boundary requires sandboxed rendering; respect the host framework.

## 4. Safety, Accessibility & Performance
Treat external descriptors and HTML as untrusted: allowlist components and bounded params, never `eval` generated JS/HTML/shell, sanitize markup, authorize mutations server-side, and never send secrets or sensitive data externally. Provide keyboard/touch operation, visible focus, non-color cues, text summaries, `prefers-reduced-motion`, no autoplay audio, and static/no-JS fallbacks. Lazy-load heavy widgets, dispose listeners, pause offscreen loops, and budget frame time/bundle size.

## 5. Verification
Validate schema rejection, math/unit edge fixtures, reset/cleanup, audio sync, reduced motion, keyboard operation, static fallback, visual regressions, and perf. Pair with [interface-craft](../interface-craft/SKILL.md), [a11y-audit](../a11y-audit/SKILL.md), [security-audit](../../07-security-quality/security-audit/SKILL.md), and [delivery-gate](../../07-security-quality/delivery-gate/SKILL.md).
