---
name: api-design
description: Design stable REST/GraphQL APIs, error envelopes, idempotency keys, pagination, and typed module contracts.
license: MIT
metadata:
  author: phorde
  version: 2.1.0
  upstream: UPSTREAM.json (e997ac5)
  last_synced: '2026-12-30'
  local_changes: Scrubbed private handbook reference; aligned cross-links to 06-backend-infra.
---

# API & Interface Design

Design stable, contract-first interfaces that are hard to misuse across REST APIs, GraphQL schemas, module boundaries, and service contracts.

Read [references/idempotency-and-patterns.md](references/idempotency-and-patterns.md) for worked idempotency, REST pagination/PATCH, and TypeScript discriminated-union/branded-ID examples.

## Core Principles
1. **Hyrum's Law:** every observable behavior (ordering, quirks, error wording, timing) becomes an implicit contract. Expose intentionally, avoid leaking internals, send `Deprecation` + `Sunset` headers, and pair breaking removals with expand-and-contract ([db-migrate](../db-migrate/SKILL.md), [release-lifecycle](../release-lifecycle/SKILL.md)).
2. **One-Version Rule:** evolve additively (optional fields) rather than mutating types or forking incompatible versions prematurely.
3. **Contract First:** define typed input/output schemas (`zod`, `pydantic`, OpenAPI, protobuf) before implementation.
4. **Uniform Error Envelope:** return one consistent shape (`{ error: { code, message, details? } }`) mapped cleanly to HTTP status codes (`400`, `401`, `403`, `404`, `409`, `422`, `500` with zero stack/secret leaks).
5. **Validate Once at Boundaries:** parse untrusted HTTP inputs, webhooks, env vars, and third-party API payloads at edges; trust validated types inside.
6. **Predictable Naming:** plural nouns without verbs (`GET /api/tasks`, `POST /api/tasks`), `camelCase` JSON/query fields (or consistent repo convention), `is`/`has`/`can` booleans, `UPPER_SNAKE` enums.
7. **Atomic `Idempotency-Key`:** derive keys from client intent (never fresh UUIDs per retry), claim atomically via unique DB constraint, reject mismatched payloads (`422`), handle in-flight duplicates deliberately (`409` / `202` / wait), persist intent before external calls, and retain keys past the longest retry/DLQ window.

## Red Flags
- Inconsistent error shapes or unpaginated list endpoints.
- Verbs in REST paths (`/api/createTask`) or silent breaking edits to existing fields.
- Validation scattered across internal helpers or unvalidated external responses.
- `SELECT` before `INSERT` for idempotency keys, per-attempt keys, or short key TTLs.

## Verification Checklist
- [ ] Every boundary has typed request and response schemas
- [ ] Uniform error envelope + edge-only validation (including third-party payloads)
- [ ] List endpoints paginated (keyset cursor preferred); additions strictly optional
- [ ] State-changing routes enforce atomic `Idempotency-Key` or explicitly document non-idempotency
