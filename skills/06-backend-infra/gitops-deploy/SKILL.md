---
name: gitops-deploy
description: Run immutable GitOps deployments with digest pinning, reverse-proxy routing, rollback, and human setup wizards.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Public vendor-neutral generalization of GitOps @sha256 deploy lifecycle plus interactive human-only setup wizard.
---

# GitOps Deployment & Setup Wizards

Promote verified, immutable artifacts declaratively from Git to production—never via ad-hoc SSH edits or floating image tags.

## 1. Core Deployment Lifecycle
1. **Build once in CI:** compile natively for target arch (`amd64`/`arm64`), push to a container registry, and record the immutable `@sha256:<digest>` ([ci-pipelines](../ci-pipelines/SKILL.md), [container-hardening](../container-hardening/SKILL.md)).
2. **Declare desired state in Git:** update the service manifest/compose tag with the exact digest (never `:latest` or mutable branch tags).
3. **Apply atomically with health gate:** pull digest, start/swap container, wait for real `/health` readiness (DB + critical deps, not hardcoded `200 OK`), and switch reverse-proxy routing only once healthy.
4. **Verify live canary:** run post-deploy checks on HTTP status, critical API/SSE routes, static assets, and console/log error rates ([service-telemetry](../service-telemetry/SKILL.md)).
5. **Fast rollback:** keep the previous healthy `@sha256` digest recorded; roll back by redeploying the previous manifest/digest—never patching inside a running container.

## 2. Reverse-Proxy & Exposure Safety
- Default internal/admin tools to private mesh/VPN access (e.g., WireGuard/Tailscale) before exposing public ingress.
- Enforce TLS everywhere, explicit host allowlists, security headers, and strict rate limits on auth/write endpoints.
- Bind app ports to `127.0.0.1` or internal container networks; let the reverse proxy own public `80`/`443`.

## 3. Interactive Human-Only Setup Wizard
When onboarding requires steps **only a human can perform** (OAuth consent screens, DNS records, firewall consoles, secret rotation, one-off cutovers), generate a small interactive bash wizard (`setup-wizard.sh`) instead of dumping a 40-line prose checklist:
- Validate prerequisites upfront (`command -v`, env check, network reachability).
- Prompt step-by-step with exact console URLs/values, read secrets silently (`read -rs`), verify each completed step live before moving on, and support safe re-runs (idempotent).
- **Never echo, log, or commit secret values.**

## Red Flags
- Running `docker build` + `up -d` directly on a busy production host without digest pinning or health checks.
- Mixing schema destruction into the same release as app deploy ([db-migrate](../db-migrate/SKILL.md)).
- Shipping without a verified previous digest and tested rollback command.
