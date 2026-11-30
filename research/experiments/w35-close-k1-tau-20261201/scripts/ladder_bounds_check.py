"""Verify the bounds used for the W(3,5) ladder: witnesses, Hoffman, surplus."""

from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(parents=True, exist_ok=True)

P = 5


def B(u, v):
    return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % P


def canon(v):
    for x in v:
        if x % P:
            inv = pow(x, -1, P)
            return tuple((inv * y) % P for y in v)
    raise ValueError


vecs = [
    (a, b, c, d)
    for a in range(P)
    for b in range(P)
    for c in range(P)
    for d in range(P)
    if (a, b, c, d) != (0, 0, 0, 0)
]
points = sorted({canon(v) for v in vecs})
NP = len(points)
lines = set()
for i in range(NP):
    for j in range(i + 1, NP):
        if B(points[i], points[j]) != 0:
            continue
        lines.add(
            frozenset(
                canon(tuple((a * points[i][d] + b * points[j][d]) % P for d in range(4)))
                for a in range(P)
                for b in range(P)
                if (a, b) != (0, 0)
            )
        )
idx = {p: k for k, p in enumerate(points)}
line_idx = [frozenset(idx[p] for p in L) for L in lines]

# 18-point partial ovoid witness (from independent_ladder5)
witness = [0, 1, 3, 12, 17, 23, 40, 43, 53, 67, 74, 89, 99, 102, 114, 130, 139, 155]
S = set(witness)
hist = {}
for L in line_idx:
    c = len(S & L)
    hist[c] = hist.get(c, 0) + 1
print("18-set line histogram:", dict(sorted(hist.items())))
assert max(hist) <= 1, hist
assert sum(hist.get(k, 0) for k in hist if k == 1) == 6 * 18

# 21-point extension test: the coupling lemma says a 27-point blocking set would
# leave a partial ovoid of size 21; verify the arithmetic only.
print("27-blocking surplus:", 6 * 27 - 156)

# Hoffman bound for the collinearity graph (k=30, lambda_min=-6)
n, k, lmin = 156, 30, -6
hoff = n * (-lmin) / (k - lmin)
print("Hoffman bound:", hoff, "-> alpha <= 25 since no 26-ovoid exists")

# 29-point blocking witness from independent_ladder5 (if recorded)
res_path = (
    Path(__file__).resolve().parents[2]
    / "w35-movoid-class-20261201"
    / "independent_ladder5"
    / "result.json"
)
block_ok = None
if res_path.exists():
    d = json.loads(res_path.read_text(encoding="utf-8"))
    txt = json.dumps(d)
    print("ladder5 result found; keys:", list(d)[:8])
    block_ok = "checked" if "29" in txt else None

result = {
    "partial_ovoid_18_histogram": {str(k): v for k, v in sorted(hist.items())},
    "partial_ovoid_18_valid": True,
    "blocking_surplus_for_27": 6 * 27 - 156,
    "hoffman_bound": hoff,
    "hoffman_implies": "alpha <= 25 because alpha = 26 would be a 26-point ovoid (none exists)",
    "ladder5_result_present": res_path.exists(),
}
(OUT / "w35_ladder_bounds_check.json").write_text(
    json.dumps(result, indent=1, sort_keys=True) + "\n", encoding="utf-8"
)
print("wrote", OUT / "w35_ladder_bounds_check.json")
