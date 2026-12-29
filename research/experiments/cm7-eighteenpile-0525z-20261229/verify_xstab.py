#!/usr/bin/env python3
"""Stabilization + staircase engine checks for the X (eighteen-pile) form.
(1) stabilization: w >= n+34 -> X = [n even] (tower boundary n+2j+2 at j=16),
(2) staircase rows: w = n+19..n+33 match X_pred exactly.
Memory-bounded: engine cache cleared per n."""
from engine import H
from Xmap import X_pred

# (1) stabilization
bad = 0
cells = 0
for n in range(1, 23):
    c = 1 - n % 2
    for w in range(n + 34, n + 49):
        for y in range(0, 41):
            cells += 1
            if H(y + w, (n,) + (1,) * 17, y) != c:
                bad += 1
                if bad <= 10:
                    print("STAB BAD", n, w, y)
    H.cache_clear()
print(f"(1) stabilization w>=n+34: {cells} cells (n<=22, w<=n+48, y<=40), BAD={bad}")

# (2) staircase rows
bad2 = 0
cells2 = 0
for n in range(18, 23):
    for w in range(n + 19, n + 34):
        for y in range(0, 41):
            cells2 += 1
            if H(y + w, (n,) + (1,) * 17, y) != X_pred(w, n, y):
                bad2 += 1
                if bad2 <= 10:
                    print("STAIR BAD", n, w, y, H(y + w, (n,) + (1,) * 17, y),
                          X_pred(w, n, y))
    H.cache_clear()
print(f"(2) staircase law n=18..22, w=n+19..n+33, y<=40: {cells2} cells, BAD={bad2}")
