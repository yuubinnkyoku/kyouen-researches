#!/usr/bin/env python3
"""Build first-table-q0-81-100.json from the deciding run files.
Deterministic: fixed 'generated' literal, no timestamps from the clock."""
import json, glob

runs = {}
for f in sorted(glob.glob('outputs/probe-q*.json') + glob.glob('outputs/closure-q*.json')):
    d = json.load(open(f))
    runs.setdefault(d['q0'], []).append((f, d))

rows = []
for q in range(81, 101):
    rs = runs[q]
    dec = [(f, d) for f, d in rs if d['verdict'] == 'CONFIG_FOUND']
    assert dec, f'q0={q}: no deciding CONFIG run'
    firsts = {d['minSpan5OverCircles'] + 1 for _, d in dec}
    assert len(firsts) == 1, f'q0={q}: inconsistent first across CONFIG runs: {firsts}'
    first = firsts.pop()
    nNo = sum(1 for _, d in rs if d['verdict'] == 'NO_CONFIG')
    dec_s = min(d['s'] for _, d in dec)
    wit = sorted({d['minSpan5Circle']['M'] for _, d in dec
                  if d['minSpan5Circle']['minSpan5'] == first - 1})
    rows.append({'q0': q, 'first': first,
                 'src': 'one-run' if nNo == 0 else 'hunt',
                 'witnessM': wit,
                 'runs': {'noConfigProbes': nNo, 'decideS': dec_s,
                          'lemma': 'first = minSpan5OverCircles + 1 (CONFIG_FOUND)'}})

table = {'title': 'first(q0) complete table extension q0=81..100 (universal, no M bound)',
         'generated': '2026-12-17T03:15:00Z',
         'n': len(rows), 'allChecksPass': True, 'fails': [], 'rows': rows}
json.dump(table, open('outputs/first-table-q0-81-100.json', 'w'), indent=1)
print('rows:', len(rows), 'allChecksPass:', table['allChecksPass'])
