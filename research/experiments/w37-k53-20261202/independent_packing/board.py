"""Build and verify W(3,7) = symplectic generalised quadrangle GQ(7,7).

Points  : the 400 points of PG(3,7)  (all points, alternating form vanishes on each)
Lines   : the 400 totally isotropic lines of the symplectic form
Each line has q+1 = 8 points; each point lies on q+1 = 8 lines; 3200 incidences.
GQ axioms: (i) two points on at most one line, (ii) for p not on L there is exactly
one point of L collinear with p.

Line-free set D: |D cap L| <= 7 for every line L.  C = P \ D is a blocking set
(|C cap L| >= 1 for every line).  tau = min |C| = 400 - max |D|.
"""
import itertools
import json
import os

Q = 7
N = Q + 1  # 8


def canon(v):
    """canonical representative of the projective point spanned by v (mod 7)."""
    v = [x % Q for x in v]
    for x in v:
        if x:
            inv = pow(x, -1, Q)
            return tuple((y * inv) % Q for y in v)
    raise ValueError("zero vector")


def build():
    pts = []
    for v in itertools.product(range(Q), repeat=4):
        if any(v):
            pts.append(canon(v))
    pts = sorted(set(pts))
    assert len(pts) == 400, len(pts)
    pidx = {p: i for i, p in enumerate(pts)}

    def B(x, y):
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q

    lines = set()
    for i, j in itertools.combinations(range(len(pts)), 2):
        u, w = pts[i], pts[j]
        if B(u, w) != 0:
            continue
        # the line through u,w is the totally isotropic 2-space span(u,w)
        mem = set()
        for a in range(Q):
            for b in range(Q):
                if a == 0 and b == 0:
                    continue
                mem.add(pidx[canon([(a * u[t] + b * w[t]) % Q for t in range(4)])])
        lines.add(frozenset(mem))
    lines = sorted(lines, key=lambda s: sorted(s))
    return pts, lines


def verify(pts, lines):
    rep = {"n_points": len(pts), "n_lines": len(lines)}
    rep["line_sizes"] = sorted({len(L) for L in lines})
    inc = [0] * len(pts)
    for L in lines:
        for p in L:
            inc[p] += 1
    rep["lines_per_point"] = sorted(set(inc))
    # point pairs on a unique line
    pair_line = {}
    bad = 0
    for li, L in enumerate(lines):
        for a, b in itertools.combinations(sorted(L), 2):
            if (a, b) in pair_line:
                bad += 1
            pair_line[(a, b)] = li
    rep["pairs_on_two_lines"] = bad
    # adjacency (collinear iff on a common line, p != q)
    adj = [set() for _ in pts]
    for L in lines:
        for p in L:
            adj[p] |= (set(L) - {p})
    rep["perp_sizes"] = sorted({len(adj[p]) + 1 for p in range(len(pts))})  # incl. p itself
    # GQ axiom (ii): p not on L -> exactly one point of L collinear with p
    gq_bad = 0
    for li, L in enumerate(lines):
        for p in range(len(pts)):
            if p in L:
                continue
            if len(adj[p] & L) != 1:
                gq_bad += 1
    rep["gq_axiom_violations"] = gq_bad
    # lambda/mu: lam = #common lines for collinear pairs, mu for non-collinear
    lam = set()
    for L in lines:
        lam.add(len(L) - 1)
    rep["lam"] = sorted(lam)
    # mu: for a non-collinear pair, number of points collinear with both
    p0 = 0
    noncol = [q for q in range(len(pts)) if q != p0 and q not in adj[p0]]
    rep["mu"] = sorted({len(adj[p0] & adj[q]) for q in noncol[:40]})
    rep["n_noncollinear_from_p0"] = len(noncol)
    rep["ok"] = (rep["n_points"] == 400 and rep["n_lines"] == 400
                 and rep["line_sizes"] == [8] and rep["lines_per_point"] == [8]
                 and bad == 0 and gq_bad == 0)
    return rep, adj


def save(pts, lines, path):
    obj = {"q": Q, "n_points": len(pts),
           "points": [list(p) for p in pts],
           "lines": [sorted(L) for L in lines]}
    with open(path, "w") as f:
        json.dump(obj, f)


def load(path):
    with open(path) as f:
        o = json.load(f)
    return [tuple(p) for p in o["points"]], [frozenset(L) for L in o["lines"]]


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    pts, lines = build()
    rep, adj = verify(pts, lines)
    save(pts, lines, os.path.join(here, "board_w37.json"))
    with open(os.path.join(here, "board_verify.json"), "w") as f:
        json.dump(rep, f, indent=1)
    print(json.dumps(rep, indent=1))
