# Subscription Monetization Skill

**A Codex skill for founders, growth teams and payment specialists.** Give it anonymized totals from a subscription experiment. It works out what each group earned after refunds and costs, finds the break-even point and suggests one change to test next.

[**Install for Codex**](#install) · [Skill overview](https://xzz12234.github.io/subscription-monetization-skill/) · [Try the calculator](https://xzz12234.github.io/subscription-monetization-skill/#en/offer) · [中文说明](README.zh-CN.md)

[![Sample Codex analysis showing why a higher conversion rate can mean lower contribution](docs/skill-preview.png)](https://xzz12234.github.io/subscription-monetization-skill/)

## What you can ask

| Question | What the skill checks |
| --- | --- |
| How much can we spend on the next customer? | [Acquisition payback](skills/subscription-monetization/references/feedback.md) for the same cohort, with a CAC ceiling and a separate check on incremental spend. |
| Which markets and ads deserve another test? | [Market differences](skills/subscription-monetization/references/markets.md), [creative performance](skills/subscription-monetization/references/creative.md) and whether the result depends on one ad. |
| Did the intro offer or add-on make money? | [Prices and product mix](skills/subscription-monetization/references/offers.md), lost full-price orders and later renewals. |
| Why did reported purchases rise faster than cash? | [Five evidence checks](skills/subscription-monetization/references/joint.md) on attribution, exposure, duplicate events, payment outcomes and missing data. |

Try the [fictional experiment above](examples/cohorts.csv) from the repository root after installing. The two groups have different sizes, so Codex compares them per 1,000 assigned. Ad spend is missing, so actual CAC stays unknown.

```text
$subscription-monetization
Review examples/cohorts.csv. Paid conversion rose from 4% to 5%.
Should we roll out the change? Explain the cost difference per 1,000 people
and tell me what evidence would change your recommendation.
```

If you’d use this again, click **Star** to save the repository.

## Install

Use Python 3.9+ with the standard library. Clone the repo or [download the ZIP](https://github.com/xzz12234/subscription-monetization-skill/archive/refs/heads/main.zip). From the repository root, run the installer and its verification step.

```sh
git clone https://github.com/xzz12234/subscription-monetization-skill.git
cd subscription-monetization-skill
python3 install.py
python3 install.py --verify
```

Installation targets `$CODEX_HOME/skills/subscription-monetization`, defaulting to `~/.codex/skills/subscription-monetization`. It stops if local files differ. To replace an older version, move your current skill outside the skills directory as a backup first.

Start a new Codex conversation. Ask in your own words or call the skill explicitly.

```text
$subscription-monetization
Our retry test used two groups of 100 eligible failed payments.
Control recovered 12 at $50. Treatment recovered 20 at $25.
Should we roll it out? What would change the decision?
```

**Example readout** — Recovery rose from 12% to 20%, but receipts fell from $600 to $500. At $25 the test needs 24 recoveries to tie. Keep the control while checking fees, refunds and later renewal value.

## Three ways to try it

| Question | Open a worked example | Decision |
| --- | --- | --- |
| Is the first week priced too low? | [Intro pricing](https://xzz12234.github.io/subscription-monetization-skill/#en/offer) | How many standard orders can you afford to lose? |
| Does a discount rescue more cash? | [Payment recovery](https://xzz12234.github.io/subscription-monetization-skill/#en/retry) | Does a higher recovery rate pay for the discount? |
| Is the new bundle incremental? | [Bundle mix](https://xzz12234.github.io/subscription-monetization-skill/#en/bundle) | How much did standalone sales fall? |

Open a scenario, change the numbers and copy the generated question into Codex. The calculator runs in your browser. You can also open `docs/index.html` from a downloaded copy.

## Run the numbers without an agent

```sh
python3 skills/subscription-monetization/scripts/economics.py switch 100 30 40 80
python3 skills/subscription-monetization/scripts/economics.py retry 12 50 20 25
python3 skills/subscription-monetization/scripts/economics.py compare examples/cohorts.csv
```

The [sample CSV](examples/cohorts.csv) has unequal group sizes. Payer rate rises from 4% to 5%, while contribution per 1,000 assigned falls from $1,300 to $1,200. Ad spend is blank, so CAC stays unknown. See [measurement and CSV rules](skills/subscription-monetization/references/measurement.md) for the formulas and limitations.

## From ad spend to collected revenue

A fictional cohort cost $1,200 to acquire. Its 20 new paying customers contributed $1,500 before ads over 35 days. At a target of 1.2×, the CAC ceiling is $62.50. The average CAC of $60 clears it. Spending another $300 for four new customers would cost $75 each.

```sh
python3 skills/subscription-monetization/scripts/growth.py feedback USD 35 1200 20 1500 --target 1.2
python3 skills/subscription-monetization/scripts/growth.py creative examples/assets.csv
python3 skills/subscription-monetization/scripts/joint.py loss 200 80 15 30 20 10 5
```

Compare [markets](skills/subscription-monetization/references/markets.md), [creative themes](skills/subscription-monetization/references/creative.md), [offers](skills/subscription-monetization/references/offers.md) and [ad payback](skills/subscription-monetization/references/feedback.md). The [five evidence checks](skills/subscription-monetization/references/joint.md) cover event coverage, revenue leakage, experiment design, reliability and opportunity sizing. The optional audit adapter needs Node.js and compatible local QA skills. The calculators and manual checks work independently.

## Eight subscription experiments

- **Acquisition** — intro offer placement and an optional smaller offer after a price objection.
- **Checkout** — authorized payment reuse, add-on order, and bundle substitution.
- **Renewal** — failed payment recovery, temporary access and cancellation alternatives.

The [skill](skills/subscription-monetization/SKILL.md) separates payment consent, entitlement, and actual receipts. It recommends experiments without executing charges or changing prices. All worked examples are fictional. Use anonymized totals in prompts. Do not upload customer data, invoices, API keys or live exports to issues.

Run tests with `python3 -B -m unittest discover -s tests`.
