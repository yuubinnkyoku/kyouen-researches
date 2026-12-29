#!/usr/bin/env python3
"""verify_xmap.py - direct anchor check of Xmap.X_pred vs raw engine.
Window: n in [1,22], w in [-8,74], y in [0,60]. Reports BAD cells.
Memory-bounded: engine cache cleared after each n (18-pile trees are large)."""
from engine import H
from Xmap import X_pred

NHI, WLO, WHI, YHI = 22, -8, 74, 60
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
            got = X_pred(w, n, y)
            exp = H(R, (n,) + (1,) * 17, y)
            if got != exp:
                bad += 1
                if len(first_bad) < 20:
                    first_bad.append((n, w, y, exp, got))
    H.cache_clear()
    print(f"n={n} cells={cells} bad={bad}", flush=True)
print(f"verify_xmap: cells={cells} BAD={bad}")
for b in first_bad:
    print("BAD", b)
