<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg" />
  <img alt="my-skills — 48 Surgical Agent Skills across 8 lifecycle domains" src="assets/hero-light.svg" width="100%" />
</picture>

<br />

<p>
  <strong>🇺🇸 English</strong> ·
  <a href="README.pt-BR.md">🇧🇷 Português (Brasil)</a> ·
  <a href="README.zh-CN.md">🇨🇳 简体中文</a>
</p>

<h3>The opinionated, CI-validated skill suite for engineers who want less rework, lower token bills, and software that actually ships.</h3>

<p>
  <a href="https://github.com/phorde/my-skills/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/phorde/my-skills/ci.yml?branch=main&style=flat-square&label=CI&color=10B981" alt="CI Status" /></a>
  <a href="https://github.com/phorde/my-skills/stargazers"><img src="https://img.shields.io/github/stars/phorde/my-skills?style=flat-square&color=F59E0B" alt="GitHub Stars" /></a>
  <img src="https://img.shields.io/badge/skills-48-0284C7?style=flat-square" alt="48 Skills" />
  <img src="https://img.shields.io/badge/domains-8_lifecycle_stages-7C3AED?style=flat-square" alt="8 Domains" />
  <img src="https://img.shields.io/badge/fixed_cost-~1%2C337_tok%2Fturn-D97706?style=flat-square" alt="~1,337 tokens per turn" />
  <img src="https://img.shields.io/badge/size_cap-%E2%89%A4150L_%2F_skill-059669?style=flat-square" alt="<=150 lines per skill" />
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/spec-Agent_Skills-0F172A?style=flat-square" alt="Agent Skills Spec" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-334155?style=flat-square" alt="MIT License" /></a>
</p>

</div>

---

## Install in 10 Seconds

```bash
bunx skills add phorde/my-skills
```

