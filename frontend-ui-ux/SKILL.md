---
name: frontend-ui-ux
description: Design-system-first frontend architecture, original art direction, cinematic/3D experiences and accessible UI composition. Use for operational apps, editorial reading, learning, exploratory interfaces and marketing surfaces. Enforces domain-appropriate visual hierarchy, primitive reuse, semantic tokens, anti-slop craft, progressive enhancement, responsive verification and keyboard/ARIA ergonomics.
license: MIT
metadata:
  author: phorde
  version: 3.0.0
  upstream: local (informed by anthropics/skills frontend-design & pbakaus/impeccable)
  last_synced: '2026-12-12'
  local_changes: Positive creative excellence, cinematic and spatial art direction, working prototypes and visual acceptance gates; retain mode-specific accessibility and engineering discipline.
---

# Frontend UI & UX Architecture

Compose accessible primitives with intentional art direction and semantic theming. Avoiding AI slop is a minimum, not the goal. Design for the subject and user task, not the component catalog. For high-ambition public work, deliver a memorable authored experience, not merely a clean functional layout.

## 1. Pre-Build Plan (Subject & Mode First)

Inspect existing routes, design system, content, audience and critical workflows. State a compact design plan before implementation; no separate approval gate unless explicitly required.

1. **Surface mode:** `Operate` (clinical/ops, dashboards, tables: scanability and task velocity), `Read` (editorial/docs: sustained reading), `Learn/Explore` (education, simulations, interactive exhibits: comprehension and control), or `Persuade` (marketing: clarity and conversion). A project can mix modes; select per surface.
2. **Palette & tokens:** Define semantic background, surface, ink, muted, border, primary/ring and status tokens. Preserve brand identity; use #155dfc as the existing Operate default, not a universal brand mandate. Support required themes.
3. **Typography & composition:** Establish a coherent type scale, spacing rhythm, grid, alignment, imagery and focal hierarchy. Use one primary sans in dense Operate views; editorial display/serif and technical mono are valid when justified by the content. Use fluid typography where appropriate.
4. **Task & expression:** Identify the primary task, meaningful interactions, visual focal point and fallback. Record what must remain intact during refactors.

## 2. Design-System Primitive Reuse

1. Inspect existing UI primitives and dependencies first. Preserve compatible components and project conventions.
2. For React/Next.js, prefer existing shadcn/ui, Radix or Base UI primitives and Lucide icons where compatible. For other stacks, use their established accessible equivalents. Preserve native HTML where sufficient.
3. Add missing primitives using the project's package manager and supported tooling (e.g. `bunx shadcn@latest add <component>` in applicable projects). Do not install competing component systems for decoration.
4. Preserve compound anatomy (DialogTrigger, DialogContent, DialogHeader, DialogFooter), accessible semantics and state behavior. Separate domain logic from presentation; customize visual style through tokens and variants.

## 3. Semantic Token Discipline

- Bind brand colors to primary/ring tokens in theme stylesheets, not inline hex overrides in components.
- Use semantic surfaces/ink and focus tokens (e.g. Tailwind v4 `bg-background`, `bg-card`, `text-foreground`, `border-border`, `focus-visible:ring-ring`).
- Contrast-check status semantics: >= 4.5:1 normal text, >= 3:1 large text and relevant non-text UI contrast. Never communicate state by color alone.
- No arbitrary component-level colors for semantic UI. Data visualization or authored artwork may use dedicated, documented domain palettes.

## 4. Art Direction & Craft

Read [references/craft-and-operate.md](references/craft-and-operate.md). Treat its Operate defaults as mode-specific, not global aesthetic constraints.

