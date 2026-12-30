#!/usr/bin/env python3
"""Port of the published (7,6) m=31 two-edit surgery engine
(research/experiments/seven-row-q6-m31-frontier-20261115/scripts/surgery_m31.py,
commit-pinned in K0827 artifacts) to arbitrary boards, parameterized by
CLI. Applied here to the (6,6) 6x26 frontier: seed = the published K1217
6x25 class{2} witness (29 stones), target T = the unique uncovered cell of
the seed on 6x26, final size <= 29 (30 stones would force all rows full =
non-deficient; 31+ needs a 6-stone row = unsafe).

Complete enumeration of final states S' = seed - R + A with |R| <= 2, |A| <= 2,
final size <= SIZE (i.e. a <= r), A disjoint from seed minus R, in-board, and
T occupied or blocked in S'.

Unified curve bookkeeping (verbatim from the published engine): every curve
carries st_on (seed stones) and ALL board cells on it (full). For any final
state: |C n S'| = |st_on minus R| + |A n full|, correct also for relocations.

Blocking-curve case split for T (complete; c = |st_on| for seed curves C ~ T):
  T occupied                                            [occ]
  c=4, t=0: >=1 addition on C (2nd addition anywhere)   [need=1]
  c=4, t=1: both additions on C                         [need=2]
  c=3, t=0: both additions on C                          [need=2]
  c=5 curves through T do not exist (T uncovered in the seed); c-t<=2 needs
  >=3 additions - impossible. Removals never create blocking curves.
Curves with <= 2 seed stones can reach at most 4 stones - never block (q-1=5)
and never violate safety (q=6) with |A|<=2.

Exact Fraction arithmetic; no repo code; self-tests included.
"""
import json, itertools, time, os, argparse
from math import gcd
from fractions import Fraction

Q = 6

def circum(a, b, c):
    ax, ay = a; bx, by = b; cx, cy = c
    d = 2*(ax*(by-cy) + bx*(cy-ay) + cx*(ay-by))
    if d == 0: return None
    a2, b2, c2 = ax*ax+ay*ay, bx*bx+by*by, cx*cx+cy*cy
    return (Fraction(a2*(by-cy) + b2*(cy-ay) + c2*(ay-by), d),
            Fraction(a2*(cx-bx) + b2*(ax-cx) + c2*(bx-ax), d))

def selftest():
    u = circum((0,0), (1,0), (0,1))
    assert u == (Fraction(1,2), Fraction(1,2)), u
    u2 = circum((0,2), (13,2), (12,3))
    assert u2 == (Fraction(13,2), Fraction(-7,2)), u2
    print("selftest PASS")

