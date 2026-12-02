#!/usr/bin/env python3
"""Deterministic validation gate for the skills catalog and harness symlinks.

Checks:
  1. Strict YAML frontmatter & agentskills.io required/standardized fields
  2. SKILL.md line (<= 150) and byte (<= 10240) progressive-disclosure budgets
  3. Internal relative markdown links inside SKILL.md resolve on disk
  4. UPSTREAM.json 100% coverage of retained skills & absence of pruned skills
  5. Zero broken symlinks and exact skill parity across all configured harnesses
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys
from pathlib import Path

import yaml

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
REQUIRED_META_KEYS = ("author", "version", "upstream", "last_synced", "local_changes")
NON_SKILL_DIRS = {"scripts", ".git"}

DEFAULT_HARNESS_DIRS = [
    "~/.claude/skills",
    "~/.codex/skills",
    "~/.agents/skills",
    "~/.gemini/config/skills",
    "~/.gemini/antigravity-cli/skills",
    "~/.config/opencode/skills",
]
T3_AGY_GLOBS = (
    "~/.t3/userdata/providers/antigravity/*/config/skills",
    "~/.t3/userdata/providers/antigravity/*/antigravity-cli/skills",
)


class _StrictSafeLoader(yaml.SafeLoader):
    pass


def _construct_mapping_no_dups(loader: yaml.SafeLoader, node: yaml.MappingNode, deep: bool = False):
    mapping = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in mapping:
            raise yaml.constructor.ConstructorError(
                "while constructing a mapping",
                node.start_mark,
                f"found duplicate key {key!r}",
                key_node.start_mark,
            )
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


_StrictSafeLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
    _construct_mapping_no_dups,
)


def extract_frontmatter(text: str) -> tuple[dict | None, str | None]:
    if not text.startswith("---\n"):
        return None, "missing opening '---' frontmatter fence"
    parts = text[4:].split("\n---\n", 1)
    if len(parts) != 2:
        return None, "missing closing '---' frontmatter fence"
    try:
        data = yaml.load(parts[0], Loader=_StrictSafeLoader)
    except yaml.YAMLError as exc:
        return None, f"YAML parse error: {exc}"
    if not isinstance(data, dict):
        return None, "frontmatter must be a YAML mapping"
    return data, None


def iter_skill_dirs(repo_root: Path) -> list[Path]:
    return sorted(
        p
        for p in repo_root.iterdir()
        if p.is_dir() and not p.name.startswith(".") and p.name not in NON_SKILL_DIRS
    )


def validate_skill_dir(
    skill_dir: Path,
    repo_root: Path,
    max_lines: int,
    max_bytes: int,
) -> tuple[list[str], dict]:
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"{skill_dir.name}: missing SKILL.md"], {}

    raw = skill_md.read_text(encoding="utf-8")
    lines = raw.splitlines()
    nbytes = len(raw.encode("utf-8"))

    if len(lines) > max_lines:
        errors.append(f"{skill_dir.name}: SKILL.md has {len(lines)} lines (budget <= {max_lines})")
    if nbytes > max_bytes:
        errors.append(f"{skill_dir.name}: SKILL.md is {nbytes} bytes (budget <= {max_bytes})")

    fm, fm_err = extract_frontmatter(raw)
    if fm_err or fm is None:
        errors.append(f"{skill_dir.name}: {fm_err}")
        return errors, {"lines": len(lines), "bytes": nbytes}

    name = fm.get("name")
    if not isinstance(name, str) or not NAME_RE.match(name) or len(name) > 64:
        errors.append(f"{skill_dir.name}: invalid frontmatter 'name': {name!r}")
    elif name != skill_dir.name:
        errors.append(f"{skill_dir.name}: frontmatter 'name' ({name}) != directory name")

    desc = fm.get("description")
    if not isinstance(desc, str) or not desc.strip() or len(desc) > 1024:
        errors.append(f"{skill_dir.name}: invalid or oversized 'description'")

    lic = fm.get("license")
    if not isinstance(lic, str) or not lic.strip():
        errors.append(f"{skill_dir.name}: missing non-empty 'license'")

    meta = fm.get("metadata")
    if not isinstance(meta, dict):
        errors.append(f"{skill_dir.name}: missing 'metadata' mapping")
    else:
        for k in REQUIRED_META_KEYS:
            val = meta.get(k)
            if not isinstance(val, str) or not val.strip():
                errors.append(f"{skill_dir.name}: metadata.{k} missing or empty")

    # Check relative file links inside SKILL.md (skip URLs, anchors, and fenced code blocks)
    stripped = re.sub(r"```.*?```", "", raw, flags=re.DOTALL)
    for m in MD_LINK_RE.finditer(stripped):
        target = m.group(1).strip().split("#", 1)[0]
        if not target or target.startswith(("http://", "https://", "mailto:", "file://")):
            continue
        if target in {"url"} or ("<" in target and ">" in target):
            continue
        resolved = (skill_dir / target).resolve()
        if not resolved.exists() or not resolved.is_relative_to(repo_root.resolve()):
            errors.append(f"{skill_dir.name}: broken relative link '{m.group(1)}'")

    return errors, {"lines": len(lines), "bytes": nbytes}


def validate_upstream(repo_root: Path, skill_names: set[str]) -> list[str]:
    errors: list[str] = []
    up_path = repo_root / "UPSTREAM.json"
    if not up_path.is_file():
        return ["missing UPSTREAM.json"]
    try:
        data = json.loads(up_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"invalid UPSTREAM.json: {exc}"]

    upstream_skills: set[str] = set()
    for u in data.get("upstreams", []):
        for key in ("repo", "url", "sha", "date", "license"):
            if not u.get(key):
                errors.append(f"UPSTREAM.json: upstream entry missing '{key}'")
        for sname in u.get("skills", {}):
            if sname in upstream_skills:
                errors.append(f"UPSTREAM.json: duplicate skill '{sname}'")
            upstream_skills.add(sname)

    local_skills = set(data.get("local_skills", []))
    overlap = upstream_skills & local_skills
    if overlap:
        errors.append(f"UPSTREAM.json: skills in both upstream and local: {sorted(overlap)}")

    covered = upstream_skills | local_skills
    missing = sorted(skill_names - covered)
    extra = sorted(covered - skill_names)
    if missing:
        errors.append(f"UPSTREAM.json: uncovered skills on disk: {missing}")
    if extra:
        errors.append(f"UPSTREAM.json: missing skill directories for entries: {extra}")

    for pruned in data.get("pruned_skills", []):
        pname = pruned.get("name")
        if pname and (repo_root / pname).exists():
            errors.append(f"pruned skill '{pname}' still exists on disk")

    return errors


def validate_harnesses(
    repo_root: Path,
    skill_names: set[str],
    harness_dirs: list[Path] | None = None,
) -> tuple[list[str], dict]:
    errors: list[str] = []
    summary: dict[str, dict] = {}
    if harness_dirs is None:
        targets = [Path(os.path.expanduser(p)) for p in DEFAULT_HARNESS_DIRS]
        for pattern in T3_AGY_GLOBS:
            matches = sorted(glob.glob(os.path.expanduser(pattern)))
            if not matches:
                errors.append(f"no T3 Antigravity skill directories matched {pattern}")
            targets.extend(map(Path, matches))
    else:
        targets = harness_dirs

    repo_resolved = repo_root.resolve()
    for hp in targets:
        h = str(hp)
        if not hp.exists():
            errors.append(f"harness directory missing: {h}")
            continue

        resolved_hp = hp.resolve()
        broken: list[str] = []
        linked_repo_skills: set[str] = set()
        for entry in sorted(resolved_hp.iterdir()):
            if entry.is_symlink() and not entry.exists():
                broken.append(entry.name)
                continue
            if entry.is_symlink():
                target = entry.resolve()
                if target.parent == repo_resolved:
                    if entry.name in skill_names and target == (repo_resolved / entry.name).resolve():
                        linked_repo_skills.add(entry.name)
                    else:
                        errors.append(f"{h}: invalid symlink target {entry.name} -> {target}")

        if broken:
            errors.append(f"{h}: broken symlinks: {broken}")
        missing_links = sorted(skill_names - linked_repo_skills)
        stale_links = sorted(linked_repo_skills - skill_names)
        if missing_links:
            errors.append(f"{h}: missing symlinks for skills: {missing_links}")
        if stale_links:
            errors.append(f"{h}: stale symlinks to unknown skills: {stale_links}")

        summary[h] = {
            "resolved": str(resolved_hp),
            "linked_count": len(linked_repo_skills),
            "broken_count": len(broken),
        }

    return errors, summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate skills catalog and harness symlinks.")
    parser.add_argument("--repo", default=str(Path(__file__).resolve().parent.parent))
    parser.add_argument("--max-lines", type=int, default=150)
    parser.add_argument("--expect-count", type=int)
    parser.add_argument("--max-bytes", type=int, default=10240)
    parser.add_argument("--skip-harnesses", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    repo_root = Path(args.repo).resolve()
    skill_dirs = iter_skill_dirs(repo_root)
    skill_names = {p.name for p in skill_dirs}

    errors: list[str] = []
    if args.expect_count is not None and len(skill_names) != args.expect_count:
        errors.append(f"expected {args.expect_count} skills; found {len(skill_names)}")
    stats: dict[str, dict] = {}
    for sd in skill_dirs:
        s_errs, s_stat = validate_skill_dir(sd, repo_root, args.max_lines, args.max_bytes)
        errors.extend(s_errs)
        stats[sd.name] = s_stat

    errors.extend(validate_upstream(repo_root, skill_names))

    harness_summary: dict = {}
    if not args.skip_harnesses:
        h_errs, harness_summary = validate_harnesses(repo_root, skill_names)
        errors.extend(h_errs)

    report = {
        "repo": str(repo_root),
        "skill_count": len(skill_dirs),
        "error_count": len(errors),
        "errors": errors,
        "harnesses": harness_summary,
        "skills": stats,
    }

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Skills checked: {len(skill_dirs)} | Errors: {len(errors)}")
        if harness_summary:
            print(f"Harnesses checked: {len(harness_summary)}")
        for e in errors:
            print(f"  FAIL: {e}")

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
