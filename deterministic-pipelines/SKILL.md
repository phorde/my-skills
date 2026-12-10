---
name: deterministic-pipelines
description: Design or refactor recurring generation, extraction, validation, conversion, synchronization and batch workflows into reproducible scripts or existing tools instead of repeated LLM calls. Use when repeated prompts, manual artifact regeneration, expensive inference or inconsistent outputs suggest automation.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-10'
  local_changes: Deterministic-first, content-addressed incremental pipelines and measurable model-use boundaries.
---

# Deterministic-first pipelines

## 1. Decide where intelligence is needed

Inventory inputs, transformations, outputs, invariants, failure modes, recurrence and cost. Prefer, in order of fit: existing tool/configuration, library or CLI, small script, reusable pipeline, then model inference for irreducibly semantic or uncertain work. Do not create automation whose lifetime cost exceeds expected reuse.

| Operation | Preferred implementation |
|---|---|
| Parse, filter, sort, deduplicate, count, validate | Parser, schema, query or pure function |
| Derive diagrams, exercises, reports, indexes, formats | Parametric model, templates, compiler |
| Batch synchronize, migrate, audit dependencies | Versioned script, CLI or workflow |
| Classify ambiguous text, interpret evidence, create original explanations | Model/human judgment with structured inputs and verification |

A model may design the algorithm once; subsequent runs should execute it. Do not use a model as a parser, calculator, template engine, retry loop or substitute for a test. Do not mistake deterministic execution for correctness: verify semantics, provenance and edge cases.

## 2. Build the smallest reliable pipeline

1. Discover existing scripts, libraries and canonical data; reuse before building.
2. Define typed or schema-validated inputs/outputs and explicit versions. Separate pure transformations from filesystem, network and model effects.
3. Make ordering, locale, timezone, random seeds, tool versions and numerical tolerances explicit where material.
4. Use content hashes incorporating all relevant inputs, config, dependency/model versions and parameters. Avoid timestamps as cache identity. Protect sensitive inputs/outputs; do not expose hashes as authorization.
5. Recompute only invalidated units. Use atomic publication or transactional writes, idempotency, bounded retries and explicit error states. Design dry-run/check modes for mutating operations; validate plans before applying.
6. Keep outputs inspectable; record concise machine-readable manifests, counts, errors, duration and cache hits. Never report a failed or skipped stage as successful.
7. Test happy paths, negative cases, repeat execution, partial failure and invalidation. Verify representative output against independent ground truth or domain invariants.

For numerical/scientific work distinguish mathematical correctness, precision and reproducibility. For neural inference pin model/runtime and parameters, record generated artifact hashes, and cache accepted results; do not promise bitwise reproducibility across hardware.

## 3. Bound model use

If inference remains necessary, batch only compatible items; provide minimal relevant context, structured output and validation. Use targeted human/model review for ambiguity; never silently replace missing evidence with generated content. Keep secrets, PHI and private data local unless authorized. Record actual model calls/tokens when available, never fabricate savings.

## 4. Integrate and verify

Use project-supported runtimes and dependencies. Prefer Python/uv, Bun/TypeScript, SQL or native CLI where already established; do not mandate one language. Expose a repeatable command and document inputs, output paths, exit behavior and recovery. Add CI checks for deterministic artifacts when justified.

Invoke `spec-driven-tdd` for material contracts, `software-engineering-fundamentals` for boundaries, and `performance-optimization` for measured bottlenecks.

Report: previous manual/model work, new deterministic boundary, command, validation evidence, remaining inference, and measured cost/latency change (or not measured).
