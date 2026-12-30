---
name: test-harness
description: Design fast, reliable unit, integration, and contract tests with deterministic fixtures and zero brittle mocks.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Initial community-ready high-signal test suite design and anti-flakiness guide.
---

# High-Signal Test Harness

Write tests that **fail when real behavior breaks** and **stay green during safe refactors**. Reject coverage theater and brittle mock soup.

## 1. Choose the Right Layer
| Layer | Test What | Avoid |
|---|---|---|
| **Unit (ms)** | Pure rules, parsers, edge cases, state machines, invariants | Mocking internal helper methods or trivial getters |
| **Integration (fast)** | Real SQLite/Postgres, HTTP handlers, CLI exit codes, file locks, migrations | Replacing the DB with an in-memory dict that hides SQL bugs |
| **Contract / Property** | API schemas, backwards compatibility, round-trip serialization, fuzz invariants | Brittle byte-for-byte snapshots of volatile timestamps/IDs |
| **E2E / Smoke (few)** | Critical user journeys from normal entry points | Duplicating 100 unit-test permutations through a slow browser |

## 2. Write Tests That Catch Real Bugs
- **Arrange-Act-Assert** through the **public seam** (not private internals).
- **Red -> Green sanity:** for bug fixes and new rules, confirm the new test fails for the **expected reason** before applying the fix.
- **Test negative & boundary cases:** empty input, duplicates, max sizes, unauthorized roles, timeouts, partial failures, idempotent retries, and cross-tenant isolation.
- **One behavior per test:** descriptive names stating condition + expected outcome (`rejects_expired_token_with_401`).

## 3. Determinism & Anti-Flakiness Rules
- Inject clocks, randomness seeds, and temp directories (`tmp_path`, `mkdtemp`)—ban `sleep()` timing guesses, shared global state, or live external network calls in unit suites.
- Clean up resources reliably (`finally`/fixtures) and isolate parallel workers on unique ports/schemas/temp paths.
- Keep synthetic fixtures obviously fake (`test@example.invalid`, never real emails, tokens, or personal/patient data).

## 4. Red Flags
- Tests asserting only *"was called once"* on a mock while the real output is never checked.
- Weakening assertions, skipping failing tests, or inflating timeouts to hide race conditions.
- Re-running flaky CI blindly instead of diagnosing the shared state or timing assumption ([root-cause-debug](../root-cause-debug/SKILL.md)).

Pair with [delivery-gate](../../07-security-quality/delivery-gate/SKILL.md) to assemble release evidence.
