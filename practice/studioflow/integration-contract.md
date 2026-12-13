# Required integration contract — offline solution and hosted acceptance

NEW project contract, not an installed connection. The source requirements for
form acceptance, contact records, permission, delivery, sending, reporting and
exits remain **required** for a hosted project. An offline completed exercise
cannot certify those systems. No accounts or network are needed to inspect this
contract and run the synthetic fixtures.

## Choose one implementation, not an accidental chain of vendors

| Source | Required capability/input | Mapping into this project | Evidence needed before hosted Ready |
|---|---|---|---|
| 5,19 WordPress page | Edit private page/template; form accepted-record/validation; success route | Exact chosen seven-point copy, HTML anchor, success and asset paths | Logged-out private access, authorized editing, actual accepted record; blocked if role/plan lacks control |
| 21 HubSpot form | Email/name field map; hidden form source; per-attempt record; contact upsert | `fitness_checklist_page` retained as `form_source`; explicit allowlist derives `studio-checklist` sequence source | Original form log, field values and separate contact subscription status; CRM marketing-contact flag is not consent |
| 22 Jotform delivery | Accepted callback, addressed autoresponse, success page, public authorized asset | This is an alternative form/delivery system, **not** assumed connected to the HubSpot form | Either prove same chosen form triggers delivery or mark Blocked; valid owned-inbox test and identical asset in email/success |
| 38 Mailchimp | Marketing-only hosted signup, double opt-in, choice/version snapshot | Separate from asset request; require affirmative choice then confirmed status/time | Three owned-address tests; integration opt-in behavior checked separately; hosted-setting switch does not configure third-party forms |
| 39 sender | Monitored from/reply identity and authorized domain authentication | StudioFlow name for this fiction; real sender/mailbox owner documented privately | Actual provider instructions, authorized DNS owner and two received/replied tests; no guessed records or credentials in repo |
| 40 symbolic map | AND entry gate, 0/2/4/7 sequence, no reentry, always-on exits | Exact field mapping below; test original negative/unknown cases | Trigger change, source, confirmed permission, deliverability, unsubscribe/booking state and active/completed tags checked |
| 42 MailerLite | Test-only workflow plus entry/exclusion groups | Alternative implementation; `Workshop - converted` -> goal marker only after evidence of mapping | Distinct confirmed/pending/unsubscribe/conversion cases and full delayed-send observation; manual group test alone not booking integration |
| 43 Mailchimp drafts | Link finished asset, four permissioned messages | Use actual seven-point title, not an unshipped Homepage Checklist file | Delivered owned-inbox link/preview checks; newly chosen cadence requires matching choice wording |
| 47 HubSpot workflow | Four automated-email actions, delay intervals, remove ineligible, goal unenrollment | Explicitly rebuild/import chosen messages and permission records; do not assume earlier Mailchimp draft appears here | Appropriate role/plan, automation and conversion-goal capability; no re-enrollment, test exits before next action. Blocked if missing |
| 48 MailerLite review | Received messages, subscriber activity and separate exit contacts | Test the chosen provider, not evidence from another vendor | Complete-copy run, unsubscribe run and conversion run with actual timestamps; no test-send preview passed as workflow entry |
| 49–51 GTM/analytics | Accepted-success action, one request event, campaign fields, consent/PII policy | Pure adapter in this companion supplies markers only; actual tag deployment not supplied | Bind only after authoritative acceptance, no invalid/click/refresh duplicate, actual Tag Assistant/DebugView and matched form records |

No current provider feature tier or pricing is asserted. Before migration,
record product, role, plan capabilities and owner in the lesson 5 worksheet.
If any required action is unavailable, mark **Blocked**, retain the prior results
and choose a capable approved route before launch. Do not replace an unknown
permission record with a tag or purchase plan capacity without authorization.

## Canonical fields and semantics

