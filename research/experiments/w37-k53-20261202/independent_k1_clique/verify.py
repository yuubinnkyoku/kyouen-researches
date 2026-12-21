"""Verify a K(1)(W(3,7)) witness twice, independently of the solver.

Input: witness_q7.txt = first line = size k, second line = k indices, where an
index i is a label of H (0-based, the order of H = [p : B(p,p0) != 0, p != p0]
in the coordinate ordering).

Check 1 (coordinates, standalone): the k+1 vectors {p0} U witness are nonzero,
and B(x,y) != 0 for every pair -> a partial ovoid of size k+1 in W(3,7).
Check 2 (board file alone): no line of w37_board.txt contains two of them.
Also: the direction histogram (fibres of F_7^2) for information.
"""
from __future__ import annotations

import itertools
import json
import sys

q = 7


def canon(v):
    for x in v:
        if x % q:
            inv = pow(int(x), -1, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero")


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


pts = sorted({canon(v) for v in itertools.product(range(q), repeat=4) if any(v)})
n = len(pts)
assert n == 400, n
p0 = pts[0]
perp = [j for j in range(n) if j != 0 and B(p0, pts[j]) == 0]
H = [j for j in range(n) if j != 0 and B(p0, pts[j]) != 0]
assert len(perp) == 56 and len(H) == 343, (len(perp), len(H))   # |perp(p0) U {p0}| = 57

raw = open("witness_q7.txt", encoding="utf-8").read().split()
k = int(raw[0])
w = [int(x) for x in raw[1:]]
assert len(w) == k, (len(w), k)
assert len(set(w)) == k and all(0 <= x < 343 for x in w)

S = [0] + [H[i] for i in w]          # board / coordinate point indices
vecs = [pts[i] for i in S]

rep = {"q": q, "witness_size_H": k, "partial_ovoid_size": len(S),
       "p0": list(p0), "perp_size": len(perp)}

# ---- check 1: coordinates
assert all(any(v) for v in vecs)
bad = [(i, j) for i in range(len(vecs)) for j in range(i + 1, len(vecs)) if B(vecs[i], vecs[j]) == 0]
rep["check1_coordinates"] = {"pairs": len(vecs) * (len(vecs) - 1) // 2,
                             "collinear_pairs": len(bad), "valid": len(bad) == 0}
# all columns of the 4 x |S| matrix: is S really a set of pairwise non-orthogonal vectors?
print(f"[coords] |S| = {len(S)}, pairwise B != 0: {len(bad) == 0} ({len(bad)} bad of "
      f"{rep['check1_coordinates']['pairs']})", flush=True)

# ---- check 2: board file alone
board = open("../../tau-q7-and-w35-census-20261202/w37_board.txt", encoding="utf-8").read().split("\n")
head = board[0].split()
assert head == ["400", "400"], head
lines = [tuple(int(x) for x in ln.split()) for ln in board[1:] if ln.strip()]
assert len(lines) == 400 and all(len(L) == 8 for L in lines), (len(lines), set(map(len, lines)))
Sset = set(S)
hist = {}
for L in lines:
    c = sum(1 for p in L if p in Sset)
    hist[c] = hist.get(c, 0) + 1
badlines = [L for L in lines if sum(1 for p in L if p in Sset) > 1]
rep["check2_board"] = {"lines": len(lines), "line_histogram": {str(a): b for a, b in sorted(hist.items())},
                       "lines_with_two": len(badlines), "valid": len(badlines) == 0}
print(f"[board ] line histogram {dict(sorted(hist.items()))}, lines with 2 points: {len(badlines)}", flush=True)

# ---- structure info
dirs = {}
for i in S[1:]:                       # p0 is not in the chart (x2 = 0)
    x = pts[i]
    assert x[2] != 0, ("not in the chart", x)
    inv = pow(x[2], -1, q)
    t = (x[3] * inv) % q
    u = ((x[0] * inv) % q, (x[1] * inv) % q)
    if u == (0, 0):
        key = "u=0"
    else:
        # direction = 1-dim subspace of F_7^2
        first = next(a for a in u if a % q)
        i2 = pow(first, -1, q)
        key = tuple((i2 * a) % q for a in u)
    dirs.setdefault(key, []).append(i)
rep["direction_histogram"] = {str(k2): len(v) for k2, v in sorted(dirs.items(), key=lambda kv: str(kv[0]))}
rep["direction_sizes"] = sorted(len(v) for v in dirs.values())
print(f"[chart ] directions: {rep['direction_histogram']}  sizes {rep['direction_sizes']}", flush=True)
rep["valid"] = rep["check1_coordinates"]["valid"] and rep["check2_board"]["valid"]
rep["board_point_indices"] = S
rep["witness_H_labels"] = w
with open("witness_q7_verify.json", "w", encoding="utf-8") as f:
    json.dump(rep, f, indent=1, sort_keys=True)
print("[done] valid =", rep["valid"], flush=True)
