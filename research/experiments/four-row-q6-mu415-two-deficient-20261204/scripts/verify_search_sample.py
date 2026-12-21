#!/usr/bin/env python3
# verify_search_sample.py — INDEPENDENT Python implementation of the inner
# (rows 1,2) search, run on a deterministic sample of the searched pairs.
# For every sampled pair the Python search must agree with the Node verdict
# ('eliminated' = no (A1,A2) with 5+5 stones satisfying safety + all demands).
#
# Independence: sets/dicts/frozensets, options built by itertools.combinations,
# its own fill routine; no code shared with the Node implementation.
#
# Usage: python3 verify_search_sample.py <m> <node_searched_pairs.csv> <stride>
from fractions import Fraction
import json, sys, itertools, time

def build_catalog(m):
    pts = [(x, y) for y in range(4) for x in range(m)]
    n = len(pts)
    seen = {}
    for i, j, k in itertools.combinations(range(n), 3):
        p, q, r = pts[i], pts[j], pts[k]
        d1 = (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
        if d1 == 0: continue
        a1, b1 = 2*(q[0]-p[0]), 2*(q[1]-p[1])
        c1 = (q[0]*q[0]+q[1]*q[1]) - (p[0]*p[0]+p[1]*p[1])
        a2, b2 = 2*(r[0]-p[0]), 2*(r[1]-p[1])
        c2 = (r[0]*r[0]+r[1]*r[1]) - (p[0]*p[0]+p[1]*p[1])
        det = a1*b2 - a2*b1
        if det == 0: continue
        cx = Fraction(c1*b2 - c2*b1, det)
        cy = Fraction(a1*c2 - a2*c1, det)
        r2 = (p[0]-cx)**2 + (p[1]-cy)**2
        key = (cx, cy, r2)
        if key in seen: continue
        on = [(x, y) for (x, y) in pts if (x-cx)**2 + (y-cy)**2 == r2]
        if len(on) >= 6: seen[key] = on
    return list(seen.values())

def popc(v): return bin(v).count('1')

def solve_pair(cat_data, a0, a3, cap=10**7):
    """Return 'witness' | 'eliminated' | 'unknown'."""
    (row0, row3, pts12, cnt12, inc0, inc3, inc12, m) = cat_data
    NC = len(row0)
    f = [popc(a0 & row0[id]) + popc(a3 & row3[id]) for id in range(NC)]
    NEED = [5 - f[id] for id in range(NC)]
    # demands
    demands = [(0, x) for x in range(m) if not (a0 >> x) & 1]
    demands += [(3, x) for x in range(m) if not (a3 >> x) & 1]
    # options per demand
    options = []
    for (ry, x) in demands:
        inc = inc0[x] if ry == 0 else inc3[x]
        opts = []
        for id in inc:
            k = NEED[id]
            if 1 <= k <= cnt12[id]:
                for T in itertools.combinations(pts12[id], k):
                    opts.append((id, frozenset(T)))
        if not opts:
            return 'eliminated'  # quickfail equivalent (should not happen for searched pairs)
        options.append(opts)
    a12 = [0] * NC
    rowcnt = [0, 0]
    placed = set()
    failed = set()
    nodes = 0
    def demand_ok(di):
        (ry, x) = demands[di]
        inc = inc0[x] if ry == 0 else inc3[x]
        for id in inc:
            if NEED[id] >= 1 and a12[id] == NEED[id]:
                return True
        return False
    def can_place(cells):
        # capacity
        add = [t for t in cells if t not in placed]
        d0 = sum(1 for t in add if t < m); d1 = len(add) - d0
        if rowcnt[0] + d0 > 5 or rowcnt[1] + d1 > 5: return None
        addset = set(add)
        for t in add:
            for id in inc12[t]:
                extra = sum(1 for v in add if v in pts12set[id])
                if a12[id] + extra > NEED[id]: return None
        return addset
    def fill():
        if rowcnt[0] == 5 and rowcnt[1] == 5: return True
        r = 0 if (rowcnt[0] < 5 and rowcnt[0] <= rowcnt[1]) or rowcnt[1] == 5 else 1
        for x in range(m):
            t = r * m + x
            if t in placed: continue
            got = can_place([t])
            if got is None: continue
            placed.add(t); rowcnt[r] += 1
            for id in inc12[t]: a12[id] += 1
            if fill(): return True
            placed.discard(t); rowcnt[r] -= 1
            for id in inc12[t]: a12[id] -= 1
        return False
    def dfs():
        nonlocal nodes
        key = frozenset(placed)
        if key in failed: return False
        nodes += 1
        if nodes > cap: raise RuntimeError('cap')
        unsat = [di for di in range(len(demands)) if not demand_ok(di)]
        if not unsat:
            if fill(): return True
            failed.add(key); return False
        # fewest options first (deterministic tie-break by index)
        di = min(unsat, key=lambda d: (len(options[d]), d))
        for (id, T) in options[di]:
            got = can_place(T)
            if got is None: continue
            for t in got:
                placed.add(t); rowcnt[t // m] += 1
                for cid in inc12[t]: a12[cid] += 1
            if dfs(): return True
            for t in got:
                placed.discard(t); rowcnt[t // m] -= 1
                for cid in inc12[t]: a12[cid] -= 1
        failed.add(key)
        return False
    pts12set = [set(p) for p in pts12]
    try:
        if dfs(): return 'witness'
        return 'eliminated'
    except RuntimeError:
        return 'unknown'

def main():
    m = int(sys.argv[1])
    node_csv = sys.argv[2]
    stride = int(sys.argv[3]) if len(sys.argv) > 3 else 300
    cat = build_catalog(m)
    row0 = []; row3 = []; pts12 = []; cnt12 = []
    inc0 = [[] for _ in range(m)]; inc3 = [[] for _ in range(m)]
    for id, on in enumerate(cat):
        r0 = r3 = 0; p12 = []
        for (x, y) in on:
            if y == 0: r0 |= 1 << x; inc0[x].append(id)
            elif y == 3: r3 |= 1 << x; inc3[x].append(id)
            else: p12.append((y-1)*m + x)
        row0.append(r0); row3.append(r3); pts12.append(tuple(p12)); cnt12.append(len(p12))
    inc12 = [[] for _ in range(2*m)]
    for id, p12 in enumerate(pts12):
        for t in p12: inc12[t].append(id)
    cat_data = (row0, row3, pts12, cnt12, inc0, inc3, inc12, m)
    subs = []
    def rec(start, rem, cur):
        if rem == 0: subs.append(cur); return
        for x in range(start, m - rem + 1): rec(x+1, rem-1, cur | (1 << x))
    rec(0, 4, 0)
    pairs = []
    with open(node_csv) as fh:
        for line in fh:
            line = line.strip()
            if line: pairs.append(tuple(int(v) for v in line.split(',')))
    sample = pairs[::stride]
    t0 = time.time()
    results = {'eliminated': 0, 'witness': 0, 'unknown': 0}
    witness = None
    for (i, j) in sample:
        v = solve_pair(cat_data, subs[i], subs[j])
        results[v] += 1
        if v == 'witness' and witness is None:
            witness = (i, j)
    print(json.dumps({
        'm': m, 'sample': len(sample), 'stride': stride,
        'results': results, 'witness_pair': witness,
        'seconds': round(time.time() - t0, 1),
        'verdict': 'PASS' if results['witness'] == 0 and results['unknown'] == 0 else 'FAIL',
    }, indent=1))
    sys.exit(0 if results['witness'] == 0 and results['unknown'] == 0 else 1)

main()
