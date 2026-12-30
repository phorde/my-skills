---
name: obsidian-bases
description: Create and edit Obsidian Bases (.base) with table, card, list, and kanban views, filters, formulas, and summaries.
license: MIT
metadata:
  author: phorde
  version: 1.1.0
  upstream: UPSTREAM.json (9c9560a)
  last_synced: '2026-12-30'
  local_changes: Renamed from vault-bases; scrubbed private vault references and kept full function reference link.
---

# Obsidian Bases (`.base`)

Create live database-like views over Markdown notes using Obsidian's Core Plugin **Bases** without polluting note files or plain-text search indexes.

## Schema Example
```yaml
filters:
  and:
    - 'file.ext == "md"'
    - 'status == "active"'
    - not: ['file.inFolder("archive")']
formulas:
  age_days: 'if(updated_at, (today() - date(updated_at)).days.round(0), "")'
properties:
  note.status:          # note. prefix REQUIRED here; bare keys ignored
    displayName: "Status"
  formula.age_days:
    displayName: "Age (d)"
views:
  - type: kanban        # table | cards | list | kanban (1.14+, needs groupBy) | map
    name: "Active by Domain"
    groupBy: { property: domain, direction: ASC } # ASC|DESC uppercase only
    groupOrder: [product, engineering, design, ops, research]
    order: [file.name, note.status, updated_at, formula.age_days]
    sort: [{ property: updated_at, direction: DESC }]
    summaries: { formula.age_days: Average }
```

## Key Rules & Pitfalls
- **Filter blocks:** single expression string or single key (`and`/`or`/`not`) wrapping a list. Operators: `== != > < >= <= && || !`. Helpers: `file.hasTag()`, `file.inFolder()`, `file.hasLink()`, `/re/.matches(file.basename)`.
- **Built-ins:** `file.{name,basename,path,folder,ext,size,ctime,mtime,tags,links,embeds,backlinks,properties,file}`, `formula.<name>`, `this` (current/embedding note).
- **Functions:** [references/FUNCTIONS_REFERENCE.md](references/FUNCTIONS_REFERENCE.md). Core helpers: `date()`, `now()`, `today()`, `if()`, `duration()`, `file()`, `link()`.
- **Duration pitfall:** `(date(d) - today())` yields a `Duration`; read `.days` / `.hours` / `.minutes` / `.seconds` before `.round(0)`. Guard optional dates with `if(d, ..., "")`.
- **Summaries:** Numeric (`Average`, `Min`, `Max`, `Sum`, `Range`, `Median`, `Stddev`); Date (`Earliest`, `Latest`, `Range`); Any (`Checked`, `Unchecked`, `Empty`, `Filled`, `Unique`).
- **YAML quoting:** single-quote formulas containing `"`; quote strings containing `: [ ] { } # > & * ! % @`. Embed via `![[MyBase.base#View]]` or a fenced `base` code block. Pair with [obsidian-notes](../obsidian-notes/SKILL.md).
