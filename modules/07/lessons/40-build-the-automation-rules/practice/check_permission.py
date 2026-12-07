"""Synthetic state table: no email, network, or provider integration."""
from dataclasses import dataclass, replace

DAYS = (0, 2, 4, 7)


@dataclass(frozen=True)
class Contact:
    accepted: bool | None = True
    source: str = 'studio-checklist'
    consent: str = 'confirmed'
    unsubscribed: bool | None = False
    booked: bool | None = False
    delivery_eligible: bool | None = True
    prior_enrollment: bool = False


def permitted(c):
    return (c.accepted is True and c.source == 'studio-checklist'
            and c.consent == 'confirmed' and c.unsubscribed is False
            and c.booked is False and c.delivery_eligible is True)


def trace(start, changes=(), *, confirmed_event=True):
    """Apply scheduled synthetic updates before that day's recorded markers."""
    sent = []
    if confirmed_event is not True or start.prior_enrollment is not False or not permitted(start):
        return sent, 'not entered'
    contact = start
    for day in DAYS:
        for effective_day, fields in changes:
            if effective_day == day:
                contact = replace(contact, **fields)
        if contact.unsubscribed is True:
            return sent, 'unsubscribed'
        if contact.booked is True:
            return sent, 'converted'
        if not permitted(contact):
            return sent, 'blocked pending review'
        sent.append(day)
    return sent, 'completed'


def main():
    c = Contact()
    scenarios = [
        ('confirmed', c, (), True, ([0, 2, 4, 7], 'completed')),
        ('no confirmation event', c, (), False, ([], 'not entered')),
        ('pending', replace(c, consent='pending'), (), True, ([], 'not entered')),
        ('rejected form', replace(c, accepted=False), (), True, ([], 'not entered')),
        ('wrong source', replace(c, source='other'), (), True, ([], 'not entered')),
        ('unknown unsubscribe', replace(c, unsubscribed=None), (), True, ([], 'not entered')),
        ('unknown booking', replace(c, booked=None), (), True, ([], 'not entered')),
        ('duplicate entry', replace(c, prior_enrollment=True), (), True, ([], 'not entered')),
        ('already booked', replace(c, booked=True), (), True, ([], 'not entered')),
        ('unsubscribe before later send', c, ((2, {'unsubscribed': True}),), True, ([0], 'unsubscribed')),
        ('book before later send', c, ((4, {'booked': True}),), True, ([0, 2], 'converted')),
        ('withdraw permission without unsubscribe flag', c, ((4, {'consent': 'revoked'}),), True, ([0, 2], 'blocked pending review')),
        ('hard bounce suppresses', c, ((2, {'delivery_eligible': False}),), True, ([0], 'blocked pending review')),
        ('unknown eligibility at first send', c, ((0, {'delivery_eligible': None}),), True, ([], 'blocked pending review')),
    ]
    for name, start, changes, event, expected in scenarios:
        actual = trace(start, changes, confirmed_event=event)
        assert actual == expected, (name, actual, expected)
    print(f'PASS: {len(scenarios)} synthetic consent, suppression and exit cases; zero email sent.')


if __name__ == '__main__':
    main()
