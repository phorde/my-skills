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
import subprocess
import tomllib
from pathlib import Path

import yaml

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
REQUIRED_META_KEYS = ("version", "upstream", "last_synced", "local_changes")
NATIVE_CODEX = {"create-statusline", "imagegen", "openai-docs", "review-agent",
                "skill-creator", "skill-installer"}
# Bundled in newer Codex versions. Keep the current and preceding layouts valid.
OPTIONAL_NATIVE_CODEX = {"match-settings-to-the-task"}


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


def read_catalog(repo_root: Path) -> dict:
    return yaml.load((repo_root / "catalog.yaml").read_text(encoding="utf-8"),
                     Loader=_StrictSafeLoader)


def catalog_paths(repo_root: Path, catalog: dict) -> dict[str, Path]:
    result = {}
    for domain, names in catalog["domains"].items():
        if not NAME_RE.fullmatch(domain):
            raise ValueError(f"invalid domain: {domain}")
        for name in names:
            if not NAME_RE.fullmatch(name) or name in result:
                raise ValueError(f"invalid or duplicate catalog ID: {name}")
            result[name] = repo_root / "skills" / domain / name
    for profile, names in catalog["opencode_profiles"].items():
        if len(names) != len(set(names)) or not set(names) <= result.keys():
            raise ValueError(f"invalid OpenCode allowlist: {profile}")
    return result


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
        if pname and pname in skill_names:
            errors.append(f"pruned skill '{pname}' still exists on disk")

    return errors


def consumer_paths(catalog: dict, home: Path) -> list[tuple[Path, str]]:
    roots = []
    for source, mode in catalog["harnesses"].items():
        if not source.startswith("~/") or mode not in {"curated", "native-only"}:
            raise ValueError(f"invalid harness declaration: {source}")
        pattern = str(home / source.removeprefix("~/"))
        matches = sorted(glob.glob(pattern)) if glob.has_magic(pattern) else [pattern]
        if not matches:
            raise ValueError(f"no harness matched: {source}")
        roots.extend((Path(match), mode) for match in matches)
    return roots


def validate_harnesses(roots: list[tuple[Path, str]],
                       paths: dict[str, Path]) -> tuple[list[str], dict]:
    errors, summary = [], {}
    for root, mode in roots:
        if not root.is_dir():
            errors.append(f"missing harness root: {root}")
            continue
        expected = paths if mode == "curated" else {}
        found = set()
        for entry in sorted(root.iterdir()):
            if entry.name == ".system" and root.parts[-2:] == (".codex", "skills"):
                native = {path.parent.name for path in entry.rglob("SKILL.md")}
                drift = (NATIVE_CODEX - native) | (native - NATIVE_CODEX - OPTIONAL_NATIVE_CODEX)
                if drift:
                    errors.append(f"{entry}: native skill drift: {sorted(drift)}")
                continue
            if entry.name in {".DS_Store", ".gitignore", ".gitkeep"}:
                continue
            if entry.name not in expected:
                errors.append(f"{root}: unexpected skill entry {entry.name}")
                continue
            if not entry.is_symlink() or not entry.is_dir() or entry.resolve() != expected[entry.name]:
                errors.append(f"{root}: invalid or dangling symlink {entry.name}")
                continue
            found.add(entry.name)
        if expected.keys() - found:
            errors.append(f"{root}: missing IDs {sorted(expected.keys() - found)}")
        summary[str(root)] = {"resolved": str(root.resolve()), "linked_count": len(found)}
    return errors, summary


def sync_links(repo_root: Path, roots: list[tuple[Path, str]], paths: dict[str, Path],
               retired: set[str]) -> None:
    """Only replace symlinks owned by this catalog. Validate before any write."""
    changes = {}
    for root, mode in roots:
        if not root.is_dir():
            raise ValueError(f"missing harness root: {root}")
        for name in paths.keys() | retired:
            link = root.resolve() / name
            wanted = paths[name] if mode == "curated" and name in paths else None
            old = (repo_root / name, paths.get(name))
            if link.is_symlink():
                target = link.resolve()
                if target not in old:
                    raise ValueError(f"{link}: unexpected symlink target {target}")
                if target == wanted:
                    continue
            elif link.exists():
                raise ValueError(f"{link}: expected a symlink, found a real entry")
            elif wanted is None:
                continue
            changes[link] = wanted
    for link, target in changes.items():
        if target is None:
            link.unlink()
            continue
        pending = link.with_name(f".{link.name}.catalog-{os.getpid()}")
        pending.symlink_to(target)
        try:
            pending.replace(link)
        finally:
            pending.unlink(missing_ok=True)


def opencode_policy(repo: Path, paths: dict[str, Path]) -> dict:
    decisions = [("*", "deny"), *((name, "allow") for name in sorted(paths))]
    return {
        "skills": [str(repo / "skills")],
        "plugins": [{"package": "/etc/opencode/skill-origin",
                     "options": {"entrypoints": {name: str(path / "SKILL.md")
                                                for name, path in sorted(paths.items())}}}],
        "policies": [{"action": "skill.use", "resource": name, "effect": effect}
                     for name, effect in decisions],
    }


