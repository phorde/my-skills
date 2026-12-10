# my-skills

Canonical master repository (`phorde/my-skills`) for autonomous agent skills across full-stack engineering, clinical AI safety, spec-driven development, databases, technical communication, and VPS architecture.

Curated under Akita-style signal-over-noise discipline: high-value upstream skills retain official fidelity (`frontend-ui-ux`, `vercel-react-best-practices`, `postgres-best-practices`, `mcp-builder`, `obsidian-markdown`, `obsidian-bases`, `agent-browser`) alongside scar-driven Marvin engineering/operations skills.

Shared across all AI agent harnesses on this machine (Antigravity / 4x T3 profiles, OpenCode, Claude Code, Codex, and Gemini CLI). Each harness's `skills/` directory holds per-skill symlinks pointing into `/home/ubuntu/projects/skills/<skill-name>` so editing a skill once updates every tool immediately while keeping harness-native directories isolated.

---

## Skills Catalog (29 Curated Skills)

| Skill | Category | Trigger / Purpose |
| :--- | :--- | :--- |
| **`accessibility-engineering`** | Frontend & A11y | WCAG 2.2 AA auditing and remediation (`@axe-core/cli`, `pa11y`, keyboard, screen readers). |
| **`agent-browser`** | Web Automation & E2E | Headless/headed Chromium automation CLI (`agent-browser`, fallback outside T3 `preview_*`). |
| **`api-and-interface-design`** | Architecture & API | Contract-first REST/GraphQL/module boundaries, error envelopes, idempotency keys, and safe deprecation. |
| **`brain-artifacts`** | Knowledge & Brain | Publishes HTML-safe OKF Markdown reports and dossiers into `brain/artifacts/` for offline rendering. |
| **`codemap`** | Codebase Exploration | Generates incremental hierarchical `codemap.md` atlases backed by `.slim/codemap.json` hashing (`bun`/`node`). |
| **`critical-thinking-guards`** | Meta-Cognitive | Combines Step-Back (anti-patch stacking) and De-Anchoring (inferring principles over example copying). |
| **`database-fundamentals`** | Data & Storage | Relational modeling (3NF), ACID transactions, B-Tree/GIN/FTS5 indexing, `EXPLAIN`, SQLite WAL, and backup verify. |
| **`database-migrations`** | Data & Backend | Zero-downtime DDL schema evolution (expand-and-contract, concurrent indexes, batched backfills). |
| **`deep-modules`** | Software Architecture | Ousterhout deep modules: small interfaces hiding complex internals; eliminates pass-through classes. |
| **`deterministic-pipelines`** | Engineering & Automation | Reproducible transformations, incremental builds, content-addressed caching and bounded model inference. |
| **`elephant-goldfish`** | Review Architecture | Dual-agent full-context builder (Elephant) vs clean zero-history reviewer (Goldfish). |
| **`frontend-ui-ux`** | Frontend Engineering | Design-system-first (`shadcn/ui` + Radix + Lucide), Dark/Light Tailwind v4 tokens (`#155dfc`), Operate-mode craft floor, and anti-slop checks. |
| **`interactive-content-engineering`** | Interactive Publishing | Typed component registries, scientific visualization, simulations, audio, accessible fallbacks and deterministic export. |
| **`mcp-builder`** | Agent Tooling | Production Python (`FastMCP`) and TypeScript (`@modelcontextprotocol/server` v2) MCP design, testing, and evals. |
| **`obsidian-bases`** | Knowledge & PKM | `.base` YAML views (`table`, `cards`, `list`, `kanban`, `map`), filters, Duration math, and summaries. |
| **`obsidian-markdown`** | Knowledge & PKM | Obsidian Flavored Markdown wikilinks, embeds, callouts, properties, and Brain Vault artifact separation. |
| **`performance-optimization`** | Performance | Measurement-first optimization workflow, Core Web Vitals, N+1/index diagnostics, and Keep-or-Revert discipline. |
| **`postgres-best-practices`** | Data & Postgres | Prioritized PostgreSQL/Neon/Supabase query, indexing, RLS, locking, and connection-pooling guides. |
| **`pr-audit`** | Review Gate | Hostile-change static gate, claim ledger, regression-leak triggers, security fix verification, and landing workflow. |
| **`security-audit`** | Security & Compliance | Threat modeling, injection, auth/tenant isolation, supply-chain/CI review, adversarial verification, and secrets/PHI hygiene. |
| **`simplify`** | Code Health | Preserves behavior while reducing accidental complexity, nesting, and dead code across stacks. |
| **`software-engineering-fundamentals`** | Software Architecture | Pure core/imperative shell, boundary validation, state machines, idempotency, static DB/code gate, and testing pyramid invariants. |
| **`spec-driven-tdd`** | Architecture & Process | Evidence-based stack selection, parametric modeling, adaptive specification architecture, and risk-proportionate TDD. |
| **`systematic-debugging`** | Diagnostics & Quality | Four-phase scientific root-cause investigation before any patch. |
| **`technical-communication`** | Writing & Reporting | ASD-STE100 (~80%) clarity (`pt-BR` human replies / English contracts), 6-state taxonomy, and evidence discipline. |
| **`vercel-react-best-practices`** | Frontend & Next.js | Prioritized React 19 & Next.js App Router performance, RSC boundary, and bundle rules. |
| **`verification-planning`** | QA & Verification | Project-specific test plans, negative/edge assertions, and post-edit evidence gates. |
| **`vps-deploy`** | Operations & DevOps | GitOps ARM64 build -> GHCR `@sha256:` -> hardened `deploy` / Tailnet-first `register-route` lifecycle on `marvin-vps`. |
| **`worktrees`** | Git Engineering | Isolated Git worktrees for parallel agent lanes without branch collisions. |

