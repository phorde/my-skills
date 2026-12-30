---
name: a11y-audit
description: Audit existing UIs for WCAG 2.2 AA (axe-core, pa11y, keyboard, AT, contrast) and fix violations.
license: MIT
metadata:
  author: phorde
  version: 1.1.0
  upstream: UPSTREAM.json (e997ac5)
  last_synced: '2026-12-30'
  local_changes: Updated cross-links to interface-craft, scrubbed private token path, Bun-first commands.
---

# Accessibility Audit (WCAG 2.2 AA)

Audit existing interfaces, triage violations, and remediate verified issues. Use [interface-craft](../interface-craft/SKILL.md) when building new components. Skip backend-only or CLI code.

## 1. Automated Smoke Test
Run pinned scanners (`bunx`, fallback `npx`):
```bash
bunx --yes @axe-core/cli@4.13.0 http://localhost:3000 --exit
bunx --yes @axe-core/cli@4.13.0 http://localhost:3000 --dir ./a11y-reports --save axe.json
bunx --yes pa11y@9.1.1 http://localhost:3000
```
Or combined runner: `bash "<abs-skill-dir>/scripts/audit-a11y.sh" url <url> --json` ([scripts/audit-a11y.sh](scripts/audit-a11y.sh); fails if either scanner emits invalid output). Review findings manually (`Critical` / `Serious` / `Moderate` / `Minor`) to eliminate false positives.

## 2. Manual Verification (Required)
- **Keyboard:** logical Tab order and visible focus ring; Enter/Space on controls; Escape closes dialogs and restores focus; Arrow keys inside menus/lists; zero keyboard traps.
- **Screen reader (VoiceOver / NVDA):** coherent heading levels, labeled landmarks, links meaningful out of context, form labels and errors announced, dynamic updates via `aria-live`.
- **Visual:** contrast `>= 4.5:1` normal text, `>= 3:1` large text and UI boundaries across default/hover/active/focus states in both light and dark themes; 200% zoom intact; forced colors; `prefers-reduced-motion`.

## 3. Remediation Order
1. Fix root causes with native HTML semantics (`<button>`, `<label>`, `alt`, heading order).
2. Add ARIA only when native HTML cannot express the widget contract.
3. Re-run automated + manual checks; verify against [references/shared/accessibility-checklist.md](references/shared/accessibility-checklist.md).

## Red Flags
- Clickable non-focusable `<div>`/`<span>`; color-only state; stripped focus outlines; unlabeled inputs/buttons; broken heading hierarchy; modal missing focus trap/restore; missing `alt` (or `alt=""` on decorative media); touch targets `< 24x24` px (SC 2.5.8 AA; `44x44` AAA); autoplaying unpaused media; low hover/disabled/placeholder contrast.

## Verification Checklist
- [ ] Zero Critical/Serious automated violations
- [ ] Keyboard navigation verified (Tab, Enter, Space, Escape, Arrows)
- [ ] Screen reader tested (named browser + AT pair, or explicitly marked untested)
- [ ] Focus order, labels, `alt`, `aria-live`, 200% zoom, contrast (`4.5:1` / `3:1`), and `24x24` targets checked
