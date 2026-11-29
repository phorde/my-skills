---
name: frontend-ui-ux
description: Design-system-first frontend architecture and accessible UI composition. Enforces shadcn/ui + Radix primitives, Lucide icons, Tailwind v4 Dark/Light semantic tokens (#155dfc accent), responsive layout verification, and keyboard/ARIA ergonomics. Use whenever building or updating React/Next.js interfaces, components, forms, dialogs, or interactive screens.
---

# Frontend UI & UX Architecture

Build interfaces by composing established, accessible design-system primitives with strict semantic theming. Never reinvent interactive controls or hardcode palette colors.

## 1. Design-System Primitive Reuse

1. **Inspect Existing Primitives First:** Read `src/components/ui/` (or project UI root) before writing markup.
2. **Compose Official Primitives:** Use `shadcn/ui`, Radix primitives, and `lucide-react` icons for Buttons, Dialogs/Modals, Sheets, Select, Tabs, Popovers, Tooltips, and Tables.
3. **Install Missing Components via Bun:** Run `bunx shadcn@latest add <component>` rather than coding custom `<div>` overlays, dropdowns, or keyboard handlers from scratch.
4. **Preserve Compound Anatomy:** Compose modular parts (`Dialog` -> `DialogTrigger`, `DialogContent`, `DialogHeader`, `DialogFooter`) instead of monolithic prop-bloated wrappers.

## 2. Dark/Light Semantic Token Discipline (Tailwind v4)

Enforce dual-theme readiness using CSS custom properties mapped to Tailwind tokens:

- **Brand Accent:** `#155dfc` (bound to `--primary` / `--ring` tokens in theme stylesheets, not inline hex overrides inside JSX).
- **Surfaces & Ink:** `bg-background`, `bg-card`, `bg-popover`, `bg-muted`, `text-foreground`, `text-muted-foreground`.
- **Borders & Focus:** `border-border`, `focus-visible:ring-2`, `focus-visible:ring-ring`, `ring-offset-background`.
- **Status Semantics:** `text-destructive`, `bg-destructive/10`, `text-primary`, `bg-accent` (and contrast-checked semantic tokens for warnings/success).
- **Zero Hardcoded Arbitrary Colors:** Forbid `bg-blue-600`, `text-[#1e293b]`, or light-only grays in components unless strictly required by clinical status badges defined in theme tokens.

## 3. Ergonomics, State Clarity & Responsive Viewports

- **Clean Layer Separation:** Keep fetching, validation (`zod`), and mutations in hooks/server modules; keep components declarative.
- **Explicit Interaction States:** Handle loading skeletons/spinners (avoiding layout shift), empty states with next actions, non-blocking inline form validation errors, and confirmation on destructive actions.
- **Keyboard & Screen-Reader Parity:** Never remove focus rings without a high-contrast `focus-visible` ring. Pair inputs with `<label>`, announce live status with `aria-live`, trap focus cleanly in modals (`Esc` closes), and meet WCAG `>= 24x24` CSS px touch-target spacing (`44x44` preferred on primary mobile controls).
- **Responsive Verification:** Validate layouts across desktop (`1366x768`, `1280x720`) and narrow mobile (`375px`) viewports without horizontal overflow or overlapping sticky bars.

## 4. Verification & Related Skills

- Run accessible conformance audits via `../accessibility-engineering/SKILL.md` before shipping user-facing flows.
- Apply `../vercel-react-best-practices/SKILL.md` for RSC boundaries, bundle size, and Suspense streaming in Next.js/React apps.
- Always run project `typecheck`, unit/component tests, and production `build` after UI edits.
