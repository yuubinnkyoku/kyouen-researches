#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""The 41-state closed form S(m) for the d=2m register, cap = 14m-70.

Coordinates: A = -2m, H = A+m = -m, B = A+4m = 2m.
W = [A, H-1] u [H+2, B+1]  (2d = 4m elements, holes at H, H+1).

S(m) = {W} u I u II u III:

Type I(a,c)  [pool T(m) witness, 23 states]:
  remove {A+a, H-(a+c)}, add {A-c, H},  inc = 2(a+c)(m-a)
  membership: s := a+c in 1..7; if s<=6: a in 0..s-1; if s==7: a in {5,6}
  (equivalently inc <= cap; for m>=7 the cap rule selects exactly these)

Type II [G/G2 witnesses, 8 states]: (p,q,x) / (p,q;x1,x2)
  G(p,q,x):   remove {A, A+x, H-x-p-q}, add {A-p, A-q, H}
  G2(p,q;x1,x2): remove {A+x1, A+x2, H-x1-x2-p-q}, add {A-p, A-q, H}
  members: G(2,1,1)=8m-12, G(1,3,1)=10m-16, G(1,2,2)=10m-24,
           G(1,2,3)=12m-40, G2(1,2;1,2)=12m-36, G(1,3,2)=12m-30,
           G(2,3,1)=12m-24, G(1,4,1)=12m-20

Type III [H family + right pool, 9 states]:
  H(p;x1): remove {A+x1, A+m+1-p-x1, B}, add {A-p, H, B+1}
  members: H(1;1)=10m [GA], H(2;0)=10m+4 [GC], H(1;2)=12m-6,
           H(2;1)=12m, H(3;0)=12m+6
  right pool: {H+1,B}->{H,B+1} =6m, {A,B}->{A-1,B+1} =8m+2,
              {H-2,B-1}->{H,B+1} =12m-4, {H-2,B}->{H,B+2} =12m
"""
import sys
sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of
from d2m_deep_model import model_values
from d2m_deep_census import blocks_of


def W_of(m):
    return tuple(candidate(2 * m, m))


def state_of(m, R, P, strict=True):
    """Concrete state at m; None if the pattern is degenerate at m
    (collisions in R/P, remove-not-in-W, add-collides)."""
    W = W_of(m)
    s = set(W)
    rv = [r[0] * m + r[1] for r in R]
    pv = [p[0] * m + p[1] for p in P]
    if len(set(rv)) != len(rv) or len(set(pv)) != len(pv):
        return None
    if set(rv) & set(pv):
        return None
    for v in rv:
        if v not in s:
            return None
        s.discard(v)
    for v in pv:
        if v in s:
            return None
        s.add(v)
    if len(s) != len(W):
        return None
    return tuple(sorted(s))


def patterns():
    """Yield (tag, R, P) with R,P as lists of (alpha,beta)."""
    out = [("W", [], [])]
    # Type I
    for s in range(1, 8):
        amax = s - 1 if s <= 6 else 6
        amin = 0 if s <= 6 else 5
        for a in range(amin, amax + 1):
            c = s - a
            R = [(-2, a), (-1, -(a + c))]
            P = [(-2, -c), (-1, 0)]
            out.append((f"I(a={a},c={c})", R, P))
    # Type II: G/G2 witnesses
    G_members = [(2, 1, 1), (1, 3, 1), (1, 2, 2), (1, 2, 3), (1, 3, 2), (2, 3, 1), (1, 4, 1)]
    for (p, q, x) in G_members:
        R = [(-2, 0), (-2, x), (-1, -(x + p + q))]
        P = [(-2, -p), (-2, -q), (-1, 0)]
        out.append((f"G({p},{q},{x})", R, P))
    # G2(1,2;1,2)
    out.append(("G2(1,2;1,2)", [(-2, 1), (-2, 2), (-1, -6)], [(-2, -1), (-2, -2), (-1, 0)]))
    # Type III: H family
    for (p, x1) in [(1, 1), (2, 0), (1, 2), (2, 1), (3, 0)]:
        R = [(-2, x1), (-1, 1 - p - x1), (2, 0)]
        P = [(-2, -p), (-1, 0), (2, 1)]
        out.append((f"H({p};{x1})", R, P))
    # right pool
    out.append(("RP1", [(-1, 1), (2, 0)], [(-1, 0), (2, 1)]))          # 6m
    out.append(("RP2", [(-2, 0), (2, 0)], [(-2, -1), (2, 1)]))        # 8m+2
    out.append(("RP3", [(-1, 2), (2, -1)], [(-1, 0), (2, 1)]))       # 12m-4
    out.append(("RP4", [(-1, 2), (2, 0)], [(-1, 0), (2, 2)]))        # 12m
    return out


def S_states(m):
    """Return dict tag -> concrete state tuple at m (degenerate patterns dropped)."""
    d = {}
    for tag, R, P in patterns():
        st = state_of(m, R, P)
        if st is not None:
            d[tag] = st
    return d


def degenerate(m):
    return [tag for tag, R, P in patterns() if state_of(m, R, P) is None]


def inc_of(m, st):
    return norm_of(st) - norm_of(W_of(m))


def main():
    # default sweep covers the Theorem Q range m >= 22. For m in [13,21] the
    # BFS reachable set has sporadic extra states beyond S (e.g. I(7,1)-type
    # witnesses) which the theorem deliberately does not claim; pass explicit
    # m values to probe that pre-threshold regime.
    ms = [int(x) for x in sys.argv[1:]] or list(range(22, 61))
    bad = 0
    for m in ms:
        pats = patterns()
        S = {}
        for tag, R, P in pats:
            st = state_of(m, R, P)
            if st is None:
                continue
            if tag != "W" and inc_of(m, st) > 14 * m - 70:
                continue
            S[tag] = st
        if len(set(S.values())) != len(S):
            print(f"m={m}: PATTERN COLLISION ({len(set(S.values()))} distinct of {len(S)})")
            bad += 1
            continue
        cap = 14 * m - 70
        # BFS
        W = W_of(m)
        mu1 = norm_of(W)
        seen = {W}
        frontier = [W]
        while frontier:
            nxt = []
            for w in frontier:
                bs = blocks_of(w)
                bottoms = sorted(set(a for a, _ in bs))
                tops = sorted(set(b for _, b in bs))
                for x in bottoms:
                    for y in tops:
                        if x == y or x - 1 == y + 1:
                            continue
                        X = tuple(sorted([t for t in w if t != x and t != y] + [x - 1, y + 1]))
                        if len(set(X)) != len(w):
                            continue
                        inc = norm_of(X) - mu1
                        if inc > cap or X in seen:
                            continue
                        seen.add(X)
                        nxt.append(X)
            frontier = nxt
        Sm = set(S.values())
        if Sm == seen:
            print(f"m={m}: BFS==S OK ({len(Sm)} states)")
        else:
            print(f"m={m}: MISMATCH bfs={len(seen)} S={len(Sm)} "
                  f"only-bfs={len(seen - Sm)} only-S={len(Sm - seen)}")
            for s in list(seen - Sm)[:4]:
                print(f"   bfs-only inc={norm_of(s)-mu1}")
            for s in list(Sm - seen)[:4]:
                print(f"   S-only inc={norm_of(s)-mu1}")
            bad += 1
    print(f"SWEEP {'PASS' if bad == 0 else f'FAIL ({bad})'}")


if __name__ == "__main__":
    main()
