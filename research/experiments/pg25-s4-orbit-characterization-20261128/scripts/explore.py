#!/usr/bin/env python3
"""PG(2,5) s=4: orbit exploration for the 9 uncharacterized maximal-safe orbits.

Model: canonical labeling identical to published kits (points = canonical
nonzero vectors over GF(5): a==1, or (a==0,b==1), or (a==0,b==0,c==1)).
"""
import json, sys
from itertools import combinations

Q = 5
PTS = []
for a in range(Q):
    for b in range(Q):
        for c in range(Q):
            if a == 1:
                PTS.append((a, b, c))
            elif a == 0 and b == 1:
                PTS.append((a, b, c))
            elif a == 0 and b == 0 and c == 1:
                PTS.append((a, b, c))
assert len(PTS) == 31, len(PTS)
PIDX = {p: i for i, p in enumerate(PTS)}

LINES = []
seen_line = set()
for a in range(Q):
    for b in range(Q):
        for c in range(Q):
            if (a, b, c) == (0, 0, 0):
                continue
            L = frozenset(i for i, p in enumerate(PTS)
                          if (a * p[0] + b * p[1] + c * p[2]) % Q == 0)
            assert len(L) == 6
            if L not in seen_line:
                seen_line.add(L)
                LINES.append(L)
assert len(LINES) == 31

through = [[] for _ in range(31)]
for L in LINES:
    for p in L:
        through[p].append(L)
assert all(len(t) == 6 for t in through)

def line_thru(p, q):
    for L in through[p]:
        if q in L:
            return L
    raise AssertionError

def is_safe(S, s=4):
    return all(len(L & S) <= s for L in LINES)

def is_maximal(S, s=4):
    if not is_safe(S, s):
        return False
    for p in range(31):
        if p in S:
            continue
        if is_safe(S | {p}, s):
            return False
    return True

def popcount(m):
    return bin(m).count('1')

def mask_of(S):
    m = 0
    for p in S:
        m |= 1 << p
    return m

def pts_of(m):
    return frozenset(i for i in range(31) if m >> i & 1)

def line_hist(m, s=4):
    h = [0] * (s + 1)
    for L in LINES:
        h[popcount(m & mask_of(L))] += 1
    return h

# ---- PGL(3,5) as point permutations ----
def mat_apply_perm(M):
    perm = [0] * 31
    for p in range(31):
        x, y, z = PTS[p]
        v = [(M[r][0] * x + M[r][1] * y + M[r][2] * z) % Q for r in range(3)]
        lead = v[0] if v[0] else (v[1] if v[1] else v[2])
        inv = pow(lead, -1, Q)
        w = tuple((t * inv) % Q for t in v)
        perm[p] = PIDX[w]
    return tuple(perm)

GENS = [
    ((1, 1, 0), (0, 1, 0), (0, 0, 1)),
    ((1, 0, 0), (0, 1, 1), (0, 0, 1)),
    ((0, 1, 0), (0, 0, 1), (1, 0, 0)),
    ((2, 0, 0), (0, 1, 0), (0, 0, 1)),
]
G = None

def build_group():
    gens = [mat_apply_perm(M) for M in GENS]
    ident = tuple(range(31))
    seen = {ident: True}
    frontier = [ident]
    while frontier:
        nf = []
        for g in frontier:
            for gen in gens:
                comp = tuple(gen[g[p]] for p in range(31))
                if comp not in seen:
                    seen[comp] = True
                    nf.append(comp)
        frontier = nf
    return list(seen.keys())

def perm_apply_mask(perm, m):
    r = 0
    for p in range(31):
        if m >> p & 1:
            r |= 1 << perm[p]
    return r

def main():
    global G
    G = build_group()
    print("group order:", len(G))
    assert len(G) == 372000
    data = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'ref/orbits25s4.json'))
    reps = []
    for size in ('13', '14', '15', '16'):
        for o in data['sizes'][size]['orbits']:
            reps.append((size, o['id'], int(o['rep'], 16), o['size'],
                         o['stabilizer_order'], o['line_hist']))
    # calibration: orbit size + stabilizer + hist from rep
    calib = []
    for size, oid, m, osize, stab, hist in reps:
        orbit = {perm_apply_mask(g, m) for g in G}
        stab_g = sum(1 for g in G if perm_apply_mask(g, m) == m)
        h = line_hist(m)
        ok = (len(orbit) == osize and stab_g == stab and h == hist)
        calib.append((size, oid, len(orbit), osize, stab_g, stab, h == hist, ok))
        print(f"calib size-{size} orbit{oid}: orbit={len(orbit)}/{osize} stab={stab_g}/{stab} hist_ok={h==hist} -> {'PASS' if ok else 'FAIL'}")
    assert all(c[-1] for c in calib)
    json.dump({'group_order': len(G)}, open('group_check.json', 'w'))

if __name__ == '__main__':
    main()
