#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""G/G2/H family value coverage check + reachability thresholds.

Families at register (d,k)=(2m,m), canonical coords A=W[0], H=A+k, B=A+2d:
  G(p,q,x)   x>=1, p!=q>=1, 2x+p+q < k:
      remove {A, A+x, H-x-p-q}, add {A-p, A-q, H}
      inc = 2(x+p+q)(k-x) - 2pq          [F(p,q) = G(p,q,1)]
  G2(p,q;x1,x2)  1<=x1<x2, x1+x2+p+q+x2 < k:
      remove {A+x1, A+x2, H-x1-x2-p-q}, add {A-p, A-q, H}
      inc = p^2+q^2+k^2 - x1^2-x2^2 - (k-x1-x2-p-q)^2
  H(p;x1)  p>=1, x1>=0, 2*x1+p <= k, p+x1 >= 2:
      remove {A+x1, A+k+1-p-x1, B}, add {A-p, H, B+1}
      inc = p^2+k^2+4d+1 - x1^2 - (k+1-p-x1)^2   [H(1;1)=GA, H(2;0)=GC]

Checks:
  A1: algebraic inc identities (Fraction, A-free) — universal.
  A2: witness set validity (|X|=2d, distinct, sum=s0) across (d,k) samples.
  A3: coverage: census extras at m in {13,15,19,21,25,30} are all in
      G U G2 U H value sets.
  A4: non-interference: min values 10m-24 (G), 12m-36 (G2), 12m-6 (H new)
      > mu14 = 10m-40 for all m.
  A5: G(1,2,2)=10m-24 reachability threshold: census at m=16,17 (pool-dup
      free) — reachable or not.
