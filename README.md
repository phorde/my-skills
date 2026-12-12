# my-skills

A portable library of procedural knowledge for coding agents. It combines maintained upstream guidance with local engineering practices developed for Marvin: reproducible delivery, explicit contracts, compact context, reliable validation and safe autonomous work.

Skills are loaded when their descriptions match a task, not as a monolithic system prompt. Each skill has a focused `SKILL.md` entry point; larger examples, checklists and executable helpers live alongside it. Project instructions and actual permissions remain authoritative.

## Catalog

| Area | Skills |
| --- | --- |
| Architecture and implementation | `software-engineering-fundamentals`, `deep-modules`, `api-and-interface-design`, `simplify` |
| Specifications and verification | `spec-driven-tdd`, `verification-planning`, `systematic-debugging`, `critical-thinking-guards`, `elephant-goldfish` |
| Database engineering | `database-fundamentals`, `database-migrations`, `postgres-best-practices` |
| Frontend and interactive content | `frontend-ui-ux`, `interactive-content-engineering`, `accessibility-engineering`, `vercel-react-best-practices`, `performance-optimization`, `agent-browser` |
| Security and integration | `security-audit`, `pr-audit`, `mcp-builder`, `worktrees`, `vps-deploy` |
| Context and automation | `codemap`, `context-economy`, `decision-models`, `deterministic-pipelines` |
| Knowledge and communication | `brain-artifacts`, `obsidian-markdown`, `obsidian-bases`, `technical-communication` |

## Design and maintenance

Prefer scoped retrieval, stable interfaces, deterministic operations, small verified changes and reusable evidence. Delegate only when independent work or review justifies coordination. Preserve security and quality gates; never optimize by removing necessary evidence.

`UPSTREAM.json` tracks sources, pinned revisions, licenses, local adaptations and retired entries. Upstream-derived skills retain their attribution and applicable licenses. The catalog is curated, not a claim that every skill has demonstrated savings in production. New context and decision workflows are candidates until paired evaluations establish their value.

For visual product work, `frontend-ui-ux` distinguishes operational clarity from authored editorial and immersive experiences. Its creative-direction reference establishes positive art direction and visual acceptance; `interactive-content-engineering` governs meaningful, deterministic multimodal content. These standards require rendered evidence, not just passing builds.

## Validation

From the repository root:

```bash
python3 scripts/validate-skills.py --skip-harnesses
python3 -m unittest discover -s scripts -p 'test_*.py'
(cd codemap/scripts && bun test codemap.test.ts)
```

The static gate checks frontmatter, size/line budgets, relative links and provenance. The engineering database gate checks selected static invariants; it is not a substitute for integration tests or security review. Runtime evaluation should compare accepted results, quota, wall time, cache, review and rework against a baseline.

## Installation in Marvin

The canonical checkout is `/home/ubuntu/projects/skills`. The existing installer or managed symlinks expose skills to `~/.agents/skills`, OpenCode, Codex, Claude Code and eligible Gemini/Antigravity profiles. Inspect the installed harness versions and preserve built-in or unrelated skills. Use one canonical checkout rather than independent copies; test updates in isolation before synchronizing production. Run `python3 scripts/validate-skills.py` on the VPS to verify actual link parity. Pin the revision in operational baselines and roll back if an update regresses behavior.

