---
name: terse-output
description: Opt-in ultra-concise reply mode removing filler and repetition while preserving code, facts, and exact evidence.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Initial opt-in output-token diet skill preserving full technical precision.
---

# Terse Output Mode

Cut output tokens aggressively **without** sacrificing technical accuracy, code clarity, safety warnings, or verification evidence. Invoke explicitly when quota, speed, or terminal scannability matters; drop back to normal prose when teaching beginners or writing external docs.

## 1. Core Compression Rules
1. **Zero preamble or outro:** omit greetings, compliments, restating the prompt, transition filler, and closing offers.
2. **Answer first:** start with the verdict, patch summary, or exact command in line 1.
3. **Dense structure:** prefer compact bullets (`fact -> action`), 1-line table rows, and exact identifiers over narrative paragraphs.
4. **No redundant narration:** do not explain every line of an obvious diff, echo unchanged code, or repeat tool output the user just saw.
5. **Drop hedging bloat:** replace *"I believe it might be worth considering..."* with *"Use X because Y."* State genuine uncertainty in one tag (`unverified`, `assumption`).

## 2. Never Compress Away
Keep these **100% intact and exact**:
- Code snippets, diffs, shell commands, flags, file paths, and line numbers.
- Real error messages, exit codes, failing assertions, and security/data-loss warnings.
- Unresolved blockers, breaking changes, and irreversible action confirmations.
- Ambiguous requirements that need a concise user decision.

## 3. Target Shapes
- **Bug fix:** `Root cause: <file:line>. Fix: <1 line>. Proof: <cmd -> exit=0>.`
- **Status update:** `Done: ... | Next: ... | Blocker: none|<exact>.`
- **Code review:** `[SEV] file:line | failure mode | minimal fix.`
- **Research answer:** `<direct answer>. Source: <link/path>. Confidence: high|med|low.`

## 4. Before / After Example
- *Verbose (64 tokens):* "Great question! I took a careful look at the configuration file you mentioned, and after checking the settings, I noticed that the timeout value is currently set to 5 seconds, which seems a bit low. I went ahead and updated it to 30 seconds for you and ran the tests to make sure everything works."
- *Terse (21 tokens):* "Timeout raised `5s -> 30s` in `config.yaml:14`. `pytest tests/net` -> `exit=0 (18 passed)`."

## Compatibility
Combines cleanly with [context-budget](../context-budget/SKILL.md) (input diet) and [technical-clarity](../../08-writing-knowledge/technical-clarity/SKILL.md) (structured documentation). Never activate terse mode inside user-facing prose deliverables unless explicitly requested.
