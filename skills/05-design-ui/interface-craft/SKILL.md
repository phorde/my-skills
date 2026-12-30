---
name: interface-craft
description: Design and review accessible UIs with versioned tokens, composition patterns, anti-slop direction, and polish.
license: MIT
metadata:
  author: phorde
  version: 3.1.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Renamed from ui-craft; added React composition rules, divergent layout exploration, micro-interaction polish, and scrubbed private token paths.
---

# Interface Craft & Design Engineering

Compose accessible primitives with authored art direction, clean component composition, and semantic theming. Avoiding generic AI-generated layouts is the floor—deliver intentional, crisp, domain-authentic interfaces backed by rendered evidence.

## 1. Pre-Build Plan (Subject & Mode First)
Before writing markup or styles, draft a compact 4-line design plan:
1. **Surface mode:** `Operate` (apps, dashboards, tables — scanability and restraint win), `Read` (editorial/docs — `65–75ch` measure), `Learn/Explore` (interactive exhibits), or `Persuade` (landing pages).
2. **Tokens & themes:** map semantic CSS tokens from the project's versioned design-token file (light + dark roles, surfaces, accents, focus rings).
3. **Typography & alignment:** coherent type scale (`tabular-nums` for metrics, prices, vitals, timestamps; monospace strictly for IDs, code, measurements).
4. **Focal point & motion:** identify primary action, key micro-interactions, and static/reduced-motion fallbacks.

For ambiguous high-visibility UIs, briefly explore **2–3 divergent layout concepts** (density, hierarchy, navigation shape) instead of anchoring on the first generic card grid.

## 2. Clean Composition & Primitive Reuse
1. Inspect existing UI primitives (`src/components/ui/` or equivalent) before authoring custom markup.
2. Reuse accessible primitives (`Radix`, `Base UI`, `shadcn/ui`, native HTML elements) via `bunx` rather than hand-coding focus traps or keyboard handlers.
3. **Avoid boolean prop explosion:** prefer compound components (`Dialog` -> `DialogTrigger`, `DialogContent`, `DialogHeader`) and explicit variants over `<Card isCompact hasBorder noPadding showFooter />`.
4. Narrow prop types and keep data fetching, schema validation, and domain math cleanly separated from presentational views.

## 3. Visual Craft, States & Anti-Slop Floor
Read [references/craft-and-operate.md](references/craft-and-operate.md) for Operate defaults and [references/creative-direction.md](references/creative-direction.md) for ambitious editorial/interactive acceptance gates.
- **Contrast:** `>= 4.5:1` normal text, `>= 3:1` large text and interactive control/focus boundaries in both themes.
- **Explicit states:** loading skeletons (no CLS), empty states with a concrete next action, inline errors naming cause + recovery, confirmations on destructive actions.
- **Polish details:** optical icon/text alignment, crisp `focus-visible` rings, responsive `min-width: 0` inside flex/grid items, `>= 16px` mobile inputs, fast state-driven transitions (`150–250ms`) honoring `prefers-reduced-motion`, touch targets `>= 24x24` px (`44x44` primary).
- **Anti-slop refusals:** no filler SaaS cards, unmotivated eyebrow kickers, arbitrary `01/02/03` labels, `border-l-4` stripe bars, decorative blur/glow clutter, or emoji icons in app chrome.

## 4. Verify Visually & Technically
- Audit WCAG 2.2 AA with [a11y-audit](../a11y-audit/SKILL.md) and runtime/bundle budgets with [perf-audit](../perf-audit/SKILL.md).
- Inspect desktop (`1280x720`, `1366x768`) and mobile (`375px`) viewports in both light and dark themes (`scrollWidth <= clientWidth`), plus `typecheck`, tests, and production build.