> Using npm? `npx skills add phorde/my-skills` works identically. Full plugin and profile setup for Claude Code, Codex, Gemini CLI, and OpenCode is in [Quick Start](#quick-start-30-seconds).

| Less Rework | Proven Token-Diet | Drop-In Everywhere |
| :--- | :--- | :--- |
| Every skill fixes a **real failure mode**—hidden blast radius, over-engineering, flaky tests, AI-slop UI, or unverified claims. | All 48 descriptions together cost **5,281 B (~1,337 tokens/turn)**—enforced automatically in CI on every commit. | Pure Markdown following the Agent Skills spec. Zero lock-in; works across Claude Code, Codex, OpenCode, Cursor, and Gemini CLI. |

> **Find this useful?** If a single skill here saves you a painful refactor or cuts your weekly token burn, **[star the repository](https://github.com/phorde/my-skills)** so other engineers can discover it too.

<br />

<div align="center">
  <img src="assets/demo.gif" alt="Live terminal run validating 48 skills, exact token budget, leak guard, and unit tests" width="900" />
</div>

---

## Contents

- [Choose Your Bundle](#choose-your-bundle)
- [Why These Skills Exist](#why-these-skills-exist)
- [Surgical Catalog vs. Mega-Packs](#surgical-catalog-vs-mega-packs)
- [Lifecycle Architecture](#lifecycle-architecture)
- [Full Catalog & Usage Examples (48 Skills)](#full-catalog--usage-examples-48-skills)
- [Quick Start (30 Seconds)](#quick-start-30-seconds)
- [Deliberately NOT in This Repo](#deliberately-not-in-this-repo)
- [Adapting This Suite to Your Workflow](#adapting-this-suite-to-your-workflow)
- [Contributing & Attribution](#contributing--attribution)

---

## Choose Your Bundle

You do **not** have to use every skill on day one. Grab the slice that fits your role:

| Persona | Recommended Core Set | Primary Payoff |
| :--- | :--- | :--- |
| **Solo Full-Stack / Indie Builder** | `spec-tdd`, `minimal-change`, `interface-craft`, `api-design`, `db-design`, `delivery-gate`, `launch-pricing` | Ship fast without rewriting AI spaghetti twice |
| **AI & Agent Engineer** | `context-budget`, `terse-output`, `model-tiering`, `instruction-craft`, `model-evals`, `semantic-routing`, `workflow-retro` | Cut quota burn and measure prompt/model changes honestly |
| **Backend / Platform / DevOps** | `blast-radius`, `db-migrate`, `pg-tuning`, `container-hardening`, `ci-pipelines`, `gitops-deploy`, `service-telemetry`, `release-lifecycle` | Zero-downtime changes, immutable deploys, fast rollbacks |
| **Security / Regulated / HealthTech** | `security-audit`, `pr-audit`, `supply-chain-audit`, `clinical-data-guard`, `source-verification`, `adversarial-review` | Fail-closed boundaries, zero PHI/PII leakage, real evidence |
| **OSS Maintainer / Technical Writer** | `issue-triage`, `decision-records`, `repo-storytelling`, `natural-prose`, `technical-clarity`, `obsidian-notes`, `obsidian-bases` | Docs, ADRs, and READMEs engineers actually trust and read |

---

## Why These Skills Exist

Most coding-agent disasters come from the same **six predictable failure modes**—not weak models:

| # | Failure Mode | What Usually Goes Wrong | The Fix in This Suite |
| :-: | :--- | :--- | :--- |
| **1** | **Wrong thing built fast** | Vague prompts skip domain terms, blast radius, and edge cases—you discover breakage only after review. | [`spec-tdd`](skills/01-planning/spec-tdd/SKILL.md) · [`blast-radius`](skills/01-planning/blast-radius/SKILL.md) · [`decision-records`](skills/01-planning/decision-records/SKILL.md) |
| **2** | **Context rot & quota burn** | Agents re-read entire repos, preload 80 tools, break prompt caches, and reply with chatty walls of filler. | [`context-budget`](skills/02-token-economy/context-budget/SKILL.md) · [`terse-output`](skills/02-token-economy/terse-output/SKILL.md) · [`model-tiering`](skills/02-token-economy/model-tiering/SKILL.md) · [`script-first-ops`](skills/02-token-economy/script-first-ops/SKILL.md) |
| **3** | **Rework & over-engineering** | Speculative abstractions, leaky wrappers, and retry loops piling patches on top of symptoms. | [`minimal-change`](skills/04-implementation/minimal-change/SKILL.md) · [`root-cause-debug`](skills/04-implementation/root-cause-debug/SKILL.md) · [`safe-refactoring`](skills/04-implementation/safe-refactoring/SKILL.md) |
| **4** | **Blind "looks good to me"** | The same model session reviews its own assumptions, skips negative tests, and calls unverified code done. | [`adversarial-review`](skills/03-agent-engineering/adversarial-review/SKILL.md) · [`test-harness`](skills/04-implementation/test-harness/SKILL.md) · [`delivery-gate`](skills/07-security-quality/delivery-gate/SKILL.md) |
| **5** | **Generic AI-slop UI & prose** | Identical card grids, boolean prop soup, missing keyboard/a11y states, and copy full of *"seamless, game-changing"* fluff. | [`interface-craft`](skills/05-design-ui/interface-craft/SKILL.md) · [`a11y-audit`](skills/05-design-ui/a11y-audit/SKILL.md) · [`natural-prose`](skills/08-writing-knowledge/natural-prose/SKILL.md) · [`repo-storytelling`](skills/08-writing-knowledge/repo-storytelling/SKILL.md) |
| **6** | **Security & data blind spots** | Prompt injection reaching tools, unpinned CI actions, plaintext MCP secrets, or sensitive data leaking into logs. | [`security-audit`](skills/07-security-quality/security-audit/SKILL.md) · [`pr-audit`](skills/07-security-quality/pr-audit/SKILL.md) · [`supply-chain-audit`](skills/07-security-quality/supply-chain-audit/SKILL.md) · [`clinical-data-guard`](skills/07-security-quality/clinical-data-guard/SKILL.md) |

---

## Surgical Catalog vs. Mega-Packs

| Dimension | `phorde/my-skills` (48 Skills) | Typical Mega-Pack (1,000–4,000+ Skills) |
| :--- | :--- | :--- |
| **Fixed always-loaded cost** | **~1,337 tok/turn** (`5,281 B` total descriptions) | Often 15,000–80,000+ tok/turn if loaded together |
| **Skill body budget** | **<= 150 lines / 10 KiB** (avg **40.9 lines**) | Unbounded (300–1,000+ line essays mixed in) |
| **Automated CI gates** | **Yes** — strict YAML, links, budgets, leak guard, unit tests | Rarely enforced uniformly |
| **Provenance & licenses** | **SHA-pinned** [`UPSTREAM.json`](UPSTREAM.json) · 100% coverage | Mixed copy-pasted sources, unclear drift |
| **Multi-harness ready** | `bunx skills`, Claude Code, Codex, Gemini CLI, OpenCode | Often tied to one editor or SaaS wrapper |
| **Private data hygiene** | Automated zero-leak regex guard in CI | Easy to accidentally ship hardcoded paths |
| **Maintenance philosophy** | Curated, failure-driven, aggressively pruned | Append-only dumping ground |

*Estimates assume `~4 bytes/token` for English descriptions measured directly by [`scripts/validate-skills.py`](scripts/validate-skills.py).*

---

## Lifecycle Architecture

Skills are numbered in the exact order real software gets planned, funded with tokens, built, polished, deployed, secured, and documented:

```mermaid
flowchart LR
    D1["01 · Planning<br/>(6 skills)"] --> D2["02 · Token Economy<br/>(6 skills)"]
    D2 --> D3["03 · Agent Engineering<br/>(6 skills)"]
    D3 --> D4["04 · Implementation<br/>(4 skills)"]
    D4 --> D5["05 · Design & UI<br/>(5 skills)"]
    D4 --> D6["06 · Backend & Infra<br/>(10 skills)"]
    D5 --> D7["07 · Security & Quality<br/>(5 skills)"]
    D6 --> D7
    D7 --> D8["08 · Writing & Knowledge<br/>(6 skills)"]
    D8 -. "workflow-retro / decision-records" .-> D1
```

---

## Full Catalog & Usage Examples (48 Skills)

> **Trigger legend:** **User** = invoke explicitly when you want that mode · **Model** = loads automatically when task context matches · **Both** = works either way.

---

### <img src="assets/icons/01-planning.svg" width="22" align="absmiddle" alt="" /> `01-planning` — Align Before Coding *(6 skills · ~170 tok)*

| Skill | Purpose | Trigger | Cost |
| :--- | :--- | :-: | ---: |
| [`spec-tdd`](skills/01-planning/spec-tdd/SKILL.md) | Contract-first specs, `GLOSSARY.md` domain language, throwaway spikes, slice tests | Both | ~28 tok |
| [`goal-framing`](skills/01-planning/goal-framing/SKILL.md) | Draft verifiable `/goal` prompts with explicit pass conditions and stop rules | User | ~28 tok |
| [`blast-radius`](skills/01-planning/blast-radius/SKILL.md) | Pre-edit impact map across callers, schemas, CI, tests, and docs + post-diff sweep | Both | ~28 tok |
| [`issue-triage`](skills/01-planning/issue-triage/SKILL.md) | Turn raw bug reports or feature ideas into repro-backed, scoped tickets | Both | ~29 tok |
| [`decision-records`](skills/01-planning/decision-records/SKILL.md) | Concise ADRs with rejected alternatives, trade-offs, and reversibility calls | Both | ~28 tok |
| [`launch-pricing`](skills/01-planning/launch-pricing/SKILL.md) | Sharp positioning, 2–3 pricing tiers, unit economics, and launch readiness | User | ~29 tok |

<details>
<summary><strong>Usage examples for all 6 planning skills</strong></summary>

- **`spec-tdd`** — *"Use `spec-tdd` to draft a brief, `GLOSSARY.md` terms, and vertical slices for webhook retries."* → Agent inspects the repo first, defines invariants, interviews you on unresolved trade-offs, creates a throwaway spike if state transitions are unclear, and builds slice by slice red→green.
- **`goal-framing`** — *"Help me turn this multi-hour migration into a clean `/goal`."* → Agent asks if you want popup refinement, nails down pass checks and rollback criteria, and prints one copy-ready `/goal` code block without executing it.
- **`blast-radius`** — *"Map the `blast-radius` before renaming `tenantId` to `workspaceId`."* → Agent greps callers, DB schemas, caches, fixtures, CI, and docs into an impact table, warns on one-way-door breaks, and verifies zero stale names remain after editing.
- **`issue-triage`** — *"Triage issue #142 using `issue-triage` before coding."* → Agent checks for duplicates, verifies reproduction against disk, classifies severity (`P0–P3`), and outputs a tight ticket with explicit non-goals and acceptance tests.
- **`decision-records`** — *"Write an ADR with `decision-records` for SQLite WAL vs. Postgres on this service."* → Agent creates `docs/adr/0004-storage-engine.md` capturing context, real rejected constraints, consequences, and one-way vs. two-way door status.
- **`launch-pricing`** — *"Design launch tiers for my CLI monitoring SaaS with `launch-pricing`."* → Agent nails positioning in 4 lines, picks one value metric, checks LLM/infra gross margins, and hands back a 7-point launch checklist.

</details>

---

### <img src="assets/icons/02-token-economy.svg" width="22" align="absmiddle" alt="" /> `02-token-economy` — More Output per Quota Dollar *(6 skills · ~174 tok)*

| Skill | Purpose | Trigger | Cost |
| :--- | :--- | :-: | ---: |
| [`context-budget`](skills/02-token-economy/context-budget/SKILL.md) | Bounded reads, prefix-cache stability, optional cheap-model bulk offload | Model | ~28 tok |
| [`terse-output`](skills/02-token-economy/terse-output/SKILL.md) | Opt-in ultra-concise reply mode: zero filler, exact code/facts/evidence | User | ~28 tok |
| [`session-handoff`](skills/02-token-economy/session-handoff/SKILL.md) | Lossless handoff snapshot so a fresh session resumes cold without drift | User | ~29 tok |
| [`repo-atlas`](skills/02-token-economy/repo-atlas/SKILL.md) | Incremental hierarchical `codemap.md` atlas for unfamiliar large repos | Both | ~31 tok |
| [`model-tiering`](skills/02-token-economy/model-tiering/SKILL.md) | Route work across deterministic, fast, standard, and frontier tiers | Both | ~29 tok |
| [`script-first-ops`](skills/02-token-economy/script-first-ops/SKILL.md) | Replace repeated LLM work with zero-token Python, SQLite, or Typst scripts | Both | ~29 tok |

<details>
<summary><strong>Usage examples for all 6 token-economy skills</strong></summary>

- **`context-budget`** — *"This session is getting expensive—apply `context-budget`."* → Agent reads targeted line ranges instead of whole files, keeps tool/instruction order stable for prefix caching, and delegates heavy >350-line scans to a configured cheap reader CLI when present.
- **`terse-output`** — *"Switch to `terse-output` for this debugging sprint."* → Agent drops greetings and filler walls, replying like `Root cause: config.yaml:14. Fix: timeout 5s -> 30s. Check: pytest -> exit=0 (18 passed).`
- **`session-handoff`** — *"Generate a `session-handoff` before I open a fresh thread."* → Agent runs `git status`, records exact commits, completed items, failed attempts not to repeat, verification statuses, and the exact next command with zero secrets.
- **`repo-atlas`** — *"Build a `repo-atlas` for `src/` so new agents stop scanning every folder."* → Agent runs `bun skills/02-token-economy/repo-atlas/scripts/codemap.mjs init`, maps core responsibilities/flows, and links `codemap.md` from `AGENTS.md`.
- **`model-tiering`** — *"Split this backlog with `model-tiering`."* → Agent assigns lint/diff parsing to Tier 0 scripts, bulk summaries to Tier 1 fast models, feature slices to Tier 2, and security/architecture review to Tier 3 while honoring privacy gates.
- **`script-first-ops`** — *"Stop checking frontmatter links by hand—use `script-first-ops`."* → Agent writes a portable PEP 723 Python script (`uv run`) with deterministic exit codes and unit tests instead of spending tokens every run.

</details>

---

### <img src="assets/icons/03-agent-engineering.svg" width="22" align="absmiddle" alt="" /> `03-agent-engineering` — Build Reliable Agent Systems *(6 skills · ~164 tok)*

| Skill | Purpose | Trigger | Cost |
| :--- | :--- | :-: | ---: |
| [`instruction-craft`](skills/03-agent-engineering/instruction-craft/SKILL.md) | Author/audit lean `SKILL.md`, `AGENTS.md`, and conditional `<important if>` rules | Both | ~28 tok |
| [`model-evals`](skills/03-agent-engineering/model-evals/SKILL.md) | Regression eval harnesses comparing prompts, skills, and models with real metrics | Both | ~28 tok |
| [`workflow-retro`](skills/03-agent-engineering/workflow-retro/SKILL.md) | Inspect finished sessions and rank fixes across lint, scripts, glossary, or skills | User | ~27 tok |
| [`semantic-routing`](skills/03-agent-engineering/semantic-routing/SKILL.md) | Closed-choice classifiers with abstention paths, holdout splits, and fail-closed policy | Both | ~28 tok |
| [`worktrees`](skills/03-agent-engineering/worktrees/SKILL.md) | Isolate parallel writers safely in Git worktrees (with quota-pool warning) | Both | ~26 tok |
| [`adversarial-review`](skills/03-agent-engineering/adversarial-review/SKILL.md) | Fresh-context, cross-model critic separating creation from skeptical review | Both | ~27 tok |

<details>
<summary><strong>Usage examples for all 6 agent-engineering skills</strong></summary>

- **`instruction-craft`** — *"Audit our `AGENTS.md` with `instruction-craft` and cut bloat."* → Agent trims generic truisms, wraps critical invariants in `<important if="...">` conditional blocks, and converts prose reminders into links to runnable checks.
- **`model-evals`** — *"Use `model-evals` to test whether a cheaper model handles ticket triage."* → Agent freezes 20 real cases with a holdout split, grades deterministically first, measures `pass@1`, tokens, latency, and blocks promotion on safety regressions.
- **`workflow-retro`** — *"Run `workflow-retro` on why this task took 5 retry loops."* → Agent outputs up to 5 ranked fixes preferring automated lint gates and scripts before adding any new steering line.
- **`semantic-routing`** — *"Design a `semantic-routing` classifier for support urgency."* → Agent defines mutually clear labels, an `escalate` abstention path, shadow-mode rollout, and strict calibration/holdout comparison against rules-only baselines.
- **`worktrees`** — *"Split these two independent API fixes with `worktrees`."* → Agent verifies disjoint paths, checks uncommitted state, spawns clean worktrees without copying `.env`, and warns that parallel workers share provider rate-limit pools.
- **`adversarial-review`** — *"Run `adversarial-review` on my auth migration diff."* → Agent hands a neutral packet (diff + invariants, no persuasive chat history) to a fresh-context reviewer from a different model family to hunt `Blocker` / `Major` flaws.

</details>

---

### <img src="assets/icons/04-implementation.svg" width="22" align="absmiddle" alt="" /> `04-implementation` — Clean Code, Zero Over-Engineering *(4 skills · ~113 tok)*

| Skill | Purpose | Trigger | Cost |
| :--- | :--- | :-: | ---: |
| [`minimal-change`](skills/04-implementation/minimal-change/SKILL.md) | Reuse first, smallest complete change, pure core/I-O shell, `shortcut:` debt tags | Model | ~30 tok |
| [`root-cause-debug`](skills/04-implementation/root-cause-debug/SKILL.md) | Minimal repro, single-hypothesis tracing, and 2–3 attempt circuit breaker | Both | ~26 tok |
| [`safe-refactoring`](skills/04-implementation/safe-refactoring/SKILL.md) | Behavior-preserving structural refactors backed by characterization tests | Both | ~29 tok |
| [`test-harness`](skills/04-implementation/test-harness/SKILL.md) | High-signal unit/integration/contract tests with zero flaky mock soup | Both | ~28 tok |

<details>
<summary><strong>Usage examples for all 4 implementation skills</strong></summary>

- **`minimal-change`** — *"Fix pagination using `minimal-change`."* → Agent reuses existing cursor helpers, avoids adding speculative wrapper files, enforces typed edge validation, tags any deliberate shortcut (`# shortcut:`), and runs `scripts/engineering-db-gate.py`.
- **`root-cause-debug`** — *"CI fails intermittently on webhook tests—use `root-cause-debug`."* → Agent isolates the first invalid state, tests one hypothesis at a time, stops after 2–3 failed patches instead of burning retries, and fixes the source invariant.
- **`safe-refactoring`** — *"Flatten these 4 pass-through service wrappers with `safe-refactoring`."* → Agent adds pinning tests against untouched code first, deepens the module in tiny green-to-green steps, and proves behavior stayed identical.
- **`test-harness`** — *"Add tests for billing idempotency using `test-harness`."* → Agent exercises real SQLite/Postgres constraints through public entry points, covers negative/duplicate/retry cases, and bans timing `sleep()` guesses.

</details>

---

### <img src="assets/icons/05-design-ui.svg" width="22" align="absmiddle" alt="" /> `05-design-ui` — Design Craft Without AI Slop *(5 skills · ~132 tok)*

| Skill | Purpose | Trigger | Cost |
| :--- | :--- | :-: | ---: |
| [`interface-craft`](skills/05-design-ui/interface-craft/SKILL.md) | Versioned tokens, clean composition (no boolean soup), anti-slop polish | Both | ~28 tok |
| [`a11y-audit`](skills/05-design-ui/a11y-audit/SKILL.md) | WCAG 2.2 AA audit via `axe-core`/`pa11y`, keyboard, screen reader, contrast | Both | ~24 tok |
| [`perf-audit`](skills/05-design-ui/perf-audit/SKILL.md) | Measurement-first CWV (`LCP`/`INP`/`CLS`), React/Next.js waterfalls, DB N+1 | Both | ~26 tok |
| [`interactive-explainers`](skills/05-design-ui/interactive-explainers/SKILL.md) | Accessible interactive charts, diagrams, simulations, and audio with fallbacks | Both | ~28 tok |
| [`agent-browser`](skills/05-design-ui/agent-browser/SKILL.md) | Fast headless CDP browser CLI for E2E checks, forms, and screenshots | Both | ~26 tok |

<details>
<summary><strong>Usage examples for all 5 design & UI skills</strong></summary>

- **`interface-craft`** — *"Redesign the billing settings view with `interface-craft`."* → Agent writes a 4-line design plan (`Operate` mode, tokens, typography, focal point), avoids `<Card isCompact hasBorder />` prop soup, adds loading/empty/error states, and checks mobile + dark themes.
- **`a11y-audit`** — *"Run `a11y-audit` on `http://localhost:3000/checkout`."* → Agent runs pinned `bunx @axe-core/cli` and `pa11y`, checks keyboard focus restoration, `4.5:1` / `3:1` contrast, `24x24` px targets, and fixes root causes with native HTML.
- **`perf-audit`** — *"Our dashboard feels sluggish—profile it with `perf-audit`."* → Agent captures baseline CWV and traces, kills one verified bottleneck (N+1 or client waterfall), keeps only improvements beating variance, and locks budgets in CI.
- **`interactive-explainers`** — *"Explain compounding interest vs. fees using `interactive-explainers`."* → Agent separates pure math from rendering, builds a keyboard-accessible SVG/chart with meaningful static fallback, reset button, and `prefers-reduced-motion` support.
- **`agent-browser`** — *"Smoke-test signup and screenshot errors with `agent-browser`."* → Agent loads the CLI's live `skills get core` guide, drives Chromium via compact `@eN` accessibility refs, and captures failure evidence cleanly.

</details>

---

### <img src="assets/icons/06-backend-infra.svg" width="22" align="absmiddle" alt="" /> `06-backend-infra` — Resilient APIs, Data & Production Ops *(10 skills · ~269 tok)*

| Skill | Purpose | Trigger | Cost |
| :--- | :--- | :-: | ---: |
| [`api-design`](skills/06-backend-infra/api-design/SKILL.md) | Contract-first REST/GraphQL, uniform errors, pagination, atomic idempotency | Both | ~27 tok |
| [`db-design`](skills/06-backend-infra/db-design/SKILL.md) | 3NF modeling, ACID, exact types, Postgres/SQLite WAL+FTS5/Redis, backups | Both | ~25 tok |
| [`db-migrate`](skills/06-backend-infra/db-migrate/SKILL.md) | Zero-downtime expand-contract DDL, concurrent indexes, batched backfills | Both | ~27 tok |
| [`pg-tuning`](skills/06-backend-infra/pg-tuning/SKILL.md) | PostgreSQL query plans, RLS, locking, `pgvector`, pooling (with rule refs) | Both | ~26 tok |
| [`mcp-builder`](skills/06-backend-infra/mcp-builder/SKILL.md) | Build, test, and evaluate MCP servers in TypeScript v2 or Python | Both | ~26 tok |
| [`container-hardening`](skills/06-backend-infra/container-hardening/SKILL.md) | Multi-stage Dockerfiles, digest pinning, non-root, read-only FS, OOM caps | Both | ~27 tok |
| [`ci-pipelines`](skills/06-backend-infra/ci-pipelines/SKILL.md) | Fast GitHub Actions with SHA-pinned actions, least perms, safe caching | Both | ~28 tok |
| [`gitops-deploy`](skills/06-backend-infra/gitops-deploy/SKILL.md) | Immutable `@sha256` deploys, proxy safety, rollback, interactive setup wizards | Both | ~28 tok |
| [`service-telemetry`](skills/06-backend-infra/service-telemetry/SKILL.md) | Structured redacted logs, SLO signals, canary watch, blameless postmortems | Both | ~27 tok |
| [`release-lifecycle`](skills/06-backend-infra/release-lifecycle/SKILL.md) | Semver cuts, changelogs, deprecation windows, clean-env smoke tests | Both | ~28 tok |

<details>
<summary><strong>Usage examples for all 10 backend & infra skills</strong></summary>

- **`api-design`** — *"Design `POST /api/invoices` with `api-design`."* → Agent defines typed input/output schemas, uniform `{ error: { code, message } }`, keyset pagination on list routes, and unique-constraint atomic `Idempotency-Key` handling.
- **`db-design`** — *"Model ledger tables with `db-design`."* → Agent uses `numeric(18, 4)` for money, `timestamptz` UTC, short transactions, composite B-tree index order, and backup verification via `PRAGMA quick_check` / `pg_restore`.
- **`db-migrate`** — *"Split `users.full_name` safely using `db-migrate`."* → Agent plans expand (nullable columns + dual write) → batched 1,000-row backfill → contract release, using `CREATE INDEX CONCURRENTLY` and short `lock_timeout`.
- **`pg-tuning`** — *"Why is this Postgres report taking 4s? Use `pg-tuning`."* → Agent inspects `EXPLAIN (ANALYZE, BUFFERS)`, pulls matching reference rules (`query-*`, `security-*`, `conn-*`), and fixes index/RLS overhead with verified numbers.
- **`mcp-builder`** — *"Build a read-only GitHub release MCP server using `mcp-builder`."* → Agent picks TypeScript v2 (`@modelcontextprotocol/server`), paginates responses for context economy, sets `readOnlyHint: true`, and verifies with `bunx @modelcontextprotocol/inspector`.
- **`container-hardening`** — *"Harden this Dockerfile and Compose stack with `container-hardening`."* → Agent switches to multi-stage digest-pinned images, adds UID `10001`, `read_only: true`, `cap_drop: ["ALL"]`, `mem_limit`, internal DB network, and real `/health` check.
- **`ci-pipelines`** — *"Audit and speed up `.github/workflows/ci.yml` with `ci-pipelines`."* → Agent sets `permissions: contents: read`, pins actions to full 40-char SHAs, adds concurrency cancellation, removes `pull_request_target` traps, and orders fast checks first.
- **`gitops-deploy`** — *"Prepare an immutable deploy + onboarding script using `gitops-deploy`."* → Agent deploys via exact `@sha256` digest with tested rollback pointer and generates an idempotent interactive `setup-wizard.sh` for human-only DNS/OAuth steps.
- **`service-telemetry`** — *"Verify our latest deploy with `service-telemetry`."* → Agent checks `/health/ready`, exercises critical JSON/SSE routes, scans last 5 minutes of structured redacted logs for new exceptions, and writes a blameless postmortem template on outages.
- **`release-lifecycle`** — *"Cut `v2.0.0` cleanly using `release-lifecycle`."* → Agent drafts user-focused `Keep a Changelog` notes, verifies deprecation windows for removed flags, smoke-tests the release in a clean environment, and includes rollback notes.

</details>

---

### <img src="assets/icons/07-security-quality.svg" width="22" align="absmiddle" alt="" /> `07-security-quality` — Trust Boundaries & Hard Gates *(5 skills · ~144 tok)*

| Skill | Purpose | Trigger | Cost |
| :--- | :--- | :-: | ---: |
| [`security-audit`](skills/07-security-quality/security-audit/SKILL.md) | 12-domain threat model & audit covering auth, injection, CI, agents, and MCPs | Both | ~29 tok |
| [`pr-audit`](skills/07-security-quality/pr-audit/SKILL.md) | Hostile-safe PR review: claim ledger, visual summary, door risk, dep fast-path | Both | ~30 tok |
| [`supply-chain-audit`](skills/07-security-quality/supply-chain-audit/SKILL.md) | Block typosquats, untrusted sources, install hooks, and lockfile drift | Both | ~28 tok |
| [`clinical-data-guard`](skills/07-security-quality/clinical-data-guard/SKILL.md) | HIPAA/LGPD/GDPR PHI/PII boundaries, RLS, audit trails, clinical math safety | Both | ~30 tok |
| [`delivery-gate`](skills/07-security-quality/delivery-gate/SKILL.md) | End-to-end verification evidence through real entry points before done/merge | Both | ~27 tok |

<details>
<summary><strong>Usage examples for all 5 security & quality skills</strong></summary>

- **`security-audit`** — *"Run `security-audit` across our webhook handlers and MCP config."* → Agent executes `scripts/security-surface.sh`, treats repo/PR text as untrusted data, checks prompt-injection sinks and plaintext MCP secrets, and reports verified findings plus residual risk.
- **`pr-audit`** — *"Audit PR #84 with `pr-audit` before I merge."* → Agent verifies `HEAD_SHA` pre-checkout, maps every PR claim against real evidence, opens with a compact visual diff + `One-way / Two-way door` call, and uses the fast-path for clean Dependabot bumps.
- **`supply-chain-audit`** — *"Review this `bun.lock` upgrade with `supply-chain-audit`."* → Agent inspects registry origins, transitive lifecycle scripts, and native binary checksums with `--ignore-scripts` before approving any install.
- **`clinical-data-guard`** — *"Audit the patient intake API with `clinical-data-guard`."* → Agent verifies zero PHI in URLs/logs/LLM prompts, enforces Postgres RLS with cross-tenant negative tests, confirms append-only audit trails, and checks deterministic decimal dosing math.
- **`delivery-gate`** — *"Run `delivery-gate` before marking this feature complete."* → Agent lists what must be proven, runs the real `verify:all` / build / E2E entry points with synthetic data, records exact exit codes, and blocks completion on any skipped required check.

</details>

---

### <img src="assets/icons/08-writing-knowledge.svg" width="22" align="absmiddle" alt="" /> `08-writing-knowledge` — Clear Docs, Research & PKM *(6 skills · ~171 tok)*

| Skill | Purpose | Trigger | Cost |
| :--- | :--- | :-: | ---: |
| [`technical-clarity`](skills/08-writing-knowledge/technical-clarity/SKILL.md) | Crisp ASD-STE100 (~80%) runbooks, active voice, and 6-state status taxonomy | Both | ~28 tok |
| [`natural-prose`](skills/08-writing-knowledge/natural-prose/SKILL.md) | Strip robotic AI tells, hype, and filler while preserving every technical fact | User | ~28 tok |
| [`source-verification`](skills/08-writing-knowledge/source-verification/SKILL.md) | Primary-source research, adversarial fact-checking, fact-vs-inference labels | Both | ~30 tok |
| [`repo-storytelling`](skills/08-writing-knowledge/repo-storytelling/SKILL.md) | Product-grade READMEs, Mermaid flows, demos, and adoption-ready docs | User | ~28 tok |
| [`obsidian-notes`](skills/08-writing-knowledge/obsidian-notes/SKILL.md) | Valid Obsidian Flavored Markdown (wikilinks, embeds, callouts, properties) | Both | ~28 tok |
| [`obsidian-bases`](skills/08-writing-knowledge/obsidian-bases/SKILL.md) | Obsidian `.base` table, card, list, and kanban views with formulas & summaries | Both | ~29 tok |

<details>
<summary><strong>Usage examples for all 6 writing & knowledge skills</strong></summary>

- **`technical-clarity`** — *"Rewrite this incident runbook with `technical-clarity`."* → Agent cuts sentences to 15–25 words, switches to imperative verbs, uses canonical identifiers, and labels every track with the 6-state verification taxonomy.
- **`natural-prose`** — *"Run `natural-prose` on our launch blog draft."* → Agent deletes *"In today's fast-paced world"* and *"seamless, game-changing"*, varies sentence cadence, and leaves every benchmark, caveat, and link intact.
- **`source-verification`** — *"Fact-check these 6 claims about HTTP/3 and TLS 1.3 with `source-verification`."* → Agent decomposes claims, searches primary RFCs/errata to falsify them first, and outputs a table marking each `Verified`, `Inference`, or `Unverified`.
- **`repo-storytelling`** — *"Upgrade our CLI's README using `repo-storytelling`."* → Agent builds a dark/light `<picture>` hero, 1-line install, real demo GIF, failure-mode table, Mermaid diagram, `<details>` disclosure, and honest non-goals.
- **`obsidian-notes`** — *"Create a linked architecture note using `obsidian-notes`."* → Agent writes valid YAML properties, escapes table wikilink pipes (`[[Note\|Alias]]`), adds foldable `> [!tip]-` callouts, and links by filename rather than bare aliases.
- **`obsidian-bases`** — *"Build a Kanban `.base` view of active projects with `obsidian-bases`."* → Agent writes valid `note.` property keys, safe `.days.round(0)` Duration formulas, uppercase `ASC`/`DESC` sorting, and clean YAML quoting.

</details>

---

## Quick Start (30 Seconds)

Pick **one** installation method per agent (installing two duplicates skills).

<details open>
<summary><strong>Any Agent — <code>bunx skills</code> (Recommended, Editable Files)</strong></summary>

```bash
# Install all 48 skills (interactive selector lets you pick a bundle)
bunx skills add phorde/my-skills

# Or target a specific agent
bunx skills add phorde/my-skills -a claude-code

# Fallback with npm
npx skills add phorde/my-skills
```

</details>

<details>
<summary><strong>Claude Code (Plugin Marketplace — Auto-Updating)</strong></summary>

```bash
claude plugin marketplace add phorde/my-skills
claude plugin install my-skills@phorde-skills
```

</details>

<details>
<summary><strong>Codex CLI (Plugin Manifest)</strong></summary>

```bash
codex plugin marketplace add phorde/my-skills
codex plugin add my-skills@phorde-skills
```

</details>

<details>
<summary><strong>Local Clone + Symlinks (Zero-Copy, CI-Validated)</strong></summary>

```bash
git clone https://github.com/phorde/my-skills.git ~/projects/skills
cd ~/projects/skills

# Validate all 48 skills, token budget, and zero private leaks (PEP 723 via uv)
uv run scripts/validate-skills.py --expect-count 48 --skip-harnesses --budget --check-private-leaks

# Or plain Python 3 + PyYAML
python3 -B scripts/validate-skills.py --expect-count 48 --skip-harnesses --budget --check-private-leaks

# Sync symlinks across configured curated harness directories in catalog.yaml
uv run scripts/validate-skills.py --sync-links
```

</details>

<details>
<summary><strong>OpenCode Least-Privilege Profiles</strong></summary>

[`catalog.yaml`](catalog.yaml) includes ready-to-adapt `opencode_profiles` allowlists so read-only explorers, implementers, reviewers, and designers receive **only** the skills their role needs (cutting context cost and enforcing least privilege). Use `scripts/opencode/skill-origin/` to verify every loaded skill resolves to the approved catalog entrypoint.

</details>

---

## Deliberately NOT in This Repo

Saying **no** keeps this suite fast and trustworthy. See [`SCOPE.md`](SCOPE.md) for the full gate.

| Excluded Category | Why It Stays Out |
| :--- | :--- |
| **800+ SaaS API wrappers** | Belong in MCP servers or vendor plugins—not always-loaded skill prompts. |
| **Heavy ceremony frameworks** | Rigid multi-phase processes hide simple bugs and multiply token cost. |
| **Framework-du jour tutorials** | Fast-rotting framework dumps drown out durable engineering invariants. |
| **Verbatim copied skill packs** | Every skill here is concise and standardized; genuine curated upstreams are SHA-pinned in [`UPSTREAM.json`](UPSTREAM.json). |
| **Private machine runbooks** | Personal servers, internal domains, and private credentials live in a local overlay outside Git. |

---

## Adapting This Suite to Your Workflow

This suite works out of the box—and shines even brighter when tailored cleanly to your team **without** creating merge conflicts:

1. **Anchor your project vocabulary (`GLOSSARY.md` + `AGENTS.md`).**
   Spend 5 minutes listing your domain's exact nouns and forbidden synonyms in `GLOSSARY.md` (`spec-tdd`) and keep `AGENTS.md` under 120 lines (`instruction-craft`). Every skill instantly becomes sharper and cheaper per turn.
2. **Keep private ops in a local overlay.**
   Clone this repo cleanly as your public upstream, then put company-specific deploy scripts, internal hostnames, or personal workflows in `~/.config/<your-team>-skills-overlay/skills/`. Combine both paths in your local validator or harness symlinks so private context never leaks into public PRs.
3. **Trim to role-based allowlists.**
   Solo devs can mount all 48 skills (~1,337 tok/turn). For multi-agent setups, expose only the matching slice from `catalog.yaml` (`explorer`, `implementer`, `reviewer`, `designer`) so every worker stays focused and cheap.
4. **Tighten or tune CI budgets.**
   Forks can adjust `--max-lines`, `--max-bytes`, `--max-desc-bytes`, and `PRIVATE_LEAK_RE` inside [`scripts/validate-skills.py`](scripts/validate-skills.py) to enforce your own organization's token ceiling and banned terms.
5. **Prune once a month with `workflow-retro`.**
   Track which skills actually prevented bugs or saved retries. Fold redundant rules into lint checks or scripts (`script-first-ops`), and delete skills nobody triggers.

---

## Contributing & Attribution

- **Star the repo:** if this suite helps you ship cleaner code with fewer tokens, a ⭐ helps others find it.
- **Propose a skill:** use the [Propose a Skill](.github/ISSUE_TEMPLATE/propose-skill.md) template—lead with an observed failure mode, not a buzzword.
- **Open a PR:** follow [`CONTRIBUTING.md`](CONTRIBUTING.md) and pass both `validate-skills.py --budget --check-private-leaks` and `unittest`.
- **Translations:** PRs keeping [`README.pt-BR.md`](README.pt-BR.md) and [`README.zh-CN.md`](README.zh-CN.md) in sync are always welcome.
- **Open-source credit:** curated upstream skills and conceptual inspirations are recorded transparently in [`UPSTREAM.json`](UPSTREAM.json).

<div align="center">
  <br />
  <sub>Released under the <a href="LICENSE">MIT License</a> (individual upstream skills retain their stated license in frontmatter). Built for engineers who measure what ships.</sub>
</div>
