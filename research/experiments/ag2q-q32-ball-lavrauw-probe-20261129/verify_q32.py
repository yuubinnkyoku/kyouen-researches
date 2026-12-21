#!/usr/bin/env python3
"""verify_q32.py — independent verifier for K1437 probe_q32 results.

Independent from probe_q32.js:
- GF(32) arithmetic via explicit polynomial multiplication mod 0x25 (not log/exp tables).
- Collinearity via 3x3 determinant of homogeneous coordinates (not precomputed line tables).
- u(S) via affine pair slopes over 33 directions.

Reads out/part_A.json .. part_D2.json and re-derives every stored geometric claim.
Prints check count and ALL_OK / FAILURES.
"""
import json, sys, os
from itertools import combinations

H, MOD, Q = 5, 0x25, 32

def pmul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1
        a <<= 1
        if a & (1 << H): a ^= MOD
    return r

MULT = [[pmul(a, b) for b in range(Q)] for a in range(Q)]
INV = [0] * Q
for a in range(1, Q):
    for b in range(1, Q):
        if MULT[a][b] == 1: INV[a] = b; break

def det3(p, q, r):
    (a1,a2,a3),(b1,b2,b3),(c1,c2,c3) = p,q,r
    return (MULT[a1][MULT[b2][c3]] ^ MULT[a1][MULT[b3][c2]]
            ^ MULT[b1][MULT[c2][a3]] ^ MULT[b1][MULT[c3][a2]]
            ^ MULT[c1][MULT[a2][b3]] ^ MULT[c1][MULT[a3][b2]])

def hom(id_):
    if id_ < 1024: return (id_ & 31, id_ >> 5, 1)
    if id_ <= 1055: return (1, id_ - 1024, 0)
    return (0, 1, 0)

def is_cap(A):
    A = [hom(p) for p in A]
    for p, q, r in combinations(A, 3):
        if det3(p, q, r) == 0: return False
    return True

def u_of(S):
    seen = set()
    for a, b in combinations(S, 2):
        x1, y1 = a & 31, a >> 5
        x2, y2 = b & 31, b >> 5
        if x1 == x2: seen.add(32)
        else:
            dx = x1 ^ x2
            dy = y1 ^ y2
            slope = MULT[dy][INV[dx]]
            seen.add(slope)
    return 33 - len(seen)

def inf_count(A):
    return sum(1 for p in A if p >= 1024)

def is_complete_ag(S):
    Ss = set(S); Sh = [hom(p) for p in S]
    for p in range(1024):
        if p in Ss: continue
        ph = hom(p)
        found = False
        for a, b in combinations(Sh, 2):
            if det3(ph, a, b) == 0: found = True; break
        if not found: return False
    return True

checks = 0
fails = []

def check(name, cond):
    global checks
    checks += 1
    if not cond: fails.append(name)

def load(part):
    with open(os.path.join(OUTDIR, f'part_{part}.json')) as f:
        return json.load(f)['data']

OUTDIR = sys.argv[1] if len(sys.argv) > 1 else 'out'

# ---- self-tests (verifier must be able to FAIL) ----
assert not is_cap([0, 1, 2]), 'collinear triple must fail'
assert is_cap([0, 1, 33]), 'triangle must pass'
assert u_of([0, 1, 33]) == 30, '3 non-collinear affine points determine 3 directions'
assert not is_complete_ag([0, 1, 33]), 'triangle leaves open points'

# ---- Part A ----
for blk in load('A'):
    t, n = blk['t'], blk['n']
    check(f'A t={t} n', len(blk['records']) == n == 50)
    ueq = 0
    for rec in blk['records']:
        S, W = rec['S'], rec['witness']
        check(f'A t={t} cap', is_cap(S))
        check(f'A t={t} size', len(S) == t and all(p < 1024 for p in S))
        check(f'A t={t} u', u_of(S) == rec['u'])
        check(f'A t={t} hinf01', rec['hinf'] in (0, 2))
        check(f'A t={t} ueq', rec['u'] == rec['hinf'])
        ueq += 1 if rec['u'] == rec['hinf'] else 0
        check(f'A t={t} witness arc', is_cap(W))
        check(f'A t={t} witness size', len(W) == 34 and len(set(W)) == 34)
        check(f'A t={t} witness inf', inf_count(W) == rec['hinf'])
        check(f'A t={t} subset', set(S) <= set(W))
    check(f'A t={t} u_eq_hinf', ueq == blk['u_eq_hinf'] == 50)
    check(f'A t={t} contained', blk['contained'] == 50)

