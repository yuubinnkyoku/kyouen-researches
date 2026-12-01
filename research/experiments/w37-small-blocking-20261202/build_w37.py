"""Build W(3,q) for q=7 from coordinates and verify its combinatorial structure.

Points  : 1-dim subspaces of F_q^4, form B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2.
Lines   : totally isotropic 2-dim subspaces (q+1 points each).
Check   : 400 points, 400 lines, 8 points/line, 8 lines/point, pair counts
          (each collinear pair on exactly one line), and the strong-regularity
          parameters of the collinearity graph.

Outputs (next to this script):
  w37.json          - points (canonical coordinate representatives), lines (point ids)
  w37_lines.txt     - 400 rows of 8 point ids (input for the C local search)
  verify_w37.json   - all computed invariants
"""
import json
from pathlib import Path

q = 7
OUT = Path(__file__).resolve().parent


def canon(v):
    """Canonical representative of a 1-dim subspace: first nonzero entry = 1."""
    for c in v:
        c %= q
        if c:
            inv = pow(c, -1, q)
            return tuple((x * inv) % q for x in v)
    return None


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


# ---------------------------------------------------------------- points
pset = set()
for a in range(q):
    for b in range(q):
        for c in range(q):
            for d in range(q):
                if (a, b, c, d) == (0, 0, 0, 0):
                    continue
                pset.add(canon((a, b, c, d)))
points = sorted(pset)
assert len(points) == 400, len(points)
idx = {p: i for i, p in enumerate(points)}
n = len(points)

# ---------------------------------------------------------------- lines
lineset = set()
for i in range(n):
    pi = points[i]
    for j in range(i + 1, n):
        pj = points[j]
        if B(pi, pj) != 0:
            continue
        span = set()
        for a in range(q):
            for b in range(q):
                if a == 0 and b == 0:
                    continue
                v = tuple((a * pi[t] + b * pj[t]) % q for t in range(4))
                span.add(idx[canon(v)])
        lineset.add(frozenset(span))
lines = sorted(sorted(s) for s in lineset)
nl = len(lines)

# ---------------------------------------------------------------- incidence
pt_lines = [[] for _ in range(n)]
for li, L in enumerate(lines):
    for p in L:
        pt_lines[p].append(li)

line_sizes = sorted({len(L) for L in lines})
pt_degrees = sorted({len(v) for v in pt_lines})
assert line_sizes == [q + 1], line_sizes
assert pt_degrees == [q + 1], pt_degrees
assert nl == n == 400

# pair counts: number of lines through each unordered pair, and common neighbours
pair_on_line = {}
for L in lines:
    for a in range(len(L)):
        for b in range(a + 1, len(L)):
            key = (L[a], L[b])
            pair_on_line[key] = pair_on_line.get(key, 0) + 1
max_pair_mult = max(pair_on_line.values())
collinear_pairs = len(pair_on_line)

# collinearity graph: p ~ r  iff  B(p,r) == 0 (and p != r)
adj = [[False] * n for _ in range(n)]
for i in range(n):
    for j in range(n):
        if i != j and B(points[i], points[j]) == 0:
            adj[i][j] = True
degrees = [sum(row) for row in adj]

lam = {}   # common neighbours of distinct collinear points
mu = {}    # common neighbours of distinct non-collinear points
for i in range(n):
    for j in range(i + 1, n):
        cn = sum(1 for t in range(n) if t != i and t != j and adj[i][t] and adj[j][t])
        if adj[i][j]:
            lam[cn] = lam.get(cn, 0) + 1
        else:
            mu[cn] = mu.get(cn, 0) + 1

# every collinear pair lies on exactly one line, and the line through it is
# exactly the common neighbourhood (in the point set) -> lambda = q-1
lam_val = sorted(lam)
mu_val = sorted(mu)

ver = {
    "q": q,
    "form": "B(x,y)=x0*y1-x1*y0+x2*y3-x3*y2 over F_7",
    "n_points": n,
    "n_lines": nl,
    "points_per_line": line_sizes,
    "lines_per_point": pt_degrees,
    "collinear_pairs": collinear_pairs,
    "pairs_on_common_line_max": max_pair_mult,
    "degree_all": sorted(set(degrees)),
    "lambda_values_(common_nbrs_of_adjacent_pairs)": lam_val,
    "lambda_pair_counts": {str(k): v for k, v in sorted(lam.items())},
    "mu_values_(common_nbrs_of_nonadjacent_pairs)": mu_val,
    "mu_pair_counts": {str(k): v for k, v in sorted(mu.items())},
    "is_srg": (sorted(set(degrees)) == [q * (q + 1)] and lam_val == [q - 1] and mu_val == [q + 1]),
    "expected_srg_params": [q * (q + 1), q - 1, q + 1],
    "note": ("For W(3,q) the collinearity graph is srg(v, q(q+1), q-1, q+1); "
             "at q=7: srg(400,56,6,8). (lambda counts common neighbours excluding "
             "the two vertices themselves.)"),
}
print(json.dumps(ver, indent=2))

(OUT / "w37.json").write_text(json.dumps({
    "q": q,
    "points": [list(p) for p in points],
    "lines": lines,
}, indent=0), encoding="utf-8")
(OUT / "w37_lines.txt").write_text(
    "\n".join(" ".join(str(p) for p in L) for L in lines) + "\n", encoding="utf-8")
(OUT / "verify_w37.json").write_text(json.dumps(ver, indent=2), encoding="utf-8")
print("wrote w37.json, w37_lines.txt, verify_w37.json")
