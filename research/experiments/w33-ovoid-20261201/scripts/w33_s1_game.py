"""Exact Grundy spectrum of the s=1 Kyouen game on W(3,3) = GQ(3,3).

Board: points = the 40 one-dimensional subspaces of F_3^4 with the symplectic
form B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2.  Two distinct points are collinear
iff B(u,v) = 0, i.e. iff they span a totally isotropic 2-space; the 40 totally
isotropic 2-spaces are the lines, each with 4 points.

s = 1 therefore means "no two points collinear": the safe sets are exactly the
PARTIAL OVOIDS of W(3,3).  All of them are enumerated as the cliques of the
non-collinearity graph and the Grundy value is computed by exact mex, which also
yields the maximal partial ovoid census.
"""

from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(parents=True, exist_ok=True)

P = 3


def vadd(a, b):
    return tuple((x + y) % P for x, y in zip(a, b))


def smul(c, a):
    return tuple((c * x) % P for x in a)


def B(u, v):
    return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % P


def canon(v):
    for x in v:
        if x % P:
            inv = pow(x, -1, P)
            return tuple((inv * y) % P for y in v)
    raise ValueError("zero vector")


# ---- points: 1-dimensional subspaces -------------------------------------
all_vecs = [
    (a, b, c, d)
    for a in range(P)
    for b in range(P)
    for c in range(P)
    for d in range(P)
    if (a, b, c, d) != (0, 0, 0, 0)
]
points = sorted({canon(v) for v in all_vecs})
NP = len(points)
assert NP == 40, NP

# ---- lines: totally isotropic 2-spaces ----------------------------------
lines = set()
for i in range(NP):
    for j in range(i + 1, NP):
        if B(points[i], points[j]) != 0:
            continue
        span = set()
        for a in range(P):
            for b in range(P):
                if (a, b) == (0, 0):
                    continue
                span.add(canon(vadd(smul(a, points[i]), smul(b, points[j]))))
        lines.add(frozenset(span))
lines = sorted(lines, key=lambda s: sorted(s))
assert len(lines) == 40, len(lines)
assert all(len(L) == 4 for L in lines)

idx = {p: k for k, p in enumerate(points)}
line_masks = []
for L in lines:
    m = 0
    for p in L:
        m |= 1 << idx[p]
    line_masks.append(m)

# ---- incidence checks ---------------------------------------------------
lines_per_point = [0] * NP
pair_counts: dict[tuple[int, int], int] = {}
for m in line_masks:
    pts = [i for i in range(NP) if (m >> i) & 1]
    for x in pts:
        lines_per_point[x] += 1
    for a in range(4):
        for b in range(a + 1, 4):
            key = (pts[a], pts[b])
            pair_counts[key] = pair_counts.get(key, 0) + 1

board = {
    "points": NP,
    "lines": len(line_masks),
    "points_per_line": sorted({bin(m).count("1") for m in line_masks}),
    "lines_per_point": sorted(set(lines_per_point)),
    "max_lines_through_point_pair": max(pair_counts.values()),
    "collinear_pairs": len(pair_counts),
}

# adjacency of the NON-collinearity graph (edges = pairs that may coexist)
non = [0] * NP
coll = [0] * NP
for i in range(NP):
    for j in range(i + 1, NP):
        if B(points[i], points[j]) == 0:
            coll[i] |= 1 << j
            coll[j] |= 1 << i
        else:
            non[i] |= 1 << j
            non[j] |= 1 << i
board["collinear_partners"] = sorted({bin(coll[i]).count("1") for i in range(NP)})

# ---- enumerate all partial ovoids (cliques of `non`) --------------------
by_size: list[list[int]] = [[] for _ in range(NP + 1)]
stack = [(0, (1 << NP) - 1, 0)]
while stack:
    cur, cand, size = stack.pop()
    by_size[size].append(cur)
    while cand:
        low = cand & -cand
        cand ^= low
        v = low.bit_length() - 1
        stack.append((cur | low, cand & non[v], size + 1))

total = sum(len(v) for v in by_size)
print("board:", board)
print("partial ovoids by size:", {k: len(v) for k, v in enumerate(by_size) if v})
print("total partial ovoids:", total)

# ---- Grundy by mex, largest size first ----------------------------------
grundy: dict[int, int] = {}
maximal_by_size: dict[int, int] = {}
m_by: dict[int, dict[int, int]] = {}
all_positions = set()
for k in range(NP, -1, -1):
    for cur in by_size[k]:
        all_positions.add(cur)
        seen = set()
        cand = ((1 << NP) - 1) ^ cur
        for i in range(NP):
            if (cand >> i) & 1 and (non[i] & cur) == cur:
                seen.add(grundy[cur | (1 << i)])
        g = 0
        while g in seen:
            g += 1
        grundy[cur] = g
        row = m_by.setdefault(k, {})
        row[g] = row.get(g, 0) + 1
        if not any(
            (cand >> i) & 1 and (non[i] & cur) == cur for i in range(NP)
        ):
            maximal_by_size[k] = maximal_by_size.get(k, 0) + 1

values = sorted({g for row in m_by.values() for g in row})
result = {
    "board": board,
    "n_positions": total,
    "N_by_size": {str(k): len(v) for k, v in enumerate(by_size) if v},
    "M_by_size_grundy": {
        str(k): {str(g): c for g, c in sorted(v.items())} for k, v in sorted(m_by.items())
    },
    "maximal_by_size": {str(k): v for k, v in sorted(maximal_by_size.items())},
    "grundy_values": values,
    "max_grundy": max(values),
    "grundy_totals": {
        str(g): sum(row.get(g, 0) for row in m_by.values()) for g in values
    },
}
print("maximal partial ovoids by size:", result["maximal_by_size"])
print("grundy values:", values, "max:", result["max_grundy"])
print("grundy totals:", result["grundy_totals"])
for k, row in result["M_by_size_grundy"].items():
    print(f"  k={k:>2} {row}")

(OUT / "w33_s1_spectrum.json").write_text(
    json.dumps(result, indent=1, sort_keys=True) + "\n", encoding="utf-8"
)
print("wrote", OUT / "w33_s1_spectrum.json")
