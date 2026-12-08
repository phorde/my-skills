# my-skills

Marvin’s 27 shared skills for engineering, verification, operations and the Brain Vault. [catalog.yaml](catalog.yaml) lists the five domains, OpenCode profile allowlists, link roots and merged IDs. [UPSTREAM.json](UPSTREAM.json) records attribution and pinned upstreams.

Skill bodies live in skills/<domain>/<id>/. Keep entrypoints within 150 lines and 10 KiB. Put detailed checks in references. Use the existing ID in prompts and resolve supporting files from the skill’s physical directory.

## Verify and publish

```bash
python3 -B scripts/validate-skills.py --expect-count 27 --skip-harnesses
python3 -B -m unittest discover -s scripts -p 'test_*.py'
```

On Marvin, review the candidate and check discovery in the affected providers before switching links. From the deployed checkout, render the Brain note and validate the actual consumers.

```bash
python3 -B scripts/validate-skills.py --expect-count 27 --sync-links
python3 -B scripts/validate-skills.py --expect-count 27
python3 -B scripts/validate-skills.py --render-brain --skip-harnesses
```

The sync updates only known catalog links. The validator reports extra entries, invalid targets, workspace skill sources and Brain revision drift when the corresponding checks are enabled. OpenCode gives the versioned source precedence over ordinary workspace aliases and restricts IDs per profile. The provider-specific native skills are tracked separately.
