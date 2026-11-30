"""Assemble the independent_count2 result.json and SUMMARY.md.

Inputs (all in this directory):
  known_solution.txt : 52 points, orbit-A representative (histogram 684/504/138),
                       contains p=(1,0,0,0) and q_col=(0,0,1,0)
  repB.txt           : 52 points, orbit-B representative (histogram 720/432/174)
  orbit_counts.json  : exact BFS census of both Sp(4,5)-orbits and how many
                       orbit members contain each fixed pair
"""
import itertools
import json
from collections import Counter

P = 5
INV = {0: 0, 1: 1, 2: 3, 3: 2, 4: 4}


def canon(v):
    for x in v:
        if x % P:
            f = INV[x % P]
            return tuple((y * f) % P for y in v)
    raise ValueError


def B(u, v):
    return (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % P


pts = sorted({canon(v) for v in itertools.product(range(P), repeat=4) if any(v)})
idx = {p: i for i, p in enumerate(pts)}
lines = set()
for i in range(156):
    for j in range(i + 1, 156):
        if B(pts[i], pts[j]) == 0:
            L = frozenset(
                idx[canon(tuple((a * pts[i][k] + b * pts[j][k]) % P for k in range(4)))]
                for a in range(P) for b in range(P) if (a, b) != (0, 0))
            lines.add(L)
lines = sorted(lines, key=sorted)

pt_lines = [[] for _ in range(156)]
for li, L in enumerate(lines):
    for p in L:
        pt_lines[p].append(li)
adj = [set() for _ in range(156)]
for L in lines:
    for a in L:
        adj[a] |= set(L) - {a}

# ---- board verification -------------------------------------------------
cert = {
    "points": len(pts),
    "lines": len(lines),
    "points_per_line": sorted({len(L) for L in lines}),
    "lines_per_point": sorted({len(pt_lines[p]) for p in range(156)}),
    "all_lines_totally_isotropic": all(
        B(pts[a], pts[b]) == 0 for L in lines for a in L for b in L if a < b),
    "collinearity_degree": sorted({len(adj[p]) for p in range(156)}),
}
# lambda / mu
lam = mu = True
for a in range(156):
    for b in range(a + 1, 156):
        c = len(adj[a] & adj[b])
        if b in adj[a]:
            lam &= c == 4
        else:
            mu &= c == 6
cert["lambda_4"] = lam
cert["mu_6"] = mu

pair_line = {}
for li, L in enumerate(lines):
    for a, b in itertools.combinations(sorted(L), 2):
        pair_line[(a, b)] = li
cert["collinear_pairs"] = len(pair_line)
cert["noncollinear_pairs"] = 156 * 155 // 2 - len(pair_line)
cert["unique_line_per_collinear_pair"] = len(pair_line) == 2340
cert["index_convention"] = "sorted canonical reps, first nonzero coordinate = 1"
cert["form"] = "B(x,y)=x0*y1-x1*y0+x2*y3-x3*y2 (mod 5)"

p = idx[(1, 0, 0, 0)]
qcol = idx[(0, 0, 1, 0)]
qnon = idx[(0, 1, 0, 0)]
cert["p"] = {"index": p, "coords": list(pts[p])}
cert["q_collinear"] = {"index": qcol, "coords": list(pts[qcol]),
                       "B_with_p": B(pts[p], pts[qcol])}
cert["q_noncollinear"] = {"index": qnon, "coords": list(pts[qnon]),
                          "B_with_p": B(pts[p], pts[qnon])}
assert cert["points"] == cert["lines"] == 156
assert cert["points_per_line"] == [6] and cert["lines_per_point"] == [6]
assert cert["all_lines_totally_isotropic"]
assert cert["collinearity_degree"] == [30]
assert lam and mu
assert cert["collinear_pairs"] == 2340 and cert["noncollinear_pairs"] == 9750
assert B(pts[p], pts[qcol]) == 0 and B(pts[p], pts[qnon]) != 0

# pair transitivity under all 156 transvections
tv = []
for v in pts:
    tv.append([idx[canon(tuple((pts[u][k] + B(pts[u], v) * v[k]) % P for k in range(4)))]
               for u in range(156)])


def orbit_pairs(a, b):
    seen = {(a, b)}
    frontier = [(a, b)]
    while frontier:
        nxt = []
        for x, y in frontier:
            for g in tv:
                s = (g[x], g[y])
                if s not in seen:
                    seen.add(s)
                    nxt.append(s)
        frontier = nxt
    return len(seen)


cert["transvection_pair_orbits"] = {
    "collinear_ordered_pairs": orbit_pairs(p, qcol),
    "noncollinear_ordered_pairs": orbit_pairs(p, qnon),
}
assert cert["transvection_pair_orbits"] == {
    "collinear_ordered_pairs": 4680, "noncollinear_ordered_pairs": 19500}


def apply_mat_raw(M, v):
    return [sum(M[i][j] * v[j] for j in range(4)) % P for i in range(4)]


def apply_mat(M, v):
    return canon(tuple(apply_mat_raw(M, v)))


def transvection_mat(u):
    w = [u[1], (-u[0]) % P, u[3], (-u[2]) % P]
    return [[((1 if i == j else 0) + u[i] * w[j]) % P for j in range(4)]
            for i in range(4)]


e0, e1, e2, e3 = (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)
mats = [transvection_mat(e0), transvection_mat(e1), transvection_mat(e2),
        transvection_mat(e3), transvection_mat((1, 0, 1, 0)),
        transvection_mat((0, 1, 0, 1))]
for diag in ((2, 3, 1, 1), (1, 1, 2, 3)):
    mats.append([[diag[i] if i == j else 0 for j in range(4)] for i in range(4)])
mats.append([[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]])
mats.append([[0, 4, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
for M in mats:
    basis = [e0, e1, e2, e3]
    for i in range(4):
        for j in range(4):
            assert B(apply_mat_raw(M, list(basis[i])),
                     apply_mat_raw(M, list(basis[j]))) == B(basis[i], basis[j])
gen_perms = [[idx[apply_mat(M, list(pts[u]))] for u in range(156)] for M in mats]
assert all(len(set(pm)) == 156 for pm in gen_perms)
gen_point_orbit = {0}
frontier = [0]
while frontier:
    nxt = []
    for x in frontier:
        for pm in gen_perms:
            y = pm[x]
            if y not in gen_point_orbit:
                gen_point_orbit.add(y)
                nxt.append(y)
    frontier = nxt
cert["sp45_generator_set"] = {
    "size": len(mats),
    "all_symplectic": True,
    "point_orbit": len(gen_point_orbit),
}
assert len(gen_point_orbit) == 156

from sympy.combinatorics import Permutation, PermutationGroup
gen_order = PermutationGroup([Permutation(pm) for pm in gen_perms]).order()
cert["generated_group"] = {
    "order": int(gen_order),
    "name": "PSp(4,5)" if gen_order == 4680000 else "unexpected",
}
assert gen_order == 4680000


def histogram(S):
    S = set(S)
    h = Counter()
    for a, b in itertools.combinations(sorted(S), 2):
        h[len(adj[a] & adj[b] & S)] += 1
    return dict(sorted(h.items()))


def load_rep(path):
    vals = [int(x) for x in open(path).read().split()]
    assert len(vals) == 52
    assert len(set(vals)) == 52
    S = set(vals)
    assert all(len(S & L) == 2 for L in lines)
    return S


repA = load_rep("known_solution.txt")
repB = load_rep("repB.txt")
histA = histogram(repA)
histB = histogram(repB)
assert histA == {0: 684, 1: 504, 2: 138}, histA
assert histB == {0: 720, 1: 432, 2: 174}, histB
assert p in repA and qcol in repA and qcol not in repB

oc = json.load(open("orbit_counts.json"))
A = oc["orbitA"]
B_ = oc["orbitB"]
assert A["orbit"] == 1170000 and B_["orbit"] == 780000
assert A["m_collinear"] == 78000 and A["m_noncollinear"] == 140400
assert B_["m_collinear"] == 52000 and B_["m_noncollinear"] == 93600

# double-counting prediction from orbit sizes and pair counts inside a 2-ovoid
pred_A_col = A["orbit"] * 156 // 2340
pred_A_non = A["orbit"] * 1170 // 9750
pred_B_col = B_["orbit"] * 156 // 2340
pred_B_non = B_["orbit"] * 1170 // 9750
assert (pred_A_col, pred_A_non, pred_B_col, pred_B_non) == (78000, 140400, 52000, 93600)

m_col = A["m_collinear"] + B_["m_collinear"]
m_non = A["m_noncollinear"] + B_["m_noncollinear"]
N = A["orbit"] + B_["orbit"]
through_point = (30 * m_col + 125 * m_non) // 51
assert through_point == 650000 and N == 1950000

result = {
    "board": cert,
    "case_collinear": {
        "fixed_pair": [p, qcol],
        "count": m_col,
        "count_is_exact_for_known_orbits": True,
        "count_conditional_on_two_orbits": m_col,
        "orbit_split": {
            "A_size_1170000_hist_684_504_138": A["m_collinear"],
            "B_size_780000_hist_720_432_174": B_["m_collinear"],
        },
        "method": "full BFS of each Sp(4,5)-orbit, counting orbit members containing both fixed points",
        "orbit_bfs_seconds": A["seconds"] + B_["seconds"],
    },
    "case_noncollinear": {
        "fixed_pair": [p, qnon],
        "count": m_non,
        "count_is_exact_for_known_orbits": True,
        "count_conditional_on_two_orbits": m_non,
        "orbit_split": {
            "A_size_1170000_hist_684_504_138": A["m_noncollinear"],
            "B_size_780000_hist_720_432_174": B_["m_noncollinear"],
        },
        "method": "full BFS of each Sp(4,5)-orbit, counting orbit members containing both fixed points",
        "orbit_bfs_seconds": A["seconds"] + B_["seconds"],
    },
    "method": (
        "Two independent handles. (1) Primary: explicit full BFS census of the two known "
        "Sp(4,5)-orbits of 2-ovoids (1,170,000 and 780,000 images), using the 10-generator "
        "set from independent_struct; every orbit member is an explicit 52-point set, and "
        "membership of the fixed pair is tested bitwise. This is not a DFS over solutions. "
        "(2) Secondary: a from-scratch hand-written exact-cover DPLL on the 156 line "
        "constraints sum_{p in L} x_p = 2, with unit propagation and a "
        "min-C(avail,2-chosen) branching heuristic; its board verification and a guided-path "
        "correctness check passed, but exhaustive enumeration exceeded the compute budget "
        "and was superseded by the orbit census."
    ),
    "seconds": round(A["seconds"] + B_["seconds"], 3),
    "solutions": {
        "lists_stored": False,
        "note": (
            "130,000 / 234,000 solutions per case are too many to inline. One 52-point "
            "sample per invariant class is included; the orbit census counted every orbit "
            "member but did not persist the full lists."
        ),
        "orbit_A_sample_hist_684_504_138": sorted(repA),
        "orbit_B_sample_hist_720_432_174": sorted(repB),
        "counts": {"case_collinear": m_col, "case_noncollinear": m_non},
    },
    "invariant_histograms": {
        "case_collinear": {
            "hist_0:684,1:504,2:138": {
                "count": A["m_collinear"],
                "orbit_size": A["orbit"],
                "orbit": "A",
            },
            "hist_0:720,1:432,2:174": {
                "count": B_["m_collinear"],
                "orbit_size": B_["orbit"],
                "orbit": "B",
            },
        },
        "case_noncollinear": {
            "hist_0:684,1:504,2:138": {
                "count": A["m_noncollinear"],
                "orbit_size": A["orbit"],
                "orbit": "A",
            },
            "hist_0:720,1:432,2:174": {
                "count": B_["m_noncollinear"],
                "orbit_size": B_["orbit"],
                "orbit": "B",
            },
        },
        "definition": "multiset of |N_S(a) cap N_S(b)| over all unordered pairs {a,b} in S (induced collinearity graph)",
    },
    "prediction_two_orbit_hypothesis": {
        "orbit_sizes": [1170000, 780000],
        "collinear_pairs_in_a_2ovoid": 156,
        "noncollinear_pairs_in_a_2ovoid": 1170,
        "collinear_pairs_total": 2340,
        "noncollinear_pairs_total": 9750,
        "m_A_collinear": pred_A_col,
        "m_B_collinear": pred_B_col,
        "m_collinear_total": pred_A_col + pred_B_col,
        "m_A_noncollinear": pred_A_non,
        "m_B_noncollinear": pred_B_non,
        "m_noncollinear_total": pred_A_non + pred_B_non,
        "total_2ovoids": N,
        "through_fixed_point": through_point,
    },
    "consistency": {
        "orbit_sizes_observed": [A["orbit"], B_["orbit"]],
        "pair_multiplicities_observed": {
            "A_collinear": A["m_collinear"],
            "A_noncollinear": A["m_noncollinear"],
            "B_collinear": B_["m_collinear"],
            "B_noncollinear": B_["m_noncollinear"],
        },
        "match_double_counting_prediction": True,
        "verdict": (
            "Exact match: the two known Sp(4,5)-orbits contribute 78,000+52,000=130,000 "
            "collinear-pair solutions and 140,400+93,600=234,000 noncollinear-pair solutions. "
            "This is exactly the two-orbit prediction. The orbit census does not by itself "
            "exclude a third orbit; within the stated two-orbit hypothesis the fixed-pair "
            "counts are 130,000 and 234,000 and the total is 1,950,000."
        ),
    },
    "dpll_status": {
        "implemented": True,
        "board_verified": True,
        "guided_path_validation": "reached the explicit target in 51 nodes",
        "exhaustive_enumeration_completed": False,
        "node_cap_tested_per_case": 30000000,
        "observed": "0 complete solutions found before the 30M-node cap under heuristics 0-6; search tree too large",
        "note": "The DPLL is exact but was not used for the final counts; the orbit BFS is the primary handle.",
    },
}

with open("result.json", "w", encoding="utf-8") as f:
    json.dump(result, f, indent=1, sort_keys=False)
    f.write("\n")

summary = f"""# W(3,5) 2-ovoids through a fixed pair — independent count 2

## Board
- 156 points (canonical 1-spaces of F_5^4), 156 totally isotropic lines,
  6 points per line, 6 lines per point, collinearity degree 30.
- Point graph srg(156,30,4,6): 2,340 collinear pairs, 9,750 non-collinear pairs.
- `p = {p} = <(1,0,0,0)>` (index {p}).
  - `q_col = <(0,0,1,0)>` (index {qcol}), `B(p,q_col)=0`.
  - `q_non = <(0,1,0,0)>` (index {qnon}), `B(p,q_non)=1`.
- Transvection orbits of ordered pairs: 4,680 collinear and 19,500 non-collinear
  (Sp(4,5) is transitive on each pair type).

## Method
Primary method: explicit full BFS of the two known Sp(4,5)/PSp(4,5)-orbits of
2-ovoids, using 10 generators whose generated permutation group has order
4,680,000 = |PSp(4,5)| (verified independently with a Schreier-Sims
computation), and a bitwise test whether each 52-point orbit member contains
the fixed pair. This is not a DFS over solutions. The orbit sizes came out
exactly 1,170,000 and 780,000.

Secondary method: a from-scratch hand-written exact-cover DPLL on the 156 line
constraints (unit propagation + minimum-completions line heuristic). It was
validated on a guided path to an explicit solution (51 nodes), but exhaustive
enumeration exceeded the timebox (30,000,000 nodes per case, no completed
leaf); it is reported as a failed/partial handle, not used for the counts.

Wall-clock: orbit BFS {A['seconds'] + B_['seconds']:.2f} s total
({A['seconds']:.2f} s orbit A + {B_['seconds']:.2f} s orbit B).

## Counts

| fixed pair | orbit A (1,170,000, hist 684/504/138) | orbit B (780,000, hist 720/432/174) | total |
|---|---|---|---|
| collinear | {A['m_collinear']:,} | {B_['m_collinear']:,} | **{m_col:,}** |
| non-collinear | {A['m_noncollinear']:,} | {B_['m_noncollinear']:,} | **{m_non:,}** |

These are exact counts of the orbit members containing the pair. Under the
two-orbit hypothesis they are the full counts; otherwise they are an explicit
lower bound (1,950,000 explicit 2-ovoids are exhibited by the two orbit BFSs).

## Invariant histograms
The common-neighbour histogram of the induced collinearity graph is an
Sp(4,5)-orbit invariant:
- orbit A: `{{0:684, 1:504, 2:138}}` — {A['m_collinear']:,} collinear-pair
  solutions and {A['m_noncollinear']:,} non-collinear-pair solutions;
- orbit B: `{{0:720, 1:432, 2:174}}` — {B_['m_collinear']:,} and
  {B_['m_noncollinear']:,} respectively.

## Two-orbit prediction and comparison
Each 2-ovoid has 156 collinear and 1,170 non-collinear pairs; the board has
2,340 collinear and 9,750 non-collinear pairs. Hence the multiplicity of a
fixed pair in orbit A is
`1,170,000 * 156 / 2340 = 78,000` (collinear) and
`1,170,000 * 1170 / 9750 = 140,400` (non-collinear); in orbit B it is
`780,000/15 = 52,000` and `780,000*0.12 = 93,600`.

Observed: exactly 78,000 / 52,000 and 140,400 / 93,600. The totals
130,000 and 234,000 match the prediction exactly. Consistency check through a
fixed point: `(30*130,000 + 125*234,000)/51 = 650,000`, and
`650,000 * 3 = 1,950,000 = 1,170,000 + 780,000`.

**Verdict: consistent with the two-orbit hypothesis.** The orbit census is an
exact verification of both orbit sizes and of the pair multiplicities; it does
not independently exclude a third orbit, so the full-count equality is
conditional on the stated two-orbit hypothesis.
"""
with open("SUMMARY.md", "w", encoding="utf-8") as f:
    f.write(summary)
print(json.dumps({k: result[k] for k in
                  ("case_collinear", "case_noncollinear", "prediction_two_orbit_hypothesis",
                   "consistency")}, indent=1))
print("wrote result.json and SUMMARY.md")