---

## Institutional Gates & Upstream Provenance

- **`UPSTREAM.json`**: Tracks pinned upstream repositories, commit SHAs, licenses, local adaptations, and pruned skills.
- **`scripts/validate-skills.py`**: Validates strict YAML frontmatter, `agentskills.io` schema fields, `SKILL.md` size/line budgets (`<= 220L`, `<= 10 KB`), internal relative links, `UPSTREAM.json` coverage, and 0 broken symlinks across all harnesses.
- **`scripts/engineering-db-gate.py`**: Read-only static analyzer for Python/TS/SQL/Prisma repos detecting unparameterized SQL interpolation, `SELECT *`, unguarded destructive DDL, empty `catch {}`/`except: pass`, missing API boundary validation markers, and unindexed foreign keys.

```bash
python3 scripts/validate-skills.py
python3 -m unittest discover -s scripts -p "test_*.py"
cd codemap/scripts && bun test codemap.test.ts
```

---

## Consumer Harnesses

| Harness | Skills Directory | Link Type |
| :--- | :--- | :--- |
| **Shared / Agent Standard** | `~/.agents/skills/` | Per-skill symlink |
| **OpenCode** | `~/.config/opencode/skills/` | Per-skill symlink (+ local `oh-my-opencode-slim/`) |
| **Claude Code** | `~/.claude/skills/` | Per-skill symlink |
| **Codex** | `~/.codex/skills/` | Per-skill symlink (+ built-in `.system/`) |
| **Gemini / Antigravity** | `~/.gemini/config/skills/` | Per-skill symlink (linked by all 4 T3 AGY profiles) |
| **Quick Alias** | `~/skills` | Directory symlink -> `/home/ubuntu/projects/skills` |

---

## Synchronizing All Harnesses

```bash
REPO="/home/ubuntu/projects/skills"
HARNESS_DIRS=(
  "$HOME/.agents/skills"
  "$HOME/.config/opencode/skills"
  "$HOME/.claude/skills"
  "$HOME/.codex/skills"
  "$HOME/.gemini/config/skills"
)

for h in "${HARNESS_DIRS[@]}"; do
  mkdir -p "$h"
  find "$h" -maxdepth 1 -xtype l -delete
  for skill in "$REPO"/*/; do
    [[ -f "${skill}SKILL.md" ]] || continue
    name="$(basename "$skill")"
    ln -sfn "${skill%/}" "$h/$name"
  done
done
python3 "$REPO/scripts/validate-skills.py"
```