CATALOG_SOURCE_PATHS = ("catalog.yaml", "skills", "scripts/opencode")


def brain_catalog(repo: Path, catalog: dict) -> str:
    git = ["git", "--no-optional-locks", "-C", str(repo)]
    if subprocess.check_output([*git, "rev-parse", "--is-shallow-repository"], text=True).strip() == "true":
        raise ValueError("Brain catalog provenance requires complete Git history")
    revision, date = subprocess.check_output([
        *git, "log", "-1", "--format=%H%n%cs", "HEAD", "--", *CATALOG_SOURCE_PATHS,
    ], text=True).splitlines()
    return render_brain(catalog, revision, date)


def render_brain(catalog: dict, revision: str, date: str) -> str:
    lines = [
        "---", "id: marvin-skill-catalog", "type: policy",
        "title: Catálogo de skills da Marvin", "tags: [infra, ia, skills]",
        "scope: local-vps", "audience: both", "domain: ai-fleet",
        "relevance: high", "status: active", f'updated_at: "{date}"',
        "aliases: [catalogo-de-skills]",
        "sources: [30_infra_e_ia/orquestracao-ia-marvin.md]", "---", "",
        "# Catálogo de skills da Marvin", "",
        f"Fonte Git `phorde/my-skills` no SHA `{revision}`.", "",
        "| Domínio | IDs aprovados |", "|---|---|",
    ]
    for domain, names in catalog["domains"].items():
        lines.append(f"| {domain} | " + ", ".join(f"`{name}`" for name in names) + " |")
    lines.extend(["", "OpenCode aplica deny por padrão e libera IDs por perfil.",
                  "O Blackboard delimita as skills de cada tarefa.",
                  "As skills nativas do Codex e do Antigravity seguem a versão do fornecedor.",
                  "O catálogo de plugins do cliente gerenciado tem controle separado.", "",
                  "| Perfil OpenCode | IDs permitidos |", "|---|---|"])
    for profile, names in catalog["opencode_profiles"].items():
        lines.append(f"| {profile} | " + ", ".join(f"`{name}`" for name in names) + " |")
    return "\n".join(lines) + "\n"


