---
name: source-verification
description: Research against primary sources, fact-check claims adversarially, verify citations, and separate fact from inference.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Initial distilled primary-source literature verification and adversarial fact-check protocol.
---

# Source Verification & Evidence Research

Investigate technical, scientific, or clinical questions against **authoritative primary sources** and audit claims adversarially before writing conclusions.

## 1. Source Hierarchy (Highest -> Lowest Trust)
1. **Primary & authoritative:** official specs/RFCs, source code/man pages, peer-reviewed primary studies, systematic reviews/guidelines, signed regulatory notices.
2. **Secondary:** reputable engineering blogs, textbooks, vendor migration guides (verify version + date).
3. **Unverified / low trust:** forums, SEO listicles, anonymous posts, unsourced LLM summaries—use only as leads, never final citations.

## 2. Adversarial Fact-Check Workflow
1. **Decompose into atomic claims:** turn prose into testable statements (number, date, version, API behavior, clinical dose/indication, comparison).
2. **Try to falsify first:** search for errata, deprecations, retractions, newer guidelines, contradicting benchmarks, or version mismatches.
3. **Open the actual source:** never cite a paper, repo, or doc solely from a search snippet or memory—verify the exact sentence, population, version, and date.
4. **Label every claim explicitly:**
   - `Verified` — confirmed in a primary source (with exact URL/path, version, and date checked).
   - `Inference` — logical synthesis derived from verified facts (state the premise).
   - `Unverified / Disputed` — missing primary access or conflicting evidence (never smooth over conflict).

## 3. Literature & Scientific Synthesis Rules
- State search scope (databases, date cutoff, inclusion/exclusion criteria) so findings are reproducible.
- Flag study design, sample size, limitations, and conflicts of interest rather than quoting headlines uncritically.
- Never invent DOIs, URLs, quotes, or page numbers. For missing links, write `citation needed` explicitly.

## 4. Output Shape
Lead with the direct answer, followed by a compact evidence table (`Claim | Status | Primary Source | Date/Version | Caveat`), key contradictions, and open questions. Pair with [clinical-data-guard](../../07-security-quality/clinical-data-guard/SKILL.md) for clinical safety boundaries and [technical-clarity](../technical-clarity/SKILL.md) for clear reporting.