| Field | Meaning / authoritative source | Invalid or missing behavior |
|---|---|---|
| accepted_id | Unique accepted-attempt ID from form storage, immutable | No ID/no accepted marker; reject conflicting reused IDs |
| contact_id | Synthetic ID here; real contact key private in CRM | Two attempts may update one contact; do not deduplicate events by person |
| form_source | Exact recorded form origin `fitness_checklist_page` | Preserve original value; only explicit map yields canonical sequence source |
| sequence_source | `studio-checklist` from allowlist above | Unknown/wrong source blocks entry; never overwrite UTM or provider original-source |
| marketing_choice | Explicit true/false separate from request | False/unknown means requested asset only |
| permission_status | `confirmed` only after required opt-in step | Pending/revoked/unknown blocks marketing |
| wording_version | `studioflow-four-tips-v1` snapshot actually shown | Wrong/missing blocks entry; never fabricate history |
| confirmed_at | Source-provided confirmation timestamp | Blank/malformed blocks entry; request time is not confirmation time |
| unsubscribed | Explicit false at eligibility; true on withdrawal | Unknown blocks; true immediately stops later markers |
| delivery_eligible | Authoritative no suppression/bounce problem | Unknown/false blocks marketing; retains historical events |
| booking_state | Explicit `none` or `booked`; unknown distinct | Unknown blocks; booked stops before next message |
| assessment_booked_at | Recorded timestamp of confirmed booking | Missing+booked is inconsistent and blocks; timestamp+none is inconsistent |
| request_submitted | A fit-assessment request, not a booking | Does not trigger booked exit; no future call is promised by local screen |
| prior_enrollment | Evidence of active/completed enrollment | True/unknown blocks; no silent replay |

HubSpot `Fit assessment booked=True` maps to booked only with authoritative
booking record/time; false must explicitly map to none. A missing field is
unknown, not false. MailerLite converted-group membership can test exits but
must be linked to the real chosen goal before operational use. Payment and
qualification are separate events and do not derive from resource activity.

For this local model, map `confirmed_at` to an ISO timestamp with date, `T`,
hours:minutes:seconds, optional 1–6 fractional digits and explicit `Z` or numeric
timezone offset (for example `2026-11-02T09:00:00Z`). Preserve the original
provider record privately; do not guess a timezone or substitute request time.
A syntactically valid value does not prove confirmation, ownership or chronology.
Missing or malformed values block entry and stop later markers if introduced
during the sequence. To test this field without changing the supplied fixtures:

```sh
python3 -B practice/studioflow/check_confirmation_time.py
```

This focused exercise copies the confirmed contact, replaces its timestamp,
then checks entry and day-2 invalidation. Expected: malformed values emit no
entry markers; day-2 invalidation retains only day 0; valid supplied timestamps
retain days 0,2,4,7. Requested checklist access remains independent of marketing.

## Acceptance/reconciliation procedure

1. Freeze copy/version and keep a private mapping record; separate test IDs from
   customer data. Check rejection cases create no accepted record or lead marker.
2. Accept a single test request. Persist authoritative ID first, then emit
   `lead_submission_accepted`/`generate_lead` with request ID only. This companion
   emits neither network traffic nor real analytics. Retry the callback with the
   same ID: one event. An actually new attempt from the same person gets a new ID.
3. Read the same ID in form/CRM records; compare accepted count with distinct
   contacts, not as if equal metrics. A source label is not a campaign or consent.
4. Deliver the requested asset independently of optional marketing. Verify actual
   success access and real email only if promised; the local route sends none.
5. Confirm choice/version/time using the relevant provider record; enroll once.
   Wait/check on days 0,2,4,7. Re-evaluate eligibility immediately on changes and
   before each send. Stop on unsubscribe, booking, suppression or unknown status.
6. Test unsubscribe before day2 and conversion before day4; preserve old events,
   remove active state, distinguish completed from exited. A request alone is not
   conversion. Reconcile real scheduled queues/activity before claiming success.
7. Compare the expected fixture solution with the local model, then leave the
   original real-business evidence sheets blank until those systems are tested.

The checker is a **reference model** of these rules, not SDK code to paste into
provider systems. Its exact-byte fixture checks are necessary local evidence,
not sufficient hosted acceptance. No original safety gate or source narration
has been edited by this companion.