- **Editorial rhythm:** Compose by content hierarchy, not identical cards. Use deliberate whitespace, optical alignment, measured reading widths (typically 65–75ch for sustained prose), typography and imagery. Give each section one dominant focal point; subordinate competing ornament. Use asymmetry or dense compositions only when the content benefits.
- **Distinct identity:** Derive visual motifs and motion from the subject matter. Avoid generic SaaS heroes, arbitrary bento grids, redundant badges, faux dashboards, decorative glass/glow, gratuitous neon, gradient text, invented metrics and unmotivated eyebrow labels/numbering. Real indexes, semantic cards, restrained texture or a domain-specific visual effect are allowed when they serve the content.
- **Motion & immersive media:** Default to native scrolling and CSS/WAAPI for simple transitions. Choose one orchestration owner per animated property; justify additional libraries by measurable need. Use Canvas/WebGL, scroll narratives, shader effects, sound or spatial composition only when they convey content or meaningfully improve the experience. Never hide primary content behind a loader, animation, scroll hijack or audio consent gate. Use semantic DOM for content and controls.
- **Progressive enhancement:** Preserve usable static/no-JS content where appropriate; honor reduced motion; never autoplay sound; provide explicit controls. Lazy-load expensive media, pause inactive work, release resources and validate real mobile performance. Degrade effects before legibility or functionality.
- **Interactive content:** Use [interactive-content-engineering](../interactive-content-engineering/SKILL.md) for typed visualizations, educational widgets, simulations, synchronized audio and static fallbacks. Reuse domain models rather than constructing one-off decorative components.

## 4A. Positive creative excellence

For substantial redesigns, public-facing experiences, editorial/learning and immersive surfaces, read [references/creative-direction.md](references/creative-direction.md). Establish an original visual thesis; prototype competing directions in the browser, then refine a working vertical slice before scaling. Create at least one memorable signature moment for ambitious public work: spatial world, cinematic revelation, visual transformation, tactile editorial composition or explorable interaction, chosen by subject. Emotional and aesthetic value are legitimate reasons to invest in art direction and 3D; not every effect must be utilitarian. Never impose spectacle on dense clinical/ops workflows.

Use deliberate camera/framing, light, materials, atmosphere, typographic rhythm, custom assets and interaction grammar as appropriate; choose rendering media and libraries by capability and device cost. A still frame must look authored before motion begins. Build for mobile, reduced motion, fallbacks and direct navigation from the start. Safira/Operate defaults apply only where appropriate; preserve project identity and semantic accessibility, not a uniform visual skin.

For major visual changes, inspect actual before/after browser screenshots and motion evidence. Review against anchored identity, composition, signature, utility, responsive consistency and technical-finish criteria in the reference. Reject generic-but-functional results in high-ambition work. Iterate on specific observable defects; if visual review cannot run, mark it unverified. A build or accessibility score alone does not establish visual quality.

## 5. Ergonomics, Copy & Responsive Hardening

- Keep fetching, validation and mutations outside presentational components.
- Provide explicit loading, empty, error and success states; prevent CLS. Write actionable copy with cause and recovery. Confirm destructive actions where appropriate.
- Preserve visible focus, semantic labels, keyboard/touch parity, `min-width: 0` on flexible text containers, mobile input font size >= 16px and >= 24x24 px targets (44x44 preferred for primary mobile controls).
- Validate representative mobile (320/375/390px), tablet (768px) and desktop (1280/1366/1440px) widths, required themes, zoom, content expansion and overflow. Test realistic long text and critical flows.
- For moving backgrounds, verify text contrast through all states or isolate text on a contrast-safe surface.

## 6. Verification & Related Skills

- Run WCAG 2.2 AA audits via [accessibility-engineering](../accessibility-engineering/SKILL.md) before shipping user-facing flows.
- Use [vercel-react-best-practices](../vercel-react-best-practices/SKILL.md) for relevant React/Next.js work, not unrelated stacks.
- Run applicable typecheck, tests, production build and browser checks. For substantial visual changes, inspect screenshots at target widths and interaction states; automated audits alone do not establish visual quality.
- Measure performance before and after expensive effects. Report tested evidence, regressions, limitations and untested claims.
