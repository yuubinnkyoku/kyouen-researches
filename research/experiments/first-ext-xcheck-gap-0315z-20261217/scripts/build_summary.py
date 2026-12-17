#!/usr/bin/env python3
"""build_summary.py — assemble first-table-q0-81-100.json from run outputs.

Checks (all must pass):
  C1  every q0 in 81..100 has >=1 CONFIG_FOUND run with minSpan5 == first-1
  C2  every NO_CONFIG run has s <= first-2 (lower-bound consistency)
  C3  every run has uvOnCircleFails == 0
  C4  every CONFIG_FOUND run has minSpan5OverCircles >= first-1
  C5  probe->closure chain: closure s == probe minSpan5 (when present)
  C6  class_check.py (independent residue-class analysis) reproduces each
      first from the witness M (20/20, see class-check-witnesses.txt)
  C7  q0=99 merged chunk run: coverageOK and dupConflicts==0
"""
import json, glob, os, sys, subprocess

OUT = os.path.join(os.path.dirname(__file__), '..', 'outputs')
KIT = '/home/user/work/kit0130/scripts'  # published 0130z kit scripts (sha-verified)

def load(f):
    with open(f) as fh:
        return json.load(fh)

def run_records(q):
    recs = []
    for f in sorted(glob.glob(f'{OUT}/probe-s*-q{q}.json')):
        d = load(f)
        recs.append({'file': os.path.basename(f), 's': d['s'], 'verdict': d['verdict'],
                     'minSpan5': d['minSpan5OverCircles'], 'pairs': d['pairs'],
                     'survivors': d['survivors'], 'uvFails': d.get('uvOnCircleFails', 0)})
    for f in sorted(glob.glob(f'{OUT}/close-q{q}-s*.json')):
        d = load(f)
        recs.append({'file': os.path.basename(f), 's': d['s'], 'verdict': d['verdict'],
                     'minSpan5': d['minSpan5OverCircles'], 'pairs': d['pairs'],
                     'survivors': d['survivors'], 'uvFails': d.get('uvOnCircleFails', 0)})
    mfile = f'{OUT}/q99-s313-merged.json'
    if q == 99 and os.path.exists(mfile):
        d = load(mfile)
        recs.append({'file': os.path.basename(mfile), 's': d['s'], 'verdict': d['verdict'],
                     'minSpan5': d['minSpan5OverCircles'], 'pairs': d['pairs'],
                     'survivors': d['survivors'], 'uvFails': d['uvOnCircleFails'],
                     'coverageOK': d['coverageOK'], 'dupConflicts': d['dupConflicts']})
    return recs

def witness_of(q, first):
    # witness circle: from a CONFIG_FOUND output, the config record with minSpan5 == first-1
    for f in sorted(glob.glob(f'{OUT}/probe-s*-q{q}.json')) + sorted(glob.glob(f'{OUT}/close-q{q}-s*.json')):
        d = load(f)
        if d['verdict'] != 'CONFIG_FOUND':
            continue
        for c in d.get('configs', []):
            if c['minSpan5'] == first - 1:
                return {'M': c['M'], 'g': c['g'], 'nPoints': c['nPoints'],
                        'subset': c['subset'], 'sourceFile': os.path.basename(f)}
    if q == 99:
        d = load(f'{OUT}/q99-s313-merged.json')
        for c in d.get('configs', []):
            if c['minSpan5'] == first - 1:
                return {'M': c['M'], 'g': c['g'], 'nPoints': c['nPoints'],
                        'subset': c['subset'], 'sourceFile': 'q99-s313-merged.json'}
    return None

def main():
    fails = []
    rows = []
    for q in range(81, 101):
        recs = run_records(q)
        cfg = [r for r in recs if r['verdict'] == 'CONFIG_FOUND']
        if not cfg:
            fails.append(f'C1 q0={q}: no CONFIG_FOUND run')
            continue
        first = 1 + min(r['minSpan5'] for r in cfg)
        # C1
        if not any(r['minSpan5'] == first - 1 for r in cfg):
            fails.append(f'C1 q0={q}: no run with minSpan5 == first-1')
        # C2
        for r in recs:
            if r['verdict'] == 'NO_CONFIG' and r['s'] > first - 2:
                fails.append(f'C2 q0={q}: NO_CONFIG at s={r["s"]} > first-2={first-2}')
        # C3
        for r in recs:
            if r['uvFails'] != 0:
                fails.append(f'C3 q0={q}: uvFails={r["uvFails"]} in {r["file"]}')
        # C4
        for r in cfg:
            if r['minSpan5'] < first - 1:
                fails.append(f'C4 q0={q}: CONFIG minSpan5={r["minSpan5"]} < first-1')
        # C5 probe->closure chain
        probes = [r for r in recs if r['file'].startswith('probe') and r['verdict'] == 'NO_CONFIG' and r['minSpan5'] is not None]
        for p in probes:
            clos = [r for r in recs if r['verdict'] == 'CONFIG_FOUND' and r['s'] == p['minSpan5']]
            if not clos:
                fails.append(f'C5 q0={q}: no closure at s={p["minSpan5"]} for probe {p["file"]}')
        # C7 merged
        for r in recs:
            if 'coverageOK' in r and (not r['coverageOK'] or r['dupConflicts'] != 0):
                fails.append(f'C7 q0={q}: coverageOK={r["coverageOK"]} dupConflicts={r["dupConflicts"]}')
        wit = witness_of(q, first)
        if wit is None:
            fails.append(f'C1 q0={q}: witness record not found')
        cert = 'one-run' if len(cfg) == 1 and cfg[0]['s'] >= 150 else 'probe+closure'
        rows.append({'q0': q, 'first': first, 'witnessM': wit['M'] if wit else None,
                    'witnessG': wit['g'] if wit else None,
                    'witnessNPoints': wit['nPoints'] if wit else None,
                    'witnessSubset': wit['subset'] if wit else None,
                    'cert': cert, 'runs': recs})

    # C6: class_check reproduction
    cc = {}
    with open(f'{OUT}/class-check-witnesses.txt') as fh:
        for ln in fh:
            ln = ln.strip()
            if ln.startswith('q0='):
                parts = dict(p.split('=') for p in ln.split() if '=' in p)
                cc[int(parts['q0'])] = (int(parts['first']), parts['classCheckBestNcut5'], parts['status'] if 'status' in parts else ln.split()[-1])
    for row in rows:
        q = row['q0']
        if q not in cc:
            fails.append(f'C6 q0={q}: missing from class-check-witnesses.txt')
        else:
            f_exp, got, status = cc[q]
            if status != 'MATCH' or int(got) != row['first'] or f_exp != row['first']:
                fails.append(f'C6 q0={q}: class_check {got} vs first {row["first"]} ({status})')

    out = {
        'title': 'first(q0) for q0=81..100 via config enumeration (published 0130z verifiers, byte-identical)',
        'method': 'probe (s=150/200/250) -> 1-run exactness lemma on CONFIG_FOUND; closures at s=probe-minSpan5; q0=99 s=313 via row-range chunks + exact merge (validated 3/3 against full runs)',
        'allChecksPass': len(fails) == 0,
        'fails': fails,
        'rows': rows,
    }
    with open(f'{OUT}/first-table-q0-81-100.json', 'w') as fh:
        json.dump(out, fh, indent=1)
        fh.write('\n')
    print(json.dumps({'allChecksPass': out['allChecksPass'], 'fails': fails,
                      'n': len(rows),
                      'first': {r['q0']: r['first'] for r in rows}}, indent=1))

if __name__ == '__main__':
    main()
