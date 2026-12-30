# Repository Guidance for Agents

This repository hosts a curated, portable suite of Agent Skills organized into 8 lifecycle domains (`skills/01-planning/` through `skills/08-writing-knowledge/`).

## Hard Rules

- **Budget:** keep every `SKILL.md` `<= 150` lines and `<= 10,240` bytes; frontmatter `description` `<= 160` bytes. Put deep examples and checklists inside `references/`.
- **Single source of truth:** every skill directory must match its frontmatter `name`, appear in `catalog.yaml`, and be covered exactly once in `UPSTREAM.json` (either under `upstreams[].skills` or `local_skills`).
- **Portability:** never commit hardcoded user home paths, private domains, internal hostnames, or secrets.
- **No verbatim upstream dumps:** write concise original workflows calibrated to this catalog's voice and standards; use `instruction-craft` when authoring or auditing skills.
- **Tooling:** prefer `bunx` for JS/TS installs and checks; use `uv run` (PEP 723) or `python3 -B` for validation scripts and unit tests.

## Required Verification

Run after any edit to `skills/`, `catalog.yaml`, `UPSTREAM.json`, or `scripts/`:

```bash
uv run scripts/validate-skills.py --skip-harnesses --budget --check-private-leaks
python3 -B -m unittest discover -s scripts -p 'test_*.py'
```

When changing the total skill count, update `--expect-count` in `.github/workflows/ci.yml` and `scripts/test_gates.py`, plugin manifests, and all three READMEs (`README.md`, `README.pt-BR.md`, `README.zh-CN.md`).
