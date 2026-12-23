# Acquisition payback

## Reconcile the cohort

Deduplicate spend by date, account, campaign, ad set, ad and creative version at the source's actual grain. Connect the agreed attribution touch to visits, assignments, quotes and paid accounts where a verified mapping exists. Aggregate payments and reversals before joining to spend. Check that totals are conserved and report unlinked spend, duplicate matches, crossovers, missing amounts and currency coverage.

If spend cannot be assigned, report platform cost, onsite conversion and [contribution per 1,000 assigned](measurement.md) separately. Use the same cohort, currency and maturity for both sides of a return ratio.

## Work out the ceiling

At horizon H, use settled contribution after refunds, net disputes, fees and variable delivery, before ad spend. Deduct each cost once. Separate gross receipts, net receipts, contribution before ads and contribution after ads.

- Actual CAC = attributable spend / unique new payers.
- Affordable CAC = contribution before ads / new payers / target contribution multiple. A target of 1 means break-even. Disclose this assumption when no target is specified. Nonpositive value leaves no room for positive spend.
- Contribution return = contribution before ads / spend. Use mature checkpoints to bound payback time. One checkpoint alone cannot establish the first day of payback or lifetime value.
- To convert an onsite gain per 1,000 eligible visitors to an increase in affordable spend per 1,000 arrivals, multiply by the share eligible and divide by the required multiple. Keep acquisition performance separate.

```sh
python3 -B scripts/growth.py feedback USD 35 1200 20 1500 --target 1.2
```

In this fictional day-35 cohort, $1,200 buys 20 new payers generating $1,500 before ads. Actual CAC is $60, the ceiling is $62.50 and $300 remains after advertising. The cohort clears 1.2×. Another $300 for four incremental payers would cost $75 each. At unchanged contribution per payer that increment would only break even.

## Recommend the next test

- Show the market, channel, theme and spend coverage. To test scale, use a comparable holdout or randomized budget contrast. Compare incremental spend per incremental new payer and incremental contribution per incremental dollar. With no additional payers, marginal CAC is undefined.
- Choose one product change, primary metric, review horizon and refund, complaint, consent and dispute limits. Hold other conditions fixed.
- Reconcile client delivery, server acceptance, platform receipt, warehouse arrival and actual settlement separately. Never treat a forecast, authorization or pending recovery as a purchase. Keep signal changes and budget changes out of the analysis.
