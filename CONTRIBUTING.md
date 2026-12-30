# Contributing

Thank you for helping keep this skill suite sharp, practical, and bloat-free!

Before opening a PR, skim [SCOPE.md](SCOPE.md)—our bias is toward **fewer, sharper skills** rather than growing a giant dump.

## Ways to Contribute

- **Sharpen an existing skill:** tighten wording, fix edge cases, cut fluff, or add a concrete failure mode learned in production.
- **Propose a new skill:** open an issue using the *Propose a Skill* template naming the observed failure mode, why existing skills do not cover it, and a draft trigger description (`<= 150` chars).
- **Improve translations:** keep `README.pt-BR.md` and `README.zh-CN.md` aligned with `README.md` without breaking skill slugs, commands, or links.
- **Add deterministic checks:** small Python (`uv` PEP 723 / stdlib) or Bun scripts that verify invariants at zero LLM token cost are always welcome.

## Hard Quality Bar

- `SKILL.md`: `<= 150` lines and `<= 10,240` bytes.
- Frontmatter `description`: `<= 160` bytes (target `<= 140` chars), stating *when to use* and *when to skip*.
- Required metadata: `version`, `upstream`, `last_synced`, `local_changes`, and accurate `license`.
- Zero verbatim copying of upstream skills. Record genuine curated upstreams (with full SHA) in `UPSTREAM.json`.
- Zero private paths, internal hostnames, or secrets anywhere in the repository.

## Local Verification (Before Opening a PR)

Run both checks from the repository root (`uv` recommended; `python3` with PyYAML works identically):

```bash
uv run scripts/validate-skills.py --expect-count 48 --skip-harnesses --budget --check-private-leaks
python3 -B -m unittest discover -s scripts -p 'test_*.py'
```

If you edit `repo-atlas` scripts:

```bash
bun test skills/02-token-economy/repo-atlas/scripts/codemap.test.ts
```

If your PR adds or removes a skill, update in the same commit:
1. `catalog.yaml` (domain placement and any affected `opencode_profiles`)
2. `UPSTREAM.json` (100% coverage with zero duplicates)
3. `.github/workflows/ci.yml` and `scripts/test_gates.py` (`--expect-count`)
4. `.claude-plugin/*.json`, `.codex-plugin/plugin.json`, and all three READMEs (`README.md`, `README.pt-BR.md`, `README.zh-CN.md`).

Keep commits small and descriptive (`feat:`, `fix:`, `docs:`, `chore:`).
