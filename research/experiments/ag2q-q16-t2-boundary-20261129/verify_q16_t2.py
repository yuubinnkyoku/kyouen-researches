#!/usr/bin/env python3
"""verify_q16_t2.py — independent verifier for K1438 (T2 boundary at q=16).

Independent from probe_q16_t2boundary.js: GF(16) via explicit polynomial
multiplication mod 0x13; collinearity via 3x3 determinant; u via pair slopes.
"""
import json, sys
from itertools import combinations

H, MOD, Q = 4, 0x13, 16

def pmul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a & (1 << H): a ^= MOD
    return r

MULT = [[pmul(a, b) for b in range(Q)] for a in range(Q)]
INV = {a: b for a in range(1, Q) for b in range(1, Q) if MULT[a][b] == 1}

def det3(p, q, r):
    (a1,a2,a3),(b1,b2,b3),(c1,c2,c3) = p,q,r
    return (MULT[a1][MULT[b2][c3]] ^ MULT[a1][MULT[b3][c2]]
            ^ MULT[b1][MULT[c2][a3]] ^ MULT[b1][MULT[c3][a2]]
            ^ MULT[c1][MULT[a2][b3]] ^ MULT[c1][MULT[a3][b2]])

def hom(i):
    if i < 256: return (i & 15, i >> 4, 1)
    if i <= 271: return (1, i - 256, 0)
    return (0, 1, 0)

def is_cap(A):
    A = [hom(p) for p in A]
    return all(det3(p, q, r) != 0 for p, q, r in combinations(A, 3))

def u_of(S):
    seen = set()
    for a, b in combinations(S, 2):
        x1, y1 = a & 15, a >> 4
        x2, y2 = b & 15, b >> 4
        if x1 == x2: seen.add(16)
        else: seen.add(MULT[y1 ^ y2][INV[x1 ^ x2]])
    return 17 - len(seen)

def inf_count(A):
    return sum(1 for p in A if p >= 256)

def slope_of_dir(d):
    # d = 256+m -> slope m; d = 272 -> vertical (marker 16)
    return None if d == 272 else d - 256

# self-tests
assert not is_cap([0, 1, 2])   # (0,0),(1,0),(2,0) collinear
assert is_cap([0, 1, 17])     # triangle
assert u_of([0, 1, 17]) == 14 # 3 directions determined of 17

checks = 0
fails = []
def check(name, cond):
    global checks
    checks += 1
    if not cond: fails.append(name)

data = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'out/probe_q16_t2boundary.json'))

# ---- Part A ----
for blk in data['partA']:
    t, n = blk['t'], blk['n']
    check(f'A t={t} n', n == 2000)
    check(f'A t={t} hist sum', sum(blk['u_hist'].values()) == n)
    nviol_stored = len(blk['violation_records'])
    for rec in blk['violation_records'] + blk['first_records']:
        S = rec['S']
        check(f'A t={t} cap', is_cap(S))
        check(f'A t={t} size', len(S) == t and all(p < 256 for p in S))
        check(f'A t={t} u', u_of(S) == rec['u'])
        if rec in blk['violation_records']:
            check(f'A t={t} viol', rec['u'] != rec['hinf'] and rec['hinf'] in (0, 2))
    if t >= 10:
        check(f'A t={t} no violations', blk['violations'] == 0 and nviol_stored == 0)
        check(f'A t={t} hist01', set(blk['u_hist']) <= {'0', '2'})
    else:
        check(f'A t={t} violations stored', nviol_stored > 0 and blk['violations'] >= nviol_stored)

# ---- Part B (T5 constructive witnesses) ----
B = data['partB']
check('B n', B['n'] == 100)
check('B min_u', B['min_u'] >= 1)
check('B hist sum', sum(B['u_hist'].values()) == 100)
for rec in B['records']:
    S, Hd, d = rec['S'], rec['H'], rec['d']
    check('B H arc', is_cap(Hd))
    check('B H size', len(Hd) == 18 and len(set(Hd)) == 18)
    check('B hinf0', inf_count(Hd) == 0)
    check('B subset', set(S) <= set(Hd))
    check('B cap', is_cap(S))
    check('B size9', len(S) == 9)
    check('B u', u_of(S) == rec['u'] and rec['u'] >= 1)
    # core T5: direction d is NOT determined by S
    sd = None if d == 272 else d - 256
    det_dir = False
    for a, b in combinations(S, 2):
        x1, y1 = a & 15, a >> 4
        x2, y2 = b & 15, b >> 4
        if x1 == x2:
            if d == 272: det_dir = True; break
        else:
            if MULT[y1 ^ y2][INV[x1 ^ x2]] == sd: det_dir = True; break
    check('B d undetermined', not det_dir)

print(f'checks={checks}')
if fails:
    print('FAILURES:', len(fails))
    for f in fails[:40]: print('  ', f)
    sys.exit(1)
print('ALL_OK')
