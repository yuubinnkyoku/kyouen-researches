#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""F(u) infinite multi-exchange family verifier (window-coordinate formulation).

Register (d,k), k in [1,2d-1]: witness W = window [A, A+2d] \\ {H}, H = A+k
(two blocks [A,H-1], [H+1,A+2d]); canonical m = min(k, 2d-k).

Theorem W (constructive, universal): for every u with 2 <= u <= m-4, the value
  F(u) = 2m(u+2) - 4(u+1)      (d-free; F(2)=8m-12, F(3)=10m-16, F(4)=12m-20, ...)
belongs to the exchange spectrum, via the explicit monotone (u+2)-step
unit-exchange chain (block bottom x -> x-1, block top y -> y+1, inc = 2(y-x)+2):

  left branch (k <= d, hole in left half, extend LEFT edge):
    phase 1 (i = 1..u):   (x,y) = (A-i+1, H-i)        inc = 2m
    phase 2:              (x,y) = (A+1, H-u-1)       inc = 2m-2u-2
                          (x,y) = (A,   H-u-2)       inc = 2m-2u-2
    witness: X = {A-u, A-1} U [A+2, A+2d] \\ {H-u-2}
  right branch (k > d, hole in right half, extend RIGHT edge), j = 2d-k = m:
    phase 1 (i = 1..u):   (x,y) = (H+i, B+i-1)        inc = 2m      (B = A+2d)
    phase 2:              (x,y) = (H+u+1, B-1)        inc = 2m-2u-2
                          (x,y) = (H+u+2, B)          inc = 2m-2u-2
    witness: X = {B+1, B+u} U [A, B-2] \\ {H+u+2}

Checks:
  V1: chain simulation at sample registers (u=2..5, both branches).
  V2: chain over the box u=2..6, all registers m=u+4..30, d=m..40, both branches.
  V3: symbolic identities (Fraction linear-form arithmetic): phase increments
      and totals as polynomials; witness sum preservation and norm increment.
  V4: witness-set direct construction, box u=2..8, m=u+4..40, d=m..80, both branches.
  V5: number theory: T(m)-membership of F(2) (= {2,3,6,9,12,14}) and F(3)
      (= {2,8,10,16,17,22}) for m<=500; no membership for m>=28 (F3) / m>=19 (F2).
  V6: non-interference: on the box d=7..60 all registers m>=7: the 6th and 7th
      smallest Ehat values are < F(2) <= F(u)  (F never affects mu2..mu8).
  V7: two-parameter extension F(p,q) (set level + sample closure membership):
      remove {A, A+1, H-(p+q+1)}, add {A-p, A-q, H}: inc = 2k(p+q+1)-2(p+1)(q+1),
      valid k >= p+q+3, p != q >= 1; closure membership machine-checked at samples.
