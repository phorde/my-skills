# my-skills

Marvin’s 30 shared skills for engineering, verification, operations and the Brain Vault. [catalog.yaml](catalog.yaml) lists the five domains, OpenCode profile allowlists, link roots, merged IDs and upstream ID mappings. [UPSTREAM.json](UPSTREAM.json) records attribution and pinned upstreams.

Skill bodies live in skills/<domain>/<id>/. Keep entrypoints within 150 lines and 10 KiB. Put detailed checks in references. Use the existing ID in prompts and resolve supporting files from the skill’s physical directory.

## Verify and publish

```bash
python3 -B scripts/validate-skills.py --expect-count 30 --skip-harnesses
python3 -B -m unittest discover -s scripts -p 'test_*.py'
```

On Marvin, review the candidate and check discovery in the affected providers before switching links. From the deployed checkout, render the Brain note and validate the actual consumers.

```bash
python3 -B scripts/validate-skills.py --expect-count 30 --sync-links
python3 -B scripts/validate-skills.py --expect-count 30
python3 -B scripts/validate-skills.py --render-brain --skip-harnesses
```

The sync updates only known catalog links. The validator reports extra entries, invalid targets, workspace skill sources and Brain revision drift when the corresponding checks are enabled. OpenCode gives the versioned source precedence over ordinary workspace aliases and restricts IDs per profile. The provider-specific native skills are tracked separately.

The control plane release at `3699ae6` adds context economy and decision-model qualification. The grouped Marvin catalog applies its workflow updates to the existing skill IDs. Verify runtime discovery and benchmark both additions before broad use.

Revision `e868fc1` reconciles authored creative direction, interactive multimodal standards, and rendered visual acceptance gates into `skills/frontend-design/ui-craft/` (`frontend-ui-ux` -> `ui-craft`), imports `skills/frontend-design/interactive-content-engineering/` (`SKILL.md` and `references/architecture.md`), and reconciles `spec-driven-tdd` v2.1.0 in place into `skills/core-workflow/spec-tdd/SKILL.md`.
