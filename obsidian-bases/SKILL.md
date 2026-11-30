---
name: obsidian-bases
description: Create and edit Obsidian Bases (.base files) with views, filters, formulas, and summaries. Use when working with .base files, creating database-like views of notes, or when the user mentions Bases, table views, card views, kanban boards, filters, or formulas in Obsidian.
license: MIT
metadata:
  author: obsidianmd
  version: 1.0.0
  upstream: obsidianmd/obsidian-skills (9c9560a)
  last_synced: '2026-11-29'
  local_changes: Extracted functions into references/FUNCTIONS_REFERENCE.md and added Brain Vault .md-only indexing note.
---

# Obsidian Bases Skill

## Workflow

1. Create a `.base` file in the vault with valid YAML (note: `brain-engine` indexes `.md` only, so `.base` files provide live Obsidian views without FTS5 noise).
2. Add global `filters` to scope notes by tag, folder, frontmatter property, or date.
3. Add optional `formulas` and configure display metadata in `properties:` (`note.` prefix required).
4. Add one or more `views` (`table`, `cards`, `list`, `kanban`, `map`) with `order`, `sort`, `groupBy`, and `summaries`.
5. Validate YAML quoting, referenced formula names (`formula.<name>`), and rendering in Obsidian (enable Core Plugin **Bases** if `.base` opens as plain text).

## Canonical YAML Schema

```yaml
filters:
  and:
    - 'status == "active"'
    - not:
        - 'file.hasTag("archived")'

formulas:
  days_old: '(now() - file.ctime).days.round(0)'

properties:
  note.status:          # note. prefix required here; bare keys are ignored
    displayName: "Status"
  formula.days_old:
    displayName: "Age (d)"

summaries:
  custom_avg: 'values.mean().round(2)'

views:
  - type: table         # table | cards | list | kanban | map
    name: "Active Notes"
    limit: 50
    groupBy:
      property: domain
      direction: ASC    # Must be uppercase ASC or DESC
    groupOrder:
      - core
      - null            # Notes without domain property
    sort:
      - property: updated_at
        direction: DESC
    filters:
      and:
        - 'domain != ""'
    order:
      - file.name
      - note.status
      - formula.days_old
    summaries:
      formula.days_old: Average
```

## Filters & Operators

- Recursive filter blocks accept a single string (`'status == "active"'`) or a single key (`and`, `or`, `not`) with a YAML list.
- Comparison/boolean operators: `==`, `!=`, `>`, `<`, `>=`, `<=`, `&&`, `||`, `!`.
- Common predicates: `file.hasTag("tag")`, `file.inFolder("00_nucleo")`, `file.hasLink("INDEX")`, `/^\d{4}-\d{2}-\d{2}$/.matches(file.basename)`.

## Properties & Built-in File Fields

1. **Note properties:** `status` or `note.status` inside expressions/`order`/`sort`; MUST use `note.status` inside top-level `properties:`.
2. **File metadata:** `file.name`, `file.basename`, `file.path`, `file.folder`, `file.ext`, `file.size`, `file.ctime`, `file.mtime`, `file.tags`, `file.links`, `file.embeds`, `file.backlinks` (slow; prefer `file.links`), `file.properties` (static cache), `file.file`.
3. **Formula properties:** `formula.<name>`.
4. **`this` keyword:** refers to the `.base` file, the embedding `.md` note when embedded inline, or the active note when placed in sidebar.

## Formulas & Duration Arithmetic

Complete signatures live in [references/FUNCTIONS_REFERENCE.md](references/FUNCTIONS_REFERENCE.md). Core functions: `date(str)`, `now()`, `today()`, `if(cond, a, b?)`, `duration(str)`, `file(path)`, `link(path, label?)`.

- **Duration Pitfall:** Subtracting dates returns a `Duration`, NOT a number. Access `.days`, `.hours`, `.minutes`, or `.seconds` before rounding:
  - Correct: `"(date(due_date) - today()).days.round(0)"`
  - Wrong: `"(date(due_date) - today()).round(0)"`
- **Date arithmetic:** `'now() + "1 day"'`, `'today() + "7d"'`.
- **Null Guard:** Always wrap optional properties with `if(due_date, ..., "")`.

## Views, Sorting & Default Summaries

- **Views:** `table`, `cards`, `list`, `map` (requires Maps plugin + lat/lng), and `kanban` (Obsidian 1.14+; requires `groupBy`, supports `groupOrder` + drag-and-drop updates to frontmatter or folders when grouped by `file.folder`).
- **Sorting:** Array of `{ property, direction }` using strict uppercase `ASC` or `DESC` (other values or plain strings are silently ignored).
- **Built-in Summary Formulas:**
  - Numeric: `Average`, `Min`, `Max`, `Sum`, `Range`, `Median`, `Stddev`
  - Date: `Earliest`, `Latest`, `Range`
  - Boolean/Any: `Checked`, `Unchecked`, `Empty`, `Filled`, `Unique`

## Brain Vault Example & Embedding

Standalone file (`00_nucleo/radar-projetos.base`):
```yaml
filters:
  and:
    - 'file.ext == "md"'
    - 'status == "active"'
    - not:
        - file.inFolder("inbox/archive")

formulas:
  age_days: 'if(updated_at, (today() - date(updated_at)).days.round(0), "")'
  is_stale_ops: 'if(domain == "ops" && updated_at, (today() - date(updated_at)).days > 14, false)'

properties:
  note.domain:
    displayName: "Domain"
  note.status:
    displayName: "Status"
  formula.age_days:
    displayName: "Age (d)"

views:
  - type: kanban
    name: "OKF by Domain"
    groupBy:
      property: domain
      direction: ASC
    groupOrder: [core, medicine, medtech, infra, ai-fleet, personal]
    order: [file.name, note.status, note.relevance, updated_at, formula.age_days]
    sort:
      - property: updated_at
        direction: DESC
    summaries:
      formula.age_days: Average
```

Embed external bases via `![[MyBase.base]]` or `![[MyBase.base#View Name]]`, or embed inline inside a note with a fenced `base` block (filtering via `this.file.links` for per-note tables). Never embed `.base` syntax inside `brain/artifacts/*.md`.

## YAML Quoting & Common Pitfalls

- Wrap formulas containing double quotes in single quotes: `'if(done, "Yes", "No")'`.
- Quote strings containing `:`, `[`, `]`, `{`, `}`, `#`, `>`, `&`, `*`, `!`, `%`, `@`.
- Missing `note.` in `properties:` causes `displayName` to be ignored; empty `displayName: ""` falls back to raw property name.
- Referencing `formula.X` without defining `X` under `formulas:` fails silently.
