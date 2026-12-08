---
name: deterministic-pipelines
description: Zero-cloud-token deterministic pipelines using Python/SQLite, Typst PDF compilation, file:line evidence verification, and bounded local Ollama triage. Use whenever transforming data, auditing evidence, or compiling documents where LLMs should not waste tokens or hallucinate formatting.
license: MIT
metadata:
  version: 1.0.0
  upstream: Local
  last_synced: '2026-12-08'
  local_changes: Initial Marvin deterministic-pipelines workflow for SQLite/Python/Typst/Ollama pipelines.
---

# Deterministic Pipelines First

Never pay LLM tokens (or risk LLM formatting drift) for work that code can do deterministically. Reserve cloud reasoning for architecture, ambiguous synthesis, and complex code.

## Core Rule: Compute vs Reason

1. **Extract & filter deterministically (`$0`):** Use Python, `sqlite3` (`mode=ro&immutable=0`, `PRAGMA query_only = ON`), `jq`, or `rg` to extract facts, counts, timestamps, diffs, and candidates first.
2. **Validate before reviewing (`$0`):** Run `python3 /home/ubuntu/scripts/marvin-verify-evidence.py` on generated specs, boards, or reports before handing off to a Goldfish reviewer.
3. **Compile documents deterministically (`$0`):** Convert Markdown or JSON to clean A4 PDFs using `/home/ubuntu/scripts/marvin-md-to-pdf.py` + `/home/ubuntu/.local/bin/typst` instead of brittle HTML/browser print hacks.
4. **Judge semantically only when bounded (`$0` local):** Send only short, redacted, untrusted-fenced excerpts (`<= 3500` chars) to local Ollama (`http://127.0.0.1:11434`, `qwen2.5:3b`, `format: "json"`, `temperature: 0.0`). Fall back deterministically on timeout.

## Standard Marvin Tools

- **Markdown/JSON -> PDF:**
  ```bash
  python3 /home/ubuntu/scripts/marvin-md-to-pdf.py <input.md|input.json> -o <out.pdf>
  ```
- **Evidence & secret/PHI verification:**
  ```bash
  python3 /home/ubuntu/scripts/marvin-verify-evidence.py <report.md> --repo-root <dir>
  python3 /home/ubuntu/scripts/marvin-verify-evidence.py --board-dir <dir> --repo-root <dir>
  ```
- **Nightly / periodic background jobs:** Follow strict lockfiles (`flock`), atomic writes (`mkstemp` + `os.replace`), read-only DB URIs, secret/PHI redaction before any Ollama call, and bounded run limits.

## Anti-Patterns (Never Do)

- Never pipe raw multi-megabyte logs, SQLite dumps, or full chat transcripts directly to cloud models.
- Never let an LLM emit PDFs or LaTeX manually when `/home/ubuntu/scripts/marvin-md-to-pdf.py` can compile validated Markdown/JSON via Typst.
- Never allow a reviewer to trust unverified `file:line` claims without passing `marvin-verify-evidence.py` first.
- Never mark failed/timed-out Ollama batches as processed in state watermarks.
