# Lesson 53 — source manual build first, guarded extension second

The narration teaches a complete, fixed synthetic cohort. It does **not** teach
the longer guarded formulas. Choose the route deliberately; do not switch tabs
mid-demonstration or infer that the script/media was updated.

## 1. Follow the narrated manual build (primary route)

Start with a blank local XLSX-compatible spreadsheet and the
[original manual worksheet](../resources/01-Pilot-acquisition-cost-worksheet.txt).
Type the cells as narrated, or paste the [source manual grid](source-manual-grid.tsv)
into A1 of a **blank** sheet (tab delimiter, formulas enabled). The
**SourceManual** tab of the [worked XLSX](pilot-acquisition-cost.xlsx) is the
completed reference, not a blank sheet to type over. Google Sheets is the
narrated interface; a local app can reproduce the arithmetic without an account,
but its menus and appearance can differ.

| Narrated step | Cells and exact formula | Expected value |
|---|---|---|
| Scene 2: cohort | B1 April 1–30, 2026; outcomes through June 30, 2026; B2=120, B3=24, B4=6 | One nested cohort, not business-wide totals |
| Scene 3: cost inputs | B5=2400; B6=15; B7=60; B8=300 | Media, hours, hourly cost, allocated software |
| Scene 4: labor and total | B9 `=B6*B7`; B10 `=SUM(B5,B8,B9)` | $900; $3,600 |
| Scene 5: Media-only CPL | B12 `=IF(B2=0,"",B5/B2)` | $20 |
| Scene 6: Fully loaded CPL | B13 `=IF(B2=0,"",B10/B2)` | $30 |
| Scene 7: Fully loaded cost per qualified lead | B14 `=IF(B3=0,"",B10/B3)` | $150 |
| Scene 8: Fully loaded customer acquisition cost | B15 `=IF(B4=0,"",B10/B4)` | $600 |
| Scene 9: scope review | A17/B17 software basis; A18/B18 labor basis | Half the shared $600 software bill; 15 attributed hours at $60 |

Scene 1 introduces the blank sheet and cohort. Blank rows 11 and 16 preserve the
narrated layout. Use the exact fully-loaded labels on this route: the narration
explicitly limits that scope to media, attributed labor and allocated software,
**not all business spending**. Currency-format B5, B7:B10 and B12:B15; formatting
is not a change to the formulas. The cohort contains 120 accepted leads, of whom
24 qualify and six become customers by the stated cutoff. The $900 labor and
$300 software cover the follow-up allocation as described; do not add the shared
bill a second time. All data is synthetic, not real spending or observed outcomes.

In a copy, enter numeric 0 in B4: B15 is blank, not $0 CAC. Restore 6. The
source formulas guard zero denominators but **assume complete valid inputs**.
For example, clearing B8 makes SUM omit software and yields $3,300/$550 CAC;
that is not evidence that unknown software costs are zero. Do not use this
manual fixture as a missing-data-safe import template.

## 2. Optional guarded extension (not narrated)

Only after reproducing route 1, open **GuardedExtension** or paste the
[guarded grid](pilot-acquisition-grid.tsv) into a separate blank sheet. The
extension keeps the input positions and results but deliberately changes B9,
B10 and B12:B15 to longer guards, renames the fully-loaded outputs to specified
cost, and adds evidence/counting notes in rows 19–20. Those changes are newly
authored companion work, **not the formulas or labels shown in the narration**.

With the supplied complete inputs both tabs return $900, $3,600, $20, $30,
$150 and $600. In an extension copy:

- Clear B8: B10 and B13:B15 stay blank; B12 remains $20. This differs deliberately
  from the source manual behavior. Enter a documented numeric 0 instead:
  B10=$3,300, CAC=$550. Restore 300.
- Set B4=0: B15 is blank, B10 stays $3,600. Restore 6.
- Try a text or fractional lead count: the dependent cost ratio is blank.
  Formula guards do not establish cohort membership or validate live source records.

## 3. Start fresh for lesson 54

Lesson 54 is **not** a continuation of this sheet. Start blank with its own
[synthetic worksheet](../../54-workshop-diagnose-a-funnel-with-sample-data/resources/01-Synthetic-funnel-scorecard.txt):
600 sessions, 30 accepted submissions, zero duplicates, 24 confirmed subscribers,
12 qualified leads, six booked calls and three customers. Its $1,200 media plus
$600 labor gives **$1,800**, with no allocated-software row. Its B9 is customer
count, B10 media spend and B12 revenue per customer—not lesson 53's cell meanings.
Copy its B1:B29 to C/D/E before making the three independent mutations.

## Offline checks and limits

From the repo root, Python 3.9+ standard library only:

```sh
python3 practice/check_workbooks.py
```

This checks cached XLSX values and formula text, the two route grids, source
handout correspondence and independent reference arithmetic. It does **not**
recalculate XLSX formulas. Try the mutations in your own spreadsheet to test
its recalculation. Actual spreadsheet GUI/menu behavior, live contact/payment
records, allocation evidence, attribution, campaign performance and full-course
readiness are not established. No accounts, cloud, ad spend or email needed.
