---
name: container-hardening
description: 'Harden Dockerfiles and Compose stacks: multi-stage builds, non-root, read-only FS, OOM limits, healthchecks.'
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Initial distilled container security and ARM64/AMD64 production hardening guide.
---

# Container Hardening

Build small, reproducible, least-privilege containers that survive memory pressure, restarts, and security audits across both `linux/arm64` and `linux/amd64`.

## 1. Dockerfile Hardening Rules
1. **Multi-stage builds:** keep compilers, dev headers, and package caches strictly in the build stage; copy only runtime artifacts into a minimal final image (`distroless`, `alpine`, or `slim`).
2. **Pin base images by digest:** use `image:tag@sha256:...` for reproducible, tamper-resistant builds (never floating `:latest`).
3. **Run as non-root:** create an explicit unprivileged UID/GID (`USER 10001:10001`), never `root`.
4. **No secrets in layers:** never put tokens in `ENV`, `ARG`, or `COPY .env`. Use BuildKit `--mount=type=secret` for private installs and runtime secret injection only.
5. **Deterministic `.dockerignore`:** exclude `.git`, `node_modules`, `.venv`, `.env*`, tests, and local caches to shrink build context and prevent leaks.
6. **Single clean PID 1:** use exec-form `ENTRYPOINT ["app"]` (or `tini` when spawning child processes) so `SIGTERM` shuts down gracefully.

## 2. Docker Compose Production Checklist
```yaml
services:
  app:
    image: ghcr.io/org/app@sha256:<digest>
    read_only: true
    tmpfs: ["/tmp:noexec,nosuid,size=64m"]
    cap_drop: ["ALL"]
    security_opt: ["no-new-privileges:true"]
    mem_limit: 512m
    pids_limit: 128
    restart: unless-stopped
    healthcheck:
      test: ["CMD-SHELL", "wget -qO- http://127.0.0.1:8080/health || exit 1"]
      interval: 30s
      timeout: 5s
      retries: 3
    networks: [app_net]
```
- **Isolate networks:** keep databases and caches on `internal: true` networks with zero published host ports (`127.0.0.1:` bind only when local host access is required).
- **Never mount `/var/run/docker.sock`** into untrusted app containers.
- **Explicit resource bounds:** set memory limits, log rotation (`max-size: 10m`, `max-file: 3`), and startup timeouts so one runaway service cannot starve the host.

## 3. Verification
- Build natively for target arch (`docker buildx build --platform linux/amd64,linux/arm64` when shipping multi-arch).
- Confirm non-root UID (`docker run --rm --entrypoint id <image>`), read-only boot, healthy status, clean `SIGTERM` stop, and image vulnerability scan ([security-audit](../../07-security-quality/security-audit/SKILL.md)).
- Pair with [gitops-deploy](../gitops-deploy/SKILL.md) and [service-telemetry](../service-telemetry/SKILL.md).
