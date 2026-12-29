#!/usr/bin/env python3
"""verify_rmap.py - direct anchor check of Rmap.R_pred vs raw engine.
Window: n in [1,22], w in [-8,64], y in [0,60]. Reports BAD cells."""
from engine import H
from Rmap import R_pred

NHI, WLO, WHI, YHI = 22, -8, 64, 60
bad = 0
cells = 0
first_bad = []
for n in range(1, NHI + 1):
    for w in range(WLO, WHI + 1):
        for y in range(0, YHI + 1):
            R = y + w
            if R < 0:
                continue
            cells += 1
            got = R_pred(w, n, y)
            exp = H(R, (n,) + (1,) * 11, y)
            if got != exp:
                bad += 1
                if len(first_bad) < 20:
                    first_bad.append((n, w, y, exp, got))
print(f"verify_rmap: cells={cells} BAD={bad}")
for b in first_bad:
    print("BAD", b)
