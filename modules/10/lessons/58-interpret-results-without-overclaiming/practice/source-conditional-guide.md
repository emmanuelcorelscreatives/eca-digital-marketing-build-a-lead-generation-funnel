# Lesson 58 — source-conditional numerical demonstration

**Classroom calculation only. No independent assignment or valid inference has
been established for the supplied session totals.** This new companion follows
the original source formulas and scene 5's numerical interval. It does not change
the existing workbook, handout, TSV or inference gate.

## Choose the route deliberately

- **Ordinary supplied-data route:** use the existing [guarded workbook](comparison-workbook.xlsx)
  and [inference-boundary guide](README.md). Its **Not verified** design gate
  keeps the interval blank. This remains the appropriate default for the supplied
  session aggregates. Unknown costs, qualification, customers and design fields
  stay blank. Do not toggle the gate just to see an answer.
- **Source-conditional classroom route:** use the new
  [completed ConditionalDemo workbook](source-conditional-comparison.xlsx), or
  paste the [exact source grid](source-conditional-comparison-grid.tsv) into A1
  of a separate blank spreadsheet (tab delimiter, formulas enabled). A numerical
  interval appears because the **source formula has no gate**, not because the
  data proves independent observations. This route is only a demonstration of
  what the source's independent-observation model calculates.

The source calls the observations **sessions**. A person may create several
sessions or appear in both variants. Equal totals of 200 per arm do not establish
randomization, stable assignment, independence, one binary outcome per unit,
comparable source mix or completed observation. Without those conditions, do not
present the demonstration interval as an interval justified for actual people,
traffic or a measured experiment. No such design evidence is supplied here.

## Source scene/cell correspondence

| Scenes | Original source calculation or state | Classroom expected result |
|---|---|---|
| 1–2 | Blank starting sheet, then A1:J10 grid. B2/B3=200 sessions, C2=10 leads, C3=14. E2:E3, G2:H3 and J4:J8 remain blank. | Two supplied aggregates; no observed cost, quality or design record. |
| 3 | D2 `=C2/B2`, D3 `=C3/B3`; percentage format. | 5% and 7%, descriptive leads/session. |
| 4 | J2 `=100*(D3-D2)`; J3 `=(D3-D2)/D2` formatted as percent. | **2 percentage points**, **40% relative change**, not 40 percentage points or more customers. |
| 5 | J9/J10 use the source's unpooled normal approximation below, **conditional on independent binary observations and a suitable design**. | About **−2.6506 to +6.6506 percentage points** in that hypothetical model; includes zero, does not prove superiority or equivalence. |
| 6–7 | J4 Review end, J5 Assignment unit, J6 Source mix comparable? | Blank. Do not invent dates, unit definitions or traffic reports. |
| 8 | F2 `=IF(E2="","",IFERROR(E2/C2,""))`; analogous F3. | Blank with unknown spend, not zero-dollar CPL. |
| 9 | G2:H3; J7 Qualification rule; J8 Follow-up window. | Blank, not measured zero. |
| 10 | Retain observed descriptive 5%/7%, 2pp/40%; all unprovided evidence blank. | Inconclusive evidence, not a winning page or forecast. |

Exact source interval formulas:

```text
J9 =100*((D3-D2)-1.96*SQRT(D2*(1-D2)/B2+D3*(1-D3)/B3))
J10 =100*((D3-D2)+1.96*SQRT(D2*(1-D2)/B2+D3*(1-D3)/B3))
```

The new workbook opens on **ConditionalDemo** to make the hypothetical scope
visible in the tab name; the formula grid itself remains A1:J10. **Readme**
explains the limits. **RealEvidence** is deliberately blank for actual evidence.
The completed file is not the source's initial blank screen, and native Google
Sheets menus are not reproduced or verified by XLSX.

## What differs from the safer extension

The existing route adds numeric/nonnegative guards to rates/CPL/lifts and an
explicit J11 design gate plus integer/binary and minimum-success/failure checks
for the interval. These are **new companion safeguards**, not the formulas the
source types. Do not mix formulas between routes during a manual demonstration.
For the complete supplied inputs, both routes give the same descriptive values.
The existing route appropriately leaves the interval blank by default; the new
route deliberately shows the source's hypothetical calculation without implying
any new evidence. Its displayed interval does not authorize setting an evidence
field to Confirmed.

## Targeted reasoning exercises (use copies, never original files)

1. **Unknown is not zero:** keep all cost, downstream and design cells blank.
   A missing spend input is not proof of free leads. Only if spend is genuinely
   observed as zero can CPL be zero when there are positive leads.
2. **Missing leads:** clear C3. The source's simple D3 formula can report 0% and
   an apparent −5pp decline, and can still produce an interval. Those are not
   valid results for unknown leads. The guarded route withholds dependent results.
   Restore 14. This source companion is not an import-safe reporting template.
3. **Nonbinary counts:** set C3=201. Leads/session becomes 1.005; the source
   square-root expression may still return a number for these particular totals.
   A displayed number does **not** validate a binary-proportion model. The
   existing gated route withholds that interval even if its gate is explicitly
   enabled in a separately labeled synthetic test. Restore 14.
4. **Zero denominator:** set B3=0. The simple source rate has an undefined
   division; it is not a measured zero. The guarded route withholds it. Restore 200.
5. **Session limitation:** restoring 200/200/10/14 repairs arithmetic only; it
   cannot establish independent visitors, one outcome per unit or a valid design.
   Leave all real evidence blank. No customer, cost or traffic-quality conclusion
   follows from the descriptive lift.

The existing approximation rule of at least ten successes and ten non-successes
per arm is a classroom screening rule, not a guarantee of valid inference.
Neither route corrects repeat sessions, clustering, repeated significance looks,
nonrandom allocation or changed traffic mix. No public campaign, account, runtime
service, desktop GUI or actual media was used to make this companion.
