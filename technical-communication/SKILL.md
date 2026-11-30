---
name: technical-communication
description: ASD-STE100 (~80%) technical communication standard for human replies, operational runbooks, architecture dossiers, and code-adjacent documentation. Enforces short sentences, active voice, strict state taxonomy, verifiable file references, and zero sycophancy.
license: MIT
metadata:
  author: phorde
  version: 1.1.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-11-29'
  local_changes: ASD-STE100 (~80%) human reply and 6-state taxonomy rules.
---

# Technical Communication Standard (ASD-STE100 ~80%)

Write concise, unambiguous, verifiable engineering prose calibrated to Simplified Technical English principles (~80% ASD-STE100) in Brazilian Portuguese (`pt-BR`) for human communication and technical English for agent contracts, code comments, and commits.

## 1. Core Sentence & Structure Rules

- **Short Sentences:** Target one main clause per sentence (15–25 words max). Split compound instructions into numbered steps or flat bullets.
- **Active Voice & Imperative Actions:** Name the actor or lead with the verb (*"Execute `brain lint`"* rather than *"It is recommended that `brain lint` be executed"*).
- **One Terminology, One Meaning:** Use exact canonical identifiers (`marvin-vps`, `marvin-laptop`, `brain-engine`, `vps-handbook`) consistently; never invent synonyms mid-document.
- **Zero Fluff & Anti-Sycophancy:** Omit greetings, praise, filler transitions, and apologetic padding. Lead directly with state, facts, or decisions.

## 2. Language Routing Contract

| Audience / Artifact | Language | Style Rules |
| :--- | :--- | :--- |
| User replies, Brain Wiki notes (`00..40/`), runbooks | `pt-BR` | Direct ASD-STE100 (~80%); keep English technical terms, CLI flags, and YAML keys untranslated. |
| `AGENTS.md`, `contexts/*`, code, docstrings, git commits | English | Terse technical prose; Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`). |
| `brain/artifacts/*.md` reports | `pt-BR` | HTML-safe Markdown strictly (see `../brain-artifacts/SKILL.md`). |

## 3. Verification & Reporting Taxonomy

Never state test results, paths, or operational states from memory. Classify multi-track work explicitly using these 6 standardized states:

1. **`Implementado e validado`** — Code/config applied and live command/test/probe verified green after the last edit.
2. **`Implementado, mas ainda não validado`** — Applied on disk, pending runtime/reboot/external check (name the missing verification).
3. **`Proposto`** — Designed or specified without host mutation yet.
4. **`Em investigação`** — Root cause, telemetry, or trade-off still under measurement.
5. **`Bloqueado`** — Stopped by concrete technical, dependency, or capacity limit (cite the exact blocker).
6. **`Dependente de autorização`** — Paused intentionally until explicit user approval (e.g., destructive deletion, production push, external messaging, clinical/PHI mutation).

## 4. Citation & Safety Hygiene

- Use clickable Markdown links for local paths: `[filename](file:///abs/path)` or `[file.py](file:///abs/path#L10-L20)`.
- Report skipped, filtered, or mocked checks honestly with exact scope.
- Never print secrets, API tokens, raw private emails, financial balances, or patient PHI.
