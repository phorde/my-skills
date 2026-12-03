---
name: ui-craft
description: Build and review Marvin user interfaces using the versioned design tokens, existing UI primitives, responsive states and keyboard ergonomics.
license: MIT
metadata:
  version: 2.0.0
  upstream: Local with external references in UPSTREAM.json
  last_synced: '2026-11-29'
  local_changes: Aligned the craft floor and semantic roles with the Marvin Design System.
---

# Frontend UI & UX Architecture

Build interfaces by composing established, accessible design-system primitives with intentional visual hierarchy, strict semantic theming, and zero template slop.

## 1. Pre-Build Plan (Subject & Mode First)

Before writing markup or styles, state a compact 4-line design plan grounded in the domain:

1. **Surface Mode:** `Operate` (clinical/ops apps, dashboards, tables — scanability and restraint win), `Read` (docs/reports — `65–75ch` measure), or `Persuade` (landing pages).
2. **Palette & Tokens:** Map the relevant semantic roles for light and dark from the project theme.
3. **Typography & Alignment:** One primary sans family with clear `rem` scale steps (`tabular-nums` for clinical/financial figures); monospace strictly for IDs, codes, or measurements.
4. **Focal Hierarchy:** Identify the single primary user task; keep surrounding chrome quiet and left-aligned.

## 2. Design-System Primitive Reuse

1. **Inspect Existing Primitives First:** Read `src/components/ui/` (or project UI root) before writing markup.
2. **Compose Official Primitives:** Use `shadcn/ui`, Radix primitives, and `lucide-react` icons for Buttons, Dialogs/Modals, Sheets, Select, Tabs, Popovers, Tooltips, and Tables.
3. **Install Missing Components via Bun:** Use the project’s pinned generator rather than coding custom `<div>` overlays, dropdowns, or keyboard handlers from scratch.
4. **Preserve Compound Anatomy:** Compose modular parts (`Dialog` -> `DialogTrigger`, `DialogContent`, `DialogHeader`, `DialogFooter`) instead of prop-bloated wrappers.

## 3. Marvin visual contract

- Use the project’s version of `~/projects/vps-handbook/design-system/marvin-tokens.css` and its adjacent contract. Tailwind and shadcn map to these roles through theme aliases. Keep the same roles in HTML, Vue and Svelte.
- Use opaque surfaces, the 4 px spacing scale and a single primary action per region. Start operational collections with a list or table. Skip decorative blur, gradients, glow, nested cards and hover displacement.
- Use `--accent-text` for links, `--accent-edge` for control boundaries and `--focus` for focus. Test both themes and verify 4.5:1 for normal text and 3:1 for applicable focus/control boundaries.

## 4. Ergonomics, Copy, Anti-Slop & Responsive Hardening

Read [references/craft-and-operate.md](references/craft-and-operate.md) before writing or polishing UI code. Non-negotiable baseline:

- **Clean Layer Separation:** Keep fetching, `zod` validation, and mutations in hooks/server modules; keep components declarative.
- **Explicit States & Actionable Copy:** Provide loading skeletons (preventing CLS), empty states with a concrete next action, inline field errors naming cause + recovery, and confirmation on destructive actions. Use active outcome verbs (`"Salvar alterações"`, never `"Submit"`).
- **Anti-Slop Floor:** No ALL-CAPS eyebrow kickers above headings, no gratuitous `01/02/03` numbering, no identical card-grid filler or nested cards, no one-sided `border-l-4` bars, no emoji icons, no decorative gradients/motion.
- **Keyboard, Touch & Overflow Parity:** Preserve high-contrast `focus-visible` rings, pair every input with `<label>`, wrap flex/grid text containers with `min-width: 0`, keep mobile inputs `>= 16px`, and ensure `>= 24x24` px targets (`44x44` preferred on primary mobile controls).
- **Responsive Verification:** Validate desktop (`1366x768`, `1280x720`) and mobile (`375px`) viewports in both light and dark modes with zero horizontal overflow (`scrollWidth <= clientWidth`).

## 5. Verification & Related Skills

- Run WCAG 2.2 AA audits via `../a11y-audit/SKILL.md` before shipping user-facing flows.
- Apply `perf-audit` for RSC boundaries, bundle size, and Suspense streaming in Next.js/React apps.
- Always run project `typecheck`, unit/component tests, and production `build` after UI edits.
