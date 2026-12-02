# my-skills

Canonical master repository (`phorde/my-skills`) for autonomous agent skills across full-stack engineering, clinical AI safety, spec-driven development, databases, technical communication, and VPS architecture.

Curated under Akita-style signal-over-noise discipline: high-value upstream skills retain official fidelity (`ui-craft`, `react-audit`, `pg-tuning`, `mcp-builder`, `vault-md`, `vault-bases`, `agent-browser`) alongside scar-driven Marvin engineering/operations skills.

Shared across all AI agent harnesses on this machine (Agent Standard, OpenCode, Claude Code, Codex, Gemini, and Antigravity CLI). Each harness's `skills/` directory holds per-skill symlinks pointing into `/home/ubuntu/projects/skills/<skill-name>` so editing a skill once updates every tool immediately while keeping harness-native directories isolated.

---

## Skills Catalog (30 Curated Skills)

| Skill | Category | Trigger / Purpose |
| :--- | :--- | :--- |
| **`a11y-audit`** | Frontend & A11y | WCAG 2.2 AA auditing and remediation (`@axe-core/cli`, `pa11y`, keyboard, screen readers). |
| **`agent-browser`** | Web Automation & E2E | Headless/headed Chromium automation CLI (`agent-browser`, fallback outside T3 `preview_*`). |
| **`api-design`** | Architecture & API | Contract-first REST/GraphQL/module boundaries, error envelopes, idempotency keys, and safe deprecation. |
| **`brain-artifacts`** | Knowledge & Brain | Publishes HTML-safe OKF Markdown reports and dossiers into `brain/artifacts/` for offline rendering. |
| **`codemap`** | Codebase Exploration | Generates incremental hierarchical `codemap.md` atlases backed by `.slim/codemap.json` hashing (`bun`/`node`). |
| **`step-back`** | Meta-Cognitive | Combines Step-Back (anti-patch stacking) and De-Anchoring (inferring principles over example copying). |
| **`db-design`** | Data & Storage | Relational modeling (3NF), ACID transactions, B-Tree/GIN/FTS5 indexing, `EXPLAIN`, SQLite WAL, and backup verify. |
| **`db-migrate`** | Data & Backend | Zero-downtime DDL schema evolution (expand-and-contract, concurrent indexes, batched backfills). |
| **`dep-audit`** | Supply Chain | Gate dependency changes against trusted sources, install hooks and lockfile drift. |
| **`deep-modules`** | Software Architecture | Ousterhout deep modules: small interfaces hiding complex internals; eliminates pass-through classes. |
| **`dual-review`** | Review Architecture | Dual-agent full-context builder (Elephant) vs clean zero-history reviewer (Goldfish). |
| **`ui-craft`** | Frontend Engineering | Design-system-first (`shadcn/ui` + Radix + Lucide), Dark/Light Tailwind v4 tokens (`#155dfc`), Operate-mode craft floor, and anti-slop checks. |
| **`marvin-finish`** | Merge Gate | Verify the exact candidate SHA and reject unfinished work or weakened coverage. |
| **`mcp-builder`** | Agent Tooling | Production Python (`FastMCP`) and TypeScript (`@modelcontextprotocol/server` v2) MCP design, testing, and evals. |
| **`vault-bases`** | Knowledge & PKM | `.base` YAML views (`table`, `cards`, `list`, `kanban`, `map`), filters, Duration math, and summaries. |
| **`vault-md`** | Knowledge & PKM | Obsidian Flavored Markdown wikilinks, embeds, callouts, properties, and Brain Vault artifact separation. |
| **`perf-audit`** | Performance | Measurement-first optimization workflow, Core Web Vitals, N+1/index diagnostics, and Keep-or-Revert discipline. |
| **`pg-tuning`** | Data & Postgres | Prioritized PostgreSQL/Neon/Supabase query, indexing, RLS, locking, and connection-pooling guides. |
| **`pr-audit`** | Review Gate | Hostile-change static gate, claim ledger, regression-leak triggers, security fix verification, and landing workflow. |
| **`reflect`** | Session Review | Propose one evidence-backed improvement after a session. |
| **`security-audit`** | Security & Compliance | Threat modeling, injection, auth/tenant isolation, supply-chain/CI review, adversarial verification, and secrets/PHI hygiene. |
| **`simplify`** | Code Health | Preserves behavior while reducing accidental complexity, nesting, and dead code across stacks. |
| **`eng-invariants`** | Software Architecture | Pure core/imperative shell, boundary validation, state machines, idempotency, static DB/code gate, and testing pyramid invariants. |
| **`spec-tdd`** | Architecture & Process | Evidence-based stack selection, parametric modeling, single-doc `PRD.md`, and Red-Green-Refactor execution. |
| **`root-debug`** | Diagnostics & Quality | Four-phase scientific root-cause investigation before any patch. |
| **`tech-write`** | Writing & Reporting | ASD-STE100 (~80%) clarity (`pt-BR` human replies / English contracts), 6-state taxonomy, and evidence discipline. |
| **`react-audit`** | Frontend & Next.js | Prioritized React 19 & Next.js App Router performance, RSC boundary, and bundle rules. |
| **`verify-gate`** | QA & Verification | Project-specific test plans, negative/edge assertions, and post-edit evidence gates. |
| **`vps-deploy`** | Operations & DevOps | GitOps ARM64 build -> GHCR `@sha256:` -> hardened `deploy` / Tailnet-first `register-route` lifecycle on `marvin-vps`. |
| **`worktrees`** | Git Engineering | Isolated Git worktrees for parallel agent lanes without branch collisions. |

---

## Institutional Gates & Upstream Provenance

- **`UPSTREAM.json`**: Tracks pinned upstream repositories, commit SHAs, licenses, local adaptations, and pruned skills.
- **`scripts/validate-skills.py`**: Validates strict YAML frontmatter, `agentskills.io` schema fields, `SKILL.md` size/line budgets (`<= 150L`, `<= 10 KB`), internal relative links, `UPSTREAM.json` coverage, and 0 broken symlinks across all harnesses.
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
| **Gemini** | `~/.gemini/config/skills/` | Per-skill symlink |
| **Antigravity CLI** | `~/.gemini/antigravity-cli/skills/` | Per-skill symlink |
| **Quick Alias** | `~/skills` | Directory symlink -> `/home/ubuntu/projects/skills` |

T3 Antigravity profiles alias the Gemini and Antigravity CLI directories.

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
  "$HOME/.gemini/antigravity-cli/skills"
)

for h in "${HARNESS_DIRS[@]}"; do
  mkdir -p "$h"
  for link in "$h"/*; do
    [[ -L "$link" && ! -e "$link" ]] || continue
    target="$(readlink -f "$link" || true)"
    case "$target" in "$REPO"/*) rm -- "$link" ;; esac
  done
  for skill in "$REPO"/*/; do
    [[ -f "${skill}SKILL.md" ]] || continue
    name="$(basename "$skill")"
    if [[ -L "$h/$name" && "$(readlink -f "$h/$name")" == "${skill%/}" ]]; then
      continue
    fi
    ln -sT "${skill%/}" "$h/$name" || exit 1
  done
done
python3 "$REPO/scripts/validate-skills.py"
```
