# Four funnel-cost scenarios

[Open the worked workbook](funnel-cost-scenarios.xlsx) or follow the [original exercise](../resources/01-Synthetic-funnel-scorecard.txt) in a private practice spreadsheet. The XLSX reproduces the supplied fictional arithmetic; it does not need a campaign account, analytics tag, inbox or live data.

## Start fresh after lesson 53

This is a separate dataset, not the lesson 53 pilot. Start a blank sheet with this lesson's original 29-row block. Lesson 53's labor formula B9 becomes customer count here; B10 is media spend, B12 is revenue per customer, and B13 is media + labor. Do not carry forward its $300 software or either of its formula routes.

The narrated workshop starts with baseline B only, then copies B1:B29 to C1, D1 and E1. The worked XLSX already contains the completed four columns: use it as a reference, not as an unmodified starting screen. Source rows, formulas and scenario changes are preserved; its Readme tab and display formatting are companion additions.

## Rebuild first, then compare

1. Duplicate the baseline column three times, including its formulas. In the copies, change only the stated variable: customers3→1, labor$600→$1,200, or duplicate submissions0→6. Do not apply the three changes to one column.
2. Reconcile accepted submissions versus unique leads. Sessions are not people; a form submission is not a confirmation, qualified lead, booking or paid customer. The duplicate scenario assumes exactly six repeats and 24 distinct remaining contacts with 24 distinct confirmations. It does not prove that real records can be deduplicated by subtraction.
3. Compare the answers:

| Outcome | Baseline | One customer | Doubled labor | Six duplicates |
|---|---:|---:|---:|---:|
| Unique accepted leads | 30 | 30 | 30 | 24 |
| Qualified per unique lead | 40% | 40% | 40% | 50% |
| Media + labor per unique lead | $60 | $60 | $80 | $75 |
| Media + labor per customer | $600 | $1,800 | $800 | $600 |
| Attributed revenue / media spend | 7.5× | 2.5× | 7.5× | 7.5× |
| Attributed revenue less media + labor | $7,200 | $1,200 | $6,600 | $7,200 |

## Interpret, don't just compute

- In the duplicate scenario, the quality rate rises because the denominator was corrected while 12 qualified leads stay fixed. This is not proof that traffic improved. The media cost per accepted submission remains $40, whereas media cost per unique lead changes from $40 to $50.
- Higher labor worsens cost per customer without changing media ROAS. The two measures use different cost bases.
- The original “fully loaded” labels include only the fictional **media and labor** here. This is not lesson53's separate media/labor/allocated-software example. Revenue minus those acquisition costs is not profit, contribution margin after fulfillment, or incremental revenue caused by advertising.
- Set baseline customers to zero in a copy: attributed revenue drops to $0 and CAC returns `#DIV/0!` (undefined in this original worksheet), not $0 CAC. Restore 3. Do not publish an error as a numerical measure. Keep unknown and observed zero distinct; these formulas assume the complete supplied inputs, not blank imports.
- In a real scorecard verify currency, matching cost/outcome window, unique entity rules, active attribution definitions and conversion maturity before comparing variants. Do not infer later engagement or paid outcomes from a booked call or a browser event.

The exercise was checked in an isolated formula engine and read back from XLSX. Actual Excel/Sheets UI, live reporting and attribution were not tested.
