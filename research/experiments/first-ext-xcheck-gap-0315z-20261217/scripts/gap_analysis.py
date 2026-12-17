#!/usr/bin/env python3
"""gap_analysis.py — nfull*(q0) - first(q0) gap structure over q0=3..64.

Inputs (published, sha-verified):
  - nfull-audit.json (2250z kit): nfull_star + minM for q0=3..64 (62 values)
  - first-table-q0-1-80.json (0130z kit): first(q0) for q0=1..80
  - first-table-q0-81-100.json (this kit): first(q0) for q0=81..100

Outputs: gap-analysis.json with
  - per-q0 gap = nfull* - first, mechanism classification
  - distribution and the loophole incidence set
  - consistency: gap >= 0 for all q0 (weak board-fit rule, 62/62;
    the universal form first(q0) <= nfull*(q0) is an elementary theorem,
    see K2559)

Mechanism classification (witnessM vs minM):
  subset(minM) : some witness achieving first has M == minM
  loophole     : every witness achieving first has M > minM
"""
import json, os

HERE = os.path.join(os.path.dirname(__file__), '..', 'outputs')
WORK = '/home/user/work'

def main():
    aud = json.load(open(f'{WORK}/nfull-audit.json'))
    minM = {r['q0']: r['minM'] for r in aud['results']}
    nfull = {r['q0']: r['nfull_star'] for r in aud['results']}
    t80 = json.load(open(f'{WORK}/kit0130/outputs/first-table-q0-1-80.json'))
    first = {r['q0']: r['first'] for r in t80['rows']}
    wit80 = {}
    for r in t80['rows']:
        w = r.get('witnessM')
        if w is None:
            continue
        wit80[r['q0']] = w if isinstance(w, list) else [w]
    t100 = json.load(open(f'{HERE}/first-table-q0-81-100.json'))
    for r in t100['rows']:
        first[r['q0']] = r['first']
        wit80[r['q0']] = [r['witnessM']]

    rows = []
    for q in sorted(nfull):
        if q not in first:
            continue
        gap = nfull[q] - first[q]
        ws = wit80.get(q)
        if ws is None:
            mech = 'unknown(witnessM n/a)'
        elif all(w == minM[q] for w in ws):
            mech = 'subset(minM)'
        elif all(w > minM[q] for w in ws):
            mech = 'loophole'
        else:
            # witnesses at minM and beyond: minM achieves first -> subset mechanism
            mech = 'subset(minM)+extraWitnesses' if any(w == minM[q] for w in ws) else 'mixed'
        rows.append({'q0': q, 'nfull_star': nfull[q], 'first': first[q], 'gap': gap,
                     'minM': minM[q], 'witnessM': ws, 'mechanism': mech})

    dist = {}
    for r in rows:
        dist[r['gap']] = dist.get(r['gap'], 0) + 1
    ge2 = [r['q0'] for r in rows if r['gap'] >= 2]
    loopholes = [r['q0'] for r in rows if r['mechanism'].startswith('loophole')]
    neg = [r['q0'] for r in rows if r['gap'] < 0]
    subset_ge2 = [r['q0'] for r in rows if r['gap'] >= 2 and r['mechanism'].startswith('subset')]

    out = {
        'title': 'nfull* - first gap structure, q0=3..64 (62 denominators)',
        'note': 'gap = nfull_star - first. Weak form first <= nfull* holds 62/62 and is an elementary theorem (minM class realizing nfull* fits in an nfull* board). Window form first in {nfull*, nfull*-1} is refuted: 15 counterexamples, max gap 23 (q0=63). Mechanisms: subset = a minM class contains a 5-subset tighter than its full bbox; loophole = no minM class achieves first (witness M > minM).',
        'n': len(rows),
        'gapDistribution': dist,
        'gapGE2': ge2,
        'gapGE2subsetMechanism': subset_ge2,
        'loopholeSet': loopholes,
        'loopholeIncidence': f'{len(loopholes)}/{len(rows)}',
        'negativeGaps': neg,
        'rows': rows,
    }
    with open(f'{HERE}/gap-analysis.json', 'w') as fh:
        json.dump(out, fh, indent=1)
        fh.write('\n')
    print(json.dumps({k: out[k] for k in ['n', 'gapDistribution', 'gapGE2', 'loopholeSet', 'negativeGaps']}))

if __name__ == '__main__':
    main()
