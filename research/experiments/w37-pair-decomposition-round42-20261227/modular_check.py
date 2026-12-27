import sys, os, time, json
sys.path.insert(0, os.path.dirname(__file__))
from lib_residual import analyze
import numpy as np

A = analyze()
lines = A['lines']; cand = A['cand']; dem = A['dem']
pvs = [j for j, l in A['pair_vars']]
rows = []
with open(os.path.join(os.path.dirname(__file__), 'root_pair_orbits.tsv')) as f:
    for line in f:
        if line.startswith('#') or not line.strip(): continue
        p = line.rstrip('\n').split('\t')
        rows.append(dict(idx=int(p[0]), k=int(p[1]), mask=int(p[2]), known=int(p[5])))

def consistent_mod(p, mask):
    # rows: point equations + fixed pair unit rows. Unknowns x0..371. Gaussian elimination mod p on augmented matrix.
    # Build rows as dicts/list ints; 400 eq +12 fixed.
    M = []
    for pt in range(400):
        row = [0] * 373
        for j, l in enumerate(cand):
            if pt in lines[l]: row[j] = 1
        row[372] = int(dem[pt]) % p
        M.append(row)
    for i, j in enumerate(pvs):
        row = [0] * 373
        row[j] = 1
        row[372] = (mask >> i) & 1
        M.append(row)
    # Gaussian elimination over GF(p)
    r = 0
    for c in range(372):
        piv = None
        for i in range(r, len(M)):
            if M[i][c] % p:
                piv = i; break
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], -1, p)
        if inv != 1:
            M[r] = [(v * inv) % p for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]
                M[i] = [(M[i][j] - f * M[r][j]) % p for j in range(373)]
        r += 1
    # check inconsistent rows
    for i in range(len(M)):
        if all(v % p == 0 for v in M[i][:372]) and M[i][372] % p != 0:
            return False, r
    return True, r

out = {}
primes = [2, 3, 5, 7]
for r in rows:
    if r['known']: continue
    res = {}
    for p in primes:
        ok, rank = consistent_mod(p, r['mask'])
        res[p] = ok
        if not ok: break
    out[r['idx']] = res
    print('idx', r['idx'], 'k', r['k'], 'mask', r['mask'], res, flush=True)
for p in primes:
    bad = [idx for idx, res in out.items() if res.get(p) is False]
    print('prime', p, 'inconsistent orbits', bad, 'count', len(bad))
json.dump(out, open(os.path.join(os.path.dirname(__file__), 'modular_results.json'), 'w'), indent=1)
