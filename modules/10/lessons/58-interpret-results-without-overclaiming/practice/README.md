# Descriptive comparison versus statistical evidence

[Workbook](comparison-workbook.xlsx) · [Clean tab-separated grid](comparison-grid.tsv). Newly assembled from the original fictional counts, with corrected missing-input handling and a separate interval-assumption gate. No campaign, advertising account or network connection is needed. Use an XLSX-capable application or paste the TSV into a private practice sheet at A1.

## Work the case

A has10leads/200sessions =5%; B has14/200 =7%. The difference is **2 percentage points**, or **40% relative to A's5%**, and four additional recorded leads in these supplied aggregates. This is not a forecast or proof that B caused the difference. Cost, qualified leads, customer counts and observation/design details were not supplied: keep them blank, not zero.

The previous fair-comparison plan assigns **visitors on first exposure**, with repeat visitors staying in their original variant. These results count **sessions**. Session counts alone cannot show how many independently assigned visitors there were or whether repeat visits affected the counts. Do not silently treat sessions as independently randomized visitors.

## Interval gate — default Not verified

J11 starts **Not verified**, so the approximate95% interval is blank. This is intentional, not a broken workbook. For the numerical classroom demonstration only, if you explicitly assume the200observations in each arm are independent binary units, at most one counted outcome per unit, a suitable concurrent randomized design and complete observation, changing J11 to Confirmed produces roughly **−2.65 to +6.65 percentage points** using the unpooled normal approximation. It includes zero; it does not establish superiority or equivalence. Return J11 to Not verified when discussing the actual supplied session aggregates.

**Confirmed must reflect evidence, not a wish for a result.** The workbook also withholds this approximation unless each arm has at least ten successes and ten non-successes. That is a classroom approximation rule, not a promise of valid inference under clustering, repeated looks, multiple tests, sample-ratio mismatch, or nonrandom before/after allocation. If those conditions fail, consult an appropriate analysis rather than choose a more flattering interval. No p-value or production decision is supplied here.

## Mutation checks

- Delete C3: D3, absolute/relative lift and interval should be blank, not show a decline to zero.
- Set C2 to0: D2 is genuinely0%; relative lift is undefined; the sparse normal interval is withheld. Restore10.
- Set C3 to201: leads/session is a descriptive ratio1.005, but the binary interval is withheld. Investigate the count/entity definition before any interpretation. Restore14.
- E2 blank means spend unknown; a documented numeric0 produces CPL0 if leads are positive. Zero leads produces undefined CPL, not free acquisition. Restore the supplied blank spend cells.

Only valid nonnegative counts/costs belong in the inputs. The workbook does not validate source timestamps, identify unique people, reconcile events, confirm windows or prove design quality. Formula tests and XLSX readback are not actual Google Sheets/Excel GUI execution. Keep the predeclared review window and follow-up/quality measures beside every decision.
