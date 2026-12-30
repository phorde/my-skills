<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg" />
  <img alt="my-skills: 48 curated Agent Skills across 8 lifecycle domains" src="assets/hero-light.svg" width="100%" />
</picture>

<br />

<p>
  <strong>🇺🇸 English</strong> ·
  <a href="README.pt-BR.md">🇧🇷 Português (Brasil)</a> ·
  <a href="README.zh-CN.md">🇨🇳 简体中文</a>
</p>

<h3>48 short, CI-checked Agent Skills for planning, building, reviewing, securing, and documenting real repositories.</h3>

<p>
  <a href="https://github.com/phorde/my-skills/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/phorde/my-skills/ci.yml?branch=main&style=flat-square&label=CI&color=10B981" alt="CI Status" /></a>
  <a href="https://github.com/phorde/my-skills/stargazers"><img src="https://img.shields.io/github/stars/phorde/my-skills?style=flat-square&color=F59E0B" alt="GitHub Stars" /></a>
  <img src="https://img.shields.io/badge/skills-48-0284C7?style=flat-square" alt="48 Skills" />
  <img src="https://img.shields.io/badge/domains-8-7C3AED?style=flat-square" alt="8 Domains" />
  <img src="https://img.shields.io/badge/index_cost-1%2C366_tok_(o200k)-D97706?style=flat-square" alt="1,366 tokens compact index (o200k_base)" />
  <img src="https://img.shields.io/badge/size_cap-%E2%89%A4150L_%2F_skill-059669?style=flat-square" alt="At most 150 lines per skill" />
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/spec-Agent_Skills-0F172A?style=flat-square" alt="Agent Skills Spec" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-334155?style=flat-square" alt="MIT License" /></a>
</p>

</div>

---

## Install

```bash
bunx skills add phorde/my-skills
```

