# Five checks from ad click to settled revenue

Use only checks that affect the decision. Stay within the authorized environment. Record source, version, time zone, window, currency, eligibility, SKU and cutoff. Preserve consent and avoid copying raw answers, payment details or personal identifiers into events or shared reports.

## 1. Audit monetization events

Trace each required action from its handler through delivery, receipt and storage. Write down positive and suppressed triggers, field sources, deduplication keys, observed coverage, the direction of possible bias and one way to check it.

| Decision | What to reconcile | Common miscount |
| --- | --- | --- |
| Match an ad to a landing page | Source and flow version at entry, valid submission, login and paywall view | Preload counted as a view, lost attribution or repeated answers |
| Change a price | Eligibility, first assignment, visible quote, currency and settled invoice | A default selection counted as a purchase |
| Add a bundle | Explicit choice, authorization, order, settlement, entitlement and other SKUs | Counting a bundle and its components twice |
| Recover payments | Original receivable, consent, reason, attempts, final outcome and reversals | Multiple callbacks counted as multiple people |
| Scale traffic | Platform eligibility, shared event ID, value source, receipt and ledger | Modeled value treated as cash or an add-on as a new payer |

## 2. Explain the loss

Join using an approved pseudonymous mapping. Verify cardinality at each transition, including guest to account. Deduplicate people, invoices, attempts and callbacks separately. Show unmatched and cross-arm shares. Subtract successive counts only if the later group is a subset of the earlier group. For incompatible windows or skipped steps report coverage separately.

Use exclusive outcomes at cutoff. Failure reason is a separate dimension. A pending retry can still settle. A final failure alone does not authorize another attempt.

```sh
python3 -B scripts/joint.py loss 200 80 15 30 20 10 5
python3 -B scripts/joint.py loss 200 80 15 30 20 10 5 --eligible 12 --lift-pp 5 --margin 24 --currency USD
```

The counts represent attempted, ever failed, recovered, pending, final failure, canceled and other. The last five must sum to ever failed. For a similar future cohort, improving recovery by five percentage points among 12 eligible cases gives an expected 0.6 additional recoveries. At $24 contribution each that is $14.40 before implementation cost. Keep eligibility, lift and margin labeled as assumptions. With missing inputs give counts or a break-even condition.

## 3. Design measurement for one change

Fix the assignment unit, eligible population and maturity rule before specifying events. For each event list the producer, trigger, suppression rule, typed fields, units, deduplication key, destination, independent check and metric. Prefer existing ledger facts to new browser events.

- Keep assignment and actual exposure separate. Preserve experiment, revision, variant, assignment key and rendered SKU. Keep missing identifiers unknown.
- Deduplicate views by view instance and offer, attempts by order and attempt ID, receipts by settlement ID, renewals by subscription and period. For dual ad delivery use the required shared identifier.
- Test a positive, a prohibited trigger and a repeated or delayed case. Pending must not register as paid. A repeated callback counts once. A delayed settlement must remain visible after the browser closes.
- Use fixed-window contribution per assigned unit. Check take rate, payment, delivery, refunds, complaints, disputes, renewal and cancellation access separately.

## 4. Decide what the data can support

Mark each relevant layer verified, conflicting, unknown or inapplicable. Check code, browser send, server acknowledgement, relay, ad platform, warehouse, settlement and entitlement independently. A receipt cannot prove ingestion. Reconcile lateness, time zones, many-to-many joins and coverage by arm.

If platform values are wrong but assignments join to settlements, an onsite comparison may still work. If assignments cannot be linked, report overall totals. Estimate how many missing receipts would reverse the recommendation. Give the smallest verification needed.

### Optional local checks

All five checks work manually. Only run trusted, already installed sibling auditors with a compatible `scripts/audit.mjs` command, Node.js and the input contract of that skill. Keep scopes separate. Pass anonymized local case paths from the skill directory.

```sh
python3 -B scripts/joint.py audit --scope local --tracking events.json --payment orders.json --need ab
```

The adapter calls each selected auditor with a case path and an output JSON path. The report must contain the skill name as `type`, overall `status`, `rows` with individual statuses, and matching `totals`. Supported sibling names are listed in [SKILL.md](../SKILL.md). Additional switches include `--ab` and `--onboarding`. Missing cases or unavailable skills are unknown. The example intentionally leaves assignment unverified.

Exit codes are 0 for selected checks passing, 1 for failure, 2 for input or execution error and 3 for unknown. Row numbers start at one. No combination of passing checks establishes a cross-source join or an increase in revenue.

## 5. Rank opportunities

For each idea estimate eligible volume × incremental conversion × contribution per conversion, less displaced contribution and additional costs. State uncertainty, break-even conditions, overlap with other ideas, implementation effort and guardrails. Keep measurement repairs separate from product experiments. For the top candidate show the control, single change, randomization point, fixed denominator, mature read date and stop condition. Close with one action for acquisition and one for product.
