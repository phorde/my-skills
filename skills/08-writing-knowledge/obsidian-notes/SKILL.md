---
name: obsidian-notes
description: Write Obsidian Flavored Markdown notes with valid wikilinks, embeds, callouts, block IDs, and YAML properties.
license: MIT
metadata:
  author: phorde
  version: 1.1.0
  upstream: UPSTREAM.json (9c9560a)
  last_synced: '2026-12-30'
  local_changes: Renamed from vault-md; scrubbed private vault references while keeping full OFM syntax guide.
---

# Obsidian Flavored Markdown

Create and edit valid Obsidian Flavored Markdown (OFM). Standard CommonMark/GFM (headings, bold, lists, tables, code fences) is assumed; this skill covers Obsidian-specific extensions.

## Workflow
1. Add YAML frontmatter properties (`title`, `tags`, `aliases`, dates). See [references/PROPERTIES.md](references/PROPERTIES.md).
2. Write structured Markdown using wikilinks (`[[Note]]`) for internal vault links and `[label](url)` for external URLs.
3. Embed notes, sections, images, or PDFs via `![[embed]]`. See [references/EMBEDS.md](references/EMBEDS.md).
4. Highlight key points with `> [!type]` callouts. See [references/CALLOUTS.md](references/CALLOUTS.md).
5. Confirm clean rendering in Obsidian reading view.

> Note: if a folder compiles Markdown to standalone static HTML rather than Obsidian, avoid Obsidian-only extensions (`[[wikilinks]]`, `> [!callout]`, embeds) in that output directory.

## Internal Links (Wikilinks)
```markdown
[[Note Name]]                          Link to note
[[Note Name|Display Text]]             Custom display text
[[Note Name#Heading]]                  Link to heading
[[Note Name#^block-id]]                Link to block
[[#Heading in same note]]              Same-note heading link
```
- Inside Markdown tables, escape alias pipes as `[[Note\|Alias]]` so the pipe does not split the cell. Leave a blank line above tables.
- Links resolve by **file name**, not `aliases`. Write `[[Note|Alias]]` rather than bare `[[Alias]]`.
- Define block IDs by appending `^block-id` to a paragraph (or on the next line after a list/quote).

## Embeds & Callouts
```markdown
![[Note Name#Heading]]
![[diagram.png|480]]
![[paper.pdf#page=3]]

> [!tip]- Collapsed by default
> Use `-` for collapsed and `+` for expanded foldable callouts.
```
Common callout types: `note`, `tip`, `warning`, `info`, `example`, `quote`, `bug`, `danger`, `success`, `failure`, `question`, `abstract`, `todo`. Full lists: [EMBEDS.md](references/EMBEDS.md), [CALLOUTS.md](references/CALLOUTS.md), [syntax-examples.md](references/syntax-examples.md).

## References
- https://help.obsidian.md/obsidian-flavored-markdown
- https://help.obsidian.md/links
- https://help.obsidian.md/properties
