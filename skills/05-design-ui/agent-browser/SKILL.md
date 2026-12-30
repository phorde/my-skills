---
name: agent-browser
description: Headless CLI browser automation for E2E checks, forms, screenshots, and extraction via CDP snapshots.
license: Apache-2.0
metadata:
  author: phorde
  version: 1.1.0
  upstream: UPSTREAM.json (3f43a2a)
  last_synced: '2026-12-30'
  local_changes: Bun-first install/run defaults and host-neutral interactive preview precedence.
allowed-tools: Bash(agent-browser:*), Bash(bunx agent-browser:*), Bash(npx agent-browser:*)
---

# agent-browser

Fast headless browser automation CLI for AI agents. Drives Chrome/Chromium via CDP using compact accessibility-tree snapshots and `@eN` element refs.

Install: `bun add -g agent-browser && agent-browser install` (or `npm i -g agent-browser && agent-browser install`).

> **Precedence:** If your agent host exposes an interactive shared browser preview tool, prefer it for collaborative user browsing; use `agent-browser` CLI for headless automation, CI/E2E scripts, or when interactive preview tools are absent.

## Start Here
This stub stays compact so versioned CLI docs never drift stale. Load the live guide matching the installed CLI before executing automation commands:
```bash
agent-browser skills get core             # workflows, patterns, troubleshooting
agent-browser skills get core --full      # full command reference and templates
```

## Specialized Workflows
```bash
agent-browser skills get electron          # desktop Electron apps
agent-browser skills get slack             # workspace automation
agent-browser skills get dogfood           # exploratory QA and bug hunts
agent-browser skills get derive-client     # capture HAR and derive an API client
agent-browser skills get vercel-sandbox    # isolated microVM execution
```
Run `agent-browser skills list` to inspect everything supported by your installed version.

## Core Strengths
- Native Rust CLI with Chrome/Chromium via CDP (no Playwright/Puppeteer wrapper overhead).
- Accessibility-tree snapshots with deterministic element refs (`@eN`) for low-token interaction.
- Persistent sessions, state storage, screenshots, and video recording.
- Works across Claude Code, Codex, OpenCode, Cursor, Gemini CLI, and headless CI.

## Observability Dashboard
The optional dashboard listens on port `4848` (or a forwarded proxy origin). Stay on the dashboard origin when inspecting session tabs, status, and streams so internal session ports stay unexposed.
