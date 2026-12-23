---
name: subscription-monetization
description: Design or review subscription experiments across introductory pricing, checkout, authorized payment reuse, upsells, bundles, renewals, dunning and cancellation. Calculate break-even points, cannibalization, CAC, LTV and payback from aggregate data. 适合订阅商业化实验、首周转四周、签约加购、组合包蚕食、重试和取消挽留。Skip general market research and low-level payment debugging.
---

# Subscription monetization

Follow one acquisition cohort from its first offer to collected cash. Answer in the user's language. Lead with the decision, the reason and what evidence could reverse it.

## Diagnose the decision

- Reconstruct the actual offer, billing schedule, eligibility, product overlap and payment state from the available evidence. Label code capabilities, observed outcomes, randomized results and assumptions separately. Keep the dates, currency, market and denominators visible.
- Distinguish an unmade decision, a price objection, required verification, a recoverable failure on an authorized order, and a cancellation. Pick the relevant section of [Experiment patterns](references/experiments.md). Identify value that could disappear elsewhere, including displaced full-price purchases.
- For a readout or a test plan, use [Measurement](references/measurement.md). For aggregate figures, use [the offline calculator](scripts/economics.py) relative to this skill's directory. It compares two arms at a common horizon, computes a plan-switch threshold or estimates break-even recoveries. Keep unknowns explicit. If data are missing, give a labeled scenario and the smallest set of facts needed to check it.

## Deliver a usable answer

- For a go/no-go question, say whether to roll out, hold, revert or collect more evidence. Show the arithmetic in comparable units. Include the break-even threshold and a plausible way the apparent win can lose money.
- For a strategy request, rank by reachable population, incremental contribution, evidence and effort. Specify the strongest test's eligibility, one change, assignment unit and timing, primary denominator, horizon, risks and stopping rule. Adjust the scope to the request.
- For observed data, report absolute changes, uncertainty where supported, sample balance, other tests, maturity and substitution. Keep assignment separate from views. Count collected payments once, even when an order succeeds on retry. Finish with the next decision the evidence supports.
- Analysis alone does not authorize a price change, deployment or charge. Show the initial total, renewal amount, timing and cancellation path. Reuse a valid authorization only within scope and after the buyer chooses any new item. Preserve the ability to decline, update a payment method and cancel. Exclude hidden renewals, fake deadlines, preselected purchases and attempts after consent is withdrawn.
