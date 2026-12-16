#!/usr/bin/env python3
"""X3 layer: regenerate every ledger CNF from the pinned encoders and compare md5."""
import json, subprocess, sys, hashlib, re

recs = []
for fn in ['records.jsonl', 'records23.jsonl']:
    for line in open(fn):
        line = line.strip()
        if line:
            recs.append(json.loads(line))

seen = {}
results = []
for r in recs:
    key = r['key']
    md5 = r.get('cnf_md5')
    if not md5:
        results.append((key, 'NO_MD5', '')); continue
    if key in seen:
        results.append((key, 'DUP_SKIP', md5)); continue
    seen[key] = True
    w, m = r['w'], r['m']
    extra = r['extra']
    cls = r['class']
    if '--x2=' in extra:
        enc = 'sat4.js'
        args = ['node', 'sat4.js', str(w), str(m), '5', f'--class={cls}'] + extra.split()
    else:
        enc = 'sat3.js'
        args = ['node', 'sat3.js', str(w), str(m), '5', f'--class={cls}'] + (extra.split() if extra else [])
    cnf = f'cnfs/{key}.cnf'
    args.append(cnf)
    p = subprocess.run(args, capture_output=True, text=True)
    if p.returncode != 0:
        results.append((key, 'GENFAIL', md5)); continue
    h = hashlib.md5(open(cnf, 'rb').read()).hexdigest()
    results.append((key, 'MATCH' if h == md5 else 'MISMATCH', md5 + ' got=' + h if h != md5 else ''))

ok = sum(1 for _, s, _ in results if s == 'MATCH')
print(json.dumps({'total_records': len(recs), 'regenerated': ok,
  'mismatch': [x for x in results if x[1] == 'MISMATCH'],
  'other': [x for x in results if x[1] not in ('MATCH',)]}, indent=1))
