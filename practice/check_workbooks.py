"""Offline cached-value/structure checks; not a spreadsheet formula interpreter."""
from pathlib import Path
import math
import zipfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
checks = 0


def check(actual, expected):
    global checks
    if isinstance(expected, (int, float)):
        assert isinstance(actual, (int, float)) and math.isclose(actual, expected, rel_tol=1e-9, abs_tol=1e-9), (actual, expected)
    else:
        assert actual == expected, (actual, expected)
    checks += 1


def workbook(name, sheet_number=1):
    matches = list(ROOT.glob('modules/**/' + name))
    assert len(matches) == 1, matches
    with zipfile.ZipFile(matches[0]) as z:
        assert not any(p.startswith('xl/externalLinks/') or p.endswith('vbaProject.bin') for p in z.namelist())
        sheet = ET.fromstring(z.read(f'xl/worksheets/sheet{sheet_number}.xml'))
    # Sheet 1 is the source route; lesson 53 sheet 2 is an optional extension.
    return {c.attrib['r']: c for c in sheet.findall('.//m:sheetData/m:row/m:c', NS)}


def cached(cells, address):
    c = cells.get(address)
    if c is None:
        return None
    v = c.find('m:v', NS)
    if v is None or not v.text:
        return None
    assert c.attrib.get('t') != 'e', (address, v.text)
    return v.text if c.attrib.get('t') in ('s', 'str') else float(v.text)


def numeric(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value) and value >= 0


def ratio(cost, count):
    return cost / count if numeric(cost) and numeric(count) and count > 0 and int(count) == count else None


def costs(media=2400, hours=15, hourly=60, software=300, leads=120, qualified=24, customers=6):
    labor = hours * hourly if numeric(hours) and numeric(hourly) else None
    total = media + labor + software if all(numeric(v) for v in (media, labor, software)) else None
    return {'B9': labor, 'B10': total, 'B12': ratio(media, leads), 'B13': ratio(total, leads), 'B14': ratio(total, qualified), 'B15': ratio(total, customers)}


def main():
    source = workbook('pilot-acquisition-cost.xlsx')
    pilot = workbook('pilot-acquisition-cost.xlsx', 2)
    for c, v in costs().items():
        check(cached(pilot, c), v)
    for key, v in {'B9': 900, 'B10': 3600, 'B12': 20, 'B13': 30, 'B14': 150, 'B15': 600}.items():
        check(costs()[key], v)
    for field in ('media', 'hours', 'hourly', 'software'):
        for bad in (None, 'unknown', -1):
            for c in ('B10', 'B13', 'B14', 'B15'):
                check(costs(**{field: bad})[c], None)
    for field, cell in (('leads', 'B13'), ('qualified', 'B14'), ('customers', 'B15')):
        for bad in (None, 'unknown', -1, 0, 1.5):
            check(costs(**{field: bad})[cell], None)
    check(costs(software=0)['B15'], 550)
    check(costs(media=0)['B12'], 0)
    p = next(ROOT.glob('modules/09/lessons/53-*/practice/pilot-acquisition-grid.tsv'))
    handout = next(p.parent.parent.glob('resources/01-*')).read_text()
    rows = p.read_text().splitlines()
    for i, row in enumerate(rows, 1):
        fields = row.split('\t')
        if len(fields) == 2 and fields[1].startswith('='):
            formula = pilot['B' + str(i)].find('m:f', NS).text
            check('=' + formula, fields[1])
            check(f'B{i}: {fields[1]}' not in handout, True)
    source_rows = (p.parent / 'source-manual-grid.tsv').read_text().splitlines()
    expected_formulas = {9: '=B6*B7', 10: '=SUM(B5,B8,B9)', 12: '=IF(B2=0,"",B5/B2)', 13: '=IF(B2=0,"",B10/B2)', 14: '=IF(B3=0,"",B10/B3)', 15: '=IF(B4=0,"",B10/B4)'}
    for i, formula in expected_formulas.items():
        check(source_rows[i-1].split('\t')[1], formula)
        check('=' + source['B'+str(i)].find('m:f', NS).text, formula)
        check(f'B{i}: {formula}' in handout, True)
        check(cached(source, 'B'+str(i)), costs()['B'+str(i)])
    score = workbook('weekly-funnel-scorecard.xlsx')
    totals = [2700, 278, 200, 71, 19]
    for col, v in zip('CDEFG', totals):
        check(cached(score, col + '5'), v)
    for col, v in zip('HIJK', [278/2700, 200/278, 71/278, 19/71]):
        check(cached(score, col + '5'), v)
    scenarios = workbook('funnel-cost-scenarios.xlsx')
    for col, customers, labor, repeats in [('B', 3, 600, 0), ('C', 1, 600, 0), ('D', 3, 1200, 0), ('E', 3, 600, 6)]:
        leads = 30 - repeats
        total = 1200 + labor
        for row, v in {5: leads, 14: customers*3000, 18: 12/leads, 23: total/leads, 25: total/customers, 26: customers*3000/1200, 27: customers*3000-total}.items():
            check(cached(scenarios, col + str(row)), v)
    comparison = workbook('comparison-workbook.xlsx')
    for cell, v in {'D2': 10/200, 'D3': 14/200, 'J2': 2, 'J3': .4}.items():
        check(cached(comparison, cell), v)
    for cell in ('F2', 'F3', 'J9', 'J10'):
        check(cached(comparison, cell), None)
    print(f'PASS: {checks} cached-value, formula-text and independent reference assertions across four workbooks; no network. Not Excel/Sheets recalculation or live funnel evidence.')


if __name__ == '__main__':
    main()
