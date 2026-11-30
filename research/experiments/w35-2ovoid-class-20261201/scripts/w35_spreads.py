"""Count the spreads of W(3,5) and check the 2-ovoid's interaction with them.

A spread of W(3,5) is a set of 26 pairwise skew lines covering all 156 points.
Counting them is a clean exact-cover enumeration: take the smallest uncovered
point and branch over the 6 lines through it.
"""

from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(parents=True, exist_ok=True)

P = 5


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
pidx = {p: k for k, p in enumerate(points)}
NP = len(points)

lines = set()
for i in range(NP):
    for j in range(i + 1, NP):
        if B(points[i], points[j]) != 0:
            continue
        lines.add(
            frozenset(
                pidx[canon(vadd(smul(a, points[i]), smul(b, points[j])))]
                for a in range(P)
                for b in range(P)
                if (a, b) != (0, 0)
            )
        )
lines = sorted(lines, key=sorted)
NL = len(lines)
through = [[] for _ in range(NP)]
for li, L in enumerate(lines):
    for p in L:
        through[p].append(li)

# ---- count spreads (exact cover by skew lines) -------------------------
spreads: list[tuple[int, ...]] = []


def rec(covered: frozenset[int], chosen: tuple[int, ...]) -> None:
    if len(covered) == NP:
        spreads.append(chosen)
        return
    p = min(set(range(NP)) - covered)
    for li in through[p]:
        L = lines[li]
        if L & covered:
            continue
        rec(covered | L, chosen + (li,))


rec(frozenset(), ())
print("spreads:", len(spreads))
assert all(len(s) == 26 for s in spreads)

# ---- 2-ovoid: how does it meet the spreads? ----------------------------
stored = json.loads(
    (
        Path(__file__).resolve().parents[4]
        / "research"
        / "experiments"
        / "cis-constant-intersection-20261201"
        / "output"
        / "w35_ovoid.json"
    ).read_text(encoding="utf-8")
)
S = set(stored["points"])
hist = {}
for sp in spreads:
    # each line of the spread meets S in exactly 2, so overlap = 2*26 = 52 - |S \ overlap|?
    # count how many lines of the spread contribute both their points from S
    full = sum(1 for li in sp if lines[li] <= S)
    hist[full] = hist.get(full, 0) + 1
print("spread / 2-ovoid containment histogram:", dict(sorted(hist.items())))

# sanity: the 2-ovoid meets every line in exactly 2
line_hist = {}
for L in lines:
    c = len(L & S)
    line_hist[c] = line_hist.get(c, 0) + 1
print("2-ovoid line histogram:", dict(sorted(line_hist.items())))

result = {
    "board": {"points": NP, "lines": NL, "line_size": 6},
    "spreads": len(spreads),
    "spread_example": list(spreads[0]) if spreads else None,
    "spread_lines_fully_inside_2ovoid": {str(k): v for k, v in sorted(hist.items())},
    "line_histogram": {str(k): v for k, v in sorted(line_hist.items())},
}
(OUT / "w35_spreads.json").write_text(
    json.dumps(result, indent=1, sort_keys=True) + "\n", encoding="utf-8"
)
print("wrote", OUT / "w35_spreads.json")
