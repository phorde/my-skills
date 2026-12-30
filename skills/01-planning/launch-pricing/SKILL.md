---
name: launch-pricing
description: Structure product positioning, pricing tiers, unit economics, and launch readiness checks for indie or SaaS tools.
license: MIT
metadata:
  author: phorde
  version: 1.0.0
  upstream: local (phorde/my-skills)
  last_synced: '2026-12-30'
  local_changes: Initial distilled positioning, pricing model, and launch readiness guide.
---

# Launch & Pricing Strategy

Turn a working software product into a clear, defensible offer without hype or dark patterns. Skip for internal-only tools with no external users or revenue model.

## 1. Sharp Positioning (Before Pricing)
Answer four lines before designing tiers or landing copy:
1. **Target user:** narrowest group feeling the pain weekly (not "everyone").
2. **Core job:** the concrete outcome replacing their current workaround.
3. **Differentiator:** one verifiable advantage competitors lack (speed, privacy, cost, local-first).
4. **Proof:** real demo, benchmark, screenshot, or reproducible case—never invented metrics.

## 2. Value Metric & Tier Design
Pick a single **value metric** that scales naturally with customer benefit (seats, active projects, processed volume, saved hours)—avoid pricing walls that punish activation.
- Keep **2–3 tiers** max (e.g., Free/Starter -> Pro -> Team/Self-Hosted). Name tiers by buyer stage, not cute metaphors.
- **Free tier rule:** deliver genuine first value, cap costly resources (LLM quota, storage, egress), and keep support burden near zero.
- **Unit economics check:** verify `Gross Margin = (Price - COGS - payment_fees - support_buffer) / Price`. Model worst-case heavy users on AI/LLM products explicitly.
- **Billing clarity:** show currency, billing cadence, tax/VAT notes, and cancellation path upfront. No surprise overages without hard caps or opt-in alerts.

## 3. Launch Readiness Checklist
- [ ] Value prop understandable in 5 seconds above the fold (use [natural-prose](../../08-writing-knowledge/natural-prose/SKILL.md) to strip fluff).
- [ ] One primary CTA works end-to-end (checkout, waitlist, or install verified via [delivery-gate](../../07-security-quality/delivery-gate/SKILL.md)).
- [ ] Onboarding reaches first "aha" outcome in under 2 minutes without manual support.
- [ ] Legal basics visible: Privacy Policy, Terms, refund/cancellation rule, support email.
- [ ] Analytics track activation funnel (`visit -> signup -> first_value -> paid`) with zero PII leakage.
- [ ] Hard spend/rate-limit caps active on upstream APIs, emails, and LLM endpoints.
- [ ] Post-launch feedback channel live and triaged with [issue-triage](../issue-triage/SKILL.md).

## Red Flags
- Copying a competitor's pricing page without checking your own inference/infra costs.
- Launching with 5+ overlapping tiers, fake scarcity timers, or buried unsubscribe links.
- Optimizing landing copy before proving one real user completes the core workflow.
