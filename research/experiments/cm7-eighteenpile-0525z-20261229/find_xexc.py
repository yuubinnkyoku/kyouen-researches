#!/usr/bin/env python3
"""find_xexc.py - cell-level comparison of the eighteen-pile family vs the
predicted generic j=16 map. Exceptions = rows with >=1 differing cell.

Generic (j=16, j even; mirrors the proved j=14 map V (K3750) with j=16
parameters from the tower meta-formulas):
  c = [n even], B = n+17+c,
(A) w<=0 or w in BAND={2,3,4} u ({6..35}\\{1 mod 4}): SAT(B)
(B) w in {1,5,9,13,17,21,25,29,33} (w=1+4i, i=0..8):
    n even -> C(1); n odd -> Ones(n+17-4i, 0) (k<0 -> C(0))
(E) n even (Zeros type, ODD w), w>=37 odd:
    37<=w<=n+17 -> Zeros(n-18,1); w=n+19+2s (s=0..7) -> Zeros(n-20-2s,1);
    else C(1)
(F) n odd (Ones type, EVEN w), w>=36 even:
    36<=w<=n+17 -> Ones(n-18,0); w=n+19+2s (s=0..7) -> Ones(n-20-2s,0);
    else C(0)
Plateau k = n-2*ceil((j+1)/2) = n-18, range up to n+2*floor(j/2)+1 = n+17;
8 stairs (floor((j+1)/2)=8) at w=n+19+2s, k=n-20-2s;
stabilization w>=n+2j+2=n+34 -> c.
Memory-bounded: engine cache cleared per n.
"""
from engine import H

NHI, WLO, WHI, YHI = 23, -4, 72, 100
J = 16
BAND = {2, 3, 4} | {x for x in range(6, 2 * J + 4) if x % 4 != 1}
SPECIAL = {1, 5, 9, 13, 17, 21, 25, 29, 33}


def zrow(k, y):
    if k < 0:
        return 1
    if y < k:
        return 0
    if y == k:
        return 2
    return 1


def orow(k, y):
    if k < 0:
        return 0
    if y < k:
        return 1
    if y == k:
        return 2
    return 0


def generic_val(w, n, y):
    c = 1 - n % 2  # [n even] = stable value at j=16 (j even)
    B = n + J + 1 + c
    R = y + w
    if w <= 0 or w in BAND:
        return 2 * (R % 2) if R < B else c
    if w in SPECIAL:
        if n % 2 == 0:
            return 1
        k = n + J + 1 - 4 * ((w - 1) // 4)
        return orow(k, y)
    if n % 2 == 0:
        # (E) Zeros type, odd w
        if w >= 2 * J + 5 and w % 2 == 1:
            if w <= n + 17:
                k = n - 18
            else:
                k = None
                for s in range(8):
                    if w == n + 19 + 2 * s:
                        k = n - 20 - 2 * s
                if k is None:
                    return 1
            return zrow(k, y)
        return 1
    else:
        # (F) Ones type, even w
        if w >= 2 * J + 4 and w % 2 == 0:
            if w <= n + 17:
                k = n - 18
            else:
                k = None
                for s in range(8):
                    if w == n + 19 + 2 * s:
                        k = n - 20 - 2 * s
                if k is None:
                    return 0
            return orow(k, y)
        return 0


def main():
    exceptions = []
    for n in range(1, NHI + 1):
        for w in range(WLO, WHI + 1):
            bad = []
            for y in range(0, YHI + 1):
                R = y + w
                if R < 0:
                    continue
                exp = H(R, (n,) + (1,) * 17, y)
                got = generic_val(w, n, y)
                if exp != got:
                    bad.append((y, exp, got))
            if bad:
                exceptions.append((n, w, len(bad), bad[:3]))
        H.cache_clear()
        print(f"n={n} done, exceptions so far {len(exceptions)}", flush=True)
    print(f"exception rows vs predicted generic j={J}: {len(exceptions)}")
    for e in exceptions:
        print(e)


if __name__ == "__main__":
    main()
