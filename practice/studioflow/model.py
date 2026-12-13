"""NEW offline reference rules. No network, filesystem persistence or email."""
from datetime import datetime
import re

DAYS = (0, 2, 4, 7)
VERSION = 'studioflow-four-tips-v1'


def confirmation_time_present(value):
    """Validate timestamp syntax, not the truth of a permission record."""
    if not isinstance(value, str) or not re.fullmatch(
            r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,6})?(?:Z|[+-]\d{2}:[0-5]\d)',
            value, flags=re.ASCII):
        return False
    try:
        parsed = datetime.fromisoformat(value.replace('Z', '+00:00'))
        return parsed.utcoffset() is not None
    except ValueError:
        return False


def source_map(value):
    return {'fitness_checklist_page': 'studio-checklist'}.get(value)


def eligible(c):
    return (c.get('accepted') is True and bool(c.get('contact_id'))
            and source_map(c.get('form_source')) == 'studio-checklist'
            and c.get('marketing_choice') is True
            and c.get('permission_status') == 'confirmed'
            and c.get('wording_version') == VERSION
            and confirmation_time_present(c.get('confirmed_at'))
            and c.get('unsubscribed') is False
            and c.get('delivery_eligible') is True
            and c.get('booking_state') == 'none'
            and c.get('assessment_booked_at') is None)


def timeline(contact, changes=()):
    """Observe state every day; emit eligibility markers only, never sends."""
    c = dict(contact)
    if c.get('prior_enrollment') is not False or not eligible(c):
        return []
    markers = []
    for day in range(8):
        for change in changes:
            if change.get('day') == day:
                c.update({k: v for k, v in change.items() if k != 'day'})
        if not eligible(c):
            return markers
        if day in DAYS:
            markers.append(day)
    return markers


def reconcile(requests):
    """Acceptance first, one event per immutable ID; no PII in payload."""
    seen, contacts, events = {}, set(), []
    for r in requests:
        if r.get('accepted') is not True or r.get('valid') is not True:
            continue
        request_id, contact = r.get('accepted_id'), r.get('contact_id')
        if not request_id or not contact:
            continue
        identity = (contact, r.get('form_source'))
        if request_id in seen:
            if seen[request_id] != identity:
                raise ValueError('Conflicting immutable accepted ID; reconcile source')
            continue
        seen[request_id] = identity
        contacts.add(contact)
        events.append({'event': 'lead_submission_accepted', 'request_id': request_id})
    return {'accepted_attempts': len(seen), 'unique_contacts': len(contacts),
            'events': events}


def asset_access(request):
    """Requested-asset access independent of marketing; fixture-only receipt."""
    accepted = (request.get('accepted') is True and request.get('valid') is True
                and bool(request.get('accepted_id')) and bool(request.get('contact_id')))
    return {'request_accepted': accepted, 'asset_route': 'checklist.html' if accepted else None,
            'marketing_enrolled': False, 'email_sent': False}
