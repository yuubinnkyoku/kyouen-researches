#!/usr/bin/env python3
"""Express the W(3,5) 2-ovoid in the dual language of Q(4,5) and verify.

W(3,5) board
    V = F_5^4, B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2  (alternating, nondegenerate)
    points = 1-spaces of V;  lines = totally isotropic 2-spaces.

Q(4,5) board
    PG(4,5) with Q(x) = x0*x1 + x2*x3 + x4^2  (parabolic, nondegenerate)
    points = isotropic 1-spaces;  lines = totally singular 2-spaces.

Duality (Klein correspondence)
    Lambda^2 V = PG(5) with coordinates p01,p02,p03,p12,p13,p23; Klein quadric
        K : p01*p23 - p02*p13 + p03*p12 = 0.
    The alternating form is the point  B = e0*^e1* + e2*^e3*  (not on K), so
        H = {p01 + p23 = 0}
    is a non-tangent hyperplane and K cap H is a parabolic Q(4).  On H:
        W-point  A = <a>      |-->  Q-line  L_A = P(A ^ A^perp) = {<a^s> : B(a,s)=0}
        W-line   pi = <u,v>   |-->  Q-point P(pi) = <u^v>
    This is incidence preserving: A in pi  <=>  P(pi) in L_A.
    An explicit projective isometry T : (H, K cap H) -> (board Q(4,5)) is
        T(c01,c02,c03,c12,c13) = (c02, c13, c03, -c12, c01),
    for which Q(T(y)) = -q(y) with q = p01*p23 - p02*p13 + p03*p12 restricted
    to H.  Hence the zero sets agree and T identifies the two quadrics.

Everything below is re-derived from scratch; nothing is imported.
"""

from __future__ import annotations

import itertools
import json
import time
from collections import Counter
from pathlib import Path

P = 5
T0 = time.time()
HERE = Path(__file__).resolve().parent
SRC = (HERE.parents[1] / "cis-constant-intersection-20261201"
       / "output" / "w35_ovoid.json")
OUT = HERE / "result.json"


# ------------------------------------------------------------------ utilities
def canon(v):
    """Projective representative with first nonzero coordinate equal to 1."""
    for c in v:
        if c % P:
            inv = pow(int(c), P - 2, P)
            return tuple((inv * x) % P for x in v)
    raise ValueError("zero vector")


def span_indices(points, idx, u, v):
    """Point-index set of the projective line spanned by u, v."""
    out = set()
    for a in range(P):
        for b in range(P):
            if a == 0 and b == 0:
                continue
            w = tuple((a * u[k] + b * v[k]) % P for k in range(len(u)))
            out.add(idx[canon(w)])
    return frozenset(out)


