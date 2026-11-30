# Security Audit Detailed Protocol (Phases 3–6)

Extended boundary inventory, adversarial testing patterns, verification workflow, and finding schema for `security-audit`.

## Phase 3: 12-Domain Manual Boundary Audit

Follow data and authority end to end across all applicable surfaces:

1. **Authentication/session:** token creation, validation, expiry, revocation, replay, fixation, audience/issuer, constant-time comparison, secure storage.
2. **Authorization/capabilities:** deny by default; check object/tenant scope on every read and write; admin/root boundaries; confused deputy; mass assignment; TOCTOU between check and use.
3. **Tenant/data isolation:** identity tuple on storage/index/cache/search/file paths; partial/missing scope fails closed; no cross-user inference via counts, errors, logs, embeddings, backups, handoffs, or background jobs.
4. **Injection:** shell/argument, SQL/query, template, path traversal/symlink, header/host, SSRF, URL redirect, CRLF/log, regex, deserialization, archive, prompt/tool, HTML/JS, and formula injection.
5. **Secrets/privacy:** collection minimization, sanitizer boundary, logs/errors, telemetry, crash dumps, exports/backups, test fixtures, config, process env, command line, browser storage, retention/deletion.
6. **Execution/extensibility:** subprocess allowlists and argv separation, plugins/hooks/MCP/tools, dynamic loading, update channels, file permissions, sandbox escape, inherited environment, working directory, cleanup.
7. **Persistence/integrity:** transactions, atomic writes, path ownership, migration rollback, backup/restore validation, symlink races, concurrent writers, audit attribution, tamper evidence, destructive-operation guards.
8. **Network/web:** bind defaults, TLS assumptions, auth middleware coverage, host validation, CORS/CSRF, request/body/time limits, redirects, proxy trust, webhook signatures/replay, error disclosure, cache behavior.
9. **Cryptography/randomness:** established primitives, CSPRNG, nonce/key use, algorithm agility, certificate validation, signature verification, no custom crypto or insecure fallback.
10. **Availability:** bounded input, queues/tasks, recursion, regex, allocation, decompression, concurrency, retries/backoff, rate limits, timeouts, locks, cardinality, disk growth, cancellation.
11. **Supply chain/CI/release:** dependency intent/provenance, build scripts, lifecycle hooks, workflow permissions, untrusted checkout with secrets, action pinning, artifact signing/checksums, tag/version integrity, deploy credentials, rollback.
12. **Malicious-code review:** covert networking, credential discovery, obfuscation, encoded payloads, delayed/conditional activation, debug/admin bypasses, hidden accounts/keys, persistence, destructive behavior, data staging/exfiltration, anti-analysis, or tests concealing these paths.

Do not mark a boundary safe merely by naming a sanitizer, middleware, or typed wrapper. Verify every route to the sink actually passes through it and fails closed.

## Phase 4: Adversarial Tests

Design focused synthetic tests from the threat model:
- Unauthenticated, wrong-role, wrong-tenant, missing/partial identity, stale or revoked credential (plus a legitimate control case so blanket deny is not mistaken for authorization).
- Traversal, symlink, alternate encoding/case/normalization, oversized/malformed input, duplicate/conflicting fields, archive edge cases.
- Shell/query/template/prompt payloads that remain inert and cannot select a privileged tool or leak context.
- SSRF to inert loopback/private/link-local canaries with redirect and DNS/IP variants in isolated test networks.
- Concurrent check/use, retry, cancellation, crash/restart, rollback, and partial persistence.
- Queue/body/time/rate/disk bounds and deterministic failure behavior.

## Phase 5: Adversarial Verification & `needs-validation` Discipline

Every candidate finding must be challenged before entering the report by an independent verifier (or clean-slate re-derivation from source):
- Spawn a fresh verifier per candidate (when subagents exist) whose sole job is to **refute** the exploit path from source, handing over only the claim, exact evidence, and minimal context—never your reasoning.
- **Confirmed:** exploit path survives source verification.
- **`needs-validation`:** cannot be completed (missing environment, unread dependency, unreachable runtime). Never assign a severity or inflate into a finding; record exact missing fact, reason, and safe verification plan.
- **Rejected candidate:** disproven by upstream validation/boundary; drop from findings and log a one-line `(claim — disproof)` entry so false positives are not rediscovered.

## Phase 6: Finding Schema & Severity Calibration

Each finding requires: severity & confidence, affected asset/boundary, attacker prerequisites & realistic exploit path, exact code/config evidence, impact/blast radius, minimal clean remediation at the owning boundary, regression tests/verification, rollout concerns, and disclosure timing.

- **Severity levels:** `Critical` (practical unauth/low-priv RCE, secret/cross-tenant breach, release compromise, destructive impact), `High` (auth bypass, tenant data access, privilege escalation, injection, persistent compromise, major availability failure), `Medium` (constrained exploit or defense-in-depth gap), `Low` (limited hardening issue), `Informational` (evidence-backed observation, not a vulnerability).
- If Layer A demonstrably blocks an attack across all routes, missing Layer B is `Informational`/`Low` hardening unless Layer A coverage is incomplete.
- Fix confirmed findings one coherent boundary at a time, re-run scanners and full trusted gates once on the final changed candidate, and never weaken tests or policy to pass.
