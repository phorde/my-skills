---
name: repo-storytelling
description: Craft high-converting READMEs, visual flows, quickstarts, and developer docs that justify adoption without hype.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Initial community-ready open-source product README and developer storytelling guide.
---

# Repository Storytelling & Product READMEs

Turn a solid codebase into an open-source repository developers immediately understand, trust, star, and adopt—using **proof, clarity, and visual craft**, never vaporware hype.

## 1. High-Impact Above-the-Fold Structure
Answer four questions in the first screen:
1. **What is it?** Sharp dark/light `<picture>` hero banner + 1-line tagline.
2. **Why should I care?** Concrete badge strip with verified metrics (CI, size/budget, spec, license) + 1–2 sentence thesis.
3. **How do I try it right now?** Copy-paste 1-line install command (`bunx`, `uv`, `brew`, `docker`).
4. **Does it actually work?** Real animated terminal demo GIF, screenshot, or reproducible output.

## 2. Body Sections That Drive Adoption
- **Choose your path (Persona bundles):** let solo builders, platform teams, and specialists grab the exact subset they need in seconds.
- **Problem -> Solution (Failure-mode narrative):** name 4–6 painful real-world failures before listing features; link each failure directly to the concrete fix.
- **Honest comparison table:** compare against status quo using verifiable axes (cost, overhead, speed, safety, maintenance)—never fabricated competitor scores.
- **Architecture flowchart (Mermaid):** one clean `flowchart LR` showing how parts connect end-to-end.
- **Progressive disclosure (`<details>`):** keep tables crisp and hide long install variants, deep examples, and per-harness snippets inside collapsible blocks.
- **Deliberately NOT here:** stating what you refused to build signals taste, focus, and trustworthiness.
- **Adaptation & Community close:** explain how to customize/extend safely, link `CONTRIBUTING.md` + issue templates, and include a tasteful Star/PR callout.

## 3. Visual & Link QA
- Provide `<picture>` dark/light variants for SVGs and check rasterized PNG renders for clipping/overlap.
- Verify every internal link, badge URL, anchor, and Mermaid fence deterministically via script.
- Run [natural-prose](../natural-prose/SKILL.md) to strip hype and [source-verification](../source-verification/SKILL.md) so every claimed metric matches real CI output.
