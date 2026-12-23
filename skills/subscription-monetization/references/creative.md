# Which creative deserves another test?

Compare within market, language, format, placement, bidding stage, time and offer. Check for device mix, scaling and fatigue. Prefer stable versioned asset IDs and reviewed tags. If relying on names, separate hook, story and promise for video, and layout, style and promise for images. Put conflicting tags and missing labels in their own buckets.

Use a single allocation per row. Split reused assets across markets only with mutually exclusive spend and payer attribution. Use unique allocation IDs. If market is unavailable use ALL. Use just one currency per row. Keep zero revenue distinct from missing receipts.

```csv
asset,market,kind,language,theme,currency,spend,payers,gross24
a1,US,video,en,weekly-report,USD,600,10,300
a2,US,video,en,weekly-report,USD,400,7,240
a3,US,video,en,unknown,USD,200,3,
```

Run `python3 -B scripts/growth.py creative assets.csv` from this skill directory. Supply comparable periods and define how the 24 hours start. The command also accepts standard input via `-`.

- `media_tag_coverage_pct` weights known tags by spend within market, format and currency across languages. `tag_coverage_pct` further splits by language. Use blank, `unknown` or `conflict` when appropriate.
- `gross24_over_paired_spend_pct` uses only rows with known gross receipts for both numerator and spend. Display `paired_spend_pct` alongside it. A 24-hour collection ratio does not establish mature contribution or incremental return.
- Compare theme spend, attributed payers and gross receipts. Repeat with the largest spend allocation removed from each theme. In the example, weekly-report goes from 54% to 60%. With only one remaining example, try another story before recommending scale.

## Connect a promise to delivery

Write one row per hypothesis covering the ad promise, explicitly confirmed goal, proof on the paywall, first deliverable, incremental paid benefit and success metric. If an answer conflicts with an inferred theme, honor the answer. Use a default page for unknown sources.

For a weekly report ad, hold traffic and price fixed. Randomize a standard page versus a readable sample report before either page can appear. Both groups can edit after purchase. Compare mature day-35 contribution per 1,000 assigned, first export, refunds and renewal. To test the ad, randomize creative with the same destination. A claim about a particular ad and page working better together requires a crossed test and an interaction estimate.
