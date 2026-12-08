#!/usr/bin/env python3
"""Independent re-verification (Python, fresh implementation) of the 7x7 k=8
structural census published from census_n7k8_structure.js.

Checks:
  V1: all grid lines with >=3 points (count + triple count) via a different
      enumeration strategy (sorted triple scan over combinations).
  V2: stabilizer census over the 3,722 published orbit representatives
      (D4 realized as explicit coordinate maps, sets as frozensets).
  V3: center membership census.
  V4: collinear-triple histogram and the zero-collinearity orbit list.
  V5: K1226's published zero-collinearity witness is D4-equivalent to one of
      the zero-collinearity orbit representatives.
"""
import itertools, json, sys
from math import gcd

N = 7
pts = [(x, y) for y in range(N) for x in range(N)]

def line_of(a, b):
    (x1, y1), (x2, y2) = a, b
    dx, dy = x2 - x1, y2 - y1
    g = gcd(abs(dx), abs(dy))
    dx, dy = dx // g, dy // g
    # canonical: walk to the minimal point on the line within the grid
    x, y = x1, y1
    while (x - dx) >= 0 and (x - dx) < N and (y - dy) >= 0 and (y - dy) < N:
        x, y = x - dx, y - dy
    out = []
    while 0 <= x < N and 0 <= y < N:
        out.append((x, y))
        x, y = x + dx, y + dy
    return tuple(out)

# V1: lines with >=3 points by scanning all pairs, keeping maximal lines
lines = set()
for a, b in itertools.combinations(pts, 2):
    L = line_of(a, b)
    if len(L) >= 3:
        lines.add(L)
lines = sorted(lines)
ntrip = sum(len(L) * (len(L) - 1) * (len(L) - 2) // 6 for L in lines)
print(f"V1 lines_ge3={len(lines)} (expect 108) triples={ntrip} (expect 824)")
assert len(lines) == 108 and ntrip == 824

triples = [t for L in lines for t in itertools.combinations(L, 3)]
tsets = [frozenset(t) for t in triples]

# V2: D4 as coordinate maps
def d4_maps():
    f = {
        'id':      lambda x, y: (x, y),
        'rot90':   lambda x, y: (y, N - 1 - x),
        'rot180':  lambda x, y: (N - 1 - x, N - 1 - y),
        'rot270':  lambda x, y: (N - 1 - y, x),
        'reflH':   lambda x, y: (N - 1 - x, y),
        'reflV':   lambda x, y: (x, N - 1 - y),
        'diag':    lambda x, y: (y, x),
        'antidiag':lambda x, y: (N - 1 - y, N - 1 - x),
    }
    return f
F = d4_maps()

def to_xy(w):
    return [(p % N, p // N) for p in w]

def apply_map(sxy, name):
    return frozenset(F[name](x, y) for (x, y) in sxy)

data = json.load(open(sys.argv[1]))
W = data['witnesses']
assert len(W) == data['orbits'] == 3722

stab = {}
zero_orbits = []
center = 0
hist = {}
for w in W:
    s = frozenset(to_xy(w))
    names = sorted(n for n in F if apply_map(s, n) == s)
    stab['+'.join(names)] = stab.get('+'.join(names), 0) + 1
    if 24 in w:
        center += 1
    c = sum(1 for t in tsets if t <= s)
    hist[c] = hist.get(c, 0) + 1
    if c == 0:
        zero_orbits.append(sorted(w))

print(f"V2 stabilizer census: {stab}")
assert stab == {'id': 3716, 'id+rot180': 6}
print(f"V3 center_member_orbits={center} (expect 1116)")
assert center == 1116
print(f"V4 collinear histogram: {dict(sorted(hist.items()))}")
assert hist == {0: 34, 1: 428, 2: 1368, 3: 1374, 4: 438, 5: 74, 6: 6}
print(f"V4 zero-collinearity orbits: {len(zero_orbits)}")

# V5: K1226 published zero-collinearity witness is in the zero set (up to D4)
k1226_w = [10, 12, 15, 20, 25, 27, 42, 45]
s = frozenset(to_xy(k1226_w))
orbit = {apply_map(s, n) for n in F}
zero_sets = {frozenset(to_xy(z)) for z in zero_orbits}
hit = any(o in zero_sets for o in orbit)
print(f"V5 K1226 witness [10,12,15,20,25,27,42,45] zero-collinear and in census: {hit}")
assert hit
# and the witness itself has zero collinear triples
c = sum(1 for t in tsets if t <= s)
print(f"V5 witness own triple count: {c} (expect 0)")
assert c == 0
print("ALL CHECKS PASSED")