"""
import sys
from fractions import Fraction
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

def window_params(d, k):
    s0 = (d - k) % (2 * d)
    W = tuple(candidate(d, s0))
    bs = blocks_of(W)
    assert len(bs) == 2, (d, k, bs)
    A = bs[0][0]; H = bs[0][1] + 1; B = bs[1][1]
    assert bs[1][0] == H + 1 and B - A == 2 * d and H - A == k, (d, k, A, H, B)
    return W, A, H, B

def apply_exchange(T, x, y):
    bs = blocks_of(T)
    bottoms = set(a for a, _ in bs)
    tops = set(b for _, b in bs)
    assert x in bottoms, ("x not a block bottom", x, bs)
    assert y in tops, ("y not a block top", y, bs)
    assert x != y and x - 1 != y + 1, ("degenerate", x, y)
    S = set(T)
    assert x in S and y in S
    assert (x - 1) not in S and (y + 1) not in S, ("target occupied", x, y)
    X = tuple(sorted((S - {x, y}) | {x - 1, y + 1}))
    assert len(set(X)) == len(T)
    return X

def fu_chain(d, k, u):
    """Simulate the F(u) chain; return (W, steps, incs, final)."""
    m = min(k, 2 * d - k)
    assert 2 <= u <= m - 4, (d, k, u, m)
    W, A, H, B = window_params(d, k)
    if k <= d:
        steps = [(A - i + 1, H - i) for i in range(1, u + 1)]
        steps += [(A + 1, H - u - 1), (A, H - u - 2)]
    else:
        steps = [(H + i, B + i - 1) for i in range(1, u + 1)]
        steps += [(H + u + 1, B - 1), (H + u + 2, B)]
    cur = W
    incs = []
    for (x, y) in steps:
        nxt = apply_exchange(cur, x, y)
        incs.append(norm_of(nxt) - norm_of(cur))
        cur = nxt
    return W, steps, incs, cur

def fu_witness(d, k, u):
    W, A, H, B = window_params(d, k)
    if k <= d:
        return tuple(sorted({A-u, A-1} | (set(range(A+2, B+1)) - {H-u-2})))
    else:
        return tuple(sorted({B+1, B+u} | (set(range(A, B-1)) - {H+u+2})))

def fu_value(m, u):
    return 2*m*(u+2) - 4*(u+1)

def v1_samples():
    print("== V1: F(u) chain at sample registers")
    ok = 0
    for (d, k, u) in [(26,13,2),(26,39,2),(14,7,3),(18,9,3),(26,13,3),(26,13,4),
                      (34,17,4),(42,21,5),(30,15,2),(8,7,2),(40,9,2),(100,40,3),
                      (20,13,2),(20,27,3),(50,25,5)]:
        m = min(k, 2*d-k)
        W, steps, incs, fin = fu_chain(d, k, u)
        expect = [2*m]*u + [2*m-2*u-2]*2
        assert incs == expect, (d, k, u, incs, expect)
        assert fin == fu_witness(d, k, u), (d, k, u)
        total = norm_of(fin) - norm_of(W)
        assert total == fu_value(m, u), (d, k, u, total, fu_value(m, u))
        assert sum(fin) == sum(W) and len(set(fin)) == 2*d
        print(f"  d={d} k={k} m={m} u={u}: incs={incs} total={total} OK")
        ok += 1
    print(f"V1 PASS ({ok} chains)")
    return ok

def v2_box():
    print("== V2: F(u) chain box u=2..6, m=u+4..30, d=m..40, both branches")
    n = 0
    for u in range(2, 7):
        for d in range(u+4, 41):
            for k in range(1, 2*d):
                m = min(k, 2*d-k)
                if not (u + 4 <= m):
                    continue
                if d > 40:
                    continue
                W, steps, incs, fin = fu_chain(d, k, u)
                assert incs == [2*m]*u + [2*m-2*u-2]*2, (d, k, u)
                assert fin == fu_witness(d, k, u), (d, k, u)
                assert norm_of(fin) - norm_of(W) == fu_value(m, u), (d, k, u)
                n += 1
    print(f"V2 PASS ({n} chains)")
    return n

def v3_symbolic():
    print("== V3: symbolic identities (Fraction linear forms)")
    F = Fraction
    def lin(*c): return tuple(F(x) for x in c)
    def add(a, b): return tuple(x + y for x, y in zip(a, b))
    def sub(a, b): return tuple(x - y for x, y in zip(a, b))
    def scal(a, t): return tuple(x * t for x in a)
    # left branch, coords (A, k): H = A + k
    # phase1 step i: x = A-i+1 (lin: 1,0,1-i), y = H-i (1,1,-i): inc = 2(y-x)+2
    for u in [2, 3, 5, 8]:
        tot = lin(0, 0, 0)
        for i in range(1, u + 1):
            x = lin(1, 0, 1 - i); y = lin(1, 1, -i)
            inc = add(scal(sub(y, x), 2), lin(0, 0, 2))
            assert inc == lin(0, 2, 0), (u, i, inc)   # 2k, A-free
            tot = add(tot, inc)
        for (x, y) in [(lin(1, 0, 1), lin(1, 1, -u - 1)), (lin(1, 0, 0), lin(1, 1, -u - 2))]:
            inc = add(scal(sub(y, x), 2), lin(0, 0, 2))
            assert inc == lin(0, 2, -2 * u - 2), (u, inc)
            tot = add(tot, inc)
        assert tot == lin(0, 2*(u+2), -4*(u+1)), (u, tot)
    # right branch, coords (B, j) with j = 2d-k, H = B - j
    for u in [2, 3, 5, 8]:
        tot = lin(0, 0, 0)
        for i in range(1, u + 1):
            x = lin(1, -1, i); y = lin(1, 0, i - 1)   # x = B-j+i, y = B+i-1
            inc = add(scal(sub(y, x), 2), lin(0, 0, 2))
            assert inc == lin(0, 2, 0), (u, i, inc)
            tot = add(tot, inc)
        for (x, y) in [(lin(1, -1, u + 1), lin(1, 0, -1)), (lin(1, -1, u + 2), lin(1, 0, 0))]:
            inc = add(scal(sub(y, x), 2), lin(0, 0, 2))
            assert inc == lin(0, 2, -2 * u - 2), (u, inc)
            tot = add(tot, inc)
        assert tot == lin(0, 2*(u+2), -4*(u+1)), (u, tot)
    # witness identities (left): X\W = {A-u, A-1, H}, W\X = {A, A+1, H-u-2}
    for (A, k, u) in [(0, 7, 2), (-13, 13, 3), (5, 40, 6), (-26, 6, 2)]:
        H = A + k
        assert (A-u)+(A-1)+H == A+(A+1)+(H-u-2), "sum preservation"
        na = (A-u)**2 + (A-1)**2 + H**2
        nr = A**2 + (A+1)**2 + (H-u-2)**2
        assert na - nr == 2*k*(u+2) - 4*(u+1), (A, k, u, na-nr)
    print("V3 PASS (phase increments, totals, witness sum/norm identities; all A-free)")
    return True

def v4_witness_box():
    print("== V4: witness-set direct check, u=2..8, m=u+4..40, d=m..80, both branches")
    n = 0
    for u in range(2, 9):
        for d in range(u+4, 81):
            for k in range(1, 2*d):
                m = min(k, 2*d-k)
                if m < u + 4 or m > 40:
                    continue
                W, A, H, B = window_params(d, k)
                X = fu_witness(d, k, u)
                assert len(set(X)) == 2*d and sum(X) == sum(W), (d, k, u)
                assert norm_of(X) - norm_of(W) == fu_value(m, u), (d, k, u)
                n += 1
    print(f"V4 PASS ({n} witness sets)")
    return n

def T_set(x):
    return set(2*s*r for s in range(1, x+1) for r in range(s+1, x+1) if s + r > x)

def v5_number_theory():
    print("== V5: T(m)-membership of F(2)=8m-12 and F(3)=10m-16")
    h2 = [m for m in range(2, 501) if (8*m - 12) in T_set(m)]
    assert h2 == [2, 3, 6, 9, 12, 14], h2
    print(f"  F(2) in T(m) exactly for m in {h2} (m<=500); none for m>=19")
    for m in range(19, 501):
        v = 4*m - 6
        for s in range(2, int(v**0.5) + 1):
            if v % s == 0:
                r = v // s
                if s < r <= m and s + r > m:
                    raise AssertionError(("F2 factorization survives", m, s, r))
    h3 = [m for m in range(2, 501) if (10*m - 16) in T_set(m)]
    assert h3 == [2, 4, 8, 10, 16, 17, 22], h3
    print(f"  F(3) in T(m) exactly for m in {h3} (m<=500); none for m>=28")
    for m in range(28, 501):
        v = 5*m - 8
        for s in range(2, int(v**0.5) + 1):
            if v % s == 0:
                r = v // s
                if s < r <= m and s + r > m:
                    raise AssertionError(("F3 factorization survives", m, s, r))
    print("V5 PASS")
    return True

def ehat_values(d, k, CAP):
    vals = set()
    for x in (k, 2*d - k):
        for s in range(1, x+1):
            lo = max(s+1, x - s + 1)
            if lo > x:
                continue
            for r in range(lo, x+1):
                v = 2*s*r
                if v <= CAP:
                    vals.add(v)
    vals.add(4*d + 2)
    return set(v for v in vals if 0 < v <= CAP)

def v6_noninterference():
    print("== V6: F never affects mu2..mu8 (box d=7..60, all registers m>=7)")
    n = 0
    for d in range(7, 61):
        for k in range(1, 2*d):
            m = min(k, 2*d-k)
            if m < 7:
                continue
            t = fu_value(m, 2)   # smallest F value = 8m-12
            assert t > 6*m, (m,)
            E = ehat_values(d, k, max(t, 8*d) + 2)
            Es = sorted(E)
            assert len(Es) >= 7, (d, k)
            assert Es[5] < t and Es[6] < t, (d, k, Es[:8], t)
            n += 1
    print(f"V6 PASS ({n} registers: mu7 <= Es[5] < F(2) <= F(u) and mu8 <= Es[6] < F(2))")
    return n

def fpq_witness(d, k, p, q):
    W, A, H, B = window_params(d, k)
    s = p + q + 1
    if k <= d:
        return tuple(sorted({A-p, A-q} | (set(range(A+2, B+1)) - {H-s})))
    else:
        return tuple(sorted({B+1, B+p+q-1} | (set(range(A, B-1)) - {H+s})))

def fpq_value(d, k, p, q):
    # left branch: 2k(p+q+1) - 2(p+1)(q+1); right branch: 2j(p+q+1) - 4(p+q),
    # j = 2d-k. The two coincide iff (p-1)(q-1)=0; the window reflection maps
    # the left witness to the right witness but is not norm-invariant.
    if k <= d:
        return 2*k*(p+q+1) - 2*(p+1)*(q+1)
    return 2*(2*d-k)*(p+q+1) - 4*(p+q)

def v7_fpq():
    print("== V7: two-parameter extension F(p,q) (set level + closure samples)")
    n = 0
    for p, q in [(2,3),(2,4),(3,4),(2,5),(3,5)]:
        for d in range(p+q+3, 41):
            for k in range(1, 2*d):
                m = min(k, 2*d-k)
                if m < p+q+3 or m > 25:
                    continue
                W, A, H, B = window_params(d, k)
                X = fpq_witness(d, k, p, q)
                if len(set(X)) != 2*d:
                    continue   # mirror-branch formula needs B+1,B+p+q-1 distinct: q>=p+1
                assert sum(X) == sum(W), (d, k, p, q)
                assert norm_of(X) - norm_of(W) == fpq_value(d, k, p, q), (d, k, p, q)
                n += 1
    print(f"  set-level validity + closed form: {n} witnesses")
    # closure membership at samples (pruned BFS to the target increment)
    for (d, k, p, q) in [(18, 9, 2, 3), (26, 13, 2, 3), (26, 13, 3, 4), (34, 17, 2, 5)]:
        m = min(k, 2*d-k)
        target = fpq_value(d, k, p, q)
        W, A, H, B = window_params(d, k)
        X = fpq_witness(d, k, p, q)
        mu1 = norm_of(W)
        cap = mu1 + target
        seen = {W}
        frontier = [W]
        found = False
        while frontier and not found:
            nxt = []
            for w in frontier:
                bs = blocks_of(w)
                bottoms = sorted(set(a for a, _ in bs))
                tops = sorted(set(b for _, b in bs))
                for x in bottoms:
                    for y in tops:
                        if x == y or x - 1 == y + 1:
                            continue
                        Y = tuple(sorted([t for t in w if t != x and t != y] + [x-1, y+1]))
                        if len(set(Y)) != len(w):
                            continue
                        if norm_of(Y) > cap or Y in seen:
                            continue
                        seen.add(Y)
                        if Y == X:
                            found = True
                            break
                        nxt.append(Y)
                    if found:
                        break
            frontier = nxt
        assert found, ("F(p,q) witness not in closure", d, k, p, q)
        print(f"  closure membership: (d={d},k={k}) F({p},{q}) inc={target} FOUND")
    print("V7 PASS")
    return n

if __name__ == "__main__":
    v1_samples()
    v2_box()
    v3_symbolic()
    v4_witness_box()
    v5_number_theory()
    v6_noninterference()
    v7_fpq()
    print("ALL PASS")
