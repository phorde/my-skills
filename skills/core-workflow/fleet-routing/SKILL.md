---
name: fleet-routing
description: Route tasks across Marvin's AI fleet using live quota-state.json, deterministic-first pipelines, local Ollama triage, and lightweight off-peak workers while keeping the parent orchestrator lean.
license: MIT
metadata:
  version: 1.0.0
  upstream: Local
  last_synced: '2026-12-08'
  local_changes: Multi-provider quota-aware routing and lightweight delegation policy for Marvin.
---

# Marvin Fleet Routing

Maximize work per quota unit without sacrificing execution accuracy or prompt-cache efficiency.

## 1. Read Live Quota State First

Before dispatching a batch of `delegate_task` calls, read `/home/ubuntu/.local/state/marvin-watchdog/quota-state.json` (or run `/home/ubuntu/scripts/marvin-t3-quota-watchdog.py --status` if missing/stale):
- Before each long batch in an existing Gemini coordinator thread, check both quota windows. At 25% remaining or less in either window, save the checkpoint and use the recommended healthy alternative for the next batch when the session permits a handoff. Project default rotation applies to new threads. The watchdog recovers existing runs after a quota stop, and T3 may already have shown the provider error by then.
- Use `recommended_workers` directly for `explorer`, `implementer`, `reviewer`, `designer`, and `local_triage`.
- Respect `brt_windows`:
  - **`zai_offpeak`** (`07:00–03:00 BRT` weekdays + all weekend): `0.5x` Z.AI credit burn (double effective quota). Avoid heavy Z.AI `glm-5.4` batches in the `03:00–07:00 BRT` weekday peak (`1x`).
  - **`deepseek_peak`** (`22:00–01:00` and `03:00–07:00 BRT` weekdays): DeepSeek costs `2x` on OpenCode Go; prefer `zai-coding-plan/glm-5.4` or `glm-5.3-flash` when `zai_offpeak` and `zai-coding-plan` is `GREEN`.

## 2. Deterministic & Local-First Gate

Never spend cloud frontier tokens on deterministic work:
1. **Deterministic first (`0` tokens):** use Python, Bun, `rg`, `fd`, `jq`, read-only SQLite, linters, and existing validators for counting, filtering, formatting, diffs, schema checks, and rendering.
2. **Local Ollama second (`0` cloud tokens, `127.0.0.1:11434`):** use `qwen2.5:3b` or `bonsai-2:4b` strictly for short classification, tagging, triage, and short summaries (`<4k` context). Never delegate multi-file coding or complex debugging to CPU Ollama.

## 3. Task-to-Pool Routing Matrix

| Role | Primary Route | Fallback Route | Guardrail |
|---|---|---|---|
| **Parent orchestrator ("Auto")** | `antigravity/gemini-pro-orchestrator-neon` | `antigravity/claude-sonnet-5-5` → `codex/gpt-6.2-sol` (`low`) | Plan, dispatch, verify, integrate only. Checkpoint before `200k` tokens or ~20 turns. |
| **Repo discovery / simple bounded edits** | `opencode` `zai-coding-plan/glm-5.3-flash` | `opencode-go/deepseek-v4.1-flash` | Exploits underused paid annual Z.AI Lite (`0.5x` off-peak). |
| **Bulk implementation & build/test loops** | `opencode` `opencode-go/deepseek-v4.1-flash` | `zai-coding-plan/glm-5.4` | Use `isolation: "worktree"`; max **`2` concurrent workers** per provider. |
| **Goldfish review (asymmetric)** | `opencode` `zai-coding-plan/glm-5.4` (off-peak) | `opencode-go/qwen4-max` → `codex/gpt-6.2-sol` (`low`) | Review model family must differ from implementer; require `file:line` evidence + exit codes. |
| **UI / visual audit** | `antigravity/gemini-4-neon` | `opencode-go/gemini-4-argon` | One instance at a time; check T3 `preview_*` before headless browser tools. |
| **Critical architecture / tight contract** | `codex/gpt-6.2-sol` (`low`/`medium`) | `antigravity/claude-sonnet-5-5` | Keep Codex VPS below `15–25M` tokens/day (shared with `laptop-nitro`). |
| **Emergency failover** | `acpRegistry_copilot` | — | Preserved for full saturation of primary pools. |

## 4. Cache & Context Hygiene Invariants

- **Sticky routing per phase:** never rotate provider, model, or Codex `reasoningEffort` mid-session; prefix instability breaks `95–98%` prompt cache hits (`10x–20x` cost spike).
- **Avoid low-cap Go traps:** do not run long loops on OpenCode Go `$15` allowance models (`gpt-6-luna`, `claude-haiku-5-5`, `kimi-k3.1-pro`); hitting `20%` in `5h` blocks the entire Go pool.
- **Isolate via Blackboard:** put brief and outputs in `.marvin/board/<task-slug>/`; return only concise diff summaries and verified test exit codes to the parent thread.
- **No polling loops:** avoid `sleep`, `task_status` polling, or repeated single-command `exec` chatter; batch read-only inspections and rely on reactive wakeups.
