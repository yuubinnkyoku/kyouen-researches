"""Build W(3,7) from coordinates: 400 points, 400 lines, 8 per line, 8 per point.

points = 1-dim subspaces of F_7^4, canonical rep = first nonzero entry 1,
point ids = lexicographic order of the canonical tuples.
lines  = totally isotropic 2-dim subspaces (spans of orthogonal pairs).
form   B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2  over F_7.

Outputs (this directory):
  board_w37.txt   "400 400" then 400 lines of 8 point ids  (task format)
  w37_geom.json   points, lines, invariants
"""
import json
from pathlib import Path

Q = 7
OUT = Path(__file__).resolve().parent


def canon(v):
    for c in v:
        c %= Q
        if c:
            inv = pow(c, -1, Q)
            return tuple((x * inv) % Q for x in v)
    return None


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


# ---- points -------------------------------------------------------------
pset = set()
for a in range(Q):
    for b in range(Q):
        for c in range(Q):
            for d in range(Q):
                if (a, b, c, d) != (0, 0, 0, 0):
                    pset.add(canon((a, b, c, d)))
points = sorted(pset)
N = len(points)
assert N == Q ** 3 + Q ** 2 + Q + 1 == 400
IDX = {p: i for i, p in enumerate(points)}

# ---- orthogonal pairs / lines ------------------------------------------
perp = [0] * N                      # bitmask of perp(p) (includes p)
for i in range(N):
    m = 0
    for j in range(N):
        if B(points[i], points[j]) == 0:
            m |= 1 << j
    perp[i] = m
assert all(perp[i].bit_count() == Q ** 2 + Q + 1 == 57 for i in range(N))

lineset = set()
for i in range(N):
    pi = points[i]
    # points j > i that are orthogonal, and j not in an already built line
    m = perp[i] & ~((1 << (i + 1)) - 1)
    while m:
        lb = m & -m
        j = lb.bit_length() - 1
        m ^= lb
        pj = points[j]
        span = 0
        for a in range(Q):
            for b in range(Q):
                if a == 0 and b == 0:
                    continue
                v = tuple((a * pi[t] + b * pj[t]) % Q for t in range(4))
                span |= 1 << IDX[canon(v)]
        lineset.add(span)
lines = sorted([sorted(k for k in range(N) if (s >> k) & 1) for s in lineset])
NL = len(lines)
assert NL == 400, NL
assert all(len(L) == Q + 1 for L in lines)

line_masks = [sum(1 << p for p in L) for L in lines]
line_set = set(line_masks)
assert len(line_set) == NL

pt_lines = [[] for _ in range(N)]
for li, L in enumerate(lines):
    for p in L:
        pt_lines[p].append(li)
assert all(len(v) == Q + 1 for v in pt_lines)

# ---- srg(400,56,6,8) check --------------------------------------------
adj = [(perp[p] & ~(1 << p)) for p in range(N)]
assert all(a.bit_count() == 56 for a in adj)
lam_cnt, mu_cnt = {}, {}
pair_line = {}
for li, L in enumerate(lines):
    for a in range(len(L)):
        for b in range(a + 1, len(L)):
            pair_line[(L[a], L[b])] = pair_line.get((L[a], L[b]), 0) + 1
collinear = len(pair_line)
lam = {}
mu = {}
for i in range(N):
    ai = adj[i]
    m = ai & ~((1 << (i + 1)) - 1)
    while m:
        lb = m & -m
        j = lb.bit_length() - 1
        m ^= lb
        cn = (ai & adj[j]).bit_count()
        lam[cn] = lam.get(cn, 0) + 1
    # non-collinear j > i
    rest = ~(ai | (1 << i)) & ((1 << N) - 1) & ~((1 << (i + 1)) - 1)
    m = rest
    while m:
        lb = m & -m
        j = lb.bit_length() - 1
        m ^= lb
        cn = (ai & adj[j]).bit_count()
        mu[cn] = mu.get(cn, 0) + 1

info = {
    "q": Q,
    "n_points": N,
    "n_lines": NL,
    "points_per_line": sorted({len(L) for L in lines}),
    "lines_per_point": sorted({len(v) for v in pt_lines}),
    "collinear_pairs": collinear,
    "expected_collinear_pairs": N * 56 // 2,
    "pair_on_multiple_lines": max(pair_line.values()),
    "adjacent_pair_common_neighbour_counts(lambda)": {str(k): v for k, v in sorted(lam.items())},
    "nonadjacent_pair_common_neighbour_counts(mu)": {str(k): v for k, v in sorted(mu.items())},
    "is_srg_400_56_6_8": (sorted({a.bit_count() for a in adj}) == [56]
                          and sorted(lam) == [6] and sorted(mu) == [8]),
}
print(json.dumps(info, indent=1))
assert info["is_srg_400_56_6_8"]
assert collinear == 11200 and info["pair_on_multiple_lines"] == 1

(OUT / "board_w37.txt").write_text(
    f"{N} {NL}\n" + "\n".join(" ".join(str(p) for p in L) for L in lines) + "\n",
    encoding="utf-8")
(OUT / "w37_geom.json").write_text(json.dumps(
    {"q": Q, "points": [list(p) for p in points], "lines": lines, **info}, indent=0),
    encoding="utf-8")
print("wrote board_w37.txt, w37_geom.json")
