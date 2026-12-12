"""Targeted new-package checks. Standard library; no listener or external I/O."""
import json
from pathlib import Path
from html.parser import HTMLParser
from copy import deepcopy
from model import timeline, eligible, reconcile, source_map, asset_access

P = Path(__file__).resolve().parent
checks = 0


def check(condition, label):
    global checks
    if not condition:
        raise AssertionError(label)
    checks += 1


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links, self.h1, self.labels = [], [], 0, set()
        self.fields, self.disabled, self.asset_items = set(), False, 0
        self.in_checks = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            self.ids.append(a['id'])
        if tag == 'a':
            self.links.append(a.get('href', ''))
        if tag == 'h1':
            self.h1 += 1
        if tag == 'label':
            self.labels.add(a.get('for'))
        if tag == 'input':
            self.fields.add(a.get('id'))
        if tag == 'form':
            check('action' not in a, 'offline form no destination')
        if tag == 'fieldset' and 'disabled' in a:
            self.disabled = True
        if tag == 'ol' and a.get('id') == 'checks':
            self.in_checks = True
        if tag == 'li' and self.in_checks:
            self.asset_items += 1
        check(tag not in {'script', 'iframe'}, 'no active or remote embed')
        check(not any(k.startswith('on') for k in a), 'no inline script handler')
        check(not any(str(v).startswith(('http:', 'https:', '//')) for v in a.values()), 'local resources only')

    def handle_endtag(self, tag):
        if tag == 'ol':
            self.in_checks = False


def main():
    f, expected = (json.loads((P / n).read_text()) for n in ['fixtures.json', 'expected.json'])
    for case in f['cases']:
        got = timeline(case['contact'], case['changes'])
        check(got == expected['days'][case['name']] == case['expected_days'], case['name'])
    c = f['cases'][0]['contact']
    for field in ['accepted', 'contact_id', 'form_source', 'marketing_choice', 'permission_status',
                  'wording_version', 'confirmed_at', 'unsubscribed', 'delivery_eligible',
                  'booking_state', 'prior_enrollment']:
        mutated = deepcopy(c)
        mutated.pop(field)
        check(timeline(mutated) == [], 'missing field blocks: ' + field)
    for day in range(8):
        for change in [{'unsubscribed': True}, {'booking_state': 'booked', 'assessment_booked_at': 'synthetic'},
                       {'permission_status': 'revoked'}, {'delivery_eligible': False}]:
            check(timeline(c, [{'day': day, **change}]) == [d for d in (0, 2, 4, 7) if d < day], 'exit day ' + str(day))
    check(source_map('fitness_checklist_page') == 'studio-checklist', 'explicit map')
    check(source_map('studio-checklist') is None, 'no guessed original source')
    for choice in [True, False, None]:
        for confirmed in ['confirmed', 'pending', None]:
            request = dict(f['requests'][0], marketing_choice=choice, permission_status=confirmed)
            access = asset_access(request)
            check(access['request_accepted'] and access['asset_route'] == 'checklist.html', 'asset not consent-gated')
            check(access['marketing_enrolled'] is False and access['email_sent'] is False, 'asset never auto-enrolls/sends')
    check(asset_access({'accepted': False})['asset_route'] is None, 'rejected request no acceptance claim')
    result = reconcile(f['requests'])
    for field in ['accepted_attempts', 'unique_contacts']:
        check(result[field] == expected[field], field)
    check([e['request_id'] for e in result['events']] == expected['event_ids'], 'event IDs')
    check(all(set(e) == {'event', 'request_id'} for e in result['events']), 'no contacts/emails/campaign in event')
    for missing in ['accepted_id', 'contact_id', 'accepted', 'valid']:
        record = dict(f['requests'][0]); record.pop(missing)
        check(reconcile([record])['accepted_attempts'] == 0, 'missing acceptance field ' + missing)
    bad = dict(f['requests'][0], contact_id='conflict')
    try:
        reconcile([f['requests'][0], bad])
    except ValueError:
        check(True, 'conflicting id fail closed')
    else:
        check(False, 'conflicting id must fail')
    check(30 + 5*20 == expected['labor_minutes'] and expected['cash'] == 0, 'bounded arithmetic')
    observations = f['harbor_mock_observations']
    check([r['item'] for r in observations] == list(range(1, 8)), 'seven worked inputs')
    statuses = ['Missing' if not r['present'] else 'Clear' if r['clear'] else 'Unclear' for r in observations]
    check(statuses == expected['asset_statuses'], 'fixture solution statuses')
    check(statuses[expected['first_fix']['item'] - 1] == 'Missing', 'worked priority addresses evidenced gap')
    check(sum(f['source_cards'].values()) == 10 and f['source_cards']['text'] == 6, 'search-card tally')
    pages = {}
    for path in P.glob('*.html'):
        page = Page(); page.feed(path.read_text()); pages[path.name] = page
        check(page.h1 == 1, path.name + ' one H1')
        check(len(page.ids) == len(set(page.ids)), 'unique IDs')
        check(page.fields <= page.labels, 'visible label bindings')
    for name, page in pages.items():
        for link in page.links:
            target, _, fragment = link.partition('#')
            target = target or name
            check(target in pages, 'local link exists ' + link)
            if fragment:
                check(fragment in pages[target].ids, 'fragment exists ' + fragment)
    check(pages['landing.html'].disabled, 'display form cannot submit')
    check(pages['checklist.html'].asset_items == 7, 'actual seven-check asset')
    guide = (P/'content.html').read_text()
    check(guide.split('<tbody>')[1].split('</tbody>')[0].count('<tr><th>') == 3, 'actual three-row audit worksheet')
    check(all(x in guide for x in ['1. Name', '2. Match', '3. Trace']), 'completed three-part guide')
    print(f'PASS: {checks} targeted NEW package assertions; synthetic state/content/link checks, no network, server or email. Not hosted, browser or business acceptance.')


if __name__ == '__main__':
    main()
