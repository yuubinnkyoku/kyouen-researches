"""Control: take the explicit 100-point 2-ovoid certificate of W(3,7) from
research/experiments/w35-2ovoid-class-20261201/independent_w37_m2/result.json
and map it into this experiment's model, then verify it and the m=2 spectral identity.

Their form:  B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2
Their point order: normalised reps (first nonzero = 1), sorted lexicographically  (same order as here)
Coordinate change (x0,x1,x2,x3) -> (x0,x2,x1,x3) turns their form into ours, so the map is
p -> normalise(p0,p2,p1,p3).

Writes control_m2.json.
"""
import json
import time

import numpy as np

t0 = time.time()
d = np.load("geoms.npz")
A = d["A"].astype(np.int64)
N = d["N"].astype(np.int64)
pts = d["pts"]
n = 400
one = np.ones(n, dtype=np.int64)
I = np.eye(n, dtype=np.int64)
idx = {tuple(int(x) for x in pts[i]): i for i in range(n)}
p7 = 7


def norm(v):
    v = [int(x) % p7 for x in v]
    for k in range(4):
        if v[k]:
            inv = pow(v[k], p7 - 2, p7)
            return tuple((x * inv) % p7 for x in v)
    raise ValueError("zero vector")


src = r"..\..\w35-2ovoid-class-20261201\independent_w37_m2\result.json"
with open(src) as f:
    cert = json.load(f)
their_idx = cert["ovoid_m2"]
assert len(their_idx) == 100

# their index -> their point tuple: re-generate their point list
their_pts = []
seen = set()
import itertools
for v in itertools.product(range(p7), repeat=4):
    if not any(v):
        continue
    w = norm(v)
    if w not in seen:
        seen.add(w)
        their_pts.append(w)
assert len(their_pts) == 400
assert their_pts == [tuple(int(x) for x in pts[i]) for i in range(n)], "point orders differ"

mapped = sorted(idx[norm([their_pts[j][0], their_pts[j][2], their_pts[j][1], their_pts[j][3]])]
                for j in their_idx)
x = np.zeros(n, dtype=np.int64)
x[mapped] = 1

B6 = -(A - 56 * I) @ (A + 8 * I)
B8 = (A - 56 * I) @ (A - 6 * I)
E6 = B6 / 700.0
E8 = B8 / 896.0

ls = N @ x
sumx = int(x.sum())
xAx = int(x @ A @ x)
w6 = E6 @ x.astype(float)
w6sq = float(w6 @ w6)
e1 = sumx / n
e1sq = float(n * e1 * e1)
e8sq = float((E8 @ x.astype(float)) @ (E8 @ x.astype(float)))

out = dict(
    source=src,
    mapped_100_points=mapped,
    all_lines_have_2=bool((ls == 2).all()),
    line_sum_histogram={int(k): int(v) for k, v in zip(*np.unique(ls, return_counts=True))},
    size=sumx,
    xAx=xAx,
    expected_xAx_m2=400 * 2 * 1,
    E1sq=round(e1sq, 9),
    w6sq=w6sq,
    E8sq=round(e8sq, 9),
    m2_identity_lhs=round(56 * e1sq + 6 * w6sq - 8 * e8sq, 9),
    m2_expected=400 * 2 * (2 - 1),
    m2_identity_slope_residual=round((56 * e1sq + 6 * w6sq - 8 * e8sq) - 800, 9),
    complement_is_6ovoid=bool((N @ (1 - x) == 6 * one).all()),
)
print(json.dumps(out, indent=2, default=str))
with open("control_m2.json", "w") as f:
    json.dump(out, f, indent=2, default=str)
print("seconds", round(time.time() - t0, 2))
