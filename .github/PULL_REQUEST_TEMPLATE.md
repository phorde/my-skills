## Summary
<!-- What changed and which observed failure mode or gap does it address? -->

## Verification Output
<!-- Paste exact output of validate-skills.py and unittest -->

## Checklist
- [ ] Every edited/added `SKILL.md` is `<= 150` lines and `<= 10,240` bytes
- [ ] Every frontmatter `description` is `<= 160` bytes
- [ ] `catalog.yaml` and `UPSTREAM.json` match 100% with zero duplicates
- [ ] Zero verbatim upstream copies and zero private paths, hostnames, or secrets
- [ ] `uv run scripts/validate-skills.py --skip-harnesses --budget --check-private-leaks` exits `0`
- [ ] `python3 -B -m unittest discover -s scripts -p 'test_*.py'` exits `0`
- [ ] If skill count changed, updated CI, tests, plugin manifests, and all three READMEs
