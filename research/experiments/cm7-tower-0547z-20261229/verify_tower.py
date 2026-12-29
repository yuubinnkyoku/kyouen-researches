#!/usr/bin/env python3
"""verify_tower.py - cross-check the unified tower structure (tower.py)
against the four proved complete maps U/V/W/X (j=13..16), cell-level,
pure map-vs-map (no engine). Window: n in [1,22], w in [-4,70], y in [0,60]."""
from tower import tower_pred
from Umap import U_pred
from Vmap import V_pred
from Wmap import W_pred
from Xmap import X_pred

MAPS = {13: U_pred, 14: V_pred, 15: W_pred, 16: X_pred}

for j, pred in MAPS.items():
    bad = 0
    cells = 0
    first = []
    for n in range(1, 23):
        for w in range(-4, 71):
            for y in range(0, 61):
                R = y + w
                if R < 0:
                    continue
                cells += 1
                tv = tower_pred(w, n, y, j)
                mv = pred(w, n, y)
                if tv != mv:
                    bad += 1
                    if len(first) < 8:
                        first.append((n, w, y, mv, tv))
    print(f"j={j}: cells={cells} BAD={bad}")
    for f in first:
        print("   BAD", f)
