#!/usr/bin/env python3
"""verify_dr4_engine.py - DIRECT ENGINE check of the K3764 R4 tower d-law
beyond the published s<=26 census: towers X=(n,1^{j+1}) at the NEW steps
j=20..25 (n<=10) and j=20,21 (n<=16), i.e. s up to 38.

d_engine(n,j): rows c=1,2,... ; row c is all-sigma iff
H(y+B(X)-c, X, y) == sigma for ALL y in [0, 2s+1] (K3759 proved window:
a row that is not all-sigma shows a non-sigma value within y <= 2s+1).
B(X) = n+2j+2, sigma = (n+j+1) mod 2. First non-all-sigma row at
c = d+1 determines d exactly (cmax = d_formula+2 per tower, so every
job resolves: the caps here are <= 17).

R4: d(n,1^J) = min(2*(J - floor(n/2))^+, 4*floor(n/4)+1), J = j+1.
"""
import sys
from engine import H


def d_formula(n, J):
    return min(2 * max(0, J - n // 2), 4 * (n // 4) + 1)


def run(n, j, cmax):
    X = (n,) + (1,) * (j + 1)
    s = n + j + 1
    sig = s % 2
    B = n + 2 * j + 2
    yhi = 2 * s + 1
    d = 0
    for c in range(1, cmax + 1):
        alls = True
        for y in range(0, yhi + 1):
            if H(y + B - c, X, y) != sig:
                alls = False
                break
        if alls:
            d = c
        else:
            return d, c
    return d, None  # unresolved beyond cmax


if __name__ == "__main__":
    jobs = []
    for j in range(20, 26):
        for n in range(1, 11):
            jobs.append((n, j))
    for j in (20, 21):
        for n in range(11, 17):
            jobs.append((n, j))
    bad = 0
    unresolved = 0
    for (n, j) in jobs:
        J = j + 1
        df = d_formula(n, J)
        cmax = df + 2  # always resolves: first non-all-sigma row is df+1
        d, first_bad_row = run(n, j, cmax)
        if first_bad_row is None:
            unresolved += 1
            ok = False
        else:
            ok = (d == df) and (first_bad_row == df + 1)
        if not ok:
            bad += 1
        print(f"n={n:2d} j={j:2d} (s={n+j+1:2d}): d_engine={d} "
              f"(first non-all-sigma row c={first_bad_row}) "
              f"d_formula={df} {'OK' if ok else '*** MISMATCH ***'}",
              flush=True)
        H.cache_clear()
    print(f"RESULT: {len(jobs)} towers checked, mismatches={bad}, "
          f"unresolved={unresolved}")
