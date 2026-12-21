#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Independent second-system cross-check against K2258 (0845z 4th push, 44bdde4e).

K2258's published mu4 closed form, transcribed VERBATIM from the K item
(this session derived its own closed form independently BEFORE reading
K2258; the two were then compared here):
  mu4 - mu1 =
    k=0: 8d
    m=1: 12 (d=2) / 8d-8 (d>=3)
    m=2: 16 (d=2, k=d) / 12 (d=3) / 4d+2 (d>=4)
    m=3: 4d+2 (d=3, k=d) / 12 (d=4) / 4d-6 (d>=5)
    k=d (d>=4): 4d
    4<=m<=d-1: 4m if 3m<=2d or 3m=2d+2; 4d-2m if 3m=2d+1; 4m-4 if 3m>2d+2

X-A: K2258 formula == this session's generator (mu4_closed.mu4_cf), d=2..200.
X-B: K2258 formula == this session's simplified piecewise, d=2..200.
X-C: mu3 from this session's value list == min(P1_2, R) of the ORIGINALLY
     published (pre-erratum) 0845z formula, d=2..60 — independent
     confirmation of K2257's masking theorem (the erratum's masked regions
     never changed R / mu3).
"""
from mu4_closed import mu4_cf, p1_vals, w2_vals
from mu4_final_check import simplified
from mu3_final_check import p1_2, r_formula

def k2258_formula(d, k):
    m = min(k, 2 * d - k)
    if m == 0:
        return 8 * d
    if m == 1:
        return 12 if d == 2 else 8 * d - 8
    if m == 2:
        if d == 2:
            return 16
        if d == 3:
            return 12
        return 4 * d + 2
    if m == 3:
        if d == 3:
            return 4 * d + 2
        if d == 4:
            return 12
        return 4 * d - 6
    if m == d:
        return 4 * d
    # 4 <= m <= d-1
    if 3 * m <= 2 * d or 3 * m == 2 * d + 2:
        return 4 * m
    if 3 * m == 2 * d + 1:
        return 4 * d - 2 * m
    return 4 * m - 4

def main():
    fails = 0
    n = 0
    for d in range(2, 201):
        for r in range(0, 2 * d):
            k = (d - r) % (2 * d)
            a = k2258_formula(d, k)
            b, _ = mu4_cf(d, k)
            c = simplified(d, k)
            n += 1
            if not (a == b == c):
                fails += 1
                if fails <= 10:
                    print(f"X FAIL d={d} k={k}: K2258={a} gen={b} simp={c}")
    print(f"X-A+B (K2258 formula == generator == simplified, d=2..200, "
          f"{n} cases): fails={fails}")
    f1 = fails
    # X-C: mu3 vs original (pre-erratum) published formula
    fails = 0
    n = 0
    for d in range(2, 61):
        for r in range(0, 2 * d):
            k = (d - r) % (2 * d)
            vals = sorted(set([0] + p1_vals(d, k) + list(w2_vals(d, k))))
            gap3 = vals[2]
            old = min(v for v in [p1_2(d, k), r_formula(d, k)] if v is not None)
            n += 1
            if gap3 != old:
                fails += 1
                if fails <= 10:
                    print(f"X-C FAIL d={d} k={k}: list={gap3} old={old}")
    print(f"X-C (mu3 value-list == pre-erratum published formula, d=2..60, "
          f"{n} cases): fails={fails}")
    f2 = fails
    total = f1 + f2
    print(f"TOTAL fails={total} {'ALL PASS' if total == 0 else 'FAIL'}")

if __name__ == "__main__":
    main()
