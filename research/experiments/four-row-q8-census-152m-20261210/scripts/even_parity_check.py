#!/usr/bin/env python3
"""even_parity_check.py — EXACT check that the three g=1 known slopes
(47/6, 53/12, 181273/40152) produce NO even-parity chord tuple with
max chord <= 5,766,072,156 (the pre-gen-6 window).

Why this matters: the census counts ALL chord tuples satisfying c1/c2
(odd and even parity alike); none of even parity exists below 1.52e8.
For a g=1 slope, the tuple (a,b,c,d) = (AL-3BM, AM-BL, AM+BL, AL+3BM) is
all-even iff L and M are both even, and then (L/2, M/2) solves the halved
family equation Q*M'^2 - P*L'^2 = 2. Conversely any solution of the =2
equation doubles to an even tuple of the =8 family. So even-parity
templates of these slopes below d_max exist iff the =2 equation has a
solution with (halved) chord bound. Scan L' = 1..floor(d_max/(2A)) and
test whether D*L'^2 + 2Q is a perfect square x^2 with x = Q*M'.

The 9/1 slope (g=3) needs no scan: M^2-10L^2=1 forces M odd and L even
(mod 2 and mod 4), so a = 9L-M, b = 3M-L are always odd — its tuples are
odd by a parity theorem, generation-independent.

Cross-validation: the same scan below the census bound must find nothing
there either (the census saw no even templates below 1.52e8).
"""
import sys
from math import isqrt

D_MAX = 5_766_072_156
CENSUS_B = 152_000_000

SLOPES = {
    '47/6': (47, 6, 2173, 1885),
    '53/12': (53, 12, 2665, 1513),
    '181273/40152': (181273, 40152, 31247717425, 18350252593),
}


def scan_even(name, A, B, P, Q, d_max, label):
    """All solutions of Q M'^2 - P L'^2 = 2 with doubled tuple chord
    d = 2*A*L' + 6*B*M' <= d_max. Completeness: d >= 2*A*L' forces
    L' <= d_max/(2A)."""
    D = P * Q
    C = 2 * Q
    Lmax = d_max // (2 * A)
    found = []
    for L in range(1, Lmax + 1):
        s = D * L * L + C
        r = isqrt(s)
        if r * r != s:
            continue
        if r % Q != 0:
            continue
        M = r // Q
        if Q * M * M - P * L * L != 2:
            continue
        a = A * L - 3 * B * M
        b = A * M - B * L
        c = A * M + B * L
        d = A * L + 3 * B * M
        dd = 2 * d  # doubled tuple max chord
        if dd > d_max:
            continue
        found.append((2 * a, 2 * b, 2 * c, 2 * d, dd + 1))
    print(f"[{label}] slope {name}: scanned L'=1..{Lmax}, even solutions: "
          f"{len(found)}", flush=True)
    for t in found:
        print(f"    even tuple {t}", flush=True)
    return found


def main():
    ok = True
    for name, (A, B, P, Q) in SLOPES.items():
        lo = scan_even(name, A, B, P, Q, CENSUS_B, "census-B")
        if lo:
            print(f"    UNEXPECTED even template below census bound: {lo}")
            ok = False
        else:
            print(f"    census-B: no even template (consistent with census)",
                  flush=True)
    print()
    for name, (A, B, P, Q) in SLOPES.items():
        hi = scan_even(name, A, B, P, Q, D_MAX, "window")
        if hi:
            print(f"    EVEN TEMPLATE(S) in the window: {hi}")
            ok = False
        else:
            print(f"    {name}: NO even-parity template with max chord "
                  f"<= {D_MAX}", flush=True)
    print()
    print("9/1 (g=3): tuples are odd by parity theorem "
          "(M odd, L even forced by M^2-10L^2=1); no scan needed.")
    print("ALL EVEN-PARITY CHECKS " + ("PASS" if ok else "FAIL"), flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