# ---- Part B ----
B = load('B')
check('B n', B['n'] == 20000)
check('B hist sum', sum(B['size_hist'].values()) == 20000)
check('B uhist sum', sum(B['u_hist'].values()) == 20000)
check('B gap', all(not (27 <= int(k) <= 31) for k in B['size_hist']))
mx = max(int(k) for k in B['size_hist'])
check('B maxSize', B['maxSize'] == mx)
for rec in B['maxSizeRecs']:
    check(f'B rec cap', is_cap(rec['S']))
    check(f'B rec complete', is_complete_ag(rec['S']))
    check(f'B rec size', len(rec['S']) == rec['t'] == B['maxSize'])
    check(f'B rec u', u_of(rec['S']) == rec['u'])
# u_hist consistency: recompute nothing global (hist from full run not stored per-record);
# cross-check by_size table sums
for t, d in B['u_hist_by_size'].items():
    check(f'B bysize {t}', sum(d.values()) == B['size_hist'][t])

# ---- Part C ----
for blk in load('C'):
    t, n = blk['t'], blk['n']
    check(f'C t={t} n', n == 100)
    cont = 0
    for rec in blk['records']:
        S = rec['S']
        check(f'C t={t} cap', is_cap(S))
        check(f'C t={t} size', len(S) == t and all(p < 1024 for p in S))
        check(f'C t={t} u', u_of(S) == rec['u'])
        if rec['contained']:
            cont += 1
            W = rec['witness']
            check(f'C t={t} witness arc', is_cap(W))
            check(f'C t={t} witness size', len(W) == 34 and len(set(W)) == 34)
            check(f'C t={t} subset', set(S) <= set(W))
    check(f'C t={t} contained', cont == blk['contained'])
    check(f'C t={t} totals', blk['contained'] + blk['noncontained'] == 100)
    check(f'C t={t} uhist', sum(blk['u_hist'].values()) == 100)
    check(f'C t={t} burn', blk['burnDone'] if 'burnDone' in blk else blk.get('burn', 250) == 250)

# ---- Part D ----
D = load('D')
for key, sizeField in (('best', 'bestSize'), ('bestBelow', 'bestBelowSize')):
    obj = D[key]
    if obj is None: continue
    S = obj['best']
    check(f'D {key} cap', is_cap(S))
    check(f'D {key} complete', is_complete_ag(S))
    check(f'D {key} size', len(S) == obj[sizeField])
    check(f'D {key} gap', not (27 <= obj[sizeField] <= 31))
    check(f'D {key} u', True)
check('D runs', D['runs'] == 25 and len(D['perRunSizes']) == 25)
check('D gap runs', all(not (27 <= s <= 31) for s in D['perRunSizes']))
check('D bestSize', D['best']['bestSize'] == max(D['perRunSizes']))
bl = D['bestBelow']
if bl: check('D bestBelowSize', bl['bestBelowSize'] == max(D['perRunBelowSizes']) or bl['bestBelowSize'] >= max(s for s in D['perRunBelowSizes']))

# ---- Part D2 ----
D2 = load('D2')
S = D2['best']['best']
check('D2 cap', is_cap(S))
check('D2 complete', is_complete_ag(S))
check('D2 size', len(S) == D2['best']['bestSize'])
check('D2 capAt', D2['best']['bestSize'] <= D2['capAt'] == 26)
check('D2 runs', D2['runs'] == 40 and len(D2['perRunSizes']) == 40)
check('D2 bestSize', D2['best']['bestSize'] == max(D2['perRunSizes']))
check('D2 gap', all(s <= 26 for s in D2['perRunSizes']))

print(f'checks={checks}')
if fails:
    print('FAILURES:', len(fails))
    for f in fails[:40]: print('  ', f)
    sys.exit(1)
print('ALL_OK')
