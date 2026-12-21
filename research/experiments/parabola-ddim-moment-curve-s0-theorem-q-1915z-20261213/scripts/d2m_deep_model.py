#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""d=2m registers: deep-window model beyond mu14 (K2278) — mu15..mu48 region.

Register (d,k) = (2m, m), m = min(k, 2d-k). Convention: mu_j = vals[j-2]
(vals = sorted distinct positive spectrum-model values; vals[0..5] = mu2..mu7).

Model pool:
  E-hat  = parametric Type-A U Type-B/C values (exact, any cap; K2266/K2269)
  multi = F_left(p,q) 1<=p<q, m >= P+2, P=p+q+1, c=(p+1)(q+1): 2mP-2c
          (Theorem W'; F(1,u) = F(u) Theorem W; absorbed pairs are T(m) dups
           for m >= P+c/P+1 but mid-field extras below that — all included)
        U GA_m = 10m, GC_m = 10m+4, GB_m = 8m-12   (K2279 families at k=m)
  F_right(p,q) = 6mP-4(P-1) >= 24m-12 > 18m cap for m>=3: omitted (noted).

Far-field lex law: every model value is (coef, const) = (2P, const) with
  level P inventory (dedup: p<q pairs only, absorbed pairs dropped — they
  coincide with slice-P consts; T(3m) entries j = 3(P-1-i) dropped — slice dups):
  slice-P T(m):  consts -2P(P-1)+2Pi, i=0..P-1
  T(3m) s=P/3 (3|P): consts -2sj, j=0..s-1, j mod 3 != 0
  A: (8, +2) at P=4;  GC: (10, +4) at P=5
  multi non-absorbed: consts -2c
For m >= M*(k) the first k values = lex order evaluated; M* from pairwise
flip thresholds. mu-index of a value = 1 + #(levels < P) + rank in level P.

Checks:
  V0: Theorem M cross-check at (2m,m): parametric E-hat == T(m) U T(3m) U A.
  C1: closed form mu15..mu25 for m >= 33 + exception table m=7..32.
  C2: far-field lex law: explicit M*(45), model == lex list for m in [M*,120].
  C3: mu-index table of non-absorbed F(p,q)/GC (analytic + numeric check).
  C5: consistency with K2278 (mu8..mu14 m>=22) and K2279 P6 (mu9=8m-16).
"""
import sys
sys.path.insert(0, ".")
from s0_minnorm_theorem import candidate, norm_of


def T_set(x):
    return set(2 * s * r for s in range(1, x + 1) for r in range(s + 1, x + 1) if s + r > x)


def occupied_pred(d, k):
    if k == 0:
        return lambda x: -d + 1 <= x <= d
    h = k - d
    return lambda x: -d <= x <= d and x != h


def type_A_values(d, k, CAP):
    occ = occupied_pred(d, k)
    eps = 1 if k >= 1 else 0
    vals = set()
    for a in range(0, 2 * d + 1):
        x = -d + a
        if not occ(x):
            continue
        for b in range(0, 2 * d + 1):
            y = d - b
            if not occ(y) or x == y:
                continue
            pmin = max(a + eps, b + 1, 1)
            p = pmin
            while True:
                inc = 2 * p * (2 * d - a - b + p)
                if inc > CAP:
                    break
                if inc > 0:
                    vals.add(inc)
                p += 1
    return vals


def type_BC_values(d, k, CAP):
    if k == 0:
        return set()
    occ = occupied_pred(d, k)
    h = k - d
    vals = set()
    for t in range(1, 2 * d - k + 1):
        s = k + t
        for x in range(-d, d + 1):
            if not occ(x):
                continue
            y = s - x
            if y <= x or not occ(y):
                continue
            inc = h * h + (d + t) ** 2 - x * x - y * y
            if 0 < inc <= CAP:
                vals.add(inc)
    for t in range(1, k):
        s = k - 2 * d - t
        for x in range(-d, d + 1):
            if not occ(x):
                continue
            y = s - x
            if y <= x or not occ(y):
                continue
            inc = h * h + (d + t) ** 2 - x * x - y * y
            if 0 < inc <= CAP:
                vals.add(inc)
    return vals


def fpq_left(m, p, q):
    P = p + q + 1
    c = (p + 1) * (q + 1)
    return 2 * m * P - 2 * c


def absorbed(p, q):
    """Lemma N' characterization: (p+q+1) | p(p+1)  <=> F(p,q) in T(m) eventually."""
    P = p + q + 1
    return (p * (p + 1)) % P == 0


