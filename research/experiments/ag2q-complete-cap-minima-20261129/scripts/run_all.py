#!/usr/bin/env python3
"""Fresh full reproduction of all small-q results (deterministic, seeded).
Run from the experiment directory:  python3 scripts/run_all.py
Produces out/: witnesses_small.json, verify_independent.json, census.json,
bounds_table.json, dircoverage_small.json, q5_k6_scan.json, witnesses_q16.json
"""
import sys, os, json, itertools, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from capmin2 import Plane, field_selftest, sa

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, '..', 'out'))
os.makedirs(OUT, exist_ok=True)

def dump_witness(q, k, seed, iters=200000, restarts=50):
    field_selftest(q)
    P = Plane(q)
    ids, r, st = sa(P, k, seed, iters, restarts)
    assert ids is not None, ('no witness found', q, k)
    ok, msg = P.verify(ids)
    assert ok, msg
    return {'q': q, 'k': k, 'points': [list(P.pts[i]) for i in ids],
            'restart': r, 'step': st, 'seed': seed}

# 1. witnesses q=5 k=5, q=8 k=6, q=9 k=6
wit = [dump_witness(5, 5, 1), dump_witness(8, 6, 1), dump_witness(9, 6, 7)]
json.dump({'witnesses': wit}, open(os.path.join(OUT, 'witnesses_small.json'), 'w'))
print('witnesses_small.json written')

# 2. independent verification (different field code path, determinant tests)
res = subprocess.run([sys.executable, os.path.join(HERE, 'verify_independent.py'),
                      os.path.join(OUT, 'witnesses_small.json')],
                     capture_output=True, text=True)
open(os.path.join(OUT, 'verify_independent.json'), 'w').write(res.stdout)
print(res.stdout.strip())
assert res.returncode == 0, 'independent verification FAILED'

# 3. census (AG line census + PG lift + direction coverage)
res = subprocess.run([sys.executable, os.path.join(HERE, 'census.py'),
                      os.path.join(OUT, 'witnesses_small.json')],
                     capture_output=True, text=True)
open(os.path.join(OUT, 'census.json'), 'w').write(res.stdout)
d = json.loads(res.stdout)
assert all(w['CENSUS_PASS'] for w in d['witness_censuses'])
print('census.json written (all CENSUS_PASS)')

# 4. bounds table
res = subprocess.run([sys.executable, os.path.join(HERE, 'gen_bounds.py'),
                      os.path.join(OUT, 'bounds_table.json')],
                     capture_output=True, text=True)
print(res.stdout.strip())

# 5. exhaustive direction-coverage scans (q=4 sizes 4,6; q=5 size 5)
def scan(q, sizes):
    field_selftest(q)
    P = Plane(q)
    n = P.n
    full = (1 << n) - 1
    res = {}
    for k in sizes:
        total = 0; comp = 0; covdirs = []
        for comb in itertools.combinations(range(n), k):
            S = set(comb)
            ok = True
            for li, ln in enumerate(P.lines):
                c = sum(1 for p in ln if P.idx[p] in S)
                if c >= 3:
                    ok = False
                    break
            if not ok:
                continue
            total += 1
            cov = 0
            for i in range(len(comb)):
                for j in range(i + 1, len(comb)):
                    a, b = comb[i], comb[j]
                    key = (a, b) if a < b else (b, a)
                    cov |= P.linemasks[P.line_of_pair[key]]
            sm = 0
            for a in comb:
                sm |= 1 << a
            if (cov | sm) == full:
                comp += 1
                dirs = set()
                for i in range(len(comb)):
                    for j in range(i + 1, len(comb)):
                        a, b = comb[i], comb[j]
                        key = (a, b) if a < b else (b, a)
                        li = P.line_of_pair[key]
                        dirs.add(li // q if li < q * q else q)
                covdirs.append(len(dirs))
        hist = {}
        for dd in covdirs:
            hist[dd] = hist.get(dd, 0) + 1
        res[k] = {'caps': total, 'complete': comp,
                  'secant_dir_hist': hist,
                  'min_dirs': min(covdirs) if covdirs else None,
                  'max_dirs': max(covdirs) if covdirs else None}
    return res

out = {'q4': scan(4, [4, 6]), 'q5': scan(5, [5])}
json.dump(out, open(os.path.join(OUT, 'dircoverage_small.json'), 'w'), indent=1)
print('dircoverage_small.json written')

# 6. q=5 size-6 cap extension scan (all 6-caps are complete; direction hist)
q = 5
field_selftest(q)
P = Plane(q)
n = P.n
full = (1 << n) - 1
caps5 = []
for comb in itertools.combinations(range(n), 5):
    S = set(comb)
    ok = True
    for li, ln in enumerate(P.lines):
        c = sum(1 for p in ln if P.idx[p] in S)
        if c >= 3:
            ok = False
            break
    if ok:
        caps5.append(comb)
seen = set()
hist = {}
complete6 = 0
for comb in caps5:
    S = set(comb)
    for x in range(n):
        if x in S:
            continue
        Sx = S | {x}
        bad = False
        for li, ln in enumerate(P.lines):
            c = sum(1 for p in ln if P.idx[p] in Sx)
            if c >= 3:
                bad = True
                break
        if bad:
            continue
        new = tuple(sorted(Sx))
        if new in seen:
            continue
        seen.add(new)
        cov = 0
        for i in range(6):
            for j in range(i + 1, 6):
                a, b = new[i], new[j]
                key = (a, b) if a < b else (b, a)
                cov |= P.linemasks[P.line_of_pair[key]]
        sm = 0
        for a in new:
            sm |= 1 << a
        if (cov | sm) == full:
            complete6 += 1
            dirs = set()
            for i in range(6):
                for j in range(i + 1, 6):
                    a, b = new[i], new[j]
                    key = (a, b) if a < b else (b, a)
                    li = P.line_of_pair[key]
                    dirs.add(li // q if li < q * q else q)
            hist[len(dirs)] = hist.get(len(dirs), 0) + 1
json.dump({'q5_caps5': len(caps5), 'q5_caps6': len(seen),
           'q5_complete6': complete6, 'q5_complete6_dirhist': hist},
          open(os.path.join(OUT, 'q5_k6_scan.json'), 'w'), indent=1)
print('q5_k6_scan.json written')
print('RUN_ALL COMPLETE')
