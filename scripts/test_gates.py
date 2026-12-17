import importlib.util
import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent


def load_module(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS_DIR / filename)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


validate_skills = load_module("validate_skills", "validate-skills.py")
eng_gate = load_module("engineering_db_gate", "engineering-db-gate.py")


class ValidateSkillsTests(unittest.TestCase):
    def test_brain_catalog_tracks_source_changes_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)

            def commit(path: str, text: str) -> None:
                (root / path).write_text(text, encoding="utf-8")
                subprocess.run(["git", "add", path], cwd=root, check=True)
                subprocess.run([
                    "git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                    "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null",
                    "commit", "-qm", path,
                ], cwd=root, check=True)

            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            catalog = {"domains": {}, "opencode_profiles": {}}
            commit("catalog.yaml", "domains: {}\n")
            baseline = validate_skills.brain_catalog(root, catalog)
            commit("README.md", "Tooling update\n")
            self.assertEqual(validate_skills.brain_catalog(root, catalog), baseline)
            commit("catalog.yaml", "domains: {}\n# Revision\n")
            self.assertNotEqual(validate_skills.brain_catalog(root, catalog), baseline)

            with tempfile.TemporaryDirectory() as clone:
                subprocess.run(["git", "clone", "-q", "--depth=1", root.as_uri(), clone], check=True)
                with self.assertRaisesRegex(ValueError, "requires complete Git history"):
                    validate_skills.brain_catalog(pathlib.Path(clone), catalog)

    def test_repo_passes_strict_validation_without_host_env(self) -> None:
        rc = validate_skills.main(["--skip-harnesses"])
        self.assertEqual(rc, 0)

    def test_broken_yaml_and_duplicate_keys_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            sdir = root / "bad-skill"
            sdir.mkdir()
            (sdir / "SKILL.md").write_text(
                "---\nname: bad-skill\ndescription: fails: here\n---\n# Bad\n",
                encoding="utf-8",
            )
            errs, _ = validate_skills.validate_skill_dir(sdir, root, 220, 10240)
            self.assertTrue(any("YAML parse error" in e for e in errs))

            (sdir / "SKILL.md").write_text(
                "---\nname: bad-skill\nname: dup\ndescription: ok\nlicense: MIT\nmetadata:\n  author: a\n  version: 1.0.0\n  upstream: local\n  last_synced: '2026-11-29'\n  local_changes: x\n---\n# Bad\n",
                encoding="utf-8",
            )
            errs2, _ = validate_skills.validate_skill_dir(sdir, root, 220, 10240)
            self.assertTrue(any("duplicate key" in e for e in errs2))

    def test_harness_rejects_swapped_symlink_target(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            repo = root / "skills"
            harness = root / "harness"
            (repo / "alpha").mkdir(parents=True)
            (repo / "beta").mkdir(parents=True)
            harness.mkdir()
            (harness / "alpha").symlink_to(repo / "beta")
            (harness / "beta").symlink_to(repo / "beta")
            errs, _ = validate_skills.validate_harnesses(
                [(harness, "curated")], {"alpha": repo / "alpha", "beta": repo / "beta"}
            )
            self.assertTrue(any("invalid or dangling symlink alpha" in e for e in errs))


    def test_reports_unknown_skill_even_without_a_symlink(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "foreign").mkdir()
            errors, _ = validate_skills.validate_harnesses([(root, "native-only")], {})
            self.assertTrue(any("unexpected skill entry foreign" in error for error in errors))


class EngineeringDbGateTests(unittest.TestCase):
    def test_detects_real_defects_and_ignores_prisma_tagged_sql(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "app.py").write_text(
                'def q(uid):\n    return f"SELECT * FROM users WHERE id = {uid}"\n\ntry:\n    pass\nexcept Exception:\n    pass\n',
                encoding="utf-8",
            )
            (root / "safe.ts").write_text(
                'const r = await tx.$queryRaw<Array<{ id: string }>>`SELECT "id" FROM "T" WHERE "x" = ${x}`;\n',
                encoding="utf-8",
            )
            (root / "mig.sql").write_text(
                "TRUNCATE old_users;\nCREATE TABLE items (id INT PRIMARY KEY, user_id INT REFERENCES users(id));\n",
                encoding="utf-8",
            )
            report = eng_gate.analyze_repo(root)
            rules = {f["rule"] for f in report["findings"]}
            self.assertIn("sql-unparameterized", rules)
            self.assertIn("sql-select-star", rules)
            self.assertIn("empty-error-swallow", rules)
            self.assertIn("ddl-destructive-guard", rules)
            self.assertIn("fk-missing-index", rules)
            self.assertFalse(any(f["file"] == "safe.ts" for f in report["findings"]))

    def test_missing_repo_raises(self) -> None:
        with self.assertRaises(FileNotFoundError):
            eng_gate.analyze_repo(pathlib.Path("/tmp/definitely-missing-repo-xyz"))


if __name__ == "__main__":
    unittest.main()
