---
name: mcp-builder
description: Build, extend, evaluate, and secure MCP servers (tools, resources, prompts) in TypeScript v2 or Python.
license: Apache-2.0
metadata:
  author: phorde
  version: 1.1.0
  upstream: UPSTREAM.json (e4bb5d9)
  last_synced: '2026-12-30'
  local_changes: Bun-first commands, removed legacy v1 node guide, linked agent security audit checks.
---

# MCP Server Development

## 1. Design & Research
- Balance API coverage with focused, high-leverage workflow tools; prefix actions consistently (e.g. `issues_create`, `issues_list`).
- Keep tool descriptions tight and paginate/filter responses so servers never flood agent context windows ([context-budget](../../02-token-economy/context-budget/SKILL.md)).
- Fetch spec docs from `https://modelcontextprotocol.io/sitemap.xml` (pages support `.md` suffix).
- Transport: **Streamable HTTP** (stateless JSON preferred) for remote services; **`stdio`** for local tools.
- Read [MCP Best Practices](./references/mcp_best_practices.md).

**SDK Choice:**
- **TypeScript (recommended):** use **v2** (`@modelcontextprotocol/server`) for new servers. Keep v1 (`@modelcontextprotocol/sdk`) only when an existing `package.json` depends on it (note `@modelcontextprotocol/codemod@latest v1-to-v2 .` migrates). Never mix v1/v2. Guide: [TypeScript Guide v2](./references/node_mcp_server_v2.md).
- **Python:** [Python Guide](./references/python_mcp_server.md) and `https://raw.githubusercontent.com/modelcontextprotocol/python-sdk/main/README.md`.

## 2. Implement & Harden
- Build strictly typed, schema-validated tools with actionable errors, pagination, and accurate annotations (`readOnlyHint`, `destructiveHint`, `idempotentHint`).
- Keep secrets in env/secret stores—never hardcoded in tool configs or returned in error payloads ([security-audit](../../07-security-quality/security-audit/SKILL.md)).
- Follow [implementation checklist](references/implementation.md).

## 3. Verify & Inspect
- Verify DRY code, uniform error handling, strict types, and crisp tool descriptions.
- TS: `bun run build`, v2 self-check ([v2 guide](./references/node_mcp_server_v2.md#verify-your-server)), `bunx @modelcontextprotocol/inspector`.
- Python: `python3 -m py_compile server.py` + MCP Inspector.

## 4. Evaluate
Follow [Evaluation Guide](./references/evaluation.md) and [evaluation checklist](references/evaluation-checklist.md) to verify 10 independent tasks.
