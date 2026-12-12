# Craft Floor & Operate-Mode Reference

Distilled non-conflicting checks from `anthropics/skills` (`frontend-design`) and `pbakaus/impeccable` (`craft-floor.md`, `operate.md`, `harden.md`), adapted for Marvin operational, clinical, and React/Tailwind v4 surfaces.

## 1. Mode Calibration

The rules below are a floor, not a ceiling. Operate constraints are not an aesthetic mandate for public/editorial/immersive experiences. For ambitious work read [creative-direction.md](creative-direction.md); deliberately authored depth, lighting, gradients, textures, motion and unconventional composition are allowed when coherent, not generic decoration.

- **Operate Mode (Default for Clinical/Ops Apps, Dashboards, Settings, Tables):**
  - Restraint, scanability, and task velocity outrank visual novelty. The tool disappears into the workflow.
  - One primary sans family with a tight fixed `rem` scale (`1.125–1.2` step ratio); reserve monospace strictly for IDs, timestamps, code, and clinical/financial measurements.
  - Enforce `font-variant-numeric: tabular-nums` on numeric tables, vitals, doses, currencies, and counters.
  - Use a secondary neutral surface (`bg-muted` / `bg-secondary`) for sidebars, toolbars, and sticky headers; reserve `--primary` (`#155dfc`) for active navigation, primary actions, and selection states.
  - Keep transitions fast (`150–250ms`) and strictly state-driven (open, expand, confirm, loading); honor `prefers-reduced-motion: reduce`.
  - Exhaust inline/progressive disclosure before reaching for a modal; overlays inside `overflow: hidden` ancestors must portal cleanly (`Dialog`, `Popover`, `<dialog>`).
- **Persuade / Read Modes (Landing Pages, Documentation, Briefings):**
  - Limit prose measure to `65–75ch` (`max-w-prose`).
  - Spend boldness in one intentional focal point; avoid competing animations or scattered cards.

## 2. Anti-Slop Refusal Checklist

Reject these AI-generated defaults unless explicitly mandated by the project brief:

- **No eyebrow/kicker labels** above headings (`WORD · WORD` or tracked-out ALL-CAPS tags above `<h1>`/`<h2>`). Let the heading carry its own hierarchy.
- **No arbitrary step numbers** (`01 / 02 / 03`) unless content is a genuine ordered sequence.
- **No identical SaaS card grids** (icon + heading + paragraph repeated uniformly) or nested cards. Prefer structured tables, definition lists, and clean split panes for operational density.
- **No one-sided accent bars** (`border-l-4` on rounded cards). Use full `1px` `border-border`, subtle background tint, or a leading status badge/icon.
- **No gradient text**, decorative glassmorphism (`backdrop-blur` without floating overlay need), or hard zero-blur offset shadows.
- **No emoji icons** in operational chrome. Use consistent-stroke `lucide-react` or authored SVGs with `aria-hidden="true"` when paired with visible labels.
- **No `min-width: 0` omission** in flex/grid children containing long patient names, URLs, or IDs (prevents silent horizontal overflow).

## 3. Browser Surfaces & Hardening

- **Theme native browser surfaces:** style `::selection`, `caret-color`, `focus-visible` outline (`2px solid var(--ring)` with `2px` offset), `text-underline-offset`, and clean scrollbars from semantic palette tokens.
- **Mobile & Input Hardening:** keep `<input>` / `<select>` / `<textarea>` font-size `>= 16px` (`1rem`) on mobile to prevent iOS Safari forced zoom; avoid fixed `w-24` widths on buttons so `pt-BR` labels never clip or wrap awkwardly.
- **Copywriting & Action Clarity:** use active outcome-matched verbs (`"Salvar alterações"`, `"Confirmar reconciliação"` — never vague `"Submit"`). Pair every error with *what failed* and *how to recover*; pair every empty state with a concrete next action.
