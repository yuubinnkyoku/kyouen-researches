#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""mu4 closed-form: structural 2-step value list from member-shape formulas.

Member shapes (K2254, proved) after one outward exchange from W1 (m=0 frame):
  k=0:        EB  inc1=4d    blocks {0} [2,2d-1] {2d+1}
  k=1:        E3' inc1=4d-2  blocks [1,2] [4,2d] {2d+2}
              E2' inc1=4d+2  blocks {0} [3,2d] {2d+2}
  2<=k<=2d-2: E1  inc1=2k    blocks {0} [2,k-1] [k+1,2d+1]
              E3  inc1=2(2d-k) blocks [1,k+1] [k+3,2d+2]
              E2  inc1=4d+2  blocks {0} [2,k] [k+2,2d] {2d+2}
  k=2d-1:     E1' inc1=4d-2  blocks {0} [2,2d-2] [2d,2d+1]
              E2' inc1=4d+2  blocks {0} [2,2d-1] {2d+2}
(k=d: E1 and E3 are distinct members, both inc1=2d.)

Second exchanges: all (bottom x of block i, top y of block j), x!=y,
x-1 != y+1, x-1 and y+1 not in the member (automatic), inc2=2(y-x)+2>0.
W2(d,k) = distinct totals inc1+inc2. P1vals from K2254.
mu4_cf = 4th smallest distinct of P1vals U W2 (counting 0 for mu1)."""
from s0_minnorm_theorem import candidate, norm_of, blocks_of

def rng(a, b):
    return list(range(a, b + 1)) if a <= b else []

def member_blocks(d, k):
    """[(inc1, blocks), ...] with blocks=[(a,b),...] in m=0 frame."""
    out = []
    if k == 0:
        out.append((4 * d, [(0, 0), (2, 2 * d - 1), (2 * d + 1, 2 * d + 1)]))
    elif k == 1:
        out.append((4 * d - 2, [(1, 2), (4, 2 * d), (2 * d + 2, 2 * d + 2)]))
        out.append((4 * d + 2, [(0, 0), (3, 2 * d), (2 * d + 2, 2 * d + 2)]))
    elif k == 2 * d - 1:
        out.append((4 * d - 2, [(0, 0), (2, 2 * d - 2), (2 * d, 2 * d + 1)]))
        out.append((4 * d + 2, [(0, 0), (2, 2 * d - 1), (2 * d + 2, 2 * d + 2)]))
    else:
        # drop empty blocks (k=2: [2,k-1]; k=2d-2: [k+3,2d])
        out.append((2 * k, [(0, 0), (2, k - 1), (k + 1, 2 * d + 1)]))
        out.append((2 * (2 * d - k), [(1, k + 1), (k + 3, 2 * d), (2 * d + 2, 2 * d + 2)]))
        out.append((4 * d + 2, [(0, 0), (2, k), (k + 2, 2 * d), (2 * d + 2, 2 * d + 2)]))
    return [(i1, [(a, b) for (a, b) in bl if a <= b]) for i1, bl in out]

def member_set(blocks):
    s = set()
    for a, b in blocks:
        s.update(range(a, b + 1))
    return s

def second_exchanges(blocks):
    """[(inc2, x, y), ...] all valid outward exchanges of the shape."""
    s = member_set(blocks)
    out = []
    for (a1, _b1) in blocks:
        x = a1
        for (_a2, b2) in blocks:
            y = b2
            if x == y or x - 1 == y + 1:
                continue
            if (x - 1) in s or (y + 1) in s:
                continue  # cannot happen for block ends, but keep for safety
            inc2 = 2 * (y - x) + 2
            if inc2 <= 0:
                continue
            out.append((inc2, x, y))
    return out

def p1_vals(d, k):
    if k == 0:
        return [4 * d]
    if k in (1, 2 * d - 1):
        return [4 * d - 2, 4 * d + 2]
    if k == d:
        return [2 * d, 4 * d + 2]
    return [2 * k, 2 * (2 * d - k), 4 * d + 2]

def w2_vals(d, k):
    tot = set()
    for inc1, blocks in member_blocks(d, k):
        for inc2, x, y in second_exchanges(blocks):
            tot.add(inc1 + inc2)
    return tot

def mu4_cf(d, k):
    vals = sorted(set([0] + p1_vals(d, k) + list(w2_vals(d, k))))
    return vals[3], vals

def main():
    # verify member shapes against actual exchanges of candidate()
    fails = 0
    for d in range(2, 21):
        for r in range(0, 2 * d):
            k = (d - r) % (2 * d)
            s0 = r
            W = tuple(candidate(d, s0))
            mu1 = norm_of(W)
            # actual P1 members
            bs = blocks_of(list(W))
            actual = {}
            for i, (a, b) in enumerate(bs):
                for j, (a2, b2) in enumerate(bs):
                    x, y = a, b2
                    if x == y or x - 1 == y + 1:
                        continue
                    X = tuple(sorted([t for t in W if t != x and t != y] + [x - 1, y + 1]))
                    if len(set(X)) != 2 * d:
                        continue
                    inc1 = norm_of(X) - mu1
                    if inc1 <= 0:
                        continue
                    # normalize X to m=0 frame: shift so min = 0
                    sh = -min(X)
                    Xn = tuple(t + sh for t in X)
                    actual[Xn] = inc1
            # formula members, normalized the same way
            formula = {}
            for inc1, blocks in member_blocks(d, k):
                Xf = sorted(member_set(blocks))
                sh = -Xf[0]
                Xn = tuple(t + sh for t in Xf)
                formula[Xn] = inc1
            if set(actual) != set(formula):
                fails += 1
                print(f"MEMBER FAIL d={d} k={k}: actual={len(actual)} formula={len(formula)}")
                for x in set(actual) ^ set(formula):
                    print("   diff:", x)
            else:
                for Xn in actual:
                    if actual[Xn] != formula[Xn]:
                        fails += 1
                        print(f"INC1 FAIL d={d} k={k} {Xn}: {actual[Xn]} != {formula[Xn]}")
    print(f"member-shape check: fails={fails}")
    if fails:
        return
    # now verify mu4_cf against BFS ground truth
    import json
    rows = json.load(open("mu4_routes.json"))
    fails2 = 0
    for row in rows:
        d, k = row["d"], row["k"]
        g_cf, vals = mu4_cf(d, k)
        g_bfs = row["first6"][3][0]
        if g_cf != g_bfs:
            fails2 += 1
            print(f"MU4 FAIL d={d} k={k}: cf={g_cf} bfs={g_bfs} vals={vals[:8]}")
    print(f"mu4 closed-form vs BFS (d=2..20, all registries): fails={fails2}"
          f"{' ALL PASS' if fails2 == 0 else ''}")

if __name__ == "__main__":
    main()
