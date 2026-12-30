import importlib.util
import pathlib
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
    def test_repo_passes_strict_validation_without_host_env(self) -> None:
        rc = validate_skills.main(
            ["--expect-count", "48", "--skip-harnesses", "--budget", "--check-private-leaks"]
        )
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
            errs, _ = validate_skills.validate_skill_dir(sdir, root, 150, 10240)
            self.assertTrue(any("YAML parse error" in e for e in errs))

            (sdir / "SKILL.md").write_text(
                "---\nname: bad-skill\nname: dup\ndescription: ok\nlicense: MIT\n"
                "metadata:\n  author: a\n  version: 1.0.0\n  upstream: local\n"
                "  last_synced: '2026-12-30'\n  local_changes: x\n---\n# Bad\n",
                encoding="utf-8",
            )
            errs2, _ = validate_skills.validate_skill_dir(sdir, root, 150, 10240)
            self.assertTrue(any("duplicate key" in e for e in errs2))

    def test_description_budget_enforced(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            sdir = root / "verbose-skill"
            sdir.mkdir()
            long_desc = "word " * 40
            (sdir / "SKILL.md").write_text(
                f"---\nname: verbose-skill\ndescription: {long_desc}\nlicense: MIT\n"
                "metadata:\n  author: a\n  version: 1.0.0\n  upstream: local\n"
                "  last_synced: '2026-12-30'\n  local_changes: x\n---\n# Verbose\n",
                encoding="utf-8",
            )
            errs, _ = validate_skills.validate_skill_dir(sdir, root, 150, 10240, max_desc_bytes=160)
            self.assertTrue(any("description" in e and "budget <= 160" in e for e in errs))

    def test_private_leak_guard_catches_hardcoded_home_path(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            sdir = root / "skills" / "01-planning" / "demo"
            sdir.mkdir(parents=True)
            (sdir / "SKILL.md").write_text("Read /home/alice/secret.txt\n", encoding="utf-8")
            errs = validate_skills.check_private_leaks(root)
            self.assertTrue(any("/home/alice/" in e for e in errs))

    def test_private_leak_guard_supports_custom_deny_pattern(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            sdir = root / "skills" / "01-planning" / "demo"
            sdir.mkdir(parents=True)
            (sdir / "SKILL.md").write_text("Internal host acme-prod.internal\n", encoding="utf-8")
            errs = validate_skills.check_private_leaks(root, deny_patterns=[r"acme-prod\.internal"])
            self.assertTrue(any("acme-prod.internal" in e for e in errs))

    def test_token_accounting_populates_all_tiers(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            sdir = root / "skills" / "01-planning" / "sample"
            sdir.mkdir(parents=True)
            (sdir / "SKILL.md").write_text(
                "---\nname: sample\ndescription: Short description for testing token accounting.\n"
                "license: MIT\nmetadata:\n  author: a\n  version: 1.0.0\n  upstream: local\n"
                "  last_synced: '2026-12-30'\n  local_changes: test\n---\n# Sample\n\nBody text here.\n",
                encoding="utf-8",
            )
            errs, stat = validate_skills.validate_skill_dir(sdir, root, 150, 10240)
            self.assertEqual(errs, [])
            self.assertGreater(stat["index_xml_tokens"], stat["index_bullet_tokens"])
            self.assertGreaterEqual(stat["index_bullet_tokens"], stat["desc_tokens"])
            self.assertGreater(stat["body_tokens"], stat["index_xml_tokens"])
            summary = validate_skills.compute_budget_summary({"sample": stat})
            self.assertIn(summary["tokenizer"], {"o200k_base", "fallback-bytes-div-4"})
            self.assertEqual(summary["totals"]["index_bullet_tokens"], stat["index_bullet_tokens"])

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
                'def q(uid):\n    return f"SELECT * FROM users WHERE id = {uid}"\n\n'
                "try:\n    pass\nexcept Exception:\n    pass\n",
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
