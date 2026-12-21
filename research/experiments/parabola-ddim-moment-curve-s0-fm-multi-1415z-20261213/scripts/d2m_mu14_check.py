#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""d=2m registers: mu8..mu14 determination with the full F(u) family + census.

C1: model table. Ehat(m,2m) = T(m) U T(3m) U {8m+2} (K2269; A contributes only
    4d+2=8m+2 below 16m). Model = sorted distinct(Ehat U {F(u): 2<=u<=m-4}),
    F(u) = 2m(u+2)-4(u+1) (Theorem W, constructive chains; F(2)=8m-12,
    F(3)=10m-16, F(4)=12m-20, ...). Closed form claim (paper): for m >= 22:
      mu8..mu14 = [8m-24, 8m-16, 8m-12, 8m-8, 8m, 8m+2, 10m-40]
    (F(2)=8m-12 is the multi intruder at position 10; F(3)=10m-16 and all
    F(u), u>=3, lie above the mu14 window for m>=22; m in {9,12,14}:
    8m-12 in T(m), no new value; m=21: tie 8m+2 = 10m-40 = 170.)
    Exception table m=7..21 by direct computation (m=7: F(3)=54 intrudes).
C2: census at samples: pruned BFS (norm <= mu1 + cap), cap = model mu14;
    every full-spectrum value <= cap must lie in Ehat U F-pool. Any other
    value = NEW multi intruder (report!).
C3: consistency with K2276 published observations at (13,26),(14,28),(15,30).
"""
import sys
sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of

def blocks_of(T):
    bs = []
    a = T[0]; prev = T[0]
    for t in T[1:]:
        if t == prev + 1:
            prev = t
        else:
            bs.append((a, prev)); a = t; prev = t
    bs.append((a, prev))
    return bs

def T_set(x):
    return set(2*s*r for s in range(1, x+1) for r in range(s+1, x+1) if s + r > x)

def fu(m, u):
    return 2*m*(u+2) - 4*(u+1)

def f_pool(m):
    return set(fu(m, u) for u in range(2, m-3))

def ehat_d2m(m):
    return T_set(m) | T_set(3*m) | {8*m + 2}

def model_d2m(m):
    E = ehat_d2m(m)
    pool = E | f_pool(m)
    vals = sorted(v for v in pool if v > 0)
    return E, vals

def c1_table():
    print("== C1: d=2m model table m=7..40 (model = Ehat U F-pool)")
    rows = []
    closed_ok = 0
    for m in range(7, 41):
        E, vals = model_d2m(m)
        mu8_14 = vals[6:13]
        assert len(mu8_14) == 7, (m, vals)
        if m >= 22:
            expect = [8*m-24, 8*m-16, 8*m-12, 8*m-8, 8*m, 8*m+2, 10*m-40]
            assert mu8_14 == expect, (m, mu8_14, expect)
            closed_ok += 1
        intruders = sorted(v for v in f_pool(m) if v not in E and v in mu8_14)
        rows.append((m, mu8_14, intruders))
        tag = f"F-intruders in window: {intruders}" if intruders else "none"
        print(f"  m={m}: mu8..mu14 = {mu8_14}   [{tag}]")
    print(f"C1 PASS: closed form verified for all m in [22,40] ({closed_ok} rows)")
    return rows

def census(m, d, cap_extra=0):
    """Pruned BFS: all reachable sets with increment <= cap; return value set."""
    s0 = (d - m) % (2 * d)
    W = tuple(candidate(d, s0))
    mu1 = norm_of(W)
    E, vals = model_d2m(m) if d == 2*m else (None, None)
    cap = (vals[12] if vals else 0) + cap_extra
    seen = {W}
    frontier = [W]
    values = set()
    A = W[0]; H = A + m; B = A + 2*d
    # F(u) witnesses (left branch, k=m<=d) that fit under the cap
    fu_witnesses = {}
    for u in range(2, m-3):
        Xf = tuple(sorted({A-u, A-1} | (set(range(A+2, B+1)) - {H-u-2})))
        fu_witnesses[Xf] = fu(m, u)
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
                    X = tuple(sorted([t for t in w if t != x and t != y] + [x-1, y+1]))
                    if len(set(X)) != len(w):
                        continue
                    inc = norm_of(X) - mu1
                    if inc > cap or X in seen:
                        continue
                    seen.add(X)
                    if inc > 0:
                        values.add(inc)
                    if X in fu_witnesses:
                        assert fu_witnesses[X] == inc, ("F witness inc mismatch", m, u, inc)
                    nxt.append(X)
        frontier = nxt
    return W, values, cap, fu_witnesses

def c2_census():
    print("== C2: full-spectrum census at d=2m samples (pruned BFS)")
    for m in [7, 13, 15, 19, 21, 25, 30]:
        d = 2*m
        W, values, cap, fuw = census(m, d)
        E, vals = model_d2m(m)
        model_vals = set(v for v in (E | f_pool(m)) if 0 < v <= cap)
        extra = sorted(v for v in values if v not in model_vals)
        missing = sorted(v for v in model_vals if v not in values)
        status = "OK" if (not extra and not missing) else "MISMATCH"
        print(f"  m={m} d={d}: cap={cap} values={len(values)} "
              f"extra={extra} missing={missing} -> {status}")
        assert not missing, (m, missing)
        assert not extra, (m, extra)
    print("C2 PASS: no multi intruder below mu14 beyond the F(u) family at all census samples")
    return True

def c3_k2276():
    print("== C3: consistency with K2276 published full-spectrum observations")
    # (13,26) depth8[:11] = [26,48,52,66,72,78,80,88,90,92,96]
    E, vals = model_d2m(13)
    assert vals[:11] == [26, 48, 52, 66, 72, 78, 80, 88, 90, 92, 96], vals[:11]
    # (14,28) depth8[:11] = [28,52,56,72,78,84,88,96,100,104,108]
    E, vals = model_d2m(14)
    assert vals[:11] == [28, 52, 56, 72, 78, 84, 88, 96, 100, 104, 108], vals[:11]
    # (15,30) depth8[:11] = [30,56,60,78,84,90,96,104,108,110,112]
    E, vals = model_d2m(15)
    assert vals[:11] == [30, 56, 60, 78, 84, 90, 96, 104, 108, 110, 112], vals[:11]
    print("  (13,26),(14,28),(15,30) first-11 values reproduce K2276 depth8/9/10 observations")
    print("C3 PASS")
    return True

if __name__ == "__main__":
    rows = c1_table()
    c3_k2276()
    c2_census()
    print("ALL PASS")
