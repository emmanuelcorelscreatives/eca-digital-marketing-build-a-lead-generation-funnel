"""Focused synthetic learner exercise; no writes, network, clock or sending."""
import json
from pathlib import Path
from model import timeline, asset_access


def main():
    fixtures = json.loads(Path(__file__).with_name('fixtures.json').read_text())
    contact = next(c['contact'] for c in fixtures['cases'] if c['name'] == 'confirmed')
    original = dict(contact)
    invalid = [None, '', '   ', '\t\n', 'not-a-time', True, 123, [], {},
               '2026-11-02', '2026-11-02T09:00:00', '2026-02-30T09:00:00Z',
               '2026-11-02T25:00:00Z', '2026-11-02T09:00:00+25:00',
               '2026-11-02T09:00:00Z ', '2026-11-02T09:00:00+00:99']
    valid = [contact['confirmed_at'], '2026-11-02T09:00:00+00:00',
             '2026-11-02T10:00:00+01:00', '2026-11-02T03:30:00-05:30',
             '2026-11-02T09:00:00.123456Z', '2028-02-29T09:00:00Z']
    checks = 0
    for value in invalid:
        assert timeline(dict(contact, confirmed_at=value)) == [], repr(value)
        assert timeline(contact, [{'day': 2, 'confirmed_at': value}]) == [0], repr(value)
        checks += 2
    for value in valid:
        assert timeline(dict(contact, confirmed_at=value)) == [0, 2, 4, 7], value
        checks += 1
    # A corrected timestamp cannot restore eligibility when another gate is closed.
    for blocked in [{'marketing_choice': False}, {'permission_status': 'pending'},
                    {'unsubscribed': True}, {'prior_enrollment': True}]:
        assert timeline(dict(contact, **blocked)) == [], blocked
        checks += 1
    assert asset_access(fixtures['requests'][0]) == {
        'request_accepted': True, 'asset_route': 'checklist.html',
        'marketing_enrolled': False, 'email_sent': False}
    assert contact == original
    checks += 2
    print(json.dumps({'checks': checks, 'invalid_values': len(invalid),
                      'valid_values': len(valid), 'status': 'PASS'}))


if __name__ == '__main__':
    main()
