---
name: subscription-monetization
description: >-
  Analyze subscription monetization and paid acquisition. Estimate CAC ceilings, payback and LTV, connect creatives to offers, audit attribution against payments, and design pricing, upsell, renewal and recovery tests.
  适合订阅买量回本、国家定价、素材与卖页匹配、漏斗埋点和订单核验、首周转四周、签约加购、礼包蚕食、补扣与取消挽留。Skip general ad production and low-level payment debugging.
---

# Subscription monetization

Follow one acquisition cohort from its first offer to collected cash. Answer in the user's language. Lead with the decision, the reason and what evidence could reverse it.

## Choose the evidence

For a paid growth review, follow the same cohort through all four questions. For a narrower request, use the relevant row. Run the [offline growth calculator](scripts/growth.py) with aggregate inputs from the skill directory.

| Decision | Guide | Calculator |
| --- | --- | --- |
| Is the problem acquisition cost, checkout or renewal? | [Market comparisons](references/markets.md) | `market` |
| Which promise is worth another test? | [Creative analysis](references/creative.md) | `creative` |
| Which product, price or placement should change? | [Offer selection](references/offers.md) | `offer` |
| Can the next users pay back the spend? | [Acquisition feedback](references/feedback.md) | `feedback` |

For tracking audits, revenue leaks, experiment instrumentation, trust checks or opportunity ranking, use the [joint evidence guide](references/joint.md) and [loss calculator](scripts/joint.py). Use existing authorized reports and anonymized records. Check whether traffic, assignments and settled orders can actually be linked. When keys are missing, describe each dataset separately. Do not infer a market-by-creative result from separate totals.

If available and trusted, consult the relevant installed skill for specialized evidence. Use `tracking-audit` for delivery and deduplication, `ab-test-qa` for assignment and exposure, `onboarding-qa` for source continuity and form completion, and `payment-qa` for terms, authorization and settlement. These integrations are optional. Without them follow the guide manually and flag unverified steps.

## Diagnose the decision

- Reconstruct the actual offer, billing schedule, eligibility, product overlap and payment state from the available evidence. Label code capabilities, observed outcomes, randomized results and assumptions separately. Keep the dates, currency, market and denominators visible.
- Distinguish an unmade decision, a price objection, required verification, a recoverable failure on an authorized order, and a cancellation. Pick the relevant section of [Experiment patterns](references/experiments.md). Identify value that could disappear elsewhere, including displaced full-price purchases.
- For a readout or a test plan, use [Measurement](references/measurement.md). For aggregate figures, use [the offline calculator](scripts/economics.py) relative to this skill's directory. It compares two arms at a common horizon, computes a plan-switch threshold or estimates break-even recoveries. Keep unknowns explicit. If data are missing, give a labeled scenario and the smallest set of facts needed to check it.

## Deliver a usable answer

- For a go/no-go question, say whether to roll out, hold, revert or collect more evidence. Show the arithmetic in comparable units. Include the break-even threshold and a plausible way the apparent win can lose money.
- For a strategy request, rank by reachable population, incremental contribution, evidence and effort. Specify the strongest test's eligibility, one change, assignment unit and timing, primary denominator, horizon, risks and stopping rule. Adjust the scope to the request.
- For observed data, report absolute changes, uncertainty where supported, sample balance, other tests, maturity and substitution. Keep assignment separate from views. Count collected payments once, even when an order succeeds on retry. Finish with the next decision the evidence supports.
- Keep analysis read-only. Do not change budgets, emit events, deploy, reprice or charge anyone as part of an analysis. Show the initial total, renewal amount, timing and cancellation path. Reuse a valid authorization only within scope and after the buyer chooses any new item. Preserve the ability to decline, update a payment method and cancel. Exclude hidden renewals, fake deadlines, preselected purchases and attempts after consent is withdrawn.
