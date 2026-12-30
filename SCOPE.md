# Scope & Inclusion Bar

This repository stays intentionally small. Every skill added to the catalog taxes **every turn** of an agent session via its frontmatter description and adds maintenance surface for humans.

## What Earns a Slot Here

A skill qualifies **only** when it clears all four bars:

1. **Observed failure mode:** it prevents a concrete, recurring agent failure (misaligned scope, hidden blast radius, rework, token bloat, brittle tests, security gaps, generic UI, or unverified claims)—never a trend or keyword.
2. **Non-overlap:** no existing skill in `catalog.yaml` already covers the workflow cleanly. If an existing skill is close, enrich that skill instead of adding a new slot.
3. **Token-diet discipline:** `SKILL.md` stays `<= 150` lines and `<= 10,240` bytes; `description` stays `<= 160` bytes; deep worked examples live inside `references/`.
4. **Zero private coupling:** no hardcoded local home paths, private domains, internal project names, or secrets. Host-specific rules belong in a personal overlay outside this repository.

## Deliberately NOT in This Repo

- **Massive SaaS connector dumps:** hundreds of thin wrappers around third-party SaaS APIs belong in MCP servers or vendor marketplaces, not always-loaded skill catalogs.
- **Framework-specific mega-packs:** stack-locked tutorials for dozens of niche frameworks drown out durable engineering invariants.
- **Heavy process bureaucracies:** multi-phase ceremony frameworks that strip developer control and multiply token overhead for routine changes.
- **Verbatim upstream copies:** we credit conceptual inspiration and SHA-pin genuine curated upstreams in `UPSTREAM.json`, while writing concise original workflows calibrated to one coherent standard.
- **Personal machine runbooks:** private deployment scripts, personal email rules, and internal hostnames live in a private overlay (see "Adapting This Suite to Your Workflow" in `README.md`).

## When to Remove a Skill

Run `workflow-retro` periodically. Retire or merge any skill that:
- Shows zero meaningful reuse over several months,
- Duplicates a stronger native harness command or automated lint check, or
- Creates more rework or friction than it removes.
