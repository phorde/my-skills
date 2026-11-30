---
name: frontend-ui-ux
description: Design-system-first frontend architecture and accessible UI composition. Enforces shadcn/ui + Radix primitives, Lucide icons, Tailwind v4 Dark/Light semantic tokens (#155dfc accent), Operate-mode restraint, anti-slop craft checks, responsive layout verification, and keyboard/ARIA ergonomics. Use whenever building or updating React/Next.js interfaces, HTML ops screens, components, forms, dialogs, or interactive workflows.
license: MIT
metadata:
  author: phorde
  version: 2.0.0
  upstream: local (informed by anthropics/skills frontend-design & pbakaus/impeccable)
  last_synced: '2026-11-29'
  local_changes: Curated Operate-mode craft floor, anti-slop refusals, and browser-surface rules onto shadcn/ui + Tailwind v4 (#155dfc) base without marketing bias or binary launcher dependencies.
---

# Frontend UI & UX Architecture

Build interfaces by composing established, accessible design-system primitives with intentional visual hierarchy, strict semantic theming, and zero template slop.

## 1. Pre-Build Plan (Subject & Mode First)

Before writing markup or styles, state a compact 4-line design plan grounded in the domain:

1. **Surface Mode:** `Operate` (clinical/ops apps, dashboards, tables — scanability and restraint win), `Read` (docs/reports — `65–75ch` measure), or `Persuade` (landing pages).
2. **Palette & Tokens:** Map 4–6 semantic tokens (`--background`, `--card`, `--muted`, `--foreground`, `--border`, `--primary: #155dfc`, `--destructive`) for both light and dark modes.
3. **Typography & Alignment:** One primary sans family with clear `rem` scale steps (`tabular-nums` for clinical/financial figures); monospace strictly for IDs, codes, or measurements.
4. **Focal Hierarchy:** Identify the single primary user task; keep surrounding chrome quiet and left-aligned.

## 2. Design-System Primitive Reuse

1. **Inspect Existing Primitives First:** Read `src/components/ui/` (or project UI root) before writing markup.
2. **Compose Official Primitives:** Use `shadcn/ui`, Radix primitives, and `lucide-react` icons for Buttons, Dialogs/Modals, Sheets, Select, Tabs, Popovers, Tooltips, and Tables.
3. **Install Missing Components via Bun:** Run `bunx shadcn@latest add <component>` rather than coding custom `<div>` overlays, dropdowns, or keyboard handlers from scratch.
4. **Preserve Compound Anatomy:** Compose modular parts (`Dialog` -> `DialogTrigger`, `DialogContent`, `DialogHeader`, `DialogFooter`) instead of prop-bloated wrappers.

## 3. Dark/Light Semantic Token Discipline (Tailwind v4)

- **Brand Accent:** `#155dfc` bound to `--primary` / `--ring` tokens in theme stylesheets, never inline hex overrides inside JSX.
- **Surfaces & Ink:** `bg-background`, `bg-card`, `bg-popover`, `bg-muted`, `text-foreground`, `text-muted-foreground`.
- **Borders & Focus:** `border-border`, `focus-visible:ring-2`, `focus-visible:ring-ring`, `ring-offset-background`.
- **Status Semantics:** Contrast-checked semantic tokens (`destructive`, `warning`, `success`) with >= 4.5:1 body text contrast and >= 3:1 large text/UI border contrast across both themes.
- **Zero Hardcoded Arbitrary Colors:** Forbid `bg-blue-600`, `text-[#1e293b]`, or light-only grays in components.

## 4. Ergonomics, Copy, Anti-Slop & Responsive Hardening

Read [references/craft-and-operate.md](references/craft-and-operate.md) before writing or polishing UI code. Non-negotiable baseline:

- **Clean Layer Separation:** Keep fetching, `zod` validation, and mutations in hooks/server modules; keep components declarative.
- **Explicit States & Actionable Copy:** Provide loading skeletons (preventing CLS), empty states with a concrete next action, inline field errors naming cause + recovery, and confirmation on destructive actions. Use active outcome verbs (`"Salvar alterações"`, never `"Submit"`).
- **Anti-Slop Floor:** No ALL-CAPS eyebrow kickers above headings, no gratuitous `01/02/03` numbering, no identical card-grid filler or nested cards, no one-sided `border-l-4` bars, no emoji icons, no decorative gradients/motion.
- **Keyboard, Touch & Overflow Parity:** Preserve high-contrast `focus-visible` rings, pair every input with `<label>`, wrap flex/grid text containers with `min-width: 0`, keep mobile inputs `>= 16px`, and ensure `>= 24x24` px targets (`44x44` preferred on primary mobile controls).
- **Responsive Verification:** Validate desktop (`1366x768`, `1280x720`) and mobile (`375px`) viewports in both light and dark modes with zero horizontal overflow (`scrollWidth <= clientWidth`).

## 5. Verification & Related Skills

- Run WCAG 2.2 AA audits via `../accessibility-engineering/SKILL.md` before shipping user-facing flows.
- Apply `../vercel-react-best-practices/SKILL.md` for RSC boundaries, bundle size, and Suspense streaming in Next.js/React apps.
- Always run project `typecheck`, unit/component tests, and production `build` after UI edits.
