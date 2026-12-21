#!/usr/bin/env python3
"""Cone DP over a triangle F in AG(2,q), s=2 cap game (3-collinear = terminal).

For a fixed non-degenerate triangle F (3 points, no 3 collinear), the cone
Cone(F) = {caps S with F subset S} is closed under the game tree, so exact
Grundy values G(S) for every S in the cone follow from a memoized DP.
Also computes M(S) = set of sizes of maximal caps containing S.

Usage: cone_analysis.py <q> <F0,F1,F2> <out.json>
"""
import sys, json, os
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_boards import gf_new

def build(q):
    add, mul = gf_new(q)
    n = q * q
    pts = [(x, y) for x in range(q) for y in range(q)]
    # pairline[i][j] = bitmask of the other q-2 points on line(i,j)
    pl = [[0] * n for _ in range(n)]
    for i in range(n):
        x1, y1 = pts[i]
        for j in range(i + 1, n):
            x2, y2 = pts[j]
            dx, dy = sub(x2, x1, q), sub(y2, y1, q)
            m = 0
            for t in range(q):
                m |= 1 << (add(mul(t, dx), x1) * q + add(mul(t, dy), y1))
            m &= ~((1 << i) | (1 << j))  # drop P (t=0) and Q (t=unit)
            pl[i][j] = pl[j][i] = m
    return q, n, pts, pl

def sub(a, b, q):
    # subtraction in GF(q); for GF(9) elements are 3a+b over GF(3)
    add, _ = gf_new(q)
    return add(a, neg(b, q))

def neg(b, q):
    if q != 9:
        return (-b) % q
    return ((3 - b // 3) % 3) * 3 + (3 - b % 3) % 3

def mex(s):
    g = 0
    while g in s:
        g += 1
    return g

def run(q, F, outpath):
    q, n, pts, pl = build(q)
    F = sorted(F)
    assert len(F) == 3 and len(set(F)) == 3
    # F must be a triangle
    assert not (pl[F[0]][F[1]] >> F[2]) & 1, "F is collinear"
    assert not (pl[F[0]][F[2]] >> F[1]) & 1
    Fmask = 0
    for p in F:
        Fmask |= 1 << p
    FULL = (1 << n) - 1
    memo = {}

    def solve(mask):
        r = memo.get(mask)
        if r is not None:
            return r
        pts_l = [p for p in range(n) if mask >> p & 1]
        cand = FULL & ~mask
        L = len(pts_l)
        for a in range(L):
            row = pl[pts_l[a]]
            for b in range(a + 1, L):
                cand &= ~row[pts_l[b]]
        if cand == 0:
            res = (0, 1 << L, True)  # (G, Mmask (bit per size), maximal?)
        else:
            gs = set()
            Mm = 0
            c = cand
            while c:
                lb = c & -c
                c ^= lb
                g, m, _ = solve(mask | lb)
                gs.add(g)
                Mm |= m
            res = (mex(gs), Mm, False)
        memo[mask] = res
        return res

    solve(Fmask)

    by_kg = defaultdict(lambda: defaultdict(int))
    sig = defaultdict(lambda: defaultdict(int))  # "k|M" -> G -> count
    cone_max = defaultdict(int)
    viol = 0
    maxg = 0
    for mask, (g, Mm, maxi) in memo.items():
        k = mask.bit_count()
        by_kg[k][g] += 1
        Ms = [t for t in range(n + 1) if Mm >> t & 1]
        key = f"{k}|{'.'.join(map(str, Ms))}"
        sig[key][g] += 1
        maxg = max(maxg, g)
        if Mm & (Mm - 1) == 0:
            t = Ms[0]
            if g != (t - k) % 2:
                viol += 1
        if maxi:
            cone_max[k] += 1

    out = {
        "impl": "py",
        "q": q,
        "F": F,
        "cone_size": len(memo),
        "max_g": maxg,
        "positions_by_k_g": {str(k): dict(v) for k, v in sorted(by_kg.items())},
        "signature_g": {k2: dict(v) for k2, v in sorted(sig.items())},
        "cone_maximal_counts": {str(k): v for k, v in sorted(cone_max.items())},
        "uniform_parity_violations": viol,
        "mixed_signatures": sorted(k2 for k2, v in sig.items() if len(v) > 1),
    }
    with open(outpath, "w") as f:
        json.dump(out, f, sort_keys=True)
    print(f"q={q} F={F} cone={out['cone_size']} maxg={maxg} mixed={len(out['mixed_signatures'])} viol={viol}")

if __name__ == "__main__":
    q = int(sys.argv[1])
    F = list(map(int, sys.argv[2].split(",")))
    run(q, F, sys.argv[3])
