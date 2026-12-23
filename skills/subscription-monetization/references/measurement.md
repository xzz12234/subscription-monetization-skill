# Measurement and calculator

## Select the right denominator

- Fix the market, currency, time zone, definition of first payment, initial plan, assignment time and observation cutoff. Keep a map of subject, assignment, exposure, invoice, billing period, payment, refund and dispute. Keep identities and raw transactions out of public artifacts.
- Assign before any difference between arms. Analyze everyone assigned to the first eligible arm, including exits, nonbuyers, fallbacks and failed checkouts. Audit split imbalance, crossovers, concurrent experiments and unresolved identity links. Report views separately.
- Use equal, mature windows from assignment. A seven-day introduction followed by four-week billing usually has dues at days 7 and 35. The direct four-week plan usually has dues at days 28 and 56. Use actual period starts and invoice linkage. A four-week interval is 28 days. Track not due, unknown, pending and failed separately. Later conditional renewal rates do not describe survival of the entire cohort.
- Keep authorization, provisional access, client events, ad attribution and collected cash distinct. Count each settled payment under initial, add-on, upgrade or renewal exactly once. A retry is a recovery flag on the original receivable. Keep its actual settlement date too. Use amounts after discounts. Reconcile refunds and chargebacks to avoid subtracting the same reversal twice.
- Contribution before ads = receipts − refunds − net chargeback losses − processing fees − variable delivery costs. Report per 1,000 assigned. Deduct acquisition spend once for after-ad contribution. CAC = attributable acquisition spend / unique first-time payers in the same cohort. When assignment occurs after arrival, equal spend attribution is often unsupported. Leave arm CAC unknown. Add-ons can increase affordable CAC without reducing actual CAC.
- H-day contribution per payer is a horizon-specific observation. To evaluate payback, locate the first comparable cumulative window covering acquisition cost. Sparse checkpoints bound the date. Check reversals later. Keep currencies, audiences and windows comparable.

## Offline commands

Run from the skill directory. Python 3.9+ standard library. Input is aggregate only. The JSON output uses decimal strings rounded to four places, and null for unavailable metrics.

```sh
python3 scripts/economics.py switch 100 30 40 80
python3 scripts/economics.py retry 12 50 20 25
python3 scripts/economics.py compare - <<'CSV'
arm,days,currency,assigned,payers,initial,addons,upgrades,renewals,refunds,chargebacks,fees,delivery,ad_spend
A,35,USD,1000,40,800,300,0,400,50,10,40,100,
B,35,USD,1200,60,960,420,0,420,120,0,60,180,
CSV
```

- **switch** takes additional low-price orders, low-price unit contribution, displaced standard orders and standard unit contribution. It returns the break-even displaced count and net change. Compare equal-sized cohorts or normalized counts. Model multiple displaced plans separately.
- **retry** takes recovered orders and value per recovery for control, then treatment. Use the same number of eligible failures on both sides. If values are receipts, results are cash changes. For contribution, include incremental costs, including fees incurred on unsuccessful attempts.
- **compare** accepts a CSV file or standard input. Use only new-customer cohorts, one control A and one treatment B, at the same mature horizon and currency. Each arm can have a different size. Use assigned for all randomized subjects and payers for unique first-time payers. This schema does not fit existing-subscriber retention tests.

## CSV contract

Use the exact column names shown above. Days is a positive integer. Currency is a three-letter uppercase code. Enter total amounts per arm, reporting costs as positive values. Use an explicit 0 for known zero and a blank cell for unknown. All numbers in the illustration are synthetic.

| Columns | Interpretation |
| --- | --- |
| initial, addons, upgrades, renewals | Mutually exclusive settled receipts |
| refunds, chargebacks | Refunds and net chargeback losses |
| fees, delivery | Processing and variable fulfillment costs |
| ad_spend | Acquisition spend attributable to this arm, if known |

In the example, payer rate increases from 4% to 5%. Contribution per 1,000 falls from 1,300 to 1,200. CAC is unknown. B_minus_A uses absolute differences. The payer_pct difference is in percentage points. contribution_per_1000 excludes ads and after_ads_per_1000 includes them.

## Decide

Set the smallest useful effect, required sample size, minimum recruitment period, maturity rule, final read date and guardrails before launch. Calculate uncertainty at the randomization unit. Use rate intervals or user-level variance or bootstrap estimates for money metrics as appropriate. Aggregate totals alone support descriptive differences, not a significance claim. Reconcile changes by SKU and cost category.

Stop for duplicate billing, incorrect amounts, invalid consent or broken cancellation. Investigate split anomalies, missing products, immature windows and missing cost data before recommending rollout. Compare refund, chargeback and complaint rates against pre-agreed limits. Report what evidence would change the decision.
