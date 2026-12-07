# Check the Studio Fit follow-up without sending email

The original worksheet uses an accepted checklist submission, the
`studio-checklist` source, confirmed marketing permission, and a separately
recorded fit-assessment booking. This exercise keeps that scenario and the
Day 0/2/4/7 schedule. A booking is not a paid customer or a marketing opt-in.
A confirmation request or asset-access message is not a promotional follow-up;
keep promised asset access separate from optional marketing permission.

## Exercise

Run `python3 check_permission.py` with Python 3.10+ and no dependencies. Read
the expected send-marker days, then try changing just one input. Expect no
marketing markers when permission is pending, submission was rejected, or a
required status is unknown. A confirmed contact can get four markers. After
an unsubscribe at Day 2, expect only the Day 0 marker. A booking recorded
before the Day 4 check allows only Day 0 and Day 2 in this completed example.

## Apply the safety check before each send, not just at entry

The original worksheet checks unsubscribe and booking before later sends. As
an additional safeguard, also recheck positive current permission and delivery
eligibility (including suppression), in line with the list-health lesson. A
contact can lose permission or become suppressed without a newly set unsubscribe
flag. Unknown eligibility must not silently become permission. A previous
sequence enrollment does not authorize re-entry; maintain that history even
if the active tag is removed on exit. Never use a simple presence check as a
substitute for a known status.

This simulation evaluates only the explicit inputs in memory. It applies
synthetic changes before the selected day’s marker; it does not resolve real
concurrency, queued delivery, scheduler timing, tag/state drift, or provider
cancellation. For actual platform acceptance, use only authorized test-only
workflows and owned inboxes. Inspect workflow activity and the inbox past the
delayed-send window before recording a result. Nothing here sends email,
changes contacts, contacts a platform, or establishes legal compliance.
