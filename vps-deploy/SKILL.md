---
name: vps-deploy
description: Canonical deployment and production lifecycle engine on VPS marvin (ARM64). Use whenever deploying, updating, onboarding, checking health, or rolling back any web application or microservice on the VPS. Enforces GitOps push-to-deploy, native ARM64 compilation, immutable GHCR @sha256 digests, Tailnet-first Caddy routing, and the official `deploy` CLI.
license: MIT
metadata:
  author: phorde
  version: 1.1.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-11-29'
  local_changes: Marvin ARM64 GitOps -> GHCR @sha256 -> deploy/register-route workflow.
---

# VPS Deployment & Production Lifecycle Engine

Canonical runbook and operating interface for application deployment on VPS `marvin` (`phorde.com.br`).

## 1. Architectural Invariants (Non-Negotiable)

1. **VPS Runs, CI Compiles:** Heavy compilation, Docker builds, and test suites run on GitHub Actions native ARM64 runners (`ubuntu-24.04-arm`). Never build production images on the VPS.
2. **Loopback Binding Only:** All containers bind strictly to `127.0.0.1:<port>:<container-port>` (never `0.0.0.0`). Caddy handles TLS (`cloudflare_tls` DNS-01) and reverse-proxying.
3. **Tailnet-First Routing:** `/usr/local/bin/register-route` defaults to `--tailscale-only` (`import tailscale_only` + `import cloudflare_tls`). Use `--public` strictly for intentionally internet-exposed apps, and `--force` only when intentionally overwriting an existing route. Routes always run `caddy validate` (with `cloudflare.env`) before reload.
4. **Universal Immutable `@sha256:` Digests:** `deploy run` enforces verified `@sha256:<64hex>` digests across all apps, resolves `sha-<40hex>` tags via `org.opencontainers.image.revision` + `RepoDigests`, rejects `:latest`, and persists `APP_IMAGE=<digest>` atomically into `.env`.
5. **No Heavy PaaS Panels:** Zero Dokploy, Coolify, Portainer, or CapRover. Keep declarative Compose + `deploy`.
6. **3-Layer Health-Gate & Post-Rollback Verification:** Every rollout verifies (1) Container health/status, (2) Loopback HTTP (`127.0.0.1:<port>` `/api/health` or `/`), and (3) Caddy TLS smoke check. On failure, `rollback_trap` restores `APP_IMAGE`, restarts previous compose state, runs a post-rollback health check, and writes `.deploy-state.json`.

## 2. Official CLI Reference (`/usr/local/bin/deploy` & `register-route`)

| Command | Purpose |
| :--- | :--- |
| `deploy init [--public] <path> <subdomain> <port>` | Creates `~/apps/<app>/{docker-compose.yml,.env}`, registers Caddy route (`--tailscale-only` default), and installs hardened `.github/workflows/deploy.yml`. |
| `deploy run <app> <image-ref>` | Deploys immutable `@sha256:` / verified `sha-<40hex>` image with `flock`, 3-layer health-gate, `.env` `APP_IMAGE` persistence, and atomic rollback. |
| `deploy status <app>` | Shows `.deploy-state.json`, container health, and recent Compose logs. |
| `deploy rollback <app>` | Rolls back deterministically to `.previous.digest // .previous.image`. |
| `deploy list` | Lists all `~/apps/*` stacks, ports, Caddy subdomains, images, and status. |
| `register-route [--tailscale-only\|--public] [--force] <subdom> <port>` | Validates subdomain/port, prevents port collisions, generates hardened Caddy config, and runs `caddy validate` before reloading. |

## 3. Onboarding & GitOps Delivery Flow

Onboard a new service in `~/projects/<nome>`:
```bash
deploy init ~/projects/<nome> <subdominio> <porta-local-livre>
# Pass --public strictly if public Internet exposure (with CF Access) is intended.
```

Generated Compose files require `APP_IMAGE` explicitly (no `:latest` fallback) and include memory limits (`mem_limit: 512m`). Generated GitHub Actions workflows build on `ubuntu-24.04-arm`, push to GHCR, capture `steps.build.outputs.digest`, connect over ephemeral Tailscale, stream the registry token over stdin (`docker login --password-stdin`), and execute `deploy run <app> ghcr.io/<repo>@sha256:<digest>`.

## 4. Diagnostics & Emergency Rollback

```bash
deploy status <app>
deploy rollback <app>
cd ~/apps/<app> && docker compose logs -f --tail=100
```
