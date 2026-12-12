# Lesson 52 — source manual build and guarded extension

## 1. Follow the narrated build first

Use a blank local spreadsheet and follow the narrated cell entry and fill-down
sequence, or paste the [source manual grid](source-manual-scorecard-grid.tsv)
into A1 (tab delimiter, formulas enabled). Use a US date locale or explicitly
import the dates as month/day/year. The [completed source manual workbook](source-manual-scorecard.xlsx)
opens on **SourceManual**; it is the reference for the finished sheet, not the blank
starting point. The narration calls its tab **Scorecard** and shows Google Sheets;
a local spreadsheet can reproduce the arithmetic, not necessarily the menus.

| Source scenes | Task and expected check |
|---|---|
| 2–3 | Enter A1:G4 with three cohort rows. Read the definitions at M1:Q5: same acquisition week for visits/accepted leads; original lead cohort for outcomes. Use 7, 14 and 30 days from submission for the three downstream outcomes. |
| 4–6 | Enter H2 `=IF(C2=0,"",D2/C2)`, I2 `=IF(D2=0,"",E2/D2)`, J2 `=IF(D2=0,"",F2/D2)`, K2 `=IF(F2=0,"",G2/F2)`. Row 2: 10.0%, 70.0%, 25.0%, 25.0%. |
| 7 | Fill H2:K2 down to row 4 and format as percentages with one decimal. Row 3: 9.0%, 70.0%, 30.0%, 22.2%. Row 4: 12.0%, 75.0%, 22.2%, 33.3%. |
| 8–9 | Sum C2:C4 through G2:G4 into row 5: 2,700, 278, 200, 71, 19. Divide matching sums for H5:K5: **10.3%, 71.9%, 25.5%, 26.8%**. H5 is `=IF(SUM(C2:C4)=0,"",SUM(D2:D4)/SUM(C2:C4))`; do not average the three weekly percentages. |
| 10 | Compare M8:Q10: 9/24 = 37.5% is mismatched calendar activity, **not** a valid funnel rate; 8/24 = 33.3% is the aligned illustrative cohort rate. |
| 11 | Review M13:P15: **October 31, 2026 is a fictional demonstration as-of date**, not an observed review date. A cohort ending September 20 completes day 30 on October 20 (INCLUDE); one ending October 4 completes it November 3 (WAIT). Do not add the WAIT example to the three-row aggregate. |

The TSV contains A1:K5 only. The completed workbook also supplies the explanatory
blocks in columns M:Q. These inputs and expected results are synthetic, not a live
analytics export or verified contact-level join. The source formulas are correct
for the complete practice data but **do not safely handle unknown counts**. In a
copy, clear G4: K4 appears as 0% and the source combined G5/K5 becomes 11 and
11/71. Those partial values are not evidence for all three cohorts. Restore 8.

## 2. Optional guarded extension — not the narrated formulas

The previously supplied [guarded workbook](weekly-funnel-scorecard.xlsx) and
[guarded worksheet handout](../resources/01-Weekly-Funnel-Scorecard-Worksheet.txt)
are unchanged. They retain the same inputs and expected normal outputs but use
numeric presence checks before calculating rates and require all three relevant
counts for a combined result. Use a separate copy after following the manual
build; do not paste these longer formulas into the manual route mid-demonstration.

1. Clear G4: K4 and combined G5/K5 stay **blank**, not 0% or a partial-cohort rate.
   Confirmation still uses its known inputs. Enter observed numeric 0 instead:
   K4 becomes 0% and K5 becomes 11/71. Restore 8.
2. Clear F3: J3/K3 and combined F5/J5/K5 stay **blank**. Restore 27. A known zero
   denominator is undefined even when the numerator is known.
3. Record your own fixed as-of date, data sources, counting/deduplication rules
   and follow-up evidence in **ReviewRecord** (guarded workbook) or **LearnerReview**
   (new companion). The real evidence cells are blank on purpose. Do not copy the
   fictional October 31 date into them as a claimed observation.

A known count does not prove maturity, eligibility or correct record linkage.
If you report mature cohorts only, label the subset and use identical included
cohorts for the numerator and denominator. The guarded combined formulas expect
three rows; update the ranges and expected count together if extending them.
Validate nonnegative integer counts and cohort relationships independently.

Both routes are usable offline with no account or campaign. Formula arithmetic
and XLSX readback are not desktop GUI verification, live tracking, attribution,
actual cohort reconciliation or full-course readiness.