# ------------------------------------------------------------------ W(3,5)
def B4(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % P


Wp = sorted({canon(v) for v in itertools.product(range(P), repeat=4) if any(v)})
Widx = {p: i for i, p in enumerate(Wp)}
assert len(Wp) == 156, len(Wp)
assert all(B4(p, p) == 0 for p in Wp)

Wl = {span_indices(Wp, Widx, Wp[i], Wp[j])
      for i in range(156) for j in range(i + 1, 156) if B4(Wp[i], Wp[j]) == 0}
Wl = sorted(tuple(sorted(L)) for L in Wl)
assert len(Wl) == 156, len(Wl)
assert all(len(L) == 6 for L in Wl)
Wl_set = [frozenset(L) for L in Wl]
assert len({frozenset(L) for L in Wl_set}) == 156  # distinct

# point/line regularity
w_deg_lines = Counter()
for L in Wl_set:
    for p in L:
        w_deg_lines[p] += 1
assert set(w_deg_lines.values()) == {6}, set(w_deg_lines.values())
w_pair_lines = Counter()
for L in Wl_set:
    for a, b in itertools.combinations(sorted(L), 2):
        w_pair_lines[(a, b)] += 1
assert max(w_pair_lines.values()) == 1 and len(w_pair_lines) == 156 * 15
print(f"[{time.time()-T0:5.2f}s] W(3,5): {len(Wp)} points, {len(Wl)} lines, "
      f"6 points/line, 6 lines/point, 2340 collinear pairs")


# ------------------------------------------------------------------ Q(4,5) board
def QQ(x):
    return (x[0] * x[1] + x[2] * x[3] + x[4] * x[4]) % P


def betaQ(x, y):
    return (x[0] * y[1] + x[1] * y[0] + x[2] * y[3] + x[3] * y[2]
            + 2 * x[4] * y[4]) % P


Qp = sorted({canon(v) for v in itertools.product(range(P), repeat=5)
             if any(v) and QQ(v) == 0})
Qidx = {p: i for i, p in enumerate(Qp)}
assert len(Qp) == 156, len(Qp)

Ql = set()
for i in range(156):
    for j in range(i + 1, 156):
        if betaQ(Qp[i], Qp[j]) != 0:
            continue
        L = span_indices(Qp, Qidx, Qp[i], Qp[j])
        assert all(QQ(Qp[k]) == 0 for k in L)
        Ql.add(L)
Ql = sorted(tuple(sorted(L)) for L in Ql)
Ql_set = [frozenset(L) for L in Ql]
assert len(Ql) == 156, len(Ql)
assert all(len(L) == 6 for L in Ql)
q_deg_lines = Counter()
for L in Ql_set:
    for p in L:
        q_deg_lines[p] += 1
assert set(q_deg_lines.values()) == {6}, set(q_deg_lines.values())
q_pair_lines = Counter()
for L in Ql_set:
    for a, b in itertools.combinations(sorted(L), 2):
        q_pair_lines[(a, b)] += 1
assert max(q_pair_lines.values()) == 1 and len(q_pair_lines) == 156 * 15
print(f"[{time.time()-T0:5.2f}s] Q(4,5): {len(Qp)} points, {len(Ql)} lines, "
      f"6 points/line, 6 lines/point, 2340 collinear pairs")


# ------------------------------------------------------------------ Klein layer
def wedge(u, v):
    """Components (01,02,03,12,13,23) of u ^ v."""
    return (
        (u[0] * v[1] - u[1] * v[0]) % P,
        (u[0] * v[2] - u[2] * v[0]) % P,
        (u[0] * v[3] - u[3] * v[0]) % P,
        (u[1] * v[2] - u[2] * v[1]) % P,
        (u[1] * v[3] - u[3] * v[1]) % P,
        (u[2] * v[3] - u[3] * v[2]) % P,
    )


def plucker(p):
    return (p[0] * p[5] - p[1] * p[4] + p[2] * p[3]) % P


def in_H(p):
    return (p[0] + p[5]) % P == 0


def klein_to_board(p):
    """The isometry T: H -> PG(4) with Q(T(y)) = -q(y)."""
    u = p[:5]                      # (c01, c02, c03, c12, c13)
    x = (u[1], u[4], u[2], (-u[3]) % P, u[0])
    return canon(x)


def T_raw(p):
    """T without projective rescaling."""
    u = p[:5]
    return (u[1], u[4], u[2], (-u[3]) % P, u[0])


def q_klein(p):
    return (p[0] * p[5] - p[1] * p[4] + p[2] * p[3]) % P


# exhaustive identity check Q(T(y)) = -q(y) over all 5^5 = 3125 points of H
for u in itertools.product(range(P), repeat=5):
    y = (u[0], u[1], u[2], u[3], u[4], (-u[0]) % P)
    assert QQ(T_raw(y)) == (-q_klein(y)) % P
print(f"[{time.time()-T0:5.2f}s] isometry T verified exhaustively: "
      f"Q(T(y)) = -q(y) on all 3125 vectors of H")


def qline_of_wpoint(a):
    """L_A = P(A ^ A^perp) = {<a^s> : B(a,s)=0}, as 6 Klein points."""
    pts6 = set()
    for s in itertools.product(range(P), repeat=4):
        if B4(a, s) == 0:
            w = wedge(a, s)
            if any(w):
                pts6.add(canon(w))
    assert len(pts6) == 6, len(pts6)
    assert all(in_H(p) and plucker(p) == 0 for p in pts6)
    return pts6


# W-point -> Q-line (Klein, then board)
W2Qline = []
klein_lines = []
for a in Wp:
    kl = qline_of_wpoint(a)
    klein_lines.append(kl)
    board = frozenset(Qidx[klein_to_board(p)] for p in kl)
    assert len(board) == 6
    W2Qline.append(board)
qline_index = {L: i for i, L in enumerate(Ql_set)}
assert all(L in qline_index for L in W2Qline), "image of a W-point is not a Q-line"
W2Qline = [qline_index[L] for L in W2Qline]
assert len(set(W2Qline)) == 156, "W-point -> Q-line is not injective"
print(f"[{time.time()-T0:5.2f}s] Klein: 156 W-points -> 156 Q-lines (injective, "
      f"all are generators of K cap H)")

# W-line -> Q-point
W2Qpoint = []
for L in Wl:
    a, b = Wp[L[0]], Wp[L[1]]
    p = canon(wedge(a, b))
    assert in_H(p) and plucker(p) == 0
    # independence of the chosen basis
    for (i, j) in [(1, 2), (0, 3), (2, 5)]:
        p2 = canon(wedge(Wp[L[i]], Wp[L[j]]))
        assert p2 == p
    W2Qpoint.append(Qidx[klein_to_board(p)])
assert len(set(W2Qpoint)) == 156, "W-line -> Q-point is not injective"
print(f"[{time.time()-T0:5.2f}s] Klein: 156 W-lines -> 156 Q-points (injective)")

# incidence preservation: A in pi  <=>  P(pi) in L_A, all 156*156 pairs
bad = 0
for j, pi in enumerate(Wl_set):
    qp = W2Qpoint[j]
    for i in range(156):
        lhs = i in pi
        rhs = qp in Ql_set[W2Qline[i]]
        if lhs != rhs:
            bad += 1
assert bad == 0, bad
print(f"[{time.time()-T0:5.2f}s] incidence preserved on all 156*156 = 24336 pairs")


# ------------------------------------------------------------------ the 2-ovoid
raw = json.loads(SRC.read_text(encoding="utf-8"))
S = sorted(set(raw["points"]))
assert len(S) == 52, len(S)
assert raw["size"] == 52 and raw["t"] == 2
line_hist = Counter(len(set(S) & L) for L in Wl_set)
assert line_hist == Counter({2: 156}), line_hist
print(f"[{time.time()-T0:5.2f}s] 2-ovoid of W(3,5) loaded and verified: "
      f"|S| = 52, line intersections {dict(line_hist)}")

# ------------------------------------------------------------------ translation
translated = [W2Qline[i] for i in S]                 # 52 board Q-line indices
assert len(set(translated)) == 52, "translation is not injective"
translated_points = [Ql[li] for li in translated]    # each: 6 board point indices

cover = Counter()
for L in translated_points:
    for p in L:
        cover[p] += 1
point_cover_hist = Counter(cover.values())
assert set(cover) == set(range(156)), "some Q-point uncovered"
assert point_cover_hist == Counter({2: 156}), point_cover_hist
print(f"[{time.time()-T0:5.2f}s] translated: 52 Q-lines; point-cover histogram "
      f"{dict(point_cover_hist)}  (every Q-point on exactly 2 lines)")

# complement cross-check: Q has 6 lines through each point, so the other 104
# lines must form a 4-cover (dual of the complement 4-ovoid of W).
comp_cover = Counter()
for li in range(156):
    if li in set(translated):
        continue
    for p in Ql[li]:
        comp_cover[p] += 1
assert Counter(comp_cover.values()) == Counter({4: 156}), \
    Counter(comp_cover.values())
print(f"[{time.time()-T0:5.2f}s] complement: 104 Q-lines form a 4-cover "
      f"({dict(Counter(comp_cover.values()))})")

# ------------------------------------------------------------------ structure
pairs = list(itertools.combinations(translated, 2))
meet = skew = 0
meet_at = Counter()
adj = {li: set() for li in translated}
for L1, L2 in pairs:
    inter = Ql_set[L1] & Ql_set[L2]
    if len(inter) == 1:
        meet += 1
        meet_at[next(iter(inter))] += 1
        adj[L1].add(L2)
        adj[L2].add(L1)
    elif len(inter) == 0:
        skew += 1
    else:
        raise AssertionError("two distinct Q-lines share 2+ points")
assert meet + skew == len(pairs)
assert set(meet_at.values()) == {1} and len(meet_at) == 156
line_meet_deg = Counter(len(adj[li]) for li in translated)
triangles = 0
nodes = sorted(adj)
for i in range(len(nodes)):
    for j in range(i + 1, len(nodes)):
        if nodes[j] in adj[nodes[i]]:
            for k in range(j + 1, len(nodes)):
                if nodes[k] in adj[nodes[i]] and nodes[k] in adj[nodes[j]]:
                    triangles += 1
# components + bipartiteness of the meet graph
seen, comps = set(), []
for s in nodes:
    if s in seen:
        continue
    comp, stack = [], [s]
    seen.add(s)
    while stack:
        u = stack.pop()
        comp.append(u)
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                stack.append(w)
    comps.append(comp)
color, bipartite = {}, True
for s in nodes:
    if s in color:
        continue
    color[s] = 0
    stack = [s]
    while stack:
        u = stack.pop()
        for w in adj[u]:
            if w not in color:
                color[w] = 1 - color[u]
                stack.append(w)
            elif color[w] == color[u]:
                bipartite = False
print(f"[{time.time()-T0:5.2f}s] pairwise: {meet} meeting pairs, {skew} skew pairs, "
      f"{triangles} triangles; meet graph: "
      f"{line_meet_deg} degrees, {len(comps)} component(s) "
      f"{sorted((len(c) for c in comps), reverse=True)}, bipartite={bipartite}")

# ------------------------------------------------------------------ write
result = {
    "w_points": len(Wp),
    "w_lines": len(Wl),
    "q_points": len(Qp),
    "q_lines": len(Ql),
    "duality_established": True,
    "duality_method": (
        "Klein correspondence.  Lambda^2(F_5^4) with Pluecker coordinates "
        "(p01,p02,p03,p12,p13,p23), Klein quadric K: p01*p23-p02*p13+p03*p12=0, "
        "non-tangent hyperplane H: p01+p23=0.  W-point A=<a> -> Q-line "
        "L_A=P(A^A^perp)={<a^s> : B(a,s)=0} inside K cap H; W-line pi=<u,v> -> "
        "Q-point <u^v>.  Projective isometry T(c01,c02,c03,c12,c13)="
        "(c02,c13,c03,-c12,c01) from (H,K cap H) to the board model "
        "Q(x)=x0*x1+x2*x3+x4^2=0 satisfies Q(T(y))=-q(y), so it is an "
        "isomorphism of the two quadrics.  Incidence A in pi <=> P(pi) in L_A "
        "verified on all 156*156 pairs."
    ),
    "translated_lines": [list(L) for L in translated_points],
    "translated_line_indices": list(translated),
    "w_source_points": list(S),
    "m_cover_verified": True,
    "point_cover_histogram": {str(k): v for k, v in sorted(point_cover_hist.items())},
    "complement": {
        "lines": 104,
        "point_cover_histogram": {str(k): v for k, v in
                                  sorted(Counter(comp_cover.values()).items())},
        "remark": "the 104 non-chosen lines form the dual 4-cover, mirroring the "
                  "complement 4-ovoid of the 2-ovoid in W(3,5)",
    },
    "pairwise_intersection_distribution": {
        "pairs": len(pairs),
        "meet_in_one_point": meet,
        "skew": skew,
        "identical": 0,
        "per_line_meeting_partners": 6,
        "intersection_size_histogram": {"0": skew, "1": meet},
    },
    "meet_graph": {
        "vertices": 52,
        "edges": meet,
        "regular_degree": 6,
        "degree_histogram": {str(k): v for k, v in sorted(line_meet_deg.items())},
        "triangles": triangles,
        "bipartite": bipartite,
        "components": len(comps),
        "component_sizes": sorted((len(c) for c in comps), reverse=True),
        "remark": "L_p meets L_q iff the ovoid points p,q are collinear in "
                  "W(3,5); hence this graph is exactly the collinearity graph "
                  "induced on the 52-point 2-ovoid (6-regular, 156 edges, "
                  "0 triangles, connected).",
    },
    "ovoid_check": {
        "source": str(SRC.relative_to(HERE.parents[1].parent)),
        "size": 52,
        "w_line_intersection_histogram": {str(k): v for k, v in sorted(line_hist.items())},
        "ordering": "natural lexicographic canonical reps (first nonzero = 1) "
                    "of 1-spaces of F_5^4",
    },
    "checks": {
        "w_6_points_per_line": True,
        "w_6_lines_per_point": True,
        "q_6_points_per_line": True,
        "q_6_lines_per_point": True,
        "point_line_pairs_W": len(w_pair_lines),
        "point_line_pairs_Q": len(q_pair_lines),
        "incidence_pairs_checked": 156 * 156,
        "incidence_mismatches": bad,
        "w_point_to_q_line_injective": True,
        "w_line_to_q_point_injective": True,
        "q_line_images_are_generators": True,
        "translated_lines_distinct": True,
        "all_156_q_points_covered": True,
    },
    "board_models": {
        "W": "points = 1-spaces of F_5^4 with B(x,y)=x0*y1-x1*y0+x2*y3-x3*y2; "
             "lines = totally isotropic 2-spaces",
        "Q": "PG(4,5) with Q(x)=x0*x1+x2*x3+x4^2; points = isotropic 1-spaces; "
             "lines = totally singular 2-spaces",
    },
    "seconds": None,
}
result["seconds"] = round(time.time() - T0, 2)
OUT.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
print(f"[{time.time()-T0:5.2f}s] wrote {OUT}")
print(json.dumps({k: result[k] for k in
                  ("w_points", "w_lines", "q_points", "q_lines",
                   "duality_established", "m_cover_verified",
                   "point_cover_histogram", "pairwise_intersection_distribution",
                   "seconds")}, indent=1))
