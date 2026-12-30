---
name: clinical-data-guard
description: Enforce PHI/PII boundaries (HIPAA/LGPD/GDPR), zero log/prompt leakage, RLS, audit trails, and clinical safety checks.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Initial distilled healthcare/regulated-data privacy and clinical decision safety guard.
---

# Clinical Data & Regulated Privacy Guard

Protect patient health information (PHI) and sensitive personal data (PII) under HIPAA, LGPD, and GDPR—and enforce strict safety guardrails on clinical decision support logic. **Never treat compliance checklists as legal sign-off; flag gaps for qualified legal/clinical review.**

## 1. PHI / PII Zero-Leakage Boundary
- **Classify fields explicitly:** tag identifiers (name, national ID, MRN, DOB, contact info, photos, free-text notes) at the schema boundary; separate identity tables from analytical/event tables via opaque pseudonyms.
- **Zero leakage in logs, errors, URLs, or analytics:** ban patient/user IDs, payloads, or query strings inside client URLs, error trackers, console logs, and telemetry ([service-telemetry](../../06-backend-infra/service-telemetry/SKILL.md)).
- **LLM & external API boundary:** never send raw PHI/PII to external models, third-party debug tools, or search APIs without explicit approved BAA/DPA, data minimization, and de-identification verified first.
- **Synthetic fixtures only:** tests, seeds, screenshots, and bug reports must use clearly fabricated placeholder records—never copied production records.

## 2. Isolation, Encryption & Audit Trails
- **Database Row-Level Security (RLS):** enforce tenant/clinician scoping in PostgreSQL ([pg-tuning](../../06-backend-infra/pg-tuning/SKILL.md)) and prove cross-tenant denial with negative integration tests.
- **Encryption & retention:** encrypt in transit (TLS 1.2+) and at rest; define explicit retention, soft-delete/anonymization, and export/erasure workflows honoring legal minimums.
- **Tamper-evident audit log:** record *who* accessed/mutated *which* record ID, *when* (UTC), *action*, and *reason/source* in an append-only store—never logging the raw clinical content itself.
- **Fail closed:** missing role, expired session, or ambiguous consent denies access by default.

## 3. Clinical Decision Logic Safety
- **Deterministic math over LLM guesses:** compute doses, renal adjustments, unit conversions, and validated scoring systems using exact decimals (`numeric` / fixed-point, never binary `float`) and unit-tested pure functions.
- **Explicit units & bounds:** tag every measurement with SI/clinical units; reject impossible values, NaN, or missing weight/age before calculating.
- **Severity-tiered alerts:** avoid alert fatigue by separating critical contraindications (hard acknowledge) from informational notes (non-blocking).
- **Clear human-in-the-loop disclaimer:** surface source guideline/version, assumptions, and calculation trace; never present unvalidated model text as authoritative diagnosis or prescription.

Pair with [security-audit](../security-audit/SKILL.md), [source-verification](../../08-writing-knowledge/source-verification/SKILL.md), and [delivery-gate](../delivery-gate/SKILL.md).
