# Weekly funnel scorecard — worked workbook

[Open the worked XLSX](weekly-funnel-scorecard.xlsx) in an XLSX-compatible spreadsheet application. Use a copy. This is the three-cohort **synthetic aggregate** from lesson 52, not a live analytics export or a verified contact-level cohort join. No account, tracker, email integration or campaign is needed.

## Reproduce and check

1. Inspect the three cohort date ranges and integer counts. Record an as-of date and evidence for the seven-, fourteen- and thirty-day windows in `ReviewRecord`. The original fixture supplies no observed as-of date; for the worked results only, treat its outcomes as mature. Do not present that assumption as a completed check.
2. Reconcile the combined counts: **2,700 visits, 278 accepted leads, 200 confirmed, 71 qualified and 19 customers**. Divide matching sums: 278/2,700 = **10.3%**, 200/278 = **71.9%**, 71/278 = **25.5%**, 19/71 = **26.8%** (one decimal). Do not average the three weekly percentages. Follow the worksheet's definitions of visits and accepted leads; those counts are not automatically unique people.
3. Delete G4 (customer count). K4 and combined G5/K5 should remain **blank**, not show zero or a partial-cohort rate. Confirmation still uses all its known inputs. Enter a genuine numeric zero instead and K4 becomes 0%; K5 becomes 11/71. Restore G4 to 8.
4. Delete F3: both that row's qualification rate and customer rate are blank; the corresponding combined rates also stay blank. Restore F3 to 27. A zero denominator makes a rate undefined even when the numerator is known.

## Limits

Blank means **unknown or not applicable**; document which in the review record. A numeric cell does not establish eligibility, deduplication or window maturity. Only enter an observed zero after the window is complete and the authoritative source is checked. If you choose to report mature cohorts only, build a separately labelled aggregate with the same subset in numerator and denominator; do not reuse the combined label for all three cohorts. These formulas expect the original three rows; extend the ranges and required count together if you add cohorts.

Validate nonnegative integer counts and cohort relationships yourself. The workbook tests exercise arithmetic and null/zero treatment; they do not verify live event delivery, conversion attribution, duplicate cleansing, or Office/Sheets UI. No submission, publication or marketing delivery is performed.
