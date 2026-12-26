#!/usr/bin/env python3
"""Probe whether canonical E16 defect point sets are lines / plane pieces etc."""
import json
from pathlib import Path
from collections import Counter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
raw = (ROOT / "research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt").read_text().splitlines()
pts = [tuple(map(int, raw[1 + i].split())) for i in range(400)]
lines = [tuple(map(int, raw[401 + i].split())) for i in range(400)]
y0 = sorted(map(int, raw[801].split()))
free = json.loads((HERE / "free_to_orig.json").read_text())["free_to_orig"]
L = [14, 85, 140, 188, 236, 284, 332, 380]
H = [16, 86, 143, 200, 208, 265, 322, 372]
lineset = {tuple(sorted(x)) for x in lines}
print("L is line:", tuple(sorted(L)) in lineset, "H is line:", tuple(sorted(H)) in lineset)
# collinear subsets within L/H: any 3 collinear? In W(3,7) isotropic line has8 points; check pairs
def line_of(p, q):
    for li, ln in enumerate(lines):
        if p in ln and q in ln:
            return li
    return None
for name, ptset in [("L", L), ("H", H), ("L+H", L + H)]:
    cnt = Counter()
    for i in range(len(ptset)):
        for j in range(i + 1, len(ptset)):
            cnt[line_of(ptset[i], ptset[j])] += 1
    print(name, "pair lines:", cnt.most_common(10))
# Which lines contain >=2 points of L etc
for name, ptset in [("L", L), ("H", H)]:
    for li, ln in enumerate(lines):
        inter = [p for p in ln if p in ptset]
        if len(inter) >= 2:
            print(f"{name} line {li} contains {len(inter)} pts: {inter}")
# coordinates of L/H
print("coords L:", [pts[p] for p in L])
print("coords H:", [pts[p] for p in H])
# Check L and H relation to Y0 lines through them; maybe L points = complement of a plane spread?
for name, ptset in [("L", L), ("H", H)]:
    ps = set(ptset)
    print(name, "Y0 lines with >=2 pts:")
    for li in y0:
        inter = [p for p in lines[li] if p in ps]
        if len(inter) >= 2:
            print("  y0line", li, inter)
    print(name, "free lines with >=2 pts:")
    for x in free:
        ln = lines[x]
        inter = [p for p in ln if p in ps]
        if len(inter) >= 2:
            print("  free", x, inter)
# point index patterns: differences mod 7?
print("L mod7:", [p % 7 for p in L], "H mod7:", [p % 7 for p in H])
print("L diffs:", [L[i + 1] - L[i] for i in range(len(L) - 1)])
print("H diffs:", [H[i + 1] - H[i] for i in range(len(H) - 1)])
# Compare with overlap-2 D set: union of skew lines 103,117
D = sorted(set(lines[103]) | set(lines[117]))
print("D lines103,117:", D)
print("D == L+H?", D == sorted(L + H))
print("L subset D?", set(L) <= set(D), "H subset D?", set(H) <= set(D))
# What are points 14,16 etc in frame order? print coordinate rows around
for p in [14, 16, 85, 86, 140, 143, 188, 200, 208, 236, 265, 284, 322, 332, 372, 380]:
    print("p", p, pts[p])
