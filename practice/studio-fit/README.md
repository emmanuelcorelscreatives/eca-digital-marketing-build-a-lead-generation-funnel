# Local Studio Fit request-to-asset practice

This is a **new synthetic companion**, not a recovered provider configuration
or completed final project. It carries the course's fitness studio website
checklist idea through a small runnable journey. Python 3.9+ standard library
only. No hosting, advertising, contact account, analytics tag or email needed.

```sh
python3 check_funnel.py
python3 funnel.py
```

The check starts and closes its own ephemeral loopback listener. The second
command serves `http://127.0.0.1:8765/` until Ctrl+C. If that port is already
occupied, stop and choose an unused port by editing the final `new_server`
argument; do not terminate an unrelated process. Do not expose this practice
server on a public interface or use it for real contact collection.

## Try the journey

1. Open the landing page, optionally with the lesson50 example UTM parameters.
   It promises five checklist items and one improvement to retest. The asset
   actually supplies those five items. No testimonials, outcome guarantees or
   unsupported time-saving claims are supplied.
2. Enter `learner@example.test`, with the optional marketing choice unchecked.
   The accepted attempt redirects to checklist access. Repeat with it selected:
   access remains available, and **neither choice sends marketing or confirms
   permission**. There is no email provider, confirmation link or persisted
   permission record. Continue the separate consent simulation in
   [lesson40](../../modules/07/lessons/40-build-the-automation-rules/practice/README.md)
   if you want to reason about entry/exit rules.
3. Invalid or missing input must not reach acceptance. Only fictional
   `@example.test` addresses are permitted here. This special teaching restriction
   is not a real-world email-validation rule. Try the server check to exercise
   duplicate-field and non-fictional-domain rejection without browser validation.
4. Reload the access page: it does not create another accepted attempt. Submitting
   the same address again **does** create another attempt. The count is not unique
   people, contacts or leads; no contact database or deduplication is implemented.
5. Open the checklist directly or use the recovery link. No sign-in, marketing
   permission or external resource is needed. A direct access-page visit is not
   proof a request was accepted. The server's in-memory count resets on exit.

## Measurement and review boundaries

The real local HTTP check exercises routes/status/body and server state, not
browser appearance. UTM parameters are accepted on the URL but are not stored,
attributed or transmitted. The counter is an accepted-attempt demonstration,
not `generate_lead`, Tag Manager, an analytics visitor/session count, a consent
receipt or a marketing automation trigger. Do not infer those integrations from
its existence. Use lesson50's own provider-specific validation for an authorized
live implementation, excluding controlled tests from performance reports.

Use the original mobile/accessibility worksheet for real browser checks:
320/375 widths, keyboard, labels, focus, contrast and screen-reader behavior.
They have not been executed for this companion. The code supplies visible labels,
semantic headings, viewport and focus styling but that is not accessibility
certification. No public deployment, inbox delivery, optional-marketing permission,
booking, conversion or lawful-processing review is performed. The production
lesson's source labels also differ (`fitness_checklist_page` versus
`studio-checklist`); choose one explicit mapping in your own approved setup,
not an unverified assumption that they are identical platform fields.
