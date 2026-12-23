# Eight subscription experiments

Choose a mechanism based on what the customer actually did. All examples are synthetic. Keep initial and recurring totals, dates and choices clear. Check the live catalog, market, payment constraints and authorization before applying any pattern.

## 1. Intro offer placement

**Question** — Does a low-priced first week bring in new buyers or move existing buyers downmarket?

Assign before the first price display. A lists the introductory and standard plans side by side. B leads with the standard plan and keeps an accessible introductory option for people who prefer a shorter start. Keep prices and terms fixed. Track orders gained and displaced per 1,000 assigned visitors, by original plan. Preserve the original cohort after any migration.

With 100 additional introductory orders worth $30 each over 90 days and 40 lost standard orders worth $80 each, the change is $3,000 − $3,200 = −$200. Break-even displacement is 37.5 orders. Historical averages from self-selected plans are sensitivity inputs. Confirm the effect using actual randomized whole-cohort contribution.

## 2. A smaller offer after a price objection

If the paths match up to the first explicit price objection, randomize there. Compare the existing exit experience with one optional smaller product. Preserve a clear exit and the original choice. If the arms differ earlier, assign earlier. Measure total contribution per eligible visitor and subsequent full-price returns. A card verification problem calls for payment help. Offering a discount there can give away margin.

## 3. Checkout and payment authorization

Among visitors eligible for both payment methods in the same market and device class, vary recommendation order while preserving free choice. Track first payment, authorized reusable methods, explicitly accepted add-ons completed without re-entry, verification fallbacks and renewal receipts separately. Compare contribution by original assignment. Conditioning on the chosen channel or successful setup selects a different population.

## 4. Add-on order

Before any add-on is visible, randomize eligible subscribers to storage first or collaboration seats first. Fix prices, availability and skip controls. Compare both items together per 1,000 assigned subscribers, including refunds and effects on the base plan. If the main checkout also changes, move assignment and the denominator to the earlier common point.

When add-on revenue comes from this subscriber population, let m be new subscribers per 1,000 assigned and u be add-on receipts per subscriber. The change equals (mB − mA) × uA + mB × (uB − uA). The first term reflects volume. The second can include buyer mix, take rate and basket size. This accounting split cannot isolate a design's causal effect. Skip it if either subscriber denominator is zero.

## 5. Bundle substitution

Assign before the standalone offers. Keep their order and prices fixed. Only B offers a bundle after both are skipped. Offer existing buyers only incremental rights. Check SKU coverage and deduplicate receipts across bundles and components. A $300 bundle gain combined with $500 less standalone revenue is a $200 loss. People reaching the second offer have already selected out of the first. Sequential take rates are vulnerable to selection bias.

## 6. Recovery of authorized failed payments

Separate first charge, add-on and renewal failures. Reconcile unknown outcomes before attempting anything again. Honor revoked authorization, cancellations and hard declines. For verification-required cases, help the buyer update or authenticate their payment method.

For eligible temporary failures, assign by customer or subscription at the first qualifying failure. Hold timing fixed when testing a discount, or hold price fixed when testing timing. Respect channel and authorization limits. Define a maximum attempt count, expiry and immediate stop conditions. Keep the original invoice, billing period, agreed price, cash date, actual amount, fees, refunds and next renewal together.

Compare net recovered value per eligible failure at a common horizon. At $50, 12 recoveries bring $600. At $25, 20 recoveries bring $500. Matching the original cash requires 24 recoveries. Late payments can also happen naturally. Keep a control to estimate incremental recovery.

## 7. Temporary access

In a low-cost service that permits grace periods, hold the collection policy constant and vary only time-limited access. Make the pending balance and expiry clear. Measure delivery costs on unpaid orders, eventual receipts, disputes and continued usage. Grant permanent access once on successful payment. At expiry remove only the temporary entitlement. A page transition or access check is not a receipt.

## 8. Cancellation and retention

A short break might call for a pause. A budget objection might call for a downgrade. Preserve immediate cancellation. Within the same stated reason, assign before showing an alternative. Compare collected contribution through the next full cycle, repeated discounts, support burden, complaints and ability to cancel. A pause, a closed dialog or a click to stay does not establish a renewal.
