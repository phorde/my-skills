#!/usr/bin/env python3
"""Deterministic engineering and database gate (Mano Deyvin Ep1 & Ep2).

Read-only static analyzer for Python, TypeScript/JavaScript, and SQL/Prisma repos.
Checks for:
  1. Unparameterized SQL string formatting / interpolation (f-strings, template literals, concat, .format)
  2. SELECT * in code or SQL files
  3. Destructive DDL without expand-contract / lock guards (DROP TABLE/COLUMN, TRUNCATE, ALTER TYPE, unguarded CREATE INDEX)
  4. Empty catch / silent except error swallowing
  5. API route handlers missing boundary validation markers (zod/pydantic/valibot/schema parse)
  6. Foreign keys (SQL REFERENCES / Prisma @relation) without matching index hints
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

SKIP_DIRS = {
    ".git",
    ".next",
    ".vercel",
    ".turbo",
    ".venv",
    "venv",
    "node_modules",
    "dist",
    "build",
    "coverage",
    "test-results",
    "playwright-report",
    ".superpowers",
    "__pycache__",
}

CODE_EXTS = {".py", ".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs"}
SQL_EXTS = {".sql"}
PRISMA_EXTS = {".prisma"}

SQL_KEYWORDS = r"(?:SELECT\s+[^\"'`\n]+\s+FROM|INSERT\s+INTO\s+[A-Za-z_][A-Za-z0-9_.\"]*|UPDATE\s+[A-Za-z_][A-Za-z0-9_.\"]*\s+SET|DELETE\s+FROM\s+[A-Za-z_][A-Za-z0-9_.\"]*)\b"

UNPARAM_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    (
        "Python f-string SQL",
        re.compile(rf'f["\'][^"\']*\b{SQL_KEYWORDS}[^"\']*\{{\s*[^}}]+\}}', re.IGNORECASE),
    ),
    (
        "JS/TS template literal SQL",
        re.compile(rf'`[^`]*\b{SQL_KEYWORDS}[^`]*\$\{{[^}}]+\}}', re.IGNORECASE),
    ),
    (
        "SQL string concatenation or .format/%",
        re.compile(
            rf'["\']\s*\b{SQL_KEYWORDS}[^"\']*["\']\s*(?:\+|%\s*\(|\.\s*format\s*\()',
            re.IGNORECASE,
        ),
    ),
]

SELECT_STAR_RE = re.compile(
    r'\bSELECT\s+\*\s+FROM\b',
    re.IGNORECASE,
)

DESTRUCTIVE_DDL_RE = re.compile(
    r'\b(DROP\s+TABLE|DROP\s+COLUMN|TRUNCATE\b(?:\s+TABLE)?|ALTER\s+TABLE\s+\S+\s+ALTER\s+COLUMN\s+\S+\s+TYPE)\b',
    re.IGNORECASE,
)

CREATE_INDEX_RE = re.compile(
    r'\bCREATE\s+(?:UNIQUE\s+)?INDEX\b(?!\s+CONCURRENTLY\b)',
    re.IGNORECASE,
)

EMPTY_JS_CATCH_RE = re.compile(
    r'\bcatch\s*(?:\([^)]*\))?\s*\{\s*(?://[^\n]*)?\s*\}',
    re.MULTILINE,
)

EMPTY_PY_EXCEPT_RE = re.compile(
    r'^[ \t]*except(?:\s+[^:\n]+)?:\s*\n[ \t]*(?:pass|\.\.\.)\s*(?:#.*)?$',
    re.MULTILINE,
)

VALIDATION_MARKERS_RE = re.compile(
    r'(?:\b(?:safeParse|parseAsync|parse)\s*\(|\b(?:zod|z\.|valibot|yup|joi|ajv|pydantic|BaseModel|Field\(|validate|Schema)\b)'
)

PRISMA_MODEL_RE = re.compile(r'model\s+(\w+)\s*\{(.*?)\}', re.DOTALL)
PRISMA_REL_FIELD_RE = re.compile(r'@relation\([^)]*fields:\s*\[([^\]]+)\]')
PRISMA_INDEX_RE = re.compile(r'@@(?:index|unique)\(\[([^\]]+)\]')

SQL_TABLE_RE = re.compile(
    r'CREATE\s+TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?["`]?(\w+)["`]?\s*\((.*?)\);',
    re.IGNORECASE | re.DOTALL,
)
SQL_FK_COL_RE = re.compile(
    r'(?:^|,)\s*["`]?(\w+)["`]?\s+[^,);\n]*\bREFERENCES\b',
    re.IGNORECASE | re.MULTILINE,
)
SQL_FK_CONSTRAINT_RE = re.compile(
    r'FOREIGN\s+KEY\s*\(\s*["`]?(\w+)["`]?\s*\)\s*REFERENCES',
    re.IGNORECASE,
)
SQL_CREATE_IDX_COLS_RE = re.compile(
    r'CREATE\s+(?:UNIQUE\s+)?INDEX\s+(?:CONCURRENTLY\s+)?(?:IF\s+NOT\s+EXISTS\s+)?["`]?\w+["`]?\s+ON\s+["`]?(\w+)["`]?\s*\(([^)]+)\)',
    re.IGNORECASE,
)


@dataclass
class Finding:
    rule: str
    severity: str  # "error" | "warning" | "info"
    file: str
    line: int
    message: str


def iter_repo_files(root: Path) -> Iterable[Path]:
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for name in sorted(filenames):
            p = Path(dirpath) / name
            if p.suffix.lower() in (CODE_EXTS | SQL_EXTS | PRISMA_EXTS):
                yield p


def is_test_file(rel: str) -> bool:
    low = rel.lower()
    return (
        "/tests/" in low
        or "/test/" in low
        or "/e2e/" in low
        or low.startswith("tests/")
        or low.startswith("e2e/")
        or ".test." in low
        or ".spec." in low
        or low.endswith("_test.py")
        or Path(low).name.startswith("test_")
    )


TAGGED_SQL_PREFIX_RE = re.compile(
    r'(?:Prisma\.sql|\$queryRaw(?:<[^\n`]+>)?|\$executeRaw(?:<[^\n`]+>)?|\bsql)\s*$'
)


def line_at(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def scan_file(root: Path, path: Path) -> list[Finding]:
    findings: list[Finding] = []
    rel = str(path.relative_to(root))
    ext = path.suffix.lower()
    test_flag = is_test_file(rel)

    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return findings

    # 1. Unparameterized SQL string formatting
    if ext in CODE_EXTS and not test_flag:
        for label, pat in UNPARAM_PATTERNS:
            for m in pat.finditer(text):
                prefix = text[max(0, m.start() - 32) : m.start()]
                if label == "JS/TS template literal SQL" and TAGGED_SQL_PREFIX_RE.search(prefix):
                    continue
                sev = "warning" if label == "JS/TS template literal SQL" else "error"
                findings.append(
                    Finding(
                        rule="sql-unparameterized",
                        severity=sev,
                        file=rel,
                        line=line_at(text, m.start()),
                        message=f"{label} detected; verify bound parameters instead of string interpolation.",
                    )
                )

    # 2. SELECT * in code or SQL (ignore COUNT(*))
    if ext in (CODE_EXTS | SQL_EXTS) and not test_flag:
        for m in SELECT_STAR_RE.finditer(text):
            findings.append(
                Finding(
                    rule="sql-select-star",
                    severity="warning",
                    file=rel,
                    line=line_at(text, m.start()),
                    message="SELECT * detected; project explicit columns to avoid schema coupling and payload bloat.",
                )
            )

    # 3. Destructive DDL / unguarded index creation in SQL or migrations
    if ext in SQL_EXTS or "migrations/" in rel.lower():
        for m in DESTRUCTIVE_DDL_RE.finditer(text):
            snippet = text[max(0, m.start() - 120) : m.end() + 120].lower()
            if "expand-contract" in snippet or "safe-drop" in snippet:
                continue
            findings.append(
                Finding(
                    rule="ddl-destructive-guard",
                    severity="warning",
                    file=rel,
                    line=line_at(text, m.start()),
                    message=f"Destructive DDL '{m.group(1)}' without expand-contract guard note.",
                )
            )
        if ext in SQL_EXTS and "sqlite" not in text.lower() and "prisma" not in rel.lower():
            for m in CREATE_INDEX_RE.finditer(text):
                findings.append(
                    Finding(
                        rule="ddl-index-concurrently",
                        severity="info",
                        file=rel,
                        line=line_at(text, m.start()),
                        message="CREATE INDEX without CONCURRENTLY (note: Postgres locks writes; SQLite/Prisma migrations may wrap in txn).",
                    )
                )

    # 4. Empty catch / except: pass error swallowing
    if ext in CODE_EXTS and not test_flag:
        for m in EMPTY_JS_CATCH_RE.finditer(text):
            findings.append(
                Finding(
                    rule="empty-error-swallow",
                    severity="warning",
                    file=rel,
                    line=line_at(text, m.start()),
                    message="Empty catch {} block swallows errors silently; log or rethrow explicitly.",
                )
            )
        if ext == ".py":
            for m in EMPTY_PY_EXCEPT_RE.finditer(text):
                findings.append(
                    Finding(
                        rule="empty-error-swallow",
                        severity="warning",
                        file=rel,
                        line=line_at(text, m.start()),
                        message="Silent except: pass/... block; handle or preserve error context.",
                    )
                )

    # 5. Missing boundary validation marker on API route handlers
    is_api_route = (
        ("src/app/api/" in rel or "/routes/" in rel or rel.endswith("route.ts") or rel.endswith("route.js"))
        and not test_flag
        and ext in {".ts", ".js", ".py"}
    )
    if is_api_route:
        has_mutation_or_input = bool(
            re.search(r'\b(POST|PUT|PATCH|DELETE|req\.json|request\.json|await\s+req\.text|formData)\b', text)
        )
        if has_mutation_or_input and not VALIDATION_MARKERS_RE.search(text):
            findings.append(
                Finding(
                    rule="boundary-validation-missing",
                    severity="warning",
                    file=rel,
                    line=1,
                    message="API mutation/payload handler lacks explicit schema validation marker (zod/pydantic/Schema).",
                )
            )

    # 6. FK index hints in Prisma schemas and SQL DDL
    if ext in PRISMA_EXTS:
        for m in PRISMA_MODEL_RE.finditer(text):
            model_name, body = m.group(1), m.group(2)
            indexed_first_cols: set[str] = set()
            for idx_m in PRISMA_INDEX_RE.finditer(body):
                cols = [c.strip().split("(")[0] for c in idx_m.group(1).split(",") if c.strip()]
                if cols:
                    indexed_first_cols.add(cols[0])
            for uniq_m in re.finditer(r'^\s*(\w+)\s+\S+.*@(?:unique|id)\b', body, re.MULTILINE):
                indexed_first_cols.add(uniq_m.group(1))
            for pk_m in re.finditer(r'@@id\(\[([^\]]+)\]\)', body):
                cols = [c.strip().split("(")[0] for c in pk_m.group(1).split(",") if c.strip()]
                if cols:
                    indexed_first_cols.add(cols[0])
            for rel_m in PRISMA_REL_FIELD_RE.finditer(body):
                fk_cols = [c.strip() for c in rel_m.group(1).split(",") if c.strip()]
                if fk_cols and fk_cols[0] not in indexed_first_cols:
                    findings.append(
                        Finding(
                            rule="fk-missing-index",
                            severity="info",
                            file=rel,
                            line=line_at(text, m.start() + rel_m.start()),
                            message=f"Prisma model '{model_name}' FK field '{fk_cols[0]}' has no leading @@index/@@unique.",
                        )
                    )

    if ext in SQL_EXTS:
        indexed_by_table: dict[str, set[str]] = {}
        for idx_m in SQL_CREATE_IDX_COLS_RE.finditer(text):
            tbl = idx_m.group(1).lower()
            first_col = idx_m.group(2).split(",")[0].strip().strip('"` ').split()[0].lower()
            indexed_by_table.setdefault(tbl, set()).add(first_col)
        for tbl_m in SQL_TABLE_RE.finditer(text):
            tbl = tbl_m.group(1).lower()
            body = tbl_m.group(2)
            fk_cols: list[tuple[str, int]] = []
            for cm in SQL_FK_COL_RE.finditer(body):
                fk_cols.append((cm.group(1), line_at(text, tbl_m.start(2) + cm.start())))
            for fm in SQL_FK_CONSTRAINT_RE.finditer(body):
                fk_cols.append((fm.group(1), line_at(text, tbl_m.start(2) + fm.start())))
            seen = indexed_by_table.get(tbl, set())
            for col, ln in fk_cols:
                if col.lower() not in seen:
                    findings.append(
                        Finding(
                            rule="fk-missing-index",
                            severity="info",
                            file=rel,
                            line=ln,
                            message=f"SQL table '{tbl}' FK column '{col}' lacks a local CREATE INDEX hint in this file.",
                        )
                    )

    return findings


def analyze_repo(root: Path) -> dict:
    root = root.resolve()
    if not root.is_dir():
        raise FileNotFoundError(f"Repository directory does not exist: {root}")
    files = list(iter_repo_files(root))
    all_findings: list[Finding] = []
    for f in files:
        all_findings.extend(scan_file(root, f))

    counts = {"error": 0, "warning": 0, "info": 0}
    by_rule: dict[str, int] = {}
    for item in all_findings:
        counts[item.severity] = counts.get(item.severity, 0) + 1
        by_rule[item.rule] = by_rule.get(item.rule, 0) + 1

    return {
        "repo": str(root),
        "files_scanned": len(files),
        "counts": counts,
        "by_rule": by_rule,
        "findings": [asdict(f) for f in all_findings],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Static engineering & DB hygiene gate.")
    parser.add_argument("paths", nargs="+", help="Repository directories to scan (read-only).")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    parser.add_argument("--fail-on-error", action="store_true", help="Exit 1 if any error-severity finding occurs.")
    args = parser.parse_args(argv)

    reports = [analyze_repo(Path(p)) for p in args.paths]
    if args.json:
        print(json.dumps(reports, indent=2))
    else:
        for rep in reports:
            print(f"=== {rep['repo']} ({rep['files_scanned']} files) ===")
            print(f"Counts: {rep['counts']} | By rule: {rep['by_rule']}")
            for f in rep["findings"]:
                print(f"  [{f['severity'].upper()}] {f['file']}:{f['line']} ({f['rule']}) {f['message']}")

    if args.fail_on_error and any(r["counts"]["error"] > 0 for r in reports):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