def multi_names(m, pmax=40):
    vals = {}
    for p in range(1, pmax + 1):
        for q in range(p + 1, pmax + 1):
            P = p + q + 1
            if m >= P + 2:
                vals.setdefault(fpq_left(m, p, q), []).append(f"F({p},{q})")
    vals.setdefault(10 * m, []).append("GA_m")
    vals.setdefault(10 * m + 4, []).append("GC_m")
    vals.setdefault(8 * m - 12, []).append("GB_m")
    return vals


def model_values(m, pmax=40, cap=None):
    d, k = 2 * m, m
    if cap is None:
        cap = 18 * m
    E = type_A_values(d, k, cap) | type_BC_values(d, k, cap)
    M = multi_names(m, pmax)
    pool = E | set(M.keys())
    vals = sorted(v for v in pool if 0 < v <= cap)
    return vals, M, E


def far_field_inventory(pmax_level=14):
    """(coef, const, name) inventory, deduped, lex-sorted."""
    inv = []
    for P in range(1, pmax_level + 1):
        for i in range(P):
            inv.append((2 * P, -2 * P * (P - 1) + 2 * P * i, f"T{P}[{i}]"))
        if P % 3 == 0:
            s = P // 3
            for j in range(s):
                if j % 3 == 0:
                    continue  # slice-P dup (j = 3(P-1-i))
                inv.append((2 * P, -2 * s * j, f"T3m[{s},{j}]"))
        if P == 4:
            inv.append((8, 2, "A(8m+2)"))
        for p in range(1, P):
            q = P - 1 - p
            if q <= p or absorbed(p, q):
                continue
            inv.append((2 * P, -2 * (p + 1) * (q + 1), f"F({p},{q})"))
        if P == 5:
            inv.append((10, 4, "GC_m"))
    # dedupe identical (coef, const) with distinct names (should not happen)
    seen = {}
    out = []
    for c, d, n in inv:
        if (c, d) in seen:
            raise AssertionError(f"dup inventory entry {(c, d)}: {n} vs {seen[(c, d)]}")
        seen[(c, d)] = n
        out.append((c, d, n))
    out.sort()
    return out


