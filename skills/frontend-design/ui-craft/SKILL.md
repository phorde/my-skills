---
name: ui-craft
description: Build and review Marvin user interfaces using the versioned design tokens, existing UI primitives, responsive states and keyboard ergonomics.
license: MIT
metadata:
  version: 3.0.0
  upstream: Local with external references in UPSTREAM.json
  last_synced: '2026-12-12'
  local_changes: Reconciled authored creative direction, interactive multimodal guidance, and visual acceptance gates (e868fc1) with Marvin Design System craft floor.
---

# Frontend UI & UX Architecture

Compose accessible primitives with intentional art direction and semantic theming. Avoiding AI slop is a minimum, not the goal; for high-ambition public/editorial/interactive work, deliver a memorable authored experience backed by rendered evidence.

## 1. Pre-Build Plan (Subject & Mode First)

Before writing markup or styles, state a compact 4-line design plan grounded in the domain:

1. **Surface Mode:** `Operate` (clinical/ops apps, dashboards, tables — scanability and restraint win), `Read` (editorial/docs — `65–75ch` measure), `Learn/Explore` (interactive exhibits/simulations — explanation → prediction → manipulation → observation), or `Persuade` (landing pages).
2. **Palette & Tokens:** Map semantic roles for required themes from the project's design tokens (do not force Operate defaults onto distinct brand identities).
3. **Typography & Alignment:** Coherent type scale and hierarchy (`tabular-nums` for clinical/financial figures; monospace strictly for IDs, codes, measurements).
4. **Task & Signature:** Identify the primary task, focal point, meaningful interactions, and static/accessible fallback.

## 2. Design-System Primitive Reuse

1. **Inspect Existing Primitives First:** Read `src/components/ui/` (or project UI root) before writing markup.
2. **Compose Official Primitives:** Use `shadcn/ui`, Radix/Base UI primitives, and `lucide-react` icons where compatible; preserve native HTML where sufficient.
3. **Install Missing Components via Bun:** Use the project’s pinned generator rather than coding custom overlays or keyboard handlers from scratch.
4. **Preserve Compound Anatomy:** Compose modular parts (`Dialog` -> `DialogTrigger`, `DialogContent`, `DialogHeader`, `DialogFooter`) cleanly.

## 3. Marvin Visual Contract

- Use the project’s version of `~/projects/vps-handbook/design-system/marvin-tokens.css` and its adjacent contract where applicable.
- For **Operate** mode: opaque surfaces, 4 px spacing scale, single primary action per region, structured lists/tables, zero decorative blur/gradients/glow/nested cards.
- Contrast: `>= 4.5:1` normal text, `>= 3:1` large text and applicable focus/control boundaries across light/dark themes.

## 4. Art Direction, Interactive Content & Ergonomics

Read [references/craft-and-operate.md](references/craft-and-operate.md) for Operate defaults and [references/creative-direction.md](references/creative-direction.md) for authored public/editorial/3D/interactive acceptance gates. Non-negotiable baseline:

- **Clean Layer Separation & Deterministic Models:** Keep fetching, `zod` validation, and domain math separate from presentation; interactive widgets need accessible static fallbacks and reduced-motion/low-power paths.
- **Explicit States & Actionable Copy:** Loading skeletons (preventing CLS), empty states with a next action, inline field errors naming cause + recovery, confirmation on destructive actions, active outcome verbs.
- **Anti-Slop Floor:** No generic SaaS filler, unmotivated eyebrow kickers, `01/02/03` numbering, identical card grids, `border-l-4` bars, emoji icons, or `min-width: 0` omissions.
- **Keyboard, Touch & Responsive Verification:** Validate desktop (`1366x768`, `1280x720`) and mobile (`375px`) viewports in light/dark themes (`scrollWidth <= clientWidth`, `>= 16px` mobile inputs, `>= 24x24` px targets / `44x44` primary).
- **Visual Acceptance Evidence:** Major visual changes require matched before/after screenshots (and motion captures when relevant), anchored 0–3 creative-direction rubric, and independent vision review when available.

## 5. Verification & Related Skills

- Run WCAG 2.2 AA audits via `../a11y-audit/SKILL.md` and `perf-audit` for RSC/bundle/frame budgets before shipping.
- Run project `typecheck`, unit/component tests, and production `build` after UI edits.
