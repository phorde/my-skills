---
name: service-telemetry
description: Add structured logs, metrics/SLOs, post-deploy HTTP/SSE canary checks, and blameless incident postmortems.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Initial distilled observability, canary verification, and blameless postmortem protocol.
---

# Service Telemetry, Canaries & Postmortems

Ship software you can actually diagnose at 3 a.m. without guessing or leaking sensitive data into logs.

## 1. Instrumentation Floor
- **Structured JSON logs:** include `timestamp` (UTC), `level`, `service`, `version/sha`, `request_id`/`trace_id`, `route`, `status`, and `duration_ms`. Ban raw `print`/`console.log` noise in hot paths.
- **Strict redaction:** strip `Authorization`, cookies, tokens, passwords, raw emails, billing data, and clinical/personal identifiers at the logger boundary.
- **Meaningful health endpoints:** `/health/live` confirms process loop responsiveness; `/health/ready` checks real DB/queue dependencies with short timeouts.
- **Golden signals (RED/USE):** track **Rate**, **Errors**, **Duration (p50/p95/p99)** per critical route, plus CPU, memory/OOM, disk, and queue depth. Tie alerts to user-impacting SLO burn—not noisy CPU spikes.

## 2. Post-Deploy Canary Watch
After every production deploy ([gitops-deploy](../gitops-deploy/SKILL.md)), run a bounded verification pass before declaring success:
1. Confirm target version/SHA responds on `/health/ready` (`200 OK`).
2. Exercise 1–3 critical read/safe routes (HTML, API JSON, SSE/WebSocket handshake, static assets) and verify zero `5xx` or broken chunk `404`s.
3. Inspect recent structured logs (last 2–5 min) for new exception classes, restart loops, memory climbs, or schema/serialization errors.
4. On browser-facing apps, verify zero uncaught console errors or failed critical requests ([agent-browser](../../05-design-ui/agent-browser/SKILL.md)).
5. If error rate or p95 breaches threshold -> **roll back to previous digest first**, then investigate.

## 3. Blameless Postmortem Template
Write one concise doc after any `P0`/`P1` outage or near-miss:
- **Summary & Impact:** exact UTC window, affected users/routes, severity.
- **Timeline:** factual UTC timestamps from trigger -> detection -> mitigation -> recovery.
- **Root Cause & Contributing Factors:** system/invariant gap, never "human error."
- **What Worked / Didn't Work:** honest notes on alerts, rollback speed, and runbooks.
- **Action Items:** concrete owners, due dates, and durable checks (alerts, tests, CI gates) fed into [workflow-retro](../../03-agent-engineering/workflow-retro/SKILL.md).