def main():
    print("== V0: Theorem M cross-check at (2m, m), m=7..30, cap=16m")
    v0_bad = 0
    for m in range(7, 31):
        d, k = 2 * m, m
        capv = 16 * m
        par = type_A_values(d, k, capv) | type_BC_values(d, k, capv)
        tm = set(t for t in (T_set(m) | T_set(3 * m)) if 0 < t <= capv) | type_A_values(d, k, capv)
        if par != tm:
            v0_bad += 1
            print(f"  FAIL m={m}: only-par={sorted(par-tm)[:5]} only-TM={sorted(tm-par)[:5]}")
    print(f"  V0 {'PASS: parametric E-hat == T(m) U T(3m) U A (24 registers)' if v0_bad == 0 else 'FAIL'}")

    print("== C1: mu15..mu25 closed form (claim: m>=33)")
    def expect25(m):
        return [10*m-30, 10*m-20, 10*m-16, 10*m-10, 10*m,
                10*m+4, 12*m-60, 12*m-48, 12*m-36, 12*m-24, 12*m-20]
    bad = 0
    for m in range(33, 121):
        vals, M, E = model_values(m)
        if vals[13:24] != expect25(m):
            bad += 1
            if bad <= 3:
                print(f"  FAIL m={m}: {vals[13:24]} != {expect25(m)}")
    print(f"  C1 {'PASS: mu15..mu25 closed form for ALL m in [33,120]' if bad == 0 else 'FAIL'}")
    print("  exception table m=7..32 (mu15..mu25, multi-intruder tags):")
    for m in range(7, 33):
        vals, M, E = model_values(m)
        row = vals[13:24]
        tags = []
        for v in row:
            if v in M and v not in E:
                tags.append(f"{v}={M[v][0]}")
        print(f"    m={m}: {row}  intruders: {tags}")

    print("== C2: far-field lex law")
    inv = far_field_inventory(14)
    K = 45
    # explicit M*(K): max over pairs (i in first K, j any later or within)
    # of flip threshold; for i<j lex we need c_i m + d_i < c_j m + d_j.
    mstar = 0
    binding = None
    first = inv[:K]
    rest = inv[K:]
    for i, (c1, d1, n1) in enumerate(first):
        for (c2, d2, n2) in first[i+1:] + rest:
            if c1 == c2:
                continue
            if c1 < c2:
                if d1 > d2:
                    t = (d1 - d2) / (c2 - c1)
                    if t > mstar:
                        mstar, binding = t, (n1, n2)
            else:  # c1 > c2: value_i > value_j for large m — must not happen
                if d1 < d2:
                    t = (d2 - d1) / (c1 - c2)
                    if t > mstar:
                        mstar, binding = t, (n1, n2)
    import math
    mstar = math.ceil(mstar) if mstar > 0 else 0
    print(f"  far-field first-{K} lex list:")
    for i, (c, d, name) in enumerate(inv[:K]):
        print(f"    mu{i+2}: {c}m{d:+d}  [{name}]")
    print(f"  explicit threshold M*({K}) = {mstar} (binding pair: {binding})")
    bad = 0
    for m in range(max(mstar, 7), 121):
        vals, M, E = model_values(m)
        ff = [c * m + d for c, d, _ in inv[:K]]
        if vals[:K] != ff:
            bad += 1
            if bad <= 3:
                print(f"  FAIL m={m}: model={vals[:K]} farfield={ff}")
    print(f"  C2 {'PASS: model == far-field lex list for ALL m in [%d,120]' % max(mstar,7) if bad == 0 else f'FAIL ({bad})'}")

    print("== C3: mu-index of non-absorbed F(p,q)/GC (far field, m>=M*)")
    # analytic: cumulative counts per level
    levels = {}
    for c, d, n in inv:
        P = c // 2
        levels.setdefault(P, []).append((c, d, n))
    cum = 0
    cum_before = {}
    for P in sorted(levels):
        cum_before[P] = cum
        cum += len(levels[P])
    names_idx = {}
    for P in sorted(levels):
        for r, (c, d, n) in enumerate(levels[P]):
            names_idx[n] = cum_before[P] + r + 2  # mu-index (vals 0-based +2)
    # numeric verification at m=100
    m = 100
    vals, M, E = model_values(m)
    bad = 0
    for n, idx in sorted(names_idx.items(), key=lambda t: t[1]):
        if not (n.startswith("F(") or n == "GC_m"):
            continue
        if idx > 46:
            continue  # C3 restricted to mu_2..mu_46 (far-field law window);
            # beyond it, A-values (>= 8d) and cap effects break the pure
            # F/GC comparison (observed: F(3,5) onward MISMATCH / None).
        if n == "GC_m":
            v = 10 * m + 4
        else:
            p, q = map(int, n[2:-1].split(","))
            v = fpq_left(m, p, q)
        if v > 18 * m:
            continue  # above model cap
        actual = vals.index(v) + 2 if v in vals else None
        ok = actual == idx
        if P_of := (2 * (p + q + 1) if n != "GC_m" else 10):
            pass
        print(f"  {n}: far-field mu-index = {idx}  (m=100 actual: {actual}) {'OK' if ok else 'MISMATCH'}")
        if not ok:
            bad += 1
    print(f"  C3 {'PASS' if bad == 0 else 'FAIL'}")

    print("== C5: consistency with K2278 / K2279")
    bad = 0
    for m in range(22, 121):
        vals, M, E = model_values(m)
        want = [8*m-24, 8*m-16, 8*m-12, 8*m-8, 8*m, 8*m+2, 10*m-40]
        if vals[6:13] != want:
            bad += 1
            print(f"  FAIL m={m}: {vals[6:13]} != {want}")
    print(f"  mu8..mu14 == K2278 closed form, m in [22,120]: {'PASS' if bad == 0 else 'FAIL'}")
    bad = 0
    for m in range(13, 121):
        vals, M, E = model_values(m)
        if vals[7] != 8 * m - 16:
            bad += 1
    print(f"  mu9 == 8m-16 (K2279 P6), m in [13,120]: {'PASS' if bad == 0 else 'FAIL'}")

    print("ALL MODEL CHECKS DONE")


if __name__ == "__main__":
    main()
