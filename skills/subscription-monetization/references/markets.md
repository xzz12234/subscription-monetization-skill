# Compare markets

Start with where collection breaks down. Keep ad targeting country, billing country, interface language, payment rail and settlement currency separate. Fix the offer, renewal interval, acquisition period and cutoff. Compare within matching strata. A language alone cannot identify a market.

| Signal | Denominator and checks |
| --- | --- |
| Acquisition | Spend per platform purchase and spend per unique first-time payer have different denominators. Use [acquisition feedback](feedback.md) for the latter. |
| Collection | For each SKU count unique attempters and those with at least one failure. Within failures, report resolution at cutoff separately from reasons such as insufficient funds or required verification. Specify whether pre-order exits are covered. |
| Retention | Divide unique net renewals by eligible customers due for that period on the original plan. State the refund rule. Isolate introductory transitions. Keep missing periods and customers yet to come due separate. |
| Payback | Use the same mature acquisition cohort at each horizon. Show refunds, currency coverage and settlement delays. The increase from day 7 to day 30 can include more than renewals. |

Aggregate non-overlapping counts before computing rates. If a market is small, present the uncertainty and a broader comparable benchmark. Preserve local currency or document a consistent conversion basis. Never impute a country's value from a regional average.

## Decide what to test

- Strong collection and renewal support an incremental benefit test. Keep the main plan as a guardrail.
- Weak add-on collection with stable renewals calls for a channel, authorization and error review. If amount is the obstacle, test a smaller add-on while keeping subscription terms fixed.
- Good initial collection with poor renewal calls for a review of delivery, renewal expectations, voluntary cancellation and failed collection.
- When both are weak check availability, payment coverage and missing attribution before testing a local price.

## Offline example

```sh
python3 -B scripts/growth.py market 200 80 --recovered 15 --pending 30 --insufficient 50 --renewal 160 72
```

Of 200 attempters, 80 experienced a failure. Of those, 15 recovered, 30 are pending and 50 experienced insufficient funds. Reasons can overlap outcomes. The separately defined renewal cohort has 72 net renewals among 160 due. Counts yield descriptive Wilson 95% intervals. Omit unavailable optional counts. An empty denominator yields no rate.