Using npm works the same way: `npx skills add phorde/my-skills`. Plugin commands for Claude Code, Codex, Gemini CLI, and OpenCode are under [Quick Start](#quick-start).

Most skill packs either dump 2,000 loosely edited Markdown files into your context window or wrap a single vendor's workflow in heavy process rules. This repo stays at 48 short files organized in the order software actually gets built. Every `SKILL.md` passes strict YAML checks, relative link checks, line/byte caps, leak checks, and real BPE token counting in CI.

If these skills save you debugging loops or context budget, consider [starring the repo](https://github.com/phorde/my-skills) so other developers can find them.

<br />

<div align="center">
  <img src="assets/demo.gif" alt="Live terminal run validating 48 skills, tiktoken o200k_base counts, leak guard, and unit tests" width="900" />
</div>

---

## Contents

- [Pick a Starting Bundle](#pick-a-starting-bundle)
- [Six Agent Mistakes These Skills Target](#six-agent-mistakes-these-skills-target)
- [How Token Cost Actually Works (Methodology)](#how-token-cost-actually-works-methodology)
- [How This Compares to Large Skill Packs](#how-this-compares-to-large-skill-packs)
- [Lifecycle Order](#lifecycle-order)
- [Catalog & Usage Examples (48 Skills)](#catalog--usage-examples-48-skills)
- [Quick Start](#quick-start)
- [What Stays Out of This Repo](#what-stays-out-of-this-repo)
- [Adapting This Suite to Your Workflow](#adapting-this-suite-to-your-workflow)
- [Contributing & Credits](#contributing--credits)

---

## Pick a Starting Bundle

Install the whole set or start with the subset matching your day-to-day work:

| Role | Starter Skills | What It Helps With |
| :--- | :--- | :--- |
| **Solo full-stack / indie dev** | `spec-tdd`, `minimal-change`, `interface-craft`, `api-design`, `db-design`, `delivery-gate`, `launch-pricing` | Shipping clean vertical slices without rewriting messy first drafts |
| **AI & agent engineer** | `context-budget`, `terse-output`, `model-tiering`, `instruction-craft`, `model-evals`, `semantic-routing`, `workflow-retro` | Keeping sessions cheap and testing prompt or model edits with real data |
| **Backend / platform / DevOps** | `blast-radius`, `db-migrate`, `pg-tuning`, `container-hardening`, `ci-pipelines`, `gitops-deploy`, `service-telemetry`, `release-lifecycle` | Safer schema changes, reproducible container deploys, faster rollbacks |
| **Security / regulated data** | `security-audit`, `pr-audit`, `supply-chain-audit`, `clinical-data-guard`, `source-verification`, `adversarial-review` | Tighter trust boundaries, zero PHI/PII leaks in logs or prompts, cited evidence |
| **OSS maintainer / writer** | `issue-triage`, `decision-records`, `repo-storytelling`, `natural-prose`, `technical-clarity`, `obsidian-notes`, `obsidian-bases` | Scoped issues, readable ADRs, clear docs without marketing filler |

---

## Six Agent Mistakes These Skills Target

Weak models cause far fewer broken PRs than predictable workflow gaps:

| # | Common Failure | Typical Symptom | Skills That Address It |
| :-: | :--- | :--- | :--- |
| **1** | **Coding before agreeing on scope** | Ambiguous prompts miss domain terms, callers, and edge cases until review breaks everything. | [`spec-tdd`](skills/01-planning/spec-tdd/SKILL.md), [`blast-radius`](skills/01-planning/blast-radius/SKILL.md), [`decision-records`](skills/01-planning/decision-records/SKILL.md) |
| **2** | **Burning context on noise** | Reading whole repos repeatedly, preloading unused tools, breaking prompt caches, and writing bloated replies. | [`context-budget`](skills/02-token-economy/context-budget/SKILL.md), [`terse-output`](skills/02-token-economy/terse-output/SKILL.md), [`model-tiering`](skills/02-token-economy/model-tiering/SKILL.md), [`script-first-ops`](skills/02-token-economy/script-first-ops/SKILL.md) |
| **3** | **Over-engineering and retry loops** | Extra wrappers nobody asked for and patch after patch piled onto symptoms. | [`minimal-change`](skills/04-implementation/minimal-change/SKILL.md), [`root-cause-debug`](skills/04-implementation/root-cause-debug/SKILL.md), [`safe-refactoring`](skills/04-implementation/safe-refactoring/SKILL.md) |
| **4** | **Calling unverified code done** | Same thread reviews its own diff, skips negative tests, and trusts green mocks over real entry points. | [`adversarial-review`](skills/03-agent-engineering/adversarial-review/SKILL.md), [`test-harness`](skills/04-implementation/test-harness/SKILL.md), [`delivery-gate`](skills/07-security-quality/delivery-gate/SKILL.md) |
| **5** | **Generic UI and stiff prose** | Identical card grids, boolean prop soup, broken keyboard focus, and filler copy full of buzzwords. | [`interface-craft`](skills/05-design-ui/interface-craft/SKILL.md), [`a11y-audit`](skills/05-design-ui/a11y-audit/SKILL.md), [`natural-prose`](skills/08-writing-knowledge/natural-prose/SKILL.md), [`repo-storytelling`](skills/08-writing-knowledge/repo-storytelling/SKILL.md) |
| **6** | **Security and data blind spots** | Untrusted text reaching privileged tools, unpinned CI actions, plaintext MCP secrets, or sensitive logs. | [`security-audit`](skills/07-security-quality/security-audit/SKILL.md), [`pr-audit`](skills/07-security-quality/pr-audit/SKILL.md), [`supply-chain-audit`](skills/07-security-quality/supply-chain-audit/SKILL.md), [`clinical-data-guard`](skills/07-security-quality/clinical-data-guard/SKILL.md) |

---

## How Token Cost Actually Works (Methodology)

A lot of skill repos advertise one made-up `"~1,000 tokens"` number derived from `bytes / 4`. That hides how agent harnesses actually load skills.

Following the [Agent Skills Specification](https://agentskills.io/specification) progressive-disclosure model, skills spend tokens in **three separate tiers**:

1. **Tier 1 (always loaded in the system prompt):** only each skill's `name` and `description` (plus path in XML harnesses) load on every turn.
2. **Tier 2 (loaded on demand):** the full `SKILL.md` body loads only after the agent activates that skill.
3. **Tier 3 (loaded selectively):** files inside `references/` load only when a step explicitly points to them (`0` tokens when idle).

### Exact Measurements for All 48 Skills

All counts below are computed with OpenAI's BPE tokenizer [`tiktoken`](https://github.com/openai/tiktoken) (`o200k_base`) by [`scripts/validate-skills.py`](scripts/validate-skills.py). Cross-checked against `cl100k_base`: within ~2.6% (`2,951` vs. `3,028` XML tokens).

| Tier | Format Measured | Total (all 48) | Avg / Skill | Range | Spec Guideline |
| :--- | :--- | ---: | ---: | ---: | :--- |
| **Tier 1A** | Raw `description` only | `1,125` tok | `23.4` tok | `19–36` tok | N/A |
| **Tier 1B** | Compact list (`- name: description\n`) | **`1,366` tok** | **`28.5` tok** | `22–41` tok | Low overhead |
| **Tier 1C** | Agent Skills XML block (`<skill>...</skill>`) | **`3,028` tok** | **`63.1` tok** | `55–76` tok | ~100 tok / skill |
| **Tier 2** | Full `SKILL.md` body (on demand) | `31,498` tok *(never loaded all at once)* | **`656` tok** | `427–1,123` tok | `< 5,000` tok / skill |

*(In the tables below, **`Index (tok)`** shows `Tier 1B / Tier 1C`, and **`Body`** shows `Tier 2` when triggered.)*

### Real-World 20-Turn Session Cost (With Prompt Caching)

On a stable system prefix, prompt caching cuts repeated Tier 1 input dramatically. Using [Anthropic Prompt Caching](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching) multipliers (`1.25×` cache write on turn 1, `0.1×` cache read on turns 2–20):

`20-turn effective multiplier = 1.25 + (19 × 0.1) = 3.15×` uncached-equivalent tokens.

| Scenario (all 48 skills installed, 20 turns, 2 skills activated) | Uncached Equivalent |
| :--- | ---: |
| Compact bullet index (`1,366 × 3.15`) + 2 avg skill bodies (`2 × 656`) | **`~5,615` tokens** across the entire 20-turn session |
| Agent Skills XML index (`3,028 × 3.15`) + 2 avg skill bodies (`2 × 656`) | **`~10,850` tokens** across the entire 20-turn session |
| Without caching, compact index (`1,366 × 20`) + 2 bodies | `~28,632` tokens |

*Caveats:* `o200k_base` matches GPT-4o, Codex, and o-series models directly. Claude's native tokenizer typically lands within 5–15% of these English BPE counts; use Anthropic's `messages.count_tokens` API for exact billing checks. OpenAI cached reads vary by model tier. Reproduce every number in this README with:

```bash
uv run scripts/validate-skills.py --expect-count 48 --skip-harnesses --budget --check-private-leaks
```

---

## How This Compares to Large Skill Packs

| Criterion | `phorde/my-skills` (48) | Typical Large Pack (1,000–4,000+) |
| :--- | :--- | :--- |
| **Always-loaded Tier 1 cost** | `1,366` compact / `3,028` XML tok (`o200k_base`) | Easily 15,000–80,000+ tok if loaded together |
| **Single `SKILL.md` size cap** | `<= 150` lines / `10 KiB` (avg **40.9** lines, **656** tok) | Unbounded (often 300–1,000+ lines) |
| **Automated CI gates** | Strict YAML, links, budgets, leak guard, unit tests | Rarely uniform across files |
| **Upstream provenance** | SHA-pinned [`UPSTREAM.json`](UPSTREAM.json) covering 100% of skills | Mixed copied files, drift unclear |
| **Cross-harness install** | `bunx skills`, Claude Code, Codex, OpenCode, Gemini CLI | Often tied to one editor or SaaS wrapper |
| **Private path hygiene** | Regex leak guard checked in CI | Easy to ship hardcoded local paths |

---

## Lifecycle Order

Domains are numbered in the order work flows through a repository, from initial scoping to docs and feedback:

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/lifecycle-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/lifecycle-light.svg" />
  <img alt="Lifecycle order: 01 Planning, 02 Token Economy, 03 Agent Engineering, 04 Implementation, parallel 05 Design &amp; UI and 06 Backend &amp; Infra, 07 Security &amp; Quality, 08 Writing &amp; Knowledge, with feedback loop via workflow-retro and decision-records back to 01" src="assets/lifecycle-light.svg" width="100%" />
</picture>
</div>

---

## Catalog & Usage Examples (48 Skills)

> **Trigger legend:** **User** = invoke explicitly when you want it. **Model** = loads automatically when the task fits. **Both** = works either way.
> **Token legend:** **Index (tok)** = `compact / XML` per session (`o200k_base`). **Body** = loaded only when activated.

---

### <img src="assets/icons/01-planning.svg" width="22" align="absmiddle" alt="" /> `01-planning` · Align Before Coding *(6 skills | 156 / 359 tok index | 637 tok avg body)*

| Skill | What It Does | Trigger | Index (tok) | Body |
| :--- | :--- | :-: | ---: | ---: |
| [`spec-tdd`](skills/01-planning/spec-tdd/SKILL.md) | Contract-first specs, `GLOSSARY.md` terms, throwaway spikes, vertical slice tests | Both | 28 / 61 | 772 tok |
| [`goal-framing`](skills/01-planning/goal-framing/SKILL.md) | Drafts a copy-ready `/goal` prompt with concrete pass checks and stop rules | User | 28 / 62 | 492 tok |
| [`blast-radius`](skills/01-planning/blast-radius/SKILL.md) | Maps callers, schemas, CI, tests, and docs before editing, then reconciles after | Both | 26 / 59 | 656 tok |
| [`issue-triage`](skills/01-planning/issue-triage/SKILL.md) | Turns vague bug reports and requests into repro-backed, scoped tickets | Both | 25 / 60 | 644 tok |
| [`decision-records`](skills/01-planning/decision-records/SKILL.md) | Short ADRs recording context, rejected options, trade-offs, and reversibility | Both | 23 / 57 | 593 tok |
| [`launch-pricing`](skills/01-planning/launch-pricing/SKILL.md) | Positioning, 2 to 3 pricing tiers, unit economics, and launch checklist | User | 26 / 60 | 663 tok |

<details>
<summary><strong>Usage examples (6 planning skills)</strong></summary>

- **`spec-tdd`**: *"Use `spec-tdd` to define a brief, `GLOSSARY.md`, and vertical slices for webhook retries."* The agent reads existing code first, pins down invariants, asks only about open trade-offs, runs a disposable spike if state flow is unclear, and ships slice by slice red to green.
- **`goal-framing`**: *"Turn this multi-hour migration into a clean `/goal`."* The agent asks whether to refine interactively, locks measurable checks and rollback limits, and outputs one copyable `/goal` block without running it.
- **`blast-radius`**: *"Check `blast-radius` before renaming `tenantId` to `workspaceId`."* It maps callers, DB schemas, caches, fixtures, CI, and docs into a table, flags one-way-door breaks, and re-greps after editing to verify zero stale names remain.
- **`issue-triage`**: *"Run `issue-triage` on issue #142 before coding."* It searches duplicates, reproduces the bug on disk, sets severity (`P0` to `P3`), and writes a scoped ticket with non-goals and acceptance checks.
- **`decision-records`**: *"Write an ADR using `decision-records` comparing SQLite WAL and Postgres here."* It saves `docs/adr/0004-storage-engine.md` with context, actual rejection constraints, consequences, and reversibility.
- **`launch-pricing`**: *"Plan pricing tiers for a CLI monitoring tool using `launch-pricing`."* It writes a 4-line positioning summary, picks one value metric, checks LLM/infra margins, and outputs a 7-item launch checklist.

</details>

---

### <img src="assets/icons/02-token-economy.svg" width="22" align="absmiddle" alt="" /> `02-token-economy` · Spend Fewer Tokens per Task *(6 skills | 161 / 374 tok index | 656 tok avg body)*

| Skill | What It Does | Trigger | Index (tok) | Body |
| :--- | :--- | :-: | ---: | ---: |
| [`context-budget`](skills/02-token-economy/context-budget/SKILL.md) | Targeted reads, stable prefix caching, optional cheap-model offload | Model | 28 / 62 | 743 tok |
| [`terse-output`](skills/02-token-economy/terse-output/SKILL.md) | Opt-in short replies with zero filler while keeping exact code and checks | User | 26 / 63 | 675 tok |
| [`session-handoff`](skills/02-token-economy/session-handoff/SKILL.md) | Lossless handoff note so a fresh session resumes cold without losing facts | User | 25 / 60 | 610 tok |
| [`repo-atlas`](skills/02-token-economy/repo-atlas/SKILL.md) | Incremental `codemap.md` atlas for large, unfamiliar repositories | Both | 25 / 61 | 590 tok |
| [`model-tiering`](skills/02-token-economy/model-tiering/SKILL.md) | Routes tasks across scripts, fast, standard, and frontier models with privacy limits | Both | 29 / 64 | 637 tok |
| [`script-first-ops`](skills/02-token-economy/script-first-ops/SKILL.md) | Replaces repeated LLM work with zero-token Python, SQLite, or Typst scripts | Both | 28 / 64 | 681 tok |

<details>
<summary><strong>Usage examples (6 token-economy skills)</strong></summary>

- **`context-budget`**: *"This thread is getting expensive; apply `context-budget`."* The agent switches to bounded line-range reads, keeps tool order stable for prefix caching, and offloads reads over 350 lines if a cheap CLI reader is configured.
- **`terse-output`**: *"Use `terse-output` for this debugging pass."* Greetings and recap prose disappear: `Root cause: config.yaml:14. Fix: timeout 5s -> 30s. Check: pytest -> exit=0 (18 passed).`
- **`session-handoff`**: *"Create a `session-handoff` before I open a fresh thread."* It checks `git status`, records commits, completed work, failed attempts not to repeat, check results, and the exact next command with zero secrets.
- **`repo-atlas`**: *"Generate a `repo-atlas` for `src/`."* It runs `bun skills/02-token-economy/repo-atlas/scripts/codemap.mjs init`, writes concise folder maps, and adds one short link inside `AGENTS.md`.
- **`model-tiering`**: *"Assign this backlog with `model-tiering`."* Lint checks go to Tier 0 scripts, bulk summaries to Tier 1 fast models, feature slices to Tier 2, and security or architecture review to Tier 3.
- **`script-first-ops`**: *"Stop checking frontmatter links by hand; use `script-first-ops`."* It writes a portable PEP 723 Python script (`uv run`) with deterministic exit codes and unit tests.

</details>

---

### <img src="assets/icons/03-agent-engineering.svg" width="22" align="absmiddle" alt="" /> `03-agent-engineering` · Reliable Agent Workflows *(6 skills | 154 / 361 tok index | 619 tok avg body)*

| Skill | What It Does | Trigger | Index (tok) | Body |
| :--- | :--- | :-: | ---: | ---: |
| [`instruction-craft`](skills/03-agent-engineering/instruction-craft/SKILL.md) | Writes and audits lean `SKILL.md` and `AGENTS.md` files with `<important if>` blocks | Both | 30 / 65 | 657 tok |
| [`model-evals`](skills/03-agent-engineering/model-evals/SKILL.md) | Regression evals comparing prompts, skills, and models on accuracy, cost, and speed | Both | 27 / 61 | 638 tok |
| [`workflow-retro`](skills/03-agent-engineering/workflow-retro/SKILL.md) | Reviews past sessions and ranks fixes across lint gates, scripts, glossary, or skills | User | 26 / 61 | 570 tok |
| [`semantic-routing`](skills/03-agent-engineering/semantic-routing/SKILL.md) | Closed-choice classifiers with abstention, holdout splits, and fail-closed defaults | Both | 24 / 58 | 623 tok |
| [`worktrees`](skills/03-agent-engineering/worktrees/SKILL.md) | Isolates parallel writers in Git worktrees (flags shared rate-limit pools) | Both | 22 / 55 | 529 tok |
| [`adversarial-review`](skills/03-agent-engineering/adversarial-review/SKILL.md) | Fresh-context, different-family critic separated from the builder thread | Both | 25 / 61 | 699 tok |

<details>
<summary><strong>Usage examples (6 agent-engineering skills)</strong></summary>

- **`instruction-craft`**: *"Audit `AGENTS.md` with `instruction-craft` and trim noise."* Generic advice gets deleted, fragile rules move into `<important if="...">` blocks, and prose reminders turn into links to runnable checks.
- **`model-evals`**: *"Use `model-evals` to see if a cheaper model passes ticket triage."* It locks 20 real cases with a holdout split, grades deterministically first, measures `pass@1`, tokens, and latency, and blocks safety regressions.
- **`workflow-retro`**: *"Run `workflow-retro` on why this fix took five retries."* It returns up to five ranked fixes, favoring automated lint checks and small scripts before adding prose rules.
- **`semantic-routing`**: *"Design a `semantic-routing` classifier for support urgency."* It specifies clean labels, an `escalate` abstention path, shadow mode, and comparison against a rules-only baseline.
- **`worktrees`**: *"Split these two independent API fixes with `worktrees`."* It checks disjoint paths, avoids copying `.env`, and warns that parallel workers share provider quota windows.
- **`adversarial-review`**: *"Run `adversarial-review` on this auth migration diff."* It sends a neutral packet (diff and invariants, no chat bias) to a fresh reviewer from a different model family to look for `Blocker` and `Major` bugs.

</details>

---

### <img src="assets/icons/04-implementation.svg" width="22" align="absmiddle" alt="" /> `04-implementation` · Less Code, Fewer Bugs *(4 skills | 106 / 241 tok index | 610 tok avg body)*

| Skill | What It Does | Trigger | Index (tok) | Body |
| :--- | :--- | :-: | ---: | ---: |
| [`minimal-change`](skills/04-implementation/minimal-change/SKILL.md) | Reuse first, smallest complete diff, pure core/I-O shell, `shortcut:` debt tags | Model | 28 / 61 | 774 tok |
| [`root-cause-debug`](skills/04-implementation/root-cause-debug/SKILL.md) | Minimal repro, one hypothesis at a time, stops after 2 to 3 failed attempts | Both | 26 / 61 | 488 tok |
| [`safe-refactoring`](skills/04-implementation/safe-refactoring/SKILL.md) | Structural refactors guarded by characterization tests before editing | Both | 28 / 62 | 566 tok |
| [`test-harness`](skills/04-implementation/test-harness/SKILL.md) | Fast unit, integration, and contract tests without brittle mock chains | Both | 24 / 57 | 614 tok |

<details>
<summary><strong>Usage examples (4 implementation skills)</strong></summary>

- **`minimal-change`**: *"Fix pagination using `minimal-change`."* Reuses existing cursor helpers, skips speculative wrappers, validates edges cleanly, tags any deliberate shortcut with `# shortcut:`, and runs `scripts/engineering-db-gate.py`.
- **`root-cause-debug`**: *"Webhook tests flake in CI; use `root-cause-debug`."* Finds the first invalid state, tests one hypothesis at a time, halts after 2 to 3 failed patches instead of burning quota, and fixes the source invariant.
- **`safe-refactoring`**: *"Collapse these four pass-through wrappers with `safe-refactoring`."* Adds black-box pinning tests against untouched code first, simplifies in tiny green steps, and keeps public behavior identical.
- **`test-harness`**: *"Cover billing idempotency with `test-harness`."* Tests real SQLite/Postgres constraints through public entry points, includes duplicate/retry/error cases, and bans timing `sleep()` guesses.

</details>

---

### <img src="assets/icons/05-design-ui.svg" width="22" align="absmiddle" alt="" /> `05-design-ui` · Interfaces That Work Well *(5 skills | 148 / 317 tok index | 722 tok avg body)*

| Skill | What It Does | Trigger | Index (tok) | Body |
| :--- | :--- | :-: | ---: | ---: |
| [`interface-craft`](skills/05-design-ui/interface-craft/SKILL.md) | Versioned design tokens, clean component composition, explicit UI states | Both | 27 / 60 | 874 tok |
| [`a11y-audit`](skills/05-design-ui/a11y-audit/SKILL.md) | WCAG 2.2 AA audit via `axe-core` and `pa11y`, keyboard, screen reader, contrast | Both | 37 / 71 | 757 tok |
| [`perf-audit`](skills/05-design-ui/perf-audit/SKILL.md) | Measure-first CWV (`LCP`, `INP`, `CLS`), React/Next.js waterfalls, DB N+1 | Both | 32 / 66 | 771 tok |
| [`interactive-explainers`](skills/05-design-ui/interactive-explainers/SKILL.md) | Prose plus accessible interactive charts, diagrams, sims, and audio | Both | 26 / 61 | 692 tok |
| [`agent-browser`](skills/05-design-ui/agent-browser/SKILL.md) | Fast headless CDP browser CLI for E2E checks, forms, and screenshots | Both | 26 / 59 | 517 tok |

<details>
<summary><strong>Usage examples (5 design & UI skills)</strong></summary>

- **`interface-craft`**: *"Redesign the billing settings view with `interface-craft`."* Starts with a 4-line design plan (`Operate` mode, tokens, type scale, focal point), avoids boolean prop soup like `<Card isCompact hasBorder />`, wires loading/empty/error states, and checks mobile and dark mode.
- **`a11y-audit`**: *"Run `a11y-audit` on `http://localhost:3000/checkout`."* Executes pinned `bunx @axe-core/cli` and `pa11y`, checks focus return, `4.5:1` / `3:1` contrast, `24x24` px targets, and fixes root causes with native HTML.
- **`perf-audit`**: *"The dashboard feels slow; profile it with `perf-audit`."* Records baseline metrics, fixes one real bottleneck (N+1 query or client waterfall), reverts changes inside noise, and adds CI budgets.
- **`interactive-explainers`**: *"Show compounding fees interactively using `interactive-explainers`."* Separates pure math from rendering, provides a static accessible fallback, keyboard controls, reset button, and `prefers-reduced-motion`.
- **`agent-browser`**: *"Smoke-test signup and capture any errors with `agent-browser`."* Loads the CLI's live `skills get core` docs, clicks via compact `@eN` accessibility refs, and saves screenshot evidence.

</details>

---

### <img src="assets/icons/06-backend-infra.svg" width="22" align="absmiddle" alt="" /> `06-backend-infra` · APIs, Storage & Production Ops *(10 skills | 299 / 653 tok index | 661 tok avg body)*

| Skill | What It Does | Trigger | Index (tok) | Body |
| :--- | :--- | :-: | ---: | ---: |
| [`api-design`](skills/06-backend-infra/api-design/SKILL.md) | Contract-first REST/GraphQL, uniform errors, pagination, atomic idempotency | Both | 27 / 61 | 697 tok |
| [`db-design`](skills/06-backend-infra/db-design/SKILL.md) | 3NF modeling, ACID, exact types, Postgres/SQLite WAL+FTS5/Redis, backups | Both | 31 / 65 | 723 tok |
| [`db-migrate`](skills/06-backend-infra/db-migrate/SKILL.md) | Zero-downtime expand-contract DDL, concurrent indexes, batched backfills | Both | 27 / 62 | 661 tok |
| [`pg-tuning`](skills/06-backend-infra/pg-tuning/SKILL.md) | PostgreSQL query plans, RLS, locking, `pgvector`, and pooling rules | Both | 32 / 69 | 565 tok |
| [`mcp-builder`](skills/06-backend-infra/mcp-builder/SKILL.md) | Build, test, and evaluate MCP servers in TypeScript v2 or Python | Both | 30 / 65 | 597 tok |
| [`container-hardening`](skills/06-backend-infra/container-hardening/SKILL.md) | Multi-stage Dockerfiles, digest pins, non-root, read-only FS, OOM limits | Both | 30 / 66 | 777 tok |
| [`ci-pipelines`](skills/06-backend-infra/ci-pipelines/SKILL.md) | Fast GitHub Actions with SHA-pinned actions, minimal permissions, caching | Both | 29 / 65 | 701 tok |
| [`gitops-deploy`](skills/06-backend-infra/gitops-deploy/SKILL.md) | Immutable `@sha256` deploys, reverse-proxy hygiene, rollback, setup wizards | Both | 29 / 65 | 671 tok |
| [`service-telemetry`](skills/06-backend-infra/service-telemetry/SKILL.md) | Structured redacted logs, SLO signals, canary watch, blameless postmortems | Both | 34 / 69 | 660 tok |
| [`release-lifecycle`](skills/06-backend-infra/release-lifecycle/SKILL.md) | Semver cuts, changelogs, deprecation windows, clean-env smoke tests | Both | 30 / 66 | 561 tok |

<details>
<summary><strong>Usage examples (10 backend & infra skills)</strong></summary>

- **`api-design`**: *"Design `POST /api/invoices` with `api-design`."* Defines typed schemas, `{ error: { code, message } }`, keyset pagination on list endpoints, and unique-constraint atomic `Idempotency-Key` handling.
- **`db-design`**: *"Model ledger tables using `db-design`."* Uses `numeric(18, 4)` for money, UTC `timestamptz`, short transactions, ordered composite B-tree indexes, and verified backups (`PRAGMA quick_check` or `pg_restore`).
- **`db-migrate`**: *"Split `users.full_name` safely with `db-migrate`."* Sequences expand (nullable columns + dual write), batched 1,000-row backfill, and contract release with `CREATE INDEX CONCURRENTLY` and short `lock_timeout`.
- **`pg-tuning`**: *"Why does this Postgres report take 4s? Check with `pg-tuning`."* Runs `EXPLAIN (ANALYZE, BUFFERS)`, pulls only relevant `query-*` / `security-*` / `conn-*` rules, and verifies the gain.
- **`mcp-builder`**: *"Build a read-only GitHub release MCP server using `mcp-builder`."* Picks TypeScript v2 (`@modelcontextprotocol/server`), paginates responses, sets `readOnlyHint: true`, and tests with `bunx @modelcontextprotocol/inspector`.
- **`container-hardening`**: *"Harden this Dockerfile and Compose stack with `container-hardening`."* Moves to multi-stage digest-pinned images, UID `10001`, `read_only: true`, `cap_drop: ["ALL"]`, `mem_limit`, internal DB network, and `/health`.
- **`ci-pipelines`**: *"Audit `.github/workflows/ci.yml` with `ci-pipelines`."* Sets `permissions: contents: read`, pins 40-char action SHAs, adds concurrency cancellation, strips `pull_request_target` risks, and runs cheap checks first.
- **`gitops-deploy`**: *"Set up immutable deploys and onboarding with `gitops-deploy`."* Deploys by exact `@sha256` digest with rollback pointer and generates an idempotent interactive `setup-wizard.sh` for manual DNS/OAuth steps.
- **`service-telemetry`**: *"Check our latest deploy with `service-telemetry`."* Hits `/health/ready`, tests critical JSON/SSE routes, scans 5 minutes of structured redacted logs for new exceptions, and offers a blameless postmortem template on outages.
- **`release-lifecycle`**: *"Cut `v2.0.0` cleanly using `release-lifecycle`."* Drafts user-facing `Keep a Changelog` notes, verifies deprecation windows, smoke-tests in a clean environment, and includes a rollback note.

</details>

---

### <img src="assets/icons/07-security-quality.svg" width="22" align="absmiddle" alt="" /> `07-security-quality` · Trust Boundaries & Real Gates *(5 skills | 165 / 335 tok index | 715 tok avg body)*

| Skill | What It Does | Trigger | Index (tok) | Body |
| :--- | :--- | :-: | ---: | ---: |
| [`security-audit`](skills/07-security-quality/security-audit/SKILL.md) | 12-domain threat model and audit covering code, CI, agents, and MCP servers | Both | 32 / 65 | 837 tok |
| [`pr-audit`](skills/07-security-quality/pr-audit/SKILL.md) | Hostile-safe PR review: claim ledger, visual diff, door risk, dep fast-path | Both | 33 / 66 | 1,123 tok |
| [`supply-chain-audit`](skills/07-security-quality/supply-chain-audit/SKILL.md) | Blocks typosquats, untrusted sources, install hooks, and lockfile drift | Both | 32 / 67 | 427 tok |
| [`clinical-data-guard`](skills/07-security-quality/clinical-data-guard/SKILL.md) | HIPAA/LGPD/GDPR PHI/PII boundaries, RLS, audit logs, safe clinical math | Both | 41 / 76 | 738 tok |
| [`delivery-gate`](skills/07-security-quality/delivery-gate/SKILL.md) | End-to-end checks through real entry points before marking work done | Both | 27 / 61 | 451 tok |

<details>
<summary><strong>Usage examples (5 security & quality skills)</strong></summary>

- **`security-audit`**: *"Run `security-audit` across our webhooks and MCP config."* Runs `scripts/security-surface.sh`, treats repo and PR text as untrusted data, checks prompt-injection paths and plaintext MCP secrets, and lists residual risk.
- **`pr-audit`**: *"Audit PR #84 with `pr-audit` before merging."* Pins `HEAD_SHA` before checkout, checks every claim against evidence, opens with a short visual summary and one-way/two-way door call, and fast-paths clean Dependabot bumps.
- **`supply-chain-audit`**: *"Inspect this `bun.lock` bump with `supply-chain-audit`."* Checks package origins, transitive install scripts, and binary checksums with `--ignore-scripts`.
- **`clinical-data-guard`**: *"Review the patient intake API with `clinical-data-guard`."* Confirms zero PHI in URLs/logs/LLM prompts, tests Postgres RLS across tenants, checks append-only audit logs, and enforces decimal dosing math.
- **`delivery-gate`**: *"Run `delivery-gate` before closing this feature."* Lists what must be proven, executes `verify:all`/build/E2E with synthetic fixtures, logs real exit codes, and blocks completion if a required gate was skipped.

</details>

---

### <img src="assets/icons/08-writing-knowledge.svg" width="22" align="absmiddle" alt="" /> `08-writing-knowledge` · Clear Docs, Research & PKM *(6 skills | 177 / 388 tok index | 631 tok avg body)*

| Skill | What It Does | Trigger | Index (tok) | Body |
| :--- | :--- | :-: | ---: | ---: |
| [`technical-clarity`](skills/08-writing-knowledge/technical-clarity/SKILL.md) | Short ASD-STE100 (~80%) runbooks, active voice, 6-state reporting taxonomy | Both | 31 / 67 | 616 tok |
| [`natural-prose`](skills/08-writing-knowledge/natural-prose/SKILL.md) | Strips AI clichés, hype, and filler while preserving every technical fact | User | 25 / 60 | 571 tok |
| [`source-verification`](skills/08-writing-knowledge/source-verification/SKILL.md) | Primary-source research, adversarial fact-checking, fact vs. inference labels | Both | 26 / 60 | 581 tok |
| [`repo-storytelling`](skills/08-writing-knowledge/repo-storytelling/SKILL.md) | Clear READMEs with real demos, diagrams, quickstarts, and honest scope | User | 28 / 63 | 589 tok |
| [`obsidian-notes`](skills/08-writing-knowledge/obsidian-notes/SKILL.md) | Valid Obsidian Flavored Markdown (wikilinks, embeds, callouts, properties) | Both | 32 / 68 | 698 tok |
| [`obsidian-bases`](skills/08-writing-knowledge/obsidian-bases/SKILL.md) | Obsidian `.base` table, card, list, and kanban views with formulas and summaries | Both | 35 / 70 | 729 tok |

<details>
<summary><strong>Usage examples (6 writing & knowledge skills)</strong></summary>

- **`technical-clarity`**: *"Tighten this incident runbook with `technical-clarity`."* Shortens sentences to 15 to 25 words, uses imperative verbs, sticks to canonical identifiers, and tags status with the 6-state taxonomy.
- **`natural-prose`**: *"Clean up this release post using `natural-prose`."* Cuts filler openers and buzzwords, varies sentence rhythm, and keeps every number, caveat, and link unchanged.
- **`source-verification`**: *"Verify these six HTTP/3 and TLS 1.3 claims with `source-verification`."* Checks primary RFCs and errata looking for counterexamples first, then labels each `Verified`, `Inference`, or `Unverified`.
- **`repo-storytelling`**: *"Rewrite my CLI's README using `repo-storytelling`."* Adds a dark/light hero, 1-line install, live demo GIF, failure-mode table, vertical Mermaid diagram, `<details>` blocks, and honest non-goals.
- **`obsidian-notes`**: *"Create an architecture note using `obsidian-notes`."* Writes valid YAML properties, escapes pipes inside table wikilinks (`[[Note\|Alias]]`), adds foldable callouts, and links by filename.
- **`obsidian-bases`**: *"Build a kanban `.base` view of active projects with `obsidian-bases`."* Uses `note.` property prefixes, safe `.days.round(0)` Duration formulas, uppercase `ASC`/`DESC` sorting, and valid YAML quoting.

</details>

---

## Quick Start

Pick **one** install method per agent so you do not load duplicate copies.

<details open>
<summary><strong>Any Agent: <code>bunx skills</code> (editable files)</strong></summary>

```bash
bunx skills add phorde/my-skills
bunx skills add phorde/my-skills -a claude-code

# npm fallback
npx skills add phorde/my-skills
```

</details>

<details>
<summary><strong>Claude Code (plugin marketplace)</strong></summary>

```bash
claude plugin marketplace add phorde/my-skills
claude plugin install my-skills@phorde-skills
```

</details>

<details>
<summary><strong>Codex CLI (plugin manifest)</strong></summary>

```bash
codex plugin marketplace add phorde/my-skills
codex plugin add my-skills@phorde-skills
```

</details>

<details>
<summary><strong>Local Clone + Symlinks (CI-validated)</strong></summary>

```bash
git clone https://github.com/phorde/my-skills.git ~/projects/skills
cd ~/projects/skills

# Validate all 48 skills, real tiktoken counts, and zero private leaks
uv run scripts/validate-skills.py --expect-count 48 --skip-harnesses --budget --check-private-leaks

# Plain Python 3 (install pyyaml and tiktoken for exact BPE counts)
python3 -B scripts/validate-skills.py --expect-count 48 --skip-harnesses --budget --check-private-leaks

# Sync symlinks across harness directories listed in catalog.yaml
uv run scripts/validate-skills.py --sync-links
```

</details>

<details>
<summary><strong>OpenCode Least-Privilege Profiles</strong></summary>

[`catalog.yaml`](catalog.yaml) ships ready-to-adapt `opencode_profiles` allowlists so `explorer`, `implementer`, `reviewer`, and `designer` agents only see the skills for their role. Pair with `scripts/opencode/skill-origin/` to ensure every loaded skill resolves to an approved entrypoint.

</details>

---

## What Stays Out of This Repo

Keeping the list small takes saying no. Full inclusion rules live in [`SCOPE.md`](SCOPE.md).

| Excluded Category | Reason |
| :--- | :--- |
| **Hundreds of SaaS API wrappers** | Belong in MCP servers or vendor plugins, not always-loaded skill prompts. |
| **Heavy ceremony frameworks** | Rigid multi-stage processes hide simple bugs and inflate token bills. |
| **Framework-of-the-week tutorials** | Age fast and crowd out durable engineering habits. |
| **Verbatim copied skill packs** | Every file follows one compact standard; genuine curated upstreams are SHA-pinned in [`UPSTREAM.json`](UPSTREAM.json). |
| **Personal server runbooks** | Private hosts, internal domains, and credentials stay in a local overlay outside Git. |

---

## Adapting This Suite to Your Workflow

Five quick adjustments let you customize the catalog without fighting upstream merges:

1. **Add `GLOSSARY.md` and keep `AGENTS.md` short.**
   List exact domain nouns and banned synonyms in `GLOSSARY.md` (`spec-tdd`) and keep `AGENTS.md` under 120 lines (`instruction-craft`). Shorter shared vocabulary cuts ambiguity on every turn.
2. **Keep private workflows in a local overlay.**
   Leave this clone clean as your public upstream. Put internal deploys, company domains, or personal routines in `~/.config/<team>-skills-overlay/skills/` and merge both paths only in your local symlinks or validator.
3. **Expose only the role slice each agent needs.**
   Solo work can mount all 48 skills (1,366 compact / 3,028 XML tokens). Multi-agent setups should map `explorer`, `implementer`, `reviewer`, and `designer` allowlists from `catalog.yaml`.
4. **Tune the CI limits for your org.**
   In a fork, adjust `--max-lines`, `--max-bytes`, `--max-desc-bytes`, and `--deny-pattern` in [`scripts/validate-skills.py`](scripts/validate-skills.py) to match your own budget and banned internal terms.
5. **Prune monthly with `workflow-retro`.**
   Notice which skills actually caught bugs or saved retries. Move mechanical rules into lint checks or scripts (`script-first-ops`), and delete skills nobody triggers.

---

## Contributing & Credits

- **Star the repo:** if this saves you tokens or avoids a bad refactor, a ⭐ helps other developers find it.
- **Propose a skill:** open an issue with [Propose a Skill](.github/ISSUE_TEMPLATE/propose-skill.md), starting with the real failure you hit.
- **Open a PR:** follow [`CONTRIBUTING.md`](CONTRIBUTING.md) and pass `validate-skills.py --budget --check-private-leaks` and `unittest`.
- **Translations:** PRs keeping [`README.pt-BR.md`](README.pt-BR.md) and [`README.zh-CN.md`](README.zh-CN.md) aligned are welcome.
- **Credits:** curated upstream repos and conceptual influences are tracked in [`UPSTREAM.json`](UPSTREAM.json).

<div align="center">
  <br />
  <sub><a href="LICENSE">MIT License</a>. Individual upstream skills keep the license stated in their frontmatter.</sub>
</div>