"""
import sys
sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of
from d2m_deep_model import type_A_values, type_BC_values, multi_names, fpq_left
from d2m_deep_census import blocks_of, census


def g_val(m, p, q, x):
    return 2 * (x + p + q) * (m - x) - 2 * p * q


def g2_val(m, p, q, x1, x2):
    u = x1 + x2
    s = p + q
    return p * p + q * q + m * m - x1 * x1 - x2 * x2 - (m - u - s) ** 2


def h_val(m, p, x1):
    d = 2 * m
    return p * p + m * m + 4 * d + 1 - x1 * x1 - (m + 1 - p - x1) ** 2


def family_values(m, cap):
    """All valid G/G2/H values <= cap at register (2m, m)."""
    vals = {}
    # G
    for x in range(1, m):
        for p in range(1, m):
            for q in range(p + 1, m):
                if 2 * x + p + q >= m:
                    break
                v = g_val(m, p, q, x)
                if v > cap:
                    continue
                vals.setdefault(v, []).append(f"G({p},{q},{x})")
    # G2
    for x1 in range(1, m):
        for x2 in range(x1 + 1, m):
            u = x1 + x2
            for p in range(1, m):
                for q in range(p + 1, m):
                    s = p + q
                    if u + s + x2 >= m:
                        break
                    v = g2_val(m, p, q, x1, x2)
                    if v > cap:
                        continue
                    vals.setdefault(v, []).append(f"G2({p},{q};{x1},{x2})")
    # H
    for p in range(1, m):
        for x1 in range(0, m):
            if 2 * x1 + p > m or p + x1 < 2:
                continue
            v = h_val(m, p, x1)
            if v > cap:
                continue
            vals.setdefault(v, []).append(f"H({p};{x1})")
    return vals


def a1_algebra():
    """Fraction identity check: inc formulas are A-free and exact.

    Direct expansion with symbolic A (as Fraction poly in A) for sample params:
    inc(A) must be constant in A and equal to the closed form.
    """
    from fractions import Fraction
    bad = []
    for (m, p, q, x) in [(13, 2, 1, 3), (15, 4, 1, 3), (19, 1, 2, 2), (30, 3, 2, 4)]:
        for A in [Fraction(-60), Fraction(-7), Fraction(0), Fraction(13)]:
            k = m
            H = A + k
            inc = ((A - p) ** 2 + (A - q) ** 2 + H ** 2
                   - A ** 2 - (A + x) ** 2 - (H - x - p - q) ** 2)
            if inc != g_val(m, p, q, x):
                bad.append(("G", m, p, q, x, str(A)))
    for (m, p, q, x1, x2) in [(13, 2, 1, 1, 3), (15, 3, 1, 1, 2), (21, 3, 1, 1, 2),
                              (30, 2, 1, 1, 4)]:
        for A in [Fraction(-60), Fraction(-7), Fraction(0), Fraction(13)]:
            k = m
            H = A + k
            inc = ((A - p) ** 2 + (A - q) ** 2 + H ** 2
                   - (A + x1) ** 2 - (A + x2) ** 2 - (H - x1 - x2 - p - q) ** 2)
            if inc != g2_val(m, p, q, x1, x2):
                bad.append(("G2", m, p, q, x1, x2, str(A)))
    for (m, p, x1) in [(13, 1, 2), (15, 1, 2), (30, 3, 0), (21, 2, 0)]:
        for A in [Fraction(-60), Fraction(-7), Fraction(0), Fraction(13)]:
            k = m
            d = 2 * m
            H = A + k
            B = A + 2 * d
            inc = ((A - p) ** 2 + H ** 2 + (B + 1) ** 2
                   - (A + x1) ** 2 - (A + k + 1 - p - x1) ** 2 - B ** 2)
            if inc != h_val(m, p, x1):
                bad.append(("H", m, p, x1, str(A)))
    return bad


def a2_validity():
    bad = []
    for m in [13, 15, 19, 21, 25, 30, 34]:
        d, k = 2 * m, m
        s0 = (d - k) % (2 * d)
        W = tuple(candidate(d, s0))
        A = W[0]; H = A + k; B = A + 2 * d
        Ws = set(W)
        # G witnesses
        for x in range(1, m):
            for p in range(1, m):
                for q in range(p + 1, m):
                    if 2 * x + p + q >= m:
                        break
                    X = tuple(sorted((Ws - {A, A + x, H - x - p - q}) | {A - p, A - q, H}))
                    if len(set(X)) != 2 * d or sum(X) != s0:
                        bad.append(("G", m, p, q, x))
                        break
        # G2
        for x1 in range(1, m):
            for x2 in range(x1 + 1, m):
                u = x1 + x2
                for p in range(1, m):
                    for q in range(p + 1, m):
                        if u + p + q + x2 >= m:
                            break
                        X = tuple(sorted((Ws - {A + x1, A + x2, H - u - p - q}) | {A - p, A - q, H}))
                        if len(set(X)) != 2 * d or sum(X) != s0:
                            bad.append(("G2", m, p, q, x1, x2))
                            break
        # H
        for p in range(1, m):
            for x1 in range(0, m):
                if 2 * x1 + p > m or p + x1 < 2:
                    continue
                X = tuple(sorted((Ws - {A + x1, A + k + 1 - p - x1, B}) | {A - p, H, B + 1}))
                if len(set(X)) != 2 * d or sum(X) != s0:
                    bad.append(("H", m, p, x1))
    return bad


def main():
    print("== A1: algebraic inc identities (A-free, Fraction)")
    bad = a1_algebra()
    print(f"  A1 {'PASS: G/G2/H inc formulas exact and A-free (sample params x A-values)' if not bad else 'FAIL'}")
    for b in bad[:5]:
        print("   ", b)
    print("== A2: witness validity across m in {13,15,19,21,25,30,34}")
    bad = a2_validity()
    print(f"  A2 {'PASS: all valid params give |X|=2d distinct sum=s0' if not bad else 'FAIL'}")
    for b in bad[:5]:
        print("   ", b)

    print("== A3: coverage — census extras are G/G2/H values")
    extras_by_m = {
        13: [116, 122, 128, 138, 142, 146, 148, 150],
        15: [162, 164, 166, 170, 174, 184, 188, 190],
        19: [166, 188, 206, 212, 218],
        21: [186, 212, 222, 246, 250],
        25: [226, 260, 270, 290, 302],
        30: [276, 320, 330, 354, 366],
    }
    all_ok = True
    for m, extras in extras_by_m.items():
        fv = family_values(m, 16 * m)
        unexplained = [v for v in extras if v not in fv]
        tags = {v: fv[v][0] for v in extras if v in fv}
        print(f"  m={m}: extras covered: {len(extras)-len(unexplained)}/{len(extras)}  {tags}")
        if unexplained:
            all_ok = False
            print(f"    UNEXPLAINED: {unexplained}")
    print(f"  A3 {'PASS: every census extra is a G/G2/H value' if all_ok else 'FAIL'}")

    print("== A4: non-interference of NEW values (G with x>=2, G2, H minus GA/GC)")
    fails = []
    for m in range(9, 121):
        mu14 = 10 * m - 40
        # G new (x>=2, valid: 2x+p+q<k): min at x=2,(p,q)=(1,2): 10m-24 (needs 7<m)
        gnew = g_val(m, 1, 2, 2)
        # G2 new (valid: x1+x2+p+q+x2<k): min valid (1,2;1,2) needs 8<m
        g2new = g2_val(m, 1, 2, 1, 2)
        # H new: exclude (1,1)=GA, (2,0)=GC; min at (1,2): 12m-6 (needs 2*2+1<=m)
        hnew = h_val(m, 1, 2)
        for name, v in [("G_new", gnew), ("G2_new", g2new), ("H_new", hnew)]:
            if v <= mu14:
                fails.append((m, name, v, mu14))
    if fails:
        print("  A4 FAIL:", fails[:10])
    else:
        print("  A4 PASS: for all m in [9,120], min G(x>=2)=10m-24 > 10m-40, "
              "min G2=12m-36 > 10m-40, min H-new=12m-6 > 10m-40  =>  mu_1..mu_14 unaffected")

    print("== A6: witness-state reachability via BFS seen set (corrected; the earlier")
    print("    'X in wit' test compared against the F-discharge list and was a bug)")
    from d2m_deep_census import census_states
    def witness_G(m, p, q, x):
        d, k = 2 * m, m
        s0 = (d - k) % (2 * d)
        W = set(candidate(d, s0))
        A = min(W); H = A + k
        return tuple(sorted((W - {A, A + x, H - x - p - q}) | {A - p, A - q, H}))
    def seen_of(m, cap):
        d, k = 2 * m, m
        s0 = (d - k) % (2 * d)
        W0 = tuple(candidate(d, s0))
        mu1 = norm_of(W0)
        seen = {W0}
        frontier = [W0]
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
        return seen
    for m in [13, 14, 15, 16, 17, 19]:
        seen = seen_of(m, 12 * m)
        X = witness_G(m, 1, 2, 2)
        print(f"  G(1,2,2)@m={m}: canonical witness-state reachable = {X in seen}")
    print("== A5: G(1,2,2)=10m-24 reachability threshold (m=16,17 pool-dup free)")
    for m in [16, 17]:
        vals, M, E = None, None, None
        from d2m_deep_model import model_values
        vals, M, E = model_values(m, cap=16 * m)
        cap = min(vals[28], 16 * m - 1)
        W, values, cap, wit, discharged, nstates = census(m, cap)
        v = 10 * m - 24
        in_pool = v in E
        in_true = v in values
        print(f"  m={m}: 10m-24={v}: pool={in_pool} true_spectrum={in_true} "
              f"{'REACHABLE' if in_true and not in_pool else ('pool-dup' if in_pool else 'UNREACHABLE')}")
        extras = sorted(v2 for v2 in values if v2 not in (E | set(M.keys())) and 0 < v2 <= cap)
        print(f"    extras at m={m}: {extras}")

    print("COVERAGE CHECKS DONE")


if __name__ == "__main__":
    main()
