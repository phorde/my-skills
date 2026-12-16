---
name: api-design
description: Guides stable API and interface design. Use when designing APIs, module boundaries, or any public interface. Use when creating REST or GraphQL endpoints, defining type contracts between modules, or establishing boundaries between frontend and backend.
license: MIT
metadata:
  version: 2.0.0
  upstream: UPSTREAM.json (e997ac5)
  last_synced: '2026-11-29'
  local_changes: Replaced deprecation-and-migration link with Deprecation/Sunset + db-migrate; split worked patterns to references/idempotency-and-patterns.md.
---

# API and Interface Design

Design stable, contract-first interfaces that are hard to misuse across REST APIs, GraphQL schemas, module boundaries, and component props. Canonical cross-project backing standard: `/home/ubuntu/projects/engineering-handbook` (`standards/software-engineering-standard.md`).

Read [references/idempotency-and-patterns.md](references/idempotency-and-patterns.md) for worked idempotency, REST pagination/PATCH, and TypeScript discriminated-union/branded-ID patterns.

## Core Principles

1. **Hyrum's Law:** Every observable behavior (quirks, error wording, ordering, timing) becomes a de facto contract. Expose intentionally, avoid leaking internals, emit `Deprecation` + `Sunset` HTTP headers, and pair breaking removals with additive expand-and-contract (`../db-migrate/SKILL.md`).
2. **One-Version Rule:** Extend additively (optional fields) instead of forking incompatible versions or mutating existing field types.
3. **Contract First:** Define typed request/response/module contracts (`zod`, `pydantic`, TypeScript interfaces) before writing implementation.
4. **Consistent Error Semantics:** Use one uniform error envelope across all endpoints (`{ error: { code, message, details? } }`) mapped cleanly to HTTP status codes (`400`, `401`, `403`, `404`, `409`, `422`, `500` without leaking internals).
5. **Validate Once at Boundaries:** Parse and validate HTTP inputs, form submissions, env config, and third-party API payloads (always treat external responses as untrusted data) at system edges; trust validated types internally.
6. **Predictable Naming:** Plural nouns without verbs (`GET /api/tasks`, `POST /api/tasks`), `camelCase` JSON/query params, `is`/`has`/`can` booleans, `UPPER_SNAKE` enums.
7. **Honour `Idempotency-Key`:** Derive keys from client/initiating intent (never UUID/timestamp per retry), claim atomically via unique DB constraint, reject mismatched payloads (`422`), handle in-flight duplicates deliberately (`409` / wait / `202`), persist intent before external calls, and retain keys past the longest retry/DLQ window.

## Red Flags

- Endpoints returning inconsistent error shapes or missing pagination on list routes
- Verbs in REST paths (`/api/createTask`) or breaking changes to existing fields
- Validation scattered inside internal helpers instead of system boundaries, or unvalidated third-party responses
- `SELECT` before `INSERT` for idempotency keys, per-attempt key generation, or short key TTLs

## Verification Checklist

- [ ] Every endpoint/module boundary has typed input and output schemas
- [ ] Uniform error envelope + boundary-only validation (including third-party payloads)
- [ ] List endpoints paginated; new fields strictly additive/optional
- [ ] State-changing endpoints honour `Idempotency-Key` atomically (unique constraint + payload hash check) or document non-idempotency
