---
name: script-first-ops
description: Replace repeated LLM work with zero-token Python, SQLite, shell, or Typst pipelines plus deterministic verification.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Public vendor-agnostic generalization of deterministic zero-token pipeline discipline.
---

# Script-First Deterministic Ops

Whenever a task repeats more than twice, parses structured data, verifies claims, or formats documents, replace LLM tokens with a small, testable script. Use models only where semantic judgment is genuinely required.

## 1. Decision Split (Script vs Model)
| Task | Owner | Tool Pattern |
|---|---|---|
| Schema validation, frontmatter lint, budget math | Script (`$0`) | Python `uv` (PEP 723) / stdlib |
| Search, aggregation, deduplication, state tracking | Script (`$0`) | SQLite (WAL + FTS5) / `jq` / `rg` |
| PDFs, reports, charts, diagrams | Script (`$0`) | Typst, SVG, Mermaid, Pillow |
| Verifying `file:line` citations & links | Script (`$0`) | AST / regex / path-existence checker |
| Ambiguous triage or prose synthesis | Bounded model | Smallest qualified tier ([model-tiering](../model-tiering/SKILL.md)) |

## 2. Pipeline Design Rules
1. **Single-file portability:** prefer PEP 723 inline dependencies (`# /// script`) runnable via `uv run script.py` or zero-dependency Python stdlib / `bun`.
2. **Idempotent & atomic:** hash inputs before recomputing, write outputs via `temp + fsync + replace`, and return deterministic exit codes (`0` pass, nonzero fail).
3. **Verify before human/LLM review:** run deterministic checks on generated boards, specs, or PR claims first so reviewers spend tokens on judgment, not typos or dead links.
4. **Fail loudly on malformed input:** validate boundaries cleanly; never swallow exceptions or silently emit partial artifacts.
5. **Local triage bounds:** when invoking a local LLM for high-volume sorting, enforce strict JSON schemas, short timeouts, and deterministic fallbacks ([semantic-routing](../../03-agent-engineering/semantic-routing/SKILL.md)).

## 3. Anti-Patterns
- Asking an LLM to count lines, check YAML syntax, sum tables, or hand-write raw HTML/LaTeX PDFs.
- Copying fragile multi-step shell commands out of prose on every run instead of checking in a 60-line script with 2 unit tests.
- Letting probabilistic model output directly mutate production state without a deterministic validator gate in between.

## Cross-Links
- [context-budget](../context-budget/SKILL.md) for caching deterministic outputs.
- [model-evals](../../03-agent-engineering/model-evals/SKILL.md) for measuring script-vs-model trade-offs.
- [delivery-gate](../../07-security-quality/delivery-gate/SKILL.md) for wiring scripts into CI gates.
