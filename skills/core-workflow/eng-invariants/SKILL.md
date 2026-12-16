---
name: eng-invariants
description: Core software engineering invariants across backend, frontend, CLI, and systems code. Enforces high cohesion/low coupling, pure domain cores with explicit I/O shells, strict boundary validation, idempotency, state machines, structured errors, and balanced testing pyramids. Use alongside api-design.
license: MIT
metadata:
  version: 1.1.0
  upstream: Local
  last_synced: '2026-11-29'
  local_changes: Added scripts/engineering-db-gate.py deterministic check reference.
---

# Software Engineering Fundamentals

Apply durable engineering principles before coding or refactoring across Python, TypeScript/Bun, SQL, and shell tooling. Canonical cross-project backing standard: `/home/ubuntu/projects/engineering-handbook` (`standards/software-engineering-standard.md`, `policies/language-and-technology-selection.md`).

## 1. Architecture, Cohesion & Dependency Direction

- **Functional Core, Imperative Shell:** Keep business rules, parsers, state transitions, and pricing/clinical logic in pure, deterministic functions; push filesystem, network, clocks, and DB side effects to narrow outer adapters.
- **High Cohesion, Low Coupling:** Group code that changes together (`module` per capability, not `controllers/` + `helpers/` scatter). Keep module surfaces small. See [Simplify within the existing contract](#simplify-within-the-existing-contract).
- **One Direction of Dependencies:** Domain code must never import transport frameworks (`FastAPI`, `NextRequest`) or CLI parsers.

## 2. Correctness, Boundaries & Failure Modes

- **Validate Once at Trust Boundaries:** Parse untrusted inputs (HTTP payloads, webhooks, CLI flags, env vars, third-party JSON, Markdown frontmatter) into typed schemas (`zod`, `pydantic`, `dataclass`); trust validated types internally.
- **Fail Loudly, Never Silently:** Preserve stack traces/context (`raise ... from exc`), avoid empty `catch`/`except: pass`, and return explicit typed errors or exit codes at boundaries.
- **Explicit State Machines over Boolean Soup:** Replace combinations like `isLoading && !isError && isDone` with a single discriminated state (`"idle" | "running" | "healthy" | "rolled_back" | "failed"`).
- **Idempotency & Concurrency Guards:** Protect shared filesystem/DB mutations with atomic `tempfile + fsync + os.replace`, file locks (`fcntl.flock`), unique DB constraints, or idempotency keys rather than TOCTOU check-then-act sequences.

## 3. Code Hygiene & Dependency Discipline

- **Single Logic Source:** Parameterize variants via lookup tables or shared helpers instead of copy-pasted `if/elif` branches.
- **Minimize External Dependencies:** Standard libraries (`sqlite3`, `fcntl`, `hashlib`, `node:crypto`) beat fragile thin npm/PyPI packages, especially on ARM64 Linux servers.
- **Observability by Default:** Emit structured, redacted logs and health endpoints reporting real state (not hardcoded `ok`); never log tokens, cookies, or PHI.

## 4. Testing Pyramid & Refactoring Discipline

- **Unit Tests (Fast, Deterministic):** Cover pure logic, edge cases, invariants, and error branches.
- **Integration Tests (Real Boundaries):** Exercise real SQLite/Postgres queries, subprocess CLI exit codes, HTTP handlers, and atomic lock/rollback behavior instead of tautological mocks.
- **Minimal E2E / Smoke Gates:** Verify critical end-to-end user journeys before release; run full typecheck, test suite, and build cleanly without relaxed assertions.
- Use `verify-gate` to plan non-trivial verification.
- Run the deterministic static gate `python3 ~/projects/skills/scripts/engineering-db-gate.py <repo>` to catch unparameterized SQL, `SELECT *`, unguarded DDL, empty `catch {}`/`except: pass`, missing API boundary validation, and unindexed FKs.

## Simplify within the existing contract

- Hide data representations, vendor details and coordination behind a narrow domain interface. Keep concepts that change together in one module.
- Remove pass-through layers once callers and extension points are understood. Keep names and boundaries that clarify intent or make failures testable.
- Preserve observable outputs, errors, side effects and ordering. Verify normal, edge and failure cases at the existing entry points.
