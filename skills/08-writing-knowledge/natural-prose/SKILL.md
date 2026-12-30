---
name: natural-prose
description: Strip robotic AI-writing tells, filler phrases, and hype while keeping every technical fact and meaning intact.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Initial distilled prose humanization and anti-slop editing skill.
---

# Natural Prose Editing

Edit drafts so they read like a sharp, opinionated human engineer—not generic model output. **Preserve every technical fact, number, caveat, link, and code block verbatim.**

## 1. Cut Common AI Tells Immediately
| Pattern to Delete / Rewrite | Better Alternative |
|---|---|
| Throat-clearing openers (*"In today's fast-paced world..."*, *"Let's dive in"*) | Start with the concrete point or result |
| Inflated adjectives (*seamless, robust, revolutionary, game-changing, leverage, unlock, elevate*) | Exact measurable fact (`"cuts cold start 400ms -> 60ms"`) |
| Empty contrast templates (*"It's not just X — it's Y"*) | State directly what it does |
| Mechanical triplet lists & excessive em-dashes in every sentence | Vary sentence length; use plain periods and commas |
| Summary padding (*"In conclusion, ... offers a powerful solution"*) | End right after the final useful instruction or CTA |
| Hedged non-claims (*"plays a crucial role in helping users potentially..."*) | Name the exact action and outcome |

## 2. Voice & Rhythm Rules
- **Prefer concrete nouns and verbs** over abstract nominalizations (*"validates YAML"* beats *"performs validation of YAML artifacts"*).
- **Vary cadence:** mix crisp 6–10 word punchlines with clear 18–25 word explanations.
- **Keep real personality:** preserve the author's tone, humor, and honest trade-offs (admitting what a tool does *not* do builds more trust than hype).
- **Respect domain precision:** never swap exact technical, legal, or clinical terms for casual synonyms that distort meaning.

## 3. Verification Pass
Read the edited copy aloud mentally and confirm:
- Zero invented statistics, testimonials, or unverified superlatives were introduced.
- Every factual claim still matches the original source ([source-verification](../source-verification/SKILL.md)).
- Structure remains scannable without turning every paragraph into a bolded bullet list.

Pair with [repo-storytelling](../repo-storytelling/SKILL.md) for READMEs and landing pages, and [technical-clarity](../technical-clarity/SKILL.md) for runbooks.
