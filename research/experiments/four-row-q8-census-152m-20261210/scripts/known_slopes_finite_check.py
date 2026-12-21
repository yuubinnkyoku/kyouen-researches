#!/usr/bin/env python3
"""known_slopes_finite_check.py — EXACT finite check: no member of any KNOWN
Pell slope family has a valid chord template with max chord in
(152,000,000, 5,766,072,157], i.e. between the census bound B = 1.52e8 and
the 9/1 generation-6 threshold m6 = 5,766,072,158.

Method (exact, pure ints): for slope A/B with g = gcd(A,3), P = A^2-B^2,
Q = (A^2-9B^2)/g^2, every family member is a solution of Q M^2 - P L^2 = 8
(K0317 foliation, proved). Setting x = Q M gives x^2 - D L^2 = 8Q with
D = P Q. For a template with max chord d = A L + (3B/g) M <= d_max we need
L <= d_max / A. So scanning L = 1..floor(d_max/A) and testing whether
D L^2 + 8Q is a perfect square is COMPLETE for the slope below d_max.

The 9/1 slope (g=3) collapses to the standard Pell equation M^2-10L^2=1
whose positive solutions are exactly the powers of 19+6sqrt(10) (classical),
so no scan is needed: the next member after generation 5 (f9) is
generation 6 at m6 = 5,766,072,158 (verified by gen6_91_verify.py). We still
scan it up to the census bound as a cross-validation of the method.

Cross-validation: scanning each slope up to d_max = 152,000,000 must
rediscover EXACTLY the census members (47/6 -> f5, 53/12 -> f6,
181273/40152 -> f8, 9/1 -> f2,f3,f4,f7,f9).
"""
import sys
from math import isqrt

D_MAX = 5_766_072_156  # window edge: max chord <= m6 - 2 (gen 6 has d = m6 - 1)
CENSUS_B = 152_000_000

SLOPES = {
    # name: (A, B, g, P, Q, [known census tuples for cross-validation])
    '9/1': (9, 1, 3, 80, 8,
            [(35, 51, 63, 73), (1331, 1935, 2391, 2773),
             (50543, 73479, 90795, 105301),
             (1919303, 2790267, 3447819, 3998665),
             (72882971, 105956667, 130926327, 151843969)]),
    '47/6': (47, 6, 1, 2173, 1885,
             [(445465, 715719, 908883, 1067653)]),
    '53/12': (53, 12, 1, 2665, 1513,
              [(98119, 1096275, 1547259, 1893727)]),
    '181273/40152': (181273, 40152, 1, 31247717425, 18350252593,
                     [(5371183, 43796547, 61704339, 75476575)]),
}


def scan_slope(name, A, B, g, P, Q, known, d_max, label):
    D = P * Q
    C = 8 * Q
    Lmax = d_max // A
    found = []
    beyond = []
    for L in range(1, Lmax + 1):
        s = D * L * L + C
        r = isqrt(s)
        if r * r != s:
            continue
        if r % Q != 0:
            continue
        M = r // Q
        if Q * M * M - P * L * L != 8:
            continue
        a = A * L - (3 * B // g) * M
        b = (A // g) * M - B * L
        c = (A // g) * M + B * L
        d = A * L + (3 * B // g) * M
        if d > d_max:
            # solution exists with L <= d_max//A but exceeds the chord bound;
            # record as beyond-window (expected: 9/1 generation 6)
            beyond.append((a, b, c, d, d + 1))
            continue
        if not (0 < a < b < c < d):
            continue
        if any(x % 2 == 0 for x in (a, b, c, d)):
            continue
        if a * a - 2 * b * b + c * c != -8 or b * b - 2 * c * c + d * d != -8:
            continue
        found.append((a, b, c, d, d + 1))
    print(f"[{label}] slope {name}: scanned L=1..{Lmax}, "
          f"valid templates: {len(found)}", flush=True)
    for (a, b, c, d, m) in found:
        print(f"    (a,b,c,d) = ({a},{b},{c},{d})  m = {m}", flush=True)
    for (a, b, c, d, m) in beyond:
        print(f"    beyond-window (L<=Lmax but d>d_max): "
              f"({a},{b},{c},{d})  m = {m}", flush=True)
    return found


def main():
    ok = True
    for name, (A, B, g, P, Q, known) in SLOPES.items():
        # cross-validation up to the census bound
        lo = scan_slope(name, A, B, g, P, Q, known, CENSUS_B, "census-B")
        got = sorted((a, b, c, d) for (a, b, c, d, m) in lo)
        if got != sorted(known):
            print(f"    CROSS-VALIDATION FAIL: got {got}")
            ok = False
        else:
            print(f"    cross-validation vs census: OK ({len(known)} template(s))", flush=True)
    print()
    # the real check: up to m6 - 1
    for name, (A, B, g, P, Q, known) in SLOPES.items():
        hi = scan_slope(name, A, B, g, P, Q, known, D_MAX, "window")
        new = [(t, m) for (t, m) in (( (a,b,c,d), mm) for (a,b,c,d,mm) in hi)
               if list(t) not in [list(k) for k in known]]
        if name == '9/1':
            # generation 6 has m = m6 = D_MAX + 1, excluded by the scan bound;
            # anything found below must be gens 1-5 only
            if len(hi) != 5:
                print(f"    UNEXPECTED 9/1 members below m6: {hi}")
                ok = False
            else:
                print("    9/1: exactly generations 1-5 below m6 (theorem-consistent)")
        else:
            if new:
                print(f"    NEW MEMBER(S) in the window: {new}")
                ok = False
            else:
                print(f"    {name}: NO new member with max chord <= {D_MAX}", flush=True)
    print()
    print("ALL KNOWN-SLOPE FINITE CHECKS " + ("PASS" if ok else "FAIL"), flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
