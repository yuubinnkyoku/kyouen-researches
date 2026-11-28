#!/usr/bin/env python3
"""Cone DP over a triangle F in AG(2,q), s=2 cap game — BigInt-free variant.

Same algorithm and output shape as cone_analysis.py. Uses plain Python ints
(no change) but iterates the cone breadth-first by size layer instead of
recursion, to serve as an independent second traversal. Kept separate from
cone_analysis.js (Node/BigInt) and cone_analysis.c (C/u128).

Usage: cone_analysis2.py <q> <F0,F1,F2> <out.json>
"""
import sys, json, os
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_boards import gf_new
from cone_analysis import build, mex

def run(q, F, outpath):
    q, n, pts, pl = build(q)
    F = sorted(F)
    assert not (pl[F[0]][F[1]] >> F[2]) & 1, "F is collinear"
    Fmask = 0
    for p in F:
        Fmask |= 1 << p
    FULL = (1 << n) - 1

    # BFS enumeration of the cone in canonical order (add point > last)
    from collections import deque
    layers = defaultdict(list)  # k -> [mask]
    seen = {Fmask}
    dq = deque([(Fmask, F[-1], 3)])
    while dq:
        mask, last, k = dq.popleft()
        layers[k].append(mask)
        pts_l = [p for p in range(n) if mask >> p & 1]
        cand = FULL & ~mask
        for a in range(len(pts_l)):
            row = pl[pts_l[a]]
            for b in range(a + 1, len(pts_l)):
                cand &= ~row[pts_l[b]]
        c = cand >> (last + 1)  # only add points > last for canonical enumeration
        while c:
            lb = c & -c
            c ^= lb
            nm = mask | (lb << (last + 1))
            if nm not in seen:
                seen.add(nm)
                p = (lb.bit_length() - 1) + last + 1
                dq.append((nm, p, k + 1))

    # G/M DP by decreasing size layer (children have size k+1)
    G = {}
    Mm = {}
    maximal = {}
    for k in sorted(layers, reverse=True):
        for mask in layers[k]:
            pts_l = [p for p in range(n) if mask >> p & 1]
            cand = FULL & ~mask
            for a in range(len(pts_l)):
                row = pl[pts_l[a]]
                for b in range(a + 1, len(pts_l)):
                    cand &= ~row[pts_l[b]]
            if cand == 0:
                G[mask] = 0
                Mm[mask] = 1 << k
                maximal[mask] = True
                continue
            gs = set()
            m = 0
            c = cand
            while c:
                lb = c & -c
                c ^= lb
                ch = mask | lb
                gs.add(G[ch])
                m |= Mm[ch]
            G[mask] = mex(gs)
            Mm[mask] = m
            maximal[mask] = False

    assert len(seen) == sum(len(v) for v in layers.values())
    by_kg = defaultdict(lambda: defaultdict(int))
    sig = defaultdict(lambda: defaultdict(int))
    cone_max = defaultdict(int)
    viol = 0
    maxg = 0
    for mask in seen:
        g, mm, maxi = G[mask], Mm[mask], maximal[mask]
        k = mask.bit_count()
        by_kg[k][g] += 1
        Ms = [t for t in range(n + 1) if mm >> t & 1]
        key = f"{k}|{'.'.join(map(str, Ms))}"
        sig[key][g] += 1
        maxg = max(maxg, g)
        if mm & (mm - 1) == 0:
            if g != (Ms[0] - k) % 2:
                viol += 1
        if maxi:
            cone_max[k] += 1

    out = {
        "impl": "py2",
        "q": q,
        "F": F,
        "cone_size": len(seen),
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
    run(int(sys.argv[1]), list(map(int, sys.argv[2].split(","))), sys.argv[3])
