#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cross-check vs K2259 (0845z 5th push, 37a258bf): closed-form equivalence.

This session derived its own mu5 closed form (delta-piecewise, from
independent depth-4 capped BFS data d=2..30) BEFORE reading K2259.
K2259's published form, transcribed VERBATIM:
  k=0: 8d+4 / m=1: 14(d=2), 8d-4(d>=3) / m=2: 14(d=3), 20(d=4), 4d+8(d>=5)
  m=3: 16(d=4), 4d+2(d>=5) / k=d: 20(d=2), 18(d=3), 4d+2(d>=4)
  general 4<=m<=d-1: mu5 = min{ v in {4m, 4d-2m, fam(m)} : v > mu4 },
    fam(m) = 24 (m=4,5) / 30 (m=6) / 6m-12 (m>=7),
    plus candidate 4d when m=d-1 (right-extension family; explains the
    (d=5,m=4)->20 exception); mu4 per K2258.

X-F: K2259 formula == this session's mu5_cf (delta-piecewise), d=2..200.
     The delta-piecewise form needs no mu4 input and no candidate filtering.
"""
from mu5_closed import mu5_cf

def k2259_cf(d, k):
    m = min(k, 2 * d - k)
    if m == 0:
        return 8 * d + 4
    if m == 1:
        return 14 if d == 2 else 8 * d - 4
    if m == 2:
        if d == 2:   # m = d
            return 20
        if d == 3:
            return 14
        if d == 4:
            return 20
        return 4 * d + 8
    if m == 3:
        if d == 3:   # m = d
            return 18
        if d == 4:
            return 16
        return 4 * d + 2
    if m == d:
        return {2: 20, 3: 18}.get(d, 4 * d + 2)
    # general branch 4 <= m <= d-1
    mu4 = 4 * m - 4 if 3 * m > 2 * d + 2 else (4 * d - 2 * m if 3 * m == 2 * d + 1 else 4 * m)
    fam = 24 if m in (4, 5) else (30 if m == 6 else 6 * m - 12)
    cands = [4 * m, 4 * d - 2 * m, fam]
    if m == d - 1:
        cands.append(4 * d)
    above = [v for v in cands if v > mu4]
    return min(above)

def main():
    fails = 0
    n = 0
    for d in range(2, 201):
        for k in range(0, 2 * d):
            a = k2259_cf(d, k)
            b = mu5_cf(d, k)
            n += 1
            if a != b:
                fails += 1
                if fails <= 10:
                    print(f"X-F FAIL d={d} k={k} m={min(k,2*d-k)}: K2259={a} mine={b}")
    print(f"X-F (K2259 closed form == delta-piecewise mu5_cf, d=2..200, "
          f"{n} residues): fails={fails}")
    print("ALL PASS" if fails == 0 else "FAIL")

if __name__ == "__main__":
    main()