def check_workspace_skills(roots: list[Path]) -> list[str]:
    errors = []
    skip = {".git", ".cache", ".venv", "venv", "site-packages", ".marvin", "_archive",
            "node_modules", "vendor", "dist", "build", "__pycache__"}
    for root in roots:
        if not root.is_dir():
            continue
        for directory, subdirs, filenames in os.walk(root):
            subdirs[:] = [name for name in subdirs if name not in skip]
            path = Path(directory)
            for name in ("opencode.json", "opencode.jsonc"):
                if name in filenames:
                    config = path / name
                    try:
                        if re.search(r'"skills"\s*:', config.read_text(encoding="utf-8")):
                            errors.append(f"workspace config declares a skill source: {config}")
                    except (OSError, UnicodeError):
                        errors.append(f"cannot inspect workspace config: {config}")
            if path.name not in {".agents", ".opencode", ".claude", ".gemini", ".codex"}:
                continue
            for suffix in ("skills", "skill"):
                current = path / suffix
                if current.is_dir() and any(current.iterdir()):
                    errors.append(f"workspace skill source outside catalog: {current}")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate skills catalog and harness symlinks.")
    parser.add_argument("--repo", default=str(Path(__file__).resolve().parent.parent))
    parser.add_argument("--max-lines", type=int, default=150)
    parser.add_argument("--expect-count", type=int)
    parser.add_argument("--max-bytes", type=int, default=10240)
    parser.add_argument("--skip-harnesses", action="store_true")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--home", default=str(Path.home()))
    parser.add_argument("--sync-links", action="store_true")
    parser.add_argument("--render-brain", action="store_true")
    parser.add_argument("--check-brain", type=Path)
    parser.add_argument("--render-opencode-policy", action="store_true")
    parser.add_argument("--check-opencode-policy", type=Path)
    parser.add_argument("--check-opencode-profiles", type=Path)
    parser.add_argument("--check-codex-config", type=Path)
    parser.add_argument("--check-workspace", type=Path, action="append", default=[])
    args = parser.parse_args(argv)

    repo_root = Path(args.repo).resolve()
    try:
        catalog = read_catalog(repo_root)
        paths = catalog_paths(repo_root, catalog)
        roots = [] if args.skip_harnesses else consumer_paths(catalog, Path(args.home))
        if args.render_brain:
            print(brain_catalog(repo_root, catalog), end="")
            return 0
        if args.render_opencode_policy:
            print(json.dumps(opencode_policy(repo_root, paths), indent=2))
            return 0
    except (OSError, ValueError, TypeError, KeyError, subprocess.CalledProcessError, yaml.YAMLError) as exc:
        print(f"FAIL: invalid catalog or consumer configuration: {exc}", file=sys.stderr)
        return 1
    skill_dirs = list(paths.values())
    skill_names = set(paths)

    present = set(repo_root.glob("skills/**/SKILL.md"))
    expected = {path / "SKILL.md" for path in skill_dirs}
    errors = [f"orphan entrypoint: {path}" for path in sorted(present - expected)]
    warnings = []
    if args.expect_count is not None and len(skill_names) != args.expect_count:
        errors.append(f"expected {args.expect_count} skills; found {len(skill_names)}")
    stats: dict[str, dict] = {}
    for sd in skill_dirs:
        s_errs, s_stat = validate_skill_dir(sd, repo_root, args.max_lines, args.max_bytes)
        errors.extend(s_errs)
        stats[sd.name] = s_stat

    errors.extend(validate_upstream(repo_root, skill_names))

    harness_summary: dict = {}
    if args.sync_links and not errors:
        try:
            sync_links(repo_root, roots, paths, set(catalog["merged"]))
        except (OSError, ValueError) as exc:
            errors.append(f"cannot sync harness links: {exc}")
    if not args.skip_harnesses:
        h_errs, harness_summary = validate_harnesses(roots, paths)
        errors.extend(h_errs)
    errors.extend(check_workspace_skills(args.check_workspace))
    if args.check_opencode_policy:
        try:
            managed = json.loads(args.check_opencode_policy.read_text(encoding="utf-8"))
            if managed != opencode_policy(repo_root, paths):
                errors.append("OpenCode managed skill policy diverges from the catalog")
            guard = args.check_opencode_policy.parent / "skill-origin"
            if any((guard / name).read_bytes() != (repo_root / "scripts/opencode/skill-origin" / name).read_bytes()
                   for name in ("index.js", "package.json")):
                errors.append("OpenCode skill origin guard diverges from the catalog")
        except (OSError, ValueError):
            errors.append("cannot read the OpenCode managed skill policy")
    if args.check_opencode_profiles:
        for profile, names in catalog["opencode_profiles"].items():
            try:
                text = (args.check_opencode_profiles / f"{profile}.md").read_text(encoding="utf-8")
                frontmatter, parse_error = extract_frontmatter(text)
                if parse_error or frontmatter is None:
                    raise ValueError("missing or invalid frontmatter")
                actual = {rule["resource"] for rule in frontmatter.get("permissions", [])
                          if rule.get("action") == "skill" and rule.get("effect") == "allow"}
                if actual != set(names):
                    errors.append(f"OpenCode skill allowlist divergence: {profile}")
            except (OSError, KeyError, ValueError):
                errors.append(f"cannot inspect OpenCode skill allowlist: {profile}")
    if args.check_codex_config:
        try:
            config = tomllib.loads(args.check_codex_config.read_text(encoding="utf-8"))
            if config.get("features", {}).get("remote_plugin") is not False:
                errors.append("Codex remote plugin discovery is not explicitly disabled")
            allowed = set(catalog.get("codex_local_plugins", []))
            active = {name for name, status in config.get("plugins", {}).items()
                      if status.get("enabled", True)}
            if active - allowed:
                errors.append("Codex has an enabled plugin outside the allowlist")
            remote_cache = args.check_codex_config.parent / "plugins/cache/openai-curated-remote"
            if (remote_cache / "superpowers").exists():
                errors.append("Removed Superpowers cache has reappeared")
            elif remote_cache.is_dir() and any(remote_cache.iterdir()):
                warnings.append("Managed client recreated remote cache; local discovery remains disabled")
        except (OSError, ValueError):
            errors.append("cannot inspect Codex plugin policy")
    if args.check_brain:
        try:
            if args.check_brain.read_text(encoding="utf-8") != brain_catalog(repo_root, catalog):
                errors.append("Brain catalog does not match this Git revision")
        except (OSError, subprocess.CalledProcessError, ValueError):
            errors.append("cannot read Brain catalog or verify Git source history")
        drift = subprocess.run(["git", "--no-optional-locks", "-C", str(repo_root),
                                "diff", "HEAD", "--quiet", "--", *CATALOG_SOURCE_PATHS],
                               check=False)
        if drift.returncode:
            errors.append("working catalog or skill files diverge from Git HEAD")

    report = {
        "repo": str(repo_root),
        "skill_count": len(skill_dirs),
        "error_count": len(errors),
        "errors": errors,
        "warnings": warnings,
        "harnesses": harness_summary,
        "skills": stats,
    }

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Skills checked: {len(skill_dirs)} | Errors: {len(errors)}")
        if harness_summary:
            print(f"Harnesses checked: {len(harness_summary)}")
        for warning in warnings:
            print(f"  WARN: {warning}")
        for e in errors:
            print(f"  FAIL: {e}")

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