def build_curves(stones, BX, BY):
    S = set(stones)
    curves = {}
    n = len(stones)
    for i, j in itertools.combinations(range(n), 2):
        a, b = stones[i], stones[j]
        A, B = b[1]-a[1], a[0]-b[0]
        C = -(A*a[0] + B*a[1])
        if A < 0 or (A == 0 and B < 0): A, B, C = -A, -B, -C
        g = gcd(gcd(abs(A), abs(B)), abs(C)) or 1
        curves[("L", A//g, B//g, C//g)] = None
    for i, j, k in itertools.combinations(range(n), 3):
        a, b, c = stones[i], stones[j], stones[k]
        if (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0]) == 0: continue
        u = circum(a, b, c)
        if u is None: continue
        r2 = (Fraction(a[0])-u[0])**2 + (Fraction(a[1])-u[1])**2
        curves[("C", u[0], u[1], r2)] = None
    out = []
    for key in curves:
        st_on = set(); full = []
        for x in range(BX):
            for y in range(BY):
                if key[0] == "L":
                    on = key[1]*x + key[2]*y + key[3] == 0
                else:
                    _, ux, uy, r2 = key
                    on = (Fraction(x)-ux)**2 + (Fraction(y)-uy)**2 == r2
                if on:
                    full.append((x, y))
                    if (x, y) in S: st_on.add((x, y))
        if len(st_on) >= 3:
            out.append((key, frozenset(st_on), frozenset(full)))
    return out

def run(BX, BY, T, seed, SIZE, outpath, label):
    t0 = time.time()
    S = set(seed)
    assert len(S) == len(seed) and T not in S
    curves = build_curves(seed, BX, BY)
    by_c = {}
    for key, st_on, full in curves:
        by_c.setdefault(len(st_on), []).append((key, st_on, full))
    for c in sorted(by_c): print(f"[{label}] curves c={c}: {len(by_c[c])}")
    assert max(by_c) <= Q - 1, "seed unsafe"
    board = [(x, y) for x in range(BX) for y in range(BY)]
    empty = [p for p in board if p not in S]
    assert T in empty and len(empty) == BX*BY - len(S)

    # T-curve census
    tc4 = [(k, s, f) for (k, s, f) in by_c.get(4, []) if T in f]
    tc3 = [(k, s, f) for (k, s, f) in by_c.get(3, []) if T in f]
    print(f"[{label}] T-curve census: c4={len(tc4)} c3={len(tc3)}")
    for k, s, f in tc4:
        print("  c4 curve:", sorted(s), "empty_on:", len(f) - 4 - (1 if T in f else 0))

    # tables: curves through each cell (c>=4 for safety; c>=3 for blocking)
    tab4 = {}; tab3 = {}; block5 = {}
    for c in (3, 4, 5):
        for key, st_on, full in by_c.get(c, []):
            for p in full:
                if c >= 4: tab4.setdefault(p, []).append((st_on, full))
                tab3.setdefault(p, []).append((st_on, full))
                if c == 5: block5.setdefault(p, []).append(st_on)

    # candidate enumeration
    cands = set()
    Rsets = [(frozenset(p), len(p)) for p in
             [()] + [(a,) for a in seed] + list(itertools.combinations(seed, 2))]
    def add(R, A):
        A = frozenset(A)
        if len(A) > 2 or len(A & (S - set(R))): return
        if SIZE - len(R) + len(A) > SIZE: return
        cands.add((R, A))
    for R, r in Rsets:
        if r == 0: continue
        add(R, [T])
        if r == 2:
            for w in empty:
                if w != T: add(R, [T, w])
    for clist in (tc4, tc3):
        for key, st_on, full in clist:
            c = len(st_on)
            ec = [z for z in full if z not in st_on and z != T]
            for R, r in Rsets:
                if r == 0: continue
                t = len(set(R) & set(st_on))
                need = 5 - (c - t)
                if need <= 0 or need > 2: continue
                if need == 1:
                    for z in ec: add(R, [z])
                    if r == 2:
                        for z in ec:
                            for w in empty:
                                if w != z: add(R, [z, w])
                else:
                    if r == 2:
                        for z1, z2 in itertools.combinations(ec, 2):
                            add(R, [z1, z2])
    print(f"[{label}] unique candidates: {len(cands)}  [{time.time()-t0:.0f}s]")

    def cnt_on(st_on, full, R, A):
        return len(st_on - set(R)) + len(A & full)

    def safe_and_max(R, A):
        Rs = set(R)
        # safety: only curves through an addition can reach 6
        for z in A:
            for st_on, full in tab4.get(z, ()):
                if cnt_on(st_on, full, Rs, A) >= 6: return None
        Sp = (S - Rs) | set(A)
        # maximality over all board cells not in S'
        for e in board:
            if e in Sp: continue
            blocked = False
            for st_on in block5.get(e, ()):
                if not (st_on & Rs): blocked = True; break
            if blocked: continue
            for st_on, full in tab3.get(e, ()):
                if cnt_on(st_on, full, Rs, A) >= 5: blocked = True; break
            if not blocked: return None
        return Sp

    witnesses = []; safe = 0; n = 0
    for R, A in cands:
        n += 1
        Sp = safe_and_max(R, A)
        if Sp is None: continue
        safe += 1
        witnesses.append({"R": sorted(map(list, R)), "A": sorted(map(list, A)),
                          "stones": sorted(map(list, Sp))})
        print("WITNESS R=", sorted(map(list, R)), "A=", sorted(map(list, A)))
    print(f"[{label}] checked={n} safe={safe} witnesses={len(witnesses)} [{time.time()-t0:.0f}s]")
    out = {"label": label, "seed": sorted(map(list, seed)), "target": list(T),
           "board": [BX, BY], "q": Q, "sizeBound": SIZE,
           "tcurve_census": {"c4": len(tc4), "c3": len(tc3)},
           "candidates": n, "safe": safe, "witnesses": witnesses}
    json.dump(out, open(outpath, "w"), indent=1)
    print("wrote", outpath)
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bx", type=int, required=True)
    ap.add_argument("--by", type=int, required=True)
    ap.add_argument("--t", required=True)          # "x,y"
    ap.add_argument("--seed", required=True)
    ap.add_argument("--size", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--label", default="run")
    args = ap.parse_args()
    selftest()
    d = json.load(open(args.seed))
    if isinstance(d, dict): d = d["stones"]
    seed = [tuple(p) for p in d]
    tx, ty = map(int, args.t.split(","))
    run(args.bx, args.by, (tx, ty), seed, args.size, args.out, args.label)

if __name__ == "__main__":
    main()
