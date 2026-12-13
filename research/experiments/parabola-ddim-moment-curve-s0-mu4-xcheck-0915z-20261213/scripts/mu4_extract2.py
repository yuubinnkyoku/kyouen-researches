#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extract 2-step landing route formulas, v2.

Classify first exchange by type (E1: inc=2k, E3: inc=2(2d-k), E2: inc=4d+2,
EB: k=0 single-block inc=4d; k=1 members: E3'=2(2d-1), E2'=2(2d+1)).
Second exchange labeled by (x_block_idx, y_block_idx) in the member's blocks.
Output: per (type, k) the list of (d, lbl2, inc2) to read off formulas."""
from collections import defaultdict
from s0_minnorm_theorem import candidate, norm_of, blocks_of

def exchanges_labeled(T):
    out = []
    bs = blocks_of(list(T))
    bottoms = sorted(set(x for x, _ in bs))
    tops = sorted(set(y for _, y in bs))
    for x in bottoms:
        for y in tops:
            if x == y or x - 1 == y + 1:
                continue
            X = tuple(sorted([t for t in T if t != x and t != y] + [x - 1, y + 1]))
            if len(set(X)) != len(T):
                continue
            inc = norm_of(X) - norm_of(T)
            xb = [i for i, (a, b) in enumerate(bs) if a == x][0]
            yb = [i for i, (a, b) in enumerate(bs) if b == y][0]
            out.append(((xb, yb), X, inc))
    return out

def first_type(d, k, inc1):
    cands = []
    if k == 0:
        cands.append(("EB", 4*d))
    else:
        if inc1 == 2*k: cands.append(("E1", 2*k))
        if inc1 == 2*(2*d-k): cands.append(("E3", 2*(2*d-k)))
        if inc1 == 2*(2*d+1): cands.append(("E2", 2*(2*d+1)))
    if len(cands) > 1:
        # k=d: E1 and E3 coincide; keep both labels merged as "E1/E3"
        return ("E1E3", inc1)
    return cands[0] if cands else ("?", inc1)

def main():
    # key: (ftype, k) -> list of (d, lbl2, inc2)
    data = defaultdict(list)
    for d in range(2, 21):
        for r in range(0, 2*d):
            k = (d - r) % (2*d)
            s0 = r
            W = tuple(candidate(d, s0))
            P1 = exchanges_labeled(W)
            seen_first = set()
            for lbl1, A, inc1 in P1:
                if inc1 <= 0: continue
                if A in seen_first: continue
                seen_first.add(A)
                ft, _ = first_type(d, k, inc1)
                for lbl2, X, inc2 in exchanges_labeled(A):
                    if X == W or inc2 <= 0: continue
                    data[(ft, k)].append((d, lbl1, lbl2, inc1, inc2))
    for key in sorted(data, key=lambda t: (t[0], t[1])):
        samples = data[key]
        ks = key[1]
        by_lbl = defaultdict(list)
        for d, l1, l2, i1, i2 in samples:
            by_lbl[(l1, l2)].append((d, i2))
        print(f"== first={key[0]} k={ks}: second-exchange groups")
        for lbl, pts in sorted(by_lbl.items()):
            # try linear fit in d: inc2 = a*d + b
            fits = set()
            for (d1, i1), (d2, i2) in zip(pts, pts[1:]):
                if d2 > d1:
                    fits.add(((i2-i1)/(d2-d1)))
            lin = None
            if len(fits) == 1:
                a = fits.pop()
                if a == int(a):
                    a = int(a)
                    b = pts[0][1] - a*pts[0][0]
                    if all(a*dd + b == ii for dd, ii in pts):
                        lin = f"inc2 = {a}*d + {b}"
            ds = sorted(set(dd for dd, _ in pts))
            print(f"   lbl={lbl}: inc2 by d: {[(dd, ii) for dd, ii in pts][:8]}{'...' if len(pts)>8 else ''} fit={lin}")

if __name__ == "__main__":
    main()
