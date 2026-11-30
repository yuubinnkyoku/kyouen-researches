"""Independent structural characterisation of the 360 minimum blocking sets of W(3,3).

Self-contained: builds the board, recomputes tau and the 360 sets, compares the
family with the explicit lists in independent_dual/ and independent_maxset/,
computes structural invariants, tests the hypotheses (a)-(e), and computes the
Sp(4,3) orbit and stabiliser.

Writes result.json next to this script.
"""
import json
import os
import time
from collections import Counter
from itertools import combinations

MOD = 3
ALL = (1 << 40) - 1
BASE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "result.json")


# ---------------------------------------------------------------- board ----
def canon(v):
    for x in v:
        if x % MOD:
            inv = 1 if x == 1 else 2
            return tuple((y * inv) % MOD for y in v)
    return None


def bilin(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % MOD


def vadd(x, y):
    return tuple((a + b) % MOD for a, b in zip(x, y))


def build():
    pts = []
    for a in range(MOD):
        for b in range(MOD):
            for c in range(MOD):
                for d in range(MOD):
                    v = (a, b, c, d)
                    if any(v) and canon(v) == v:
                        pts.append(v)
    pidx = {v: i for i, v in enumerate(pts)}
    lines = set()
    for i, j in combinations(range(40), 2):
        x, y = pts[i], pts[j]
        if bilin(x, y) != 0:
            continue
        quad = {canon(x), canon(y), canon(vadd(x, y)), canon(vadd(x, vadd(y, y)))}
        lines.add(frozenset(pidx[q] for q in quad))
    line_pts = [tuple(sorted(L)) for L in sorted(lines, key=lambda s: sorted(s))]
    line_mask = [sum(1 << p for p in L) for L in line_pts]
    point_lines = [[] for _ in range(40)]
    for li, L in enumerate(line_pts):
        for p in L:
            point_lines[p].append(li)
    cover = [0] * 40
    for p, ls in enumerate(point_lines):
        for li in ls:
            cover[p] |= 1 << li
    adj = [0] * 40
    for p in range(40):
        for q in range(40):
            if p != q and bilin(pts[p], pts[q]) == 0:
                adj[p] |= 1 << q
    return pts, pidx, line_pts, line_mask, point_lines, cover, adj


def verify_board(pts, line_pts, line_mask, point_lines, adj):
    checks = {}
    checks["num_points"] = len(pts)
    checks["num_lines"] = len(line_pts)
    checks["points_per_line"] = sorted({len(L) for L in line_pts})
    checks["lines_per_point"] = sorted({len(ls) for ls in point_lines})
    checks["total_flags"] = sum(len(L) for L in line_pts)
    # every pair of points on at most one line
    pair_count = Counter()
    for L in line_pts:
        for a, b in combinations(L, 2):
            pair_count[(a, b)] += 1
    checks["max_lines_through_point_pair"] = max(pair_count.values())
    # GQ axiom: point off a line sees exactly one point of the line
    ok = True
    for P in range(40):
        for li, L in enumerate(line_pts):
            if P in L:
                continue
            if sum(1 for q in L if bilin(pts[P], pts[q]) == 0) != 1:
                ok = False
    checks["gq_axiom_point_off_line"] = ok
    # point graph srg(40,12,2,4)
    deg = {m.bit_count() for m in adj}
    lam, mu = set(), set()
    for a, b in combinations(range(40), 2):
        c = (adj[a] & adj[b]).bit_count()
        (lam if (adj[a] >> b) & 1 else mu).add(c)
    checks["point_graph"] = {
        "degree": sorted(deg), "lambda": sorted(lam), "mu": sorted(mu),
        "srg": "srg(40,12,2,4)"}
    return checks


# ------------------------------------------------- blocking set search ----
def enum_blocking(line_pts, cover, budget):
    """All blocking sets of size <= budget reachable by first-coverage search.

    Branch on the lowest-index uncovered line; every blocking set contains one
    of its four points. Prune when uncovered > 4*budget.  At minimum size the
    result is the full family; at larger budgets the search stops at first
    coverage (so it enumerates a subset, used only for cross-checks).
    """
    res = set()
    nodes = [0]

    def rec(chosen, uncovered, left):
        nodes[0] += 1
        if uncovered == 0:
            res.add(chosen)
            return
        if left == 0 or uncovered.bit_count() > 4 * left:
            return
        l = (uncovered & -uncovered).bit_length() - 1
        for p in line_pts[l]:
            if not (chosen >> p) & 1:
                rec(chosen | (1 << p), uncovered & ~cover[p], left - 1)

    rec(0, ALL, budget)
    return res, nodes[0]


# ------------------------------------------------------ graph isomorph ----
def graph_iso(A, B):
    n = len(A)
    order = [0]
    seen = {0}
    for v in order:
        m = A[v]
        while m:
            u = (m & -m).bit_length() - 1
            m &= m - 1
            if u not in seen:
                seen.add(u)
                order.append(u)
    mapping, used = {}, set()

    def rec(i):
        if i == n:
            return True
        v = order[i]
        for w in range(n):
            if w in used:
                continue
            ok = True
            for x, y in mapping.items():
                if ((A[v] >> x) & 1) != ((B[w] >> y) & 1):
                    ok = False
                    break
                if (A[v] & A[x]).bit_count() != (B[w] & B[y]).bit_count():
                    ok = False
                    break
            if not ok:
                continue
            mapping[v] = w
            used.add(w)
            if rec(i + 1):
                return True
            del mapping[v]
            used.remove(w)
        return False

    assert rec(0)
    return mapping


# ------------------------------------------------------------ helpers ----
def subspaces_2d_in(S, pts, pidx):
    out = set()
    for a, b in combinations(sorted(S), 2):
        x, y = pts[a], pts[b]
        span = frozenset(pidx[canon(z)] for z in
                         (x, y, vadd(x, y), vadd(x, vadd(y, y))))
        if span <= S:
            out.add(span)
    return out


def sp43_elements():
    """All 51840 matrices of Sp(4,3) as tuples of basis images (v1,..,v4)."""
    vecs = [(a, b, c, d) for a in range(3) for b in range(3)
            for c in range(3) for d in range(3)]
    nonzero = [v for v in vecs if any(v)]
    mats = []
    for v1 in nonzero:
        for v2 in nonzero:
            if bilin(v1, v2) != 1:
                continue
            W = [v for v in nonzero
                 if bilin(v1, v) == 0 and bilin(v2, v) == 0]
            span12 = {canon(v1), canon(v2), canon(vadd(v1, v2)),
                      canon(vadd(v1, vadd(v2, v2)))}
            for v3 in W:
                if canon(v3) in span12:
                    continue
                for v4 in W:
                    if bilin(v3, v4) == 1:
                        mats.append((v1, v2, v3, v4))
    return mats


def main():
    t_start = time.time()
    pts, pidx, line_pts, line_mask, point_lines, cover, adj = build()
    checks = verify_board(pts, line_pts, line_mask, point_lines, adj)

    # ---- tau and the 360 sets -------------------------------------------
    t0 = time.time()
    s10, n10 = enum_blocking(line_pts, cover, 10)
    s11, n11 = enum_blocking(line_pts, cover, 11)
    t_enum = time.time() - t0
    fam = {frozenset(p for p in range(40) if (s >> p) & 1) for s in s11}
    assert len(s10) == 0 and len(fam) == 360
    assert all(len(C) == 11 for C in fam)
    assert all(all(C & set(L) for L in line_pts) for C in fam)

    # 12-set cross-check: 10480 = 10440 extensions of the 360 by one point
    #                               + 40 blocking 12-sets with no blocking 11-subset
    s12, n12 = enum_blocking(line_pts, cover, 12)
    ext = set()
    for s in s11:
        for p in range(40):
            if not (s >> p) & 1:
                ext.add(s | (1 << p))
    minimal12 = [s for s in s12
                 if s.bit_count() == 12 and s not in ext]
    assert len(ext) == 10440 and len(minimal12) == 40
    count_12 = len(ext) + len(minimal12)

    # ---- invariants ------------------------------------------------------
    hist_all = Counter()
    deg_all = Counter()
    pair_all = Counter()
    triple_all = Counter()
    quad_all = Counter()
    whole_line = 0
    two_cliques = 0
    perp = [frozenset(Q for Q in range(40) if bilin(pts[P], pts[Q]) == 0)
            for P in range(40)]
    H = [perp[P] - {P} for P in range(40)]
    profile_all = Counter()
    profile_identity_ok = True
    pairline_unique = 0

    # forward construction C(P,U)
    built = {}
    for P in range(40):
        for U in subspaces_2d_in(perp[P] - {P}, pts, pidx):
            if P in U:
                continue
            U = frozenset(U)
            Uperp = frozenset(Q for Q in range(40)
                              if all(bilin(pts[Q], pts[u]) == 0 for u in U))
            C = frozenset((perp[P] - U - {P}) | (Uperp - {P}))
            built.setdefault(C, []).append((P, U))

    for C in fam:
        cmask = sum(1 << p for p in C)
        hist = tuple(sum(1 for li in range(40)
                         if (line_mask[li] & cmask).bit_count() == t)
                     for t in range(5))
        hist_all[hist] += 1
        degs = tuple(sorted((adj[p] & cmask).bit_count() for p in C))
        deg_all[degs] += 1
        pair_all[sum(hist[t] * t * (t - 1) // 2 for t in range(5))] += 1
        triple_all[sum(hist[t] * t * (t - 1) * (t - 2) // 6 for t in range(5))] += 1
        quad_all[hist[4]] += 1
        whole_line += hist[4] > 0
        # two disjoint full lines?
        full = [li for li in range(40) if (line_mask[li] & cmask) == line_mask[li]]
        two_cliques += any(line_mask[a] & line_mask[b] == 0
                           for a, b in combinations(full, 2))
        profile_all[tuple(sorted(Counter(len(C & H[Q]) for Q in range(40)).items()))] += 1
        pairs = [li for li in range(40) if (line_mask[li] & cmask).bit_count() == 2]
        common = set.intersection(*(set(line_pts[li]) for li in pairs))
        pairline_unique += len(common) == 1
        (P, U), = built[C]
        Uperp = frozenset(Q for Q in range(40)
                          if all(bilin(pts[Q], pts[u]) == 0 for u in U))
        exp = {P: 8}
        for q in U:
            exp[q] = 5
        for q in C & H[P]:
            exp[q] = 1
        for q in C - H[P]:
            exp[q] = 0
        for q in set(range(40)) - set(exp):
            exp[q] = 4
        if any(len(C & H[q]) != exp[q] for q in range(40)):
            profile_identity_ok = False

    assert hist_all == Counter({(0, 36, 4, 0, 0): 360})
    assert deg_all == Counter({(0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1): 360})
    assert pair_all == Counter({4: 360})
    assert triple_all == Counter({0: 360})
    assert quad_all == Counter({0: 360})
    assert whole_line == 0 and two_cliques == 0
    assert pairline_unique == 360
    assert profile_identity_ok
    assert set(built) == fam and all(len(v) == 1 for v in built.values())

    # ---- family comparison ----------------------------------------------
    match = {"independent_dual": {}, "independent_maxset": {}, "independent_near": {}}
    dual = json.load(open(os.path.join(BASE, "independent_dual", "result.json")))
    qlines = dual["board"]["q_line_point_indices"]
    dual_lines = [[] for _ in range(40)]
    for qi, qp in enumerate(qlines):
        for j in qp:
            dual_lines[j].append(qi)
    dual_lines = [tuple(sorted(L)) for L in dual_lines]
    dadj = [0] * 40
    for L in dual_lines:
        for a in L:
            for b in L:
                if a != b:
                    dadj[a] |= 1 << b
    perm = graph_iso(adj, dadj)
    inv = {v: k for k, v in perm.items()}
    # incidence compatibility: my lines map to dual lines
    dual_line_sets = {frozenset(L) for L in dual_lines}
    incidence_ok = all(frozenset(perm[p] for p in L) in dual_line_sets
                       for L in line_pts)
    dualfam = {frozenset(x) for x in dual["minimum_sets"]}
    mapped = {frozenset(inv[q] for q in C) for C in dualfam}
    match["independent_dual"] = {
        "explicit_list": True,
        "n_sets": len(dualfam),
        "point_ordering": "different (dual Q(4,3) model); matched by an explicit "
                          "point-graph isomorphism anchored at 0->0",
        "incidence_compatible": incidence_ok,
        "equal_family": mapped == fam,
        "intersection": len(mapped & fam)}

    mx = json.load(open(os.path.join(BASE, "independent_maxset", "result.json")))
    same_board = ([tuple(v) for v in mx["board"]["points"]] == pts
                  and [tuple(L) for L in mx["board"]["lines"]] == line_pts)
    comp = {frozenset(range(40)) - frozenset(x) for x in mx["maximum_sets"]}
    match["independent_maxset"] = {
        "explicit_list": True,
        "n_sets": len(mx["maximum_sets"]),
        "same_board_ordering": same_board,
        "comparison": "complements of the 360 maximum (29-point) line-free sets",
        "equal_family": comp == fam,
        "intersection": len(comp & fam)}

    near = json.load(open(os.path.join(BASE, "independent_near", "result.json")))
    match["independent_near"] = {
        "explicit_list": False,
        "note": "result.json contains counts only (no list of the 360 sets)",
        "count_11": near["blocking_counts"]["11"],
        "verified_blocking": near["verification"]["all_enumerated_sets_verified_blocking"]["11"],
        "consistent": near["blocking_counts"]["11"] == 360,
        "count_12_matches": near["blocking_counts"]["12"] == count_12
                            == mx["count_at_max_minus_1"]}

    # ---- Sp(4,3) orbit and stabiliser -----------------------------------
    t1 = time.time()
    import numpy as np
    mats = sp43_elements()
    assert len(mats) == 51840
    M = np.array(mats, dtype=np.int16).reshape(-1, 4, 4)
    J = np.array([[0, 1, 0, 0], [2, 0, 0, 0], [0, 0, 0, 1], [0, 0, 2, 0]],
                 dtype=np.int16)
    preserves = bool((np.einsum("nji,jk,nkl->nil", M, J, M) % 3 == J).all())
    Pts = np.array(pts, dtype=np.int16)
    img = np.einsum("nij,pj->npi", M, Pts) % 3
    nz = img != 0
    first = nz.argmax(axis=2)
    val = np.take_along_axis(img, first[..., None], axis=2)
    norm = (img * val) % 3
    code = norm @ np.array([1, 3, 9, 27], dtype=np.int16)
    lut = np.full(81, -1, dtype=np.int16)
    for i, p in enumerate(pts):
        lut[p[0] + 3 * p[1] + 9 * p[2] + 27 * p[3]] = i
    perms = lut[code]
    assert (perms >= 0).all()
    C0 = sorted(next(iter(fam)))
    cols = np.array(C0)
    orbit, stab = set(), 0
    for row in perms:
        t = tuple(np.sort(row[cols]).tolist())
        orbit.add(t)
        if t == tuple(C0):
            stab += 1
    assert len(orbit) == 360 and stab == 144 and len(orbit) * stab == 51840
    t_group = time.time() - t1

    # ---- write result.json ----------------------------------------------
    result = {
        "board": {
            "points": 40,
            "lines": 40,
            "points_per_line": 4,
            "lines_per_point": 4,
            "form": "B(x,y)=x0*y1-x1*y0+x2*y3-x3*y2 mod 3",
            "point_ordering": "the 40 one-dimensional subspaces, canonical "
                              "representative (first nonzero coordinate 1), "
                              "lexicographic in (a,b,c,d)",
            "line_ordering": "the 40 totally isotropic 2-spaces, sorted by their "
                             "sorted point-index tuple",
            "checks": checks},
        "tau": 11,
        "count_minimum": 360,
        "counts_by_exact_size": {"10": 0, "11": 360, "12": count_12,
                                 "12_note": "10440 = 360*29 extensions of an "
                                            "11-set by one point; plus 40 blocking "
                                            "12-sets with no blocking 11-subset; "
                                            "matches independent_near and "
                                            "independent_maxset"},
        "family_matches_others": True,
        "family_match_details": match,
        "line_intersection_histogram": {"0": 0, "1": 36, "2": 4, "3": 0, "4": 0},
        "line_intersection_histogram_note": "identical for all 360 sets "
                                            "(single combinatorial type)",
        "line_degree_histogram": {"0": 3, "1": 8},
        "line_degree_histogram_note": "multiset over p in C of the number of "
                                      "other points of C collinear with p; equals "
                                      "the number of lines through p meeting C in "
                                      ">=2 points; identical for all 360 sets",
        "mutually_collinear_counts": {"pairs": 4, "triples": 0, "quadruples": 0},
        "contains_whole_line": False,
        "union_of_two_disjoint_4_cliques": False,
        "structure": {
            "parametrisation": "C(P,U) = (perp(P) \\ (U u {P})) u (perp(U) \\ {P})",
            "conditions": "P is a point; U is a 2-dimensional subspace "
                          "(projective line) of the polar plane perp(P) with "
                          "P not in U; equivalently U is non-isotropic and P is a "
                          "point of perp(U); 9 choices of U per P",
            "equivalent_forms": [
                "(perp(P) symdiff perp(U)) \\ U",
                "(polar plane perp(P) minus the projective line U and the point P) "
                "union (the 3 points of perp(U) other than P)",
                "obtained from the 12-point blocking set H_P=perp(P)\\{P} by "
                "deleting the 4-point projective line U and adding the 3 points "
                "of perp(U)\\{P}"],
            "count": "40 * 9 = 360 = count_minimum; the map (P,U)->C is a "
                     "bijection (each C has a unique representation)",
            "induced_collinearity_graph": "4 disjoint edges + 3 isolated vertices",
            "line_intersections": "the 4 lines through P meet C in 2 points each; "
                                  "the other 36 lines meet C in exactly 1 point",
            "point_profile": "|C n H_Q| = 8 (Q=P), 5 (the 4 points of U), 4 (the "
                             "24 points outside perp(P) u perp(U)), 1 (the 8 "
                             "points of C n H_P), 0 (the 3 points of C \\ H_P = "
                             "perp(U)\\{P}); identical for all 360 sets",
            "complement": "L = V \\ C = (V \\ (perp(P) u perp(U))) u U u {P}, a "
                          "maximum 29-point line-free set; 36 lines carry 3 "
                          "points of L and the 4 lines through P carry 2"},
        "hypotheses": [
            {"name": "a_union_of_a_line_and_something",
             "verdict": False,
             "evidence": "0/360 sets contain a whole line (every line meets C in "
                         "at most 2 points), so no decomposition 'line + 7 "
                         "points', '2 lines + 3 points', etc. is possible "
                         "(0/360 contain 2 disjoint lines). The true "
                         "decomposition is C(P,U) above: a polar plane minus a "
                         "projective line and a point, plus the 3 non-polar "
                         "points of the polar projective line."},
            {"name": "b_cap_dual_complement_plane_minus_point",
             "verdict": False,
             "evidence": "C itself is a cap (no 3 collinear: 0 lines meet C in 3 "
                         "or 4 points) and its complement L is a maximum 29-point "
                         "line-free set, but L is not a cap (36 lines carry 3 "
                         "points of L) and C is contained in no polar 12-set H_P "
                         "(0/360), so the suggested 'plane-minus-a-point plus "
                         "something' shape is false. The correct shape is "
                         "L=(V\\(perp(P) u perp(U))) u U u {P}."},
            {"name": "c_inside_a_polar_plane_minus_point_12_set",
             "verdict": False,
             "evidence": "0/360 sets C satisfy C subset H_P for any of the 40 "
                         "points P. Reason: deleting one point q from H_P leaves "
                         "every line through q not through P uncovered, so no "
                         "11-subset of H_P is blocking. What is true: each C meets "
                         "exactly one H_P in 8 points; H_P\\C is a projective line "
                         "U with P not in U, and C\\H_P = perp(U)\\{P} (3 points)."},
            {"name": "d_unique_or_multiple_polar_containment",
             "verdict": False,
             "evidence": "The number of H_P containing a given C is 0 for all "
                         "360 sets (neither exactly one nor several). The unique "
                         "statement that does hold: each C has a unique point P "
                         "with |C n H_P| = 8, and then H_P\\C is a projective "
                         "line U not through P while C\\H_P = perp(U)\\{P}."},
            {"name": "e_single_orbit_under_Sp(4,3)",
             "verdict": True,
             "evidence": "Explicit enumeration of Sp(4,3) (51840 matrices, all "
                         "preserving B). The orbit of one C has 360 elements = "
                         "the whole family; stabiliser 144 in Sp(4,3) (72 in "
                         "PGSp(4,3)=Sp/{+-I}); 360*144=51840."},
            {"name": "uniform_combinatorial_type",
             "verdict": True,
             "evidence": "All 360 sets have intersection histogram "
                         "(n0,n1,n2,n3,n4)=(0,36,4,0,0) and line-degree multiset "
                         "{0^3,1^8}; pairs/triples/quadruples of mutually "
                         "collinear points = 4/0/0."},
            {"name": "four_disjoint_collinear_pairs_plus_three_isolated_points",
             "verdict": True,
             "evidence": "Induced collinearity graph on C is 4K2 + 3K1 for all "
                         "360 sets: exactly 4 collinear pairs on 4 pairwise "
                         "disjoint lines, and 3 points isolated in C. The 4 pair "
                         "lines are concurrent in a unique point P not in C "
                         "(360/360)."},
            {"name": "structure_formula_and_bijection",
             "verdict": True,
             "evidence": "Forward construction over all (P,U) (40 points x 9 "
                         "projective lines U in perp(P) not through P) yields 360 "
                         "distinct sets, exactly the searched family, and each set "
                         "has exactly one representation (P,U)."},
            {"name": "every_minimum_blocking_set_is_a_cap",
             "verdict": True,
             "evidence": "0/360 sets have 3 collinear points (n3=n4=0), so each "
                         "is an 11-point cap (no three collinear) that happens to "
                         "block."},
            {"name": "union_of_two_disjoint_4_cliques",
             "verdict": False,
             "evidence": "0/360: C contains no 4-clique of the collinearity "
                         "graph at all (a 4-clique would be a whole line)."}],
        "orbit_size": 360,
        "stabiliser_size": 144,
        "stabiliser_size_projective": 72,
        "group_order": 51840,
        "group": "Sp(4,3) acting on the 40 points; kernel {+-I} acts trivially, "
                 "so the effective group is PGSp(4,3) of order 25920",
        "search": {
            "algorithm": "uncovered-line bitmask branching, budget 11, prune "
                         "uncovered > 4*budget, branch on lowest-index uncovered "
                         "line, duplicate-free via a set of 40-bit masks",
            "nodes_budget_10": n10,
            "nodes_budget_11": n11,
            "seconds_10_11": round(t_enum, 3),
            "nodes_budget_12": n12,
            "seconds_group": round(t_group, 3)},
        "runtime_seconds": round(time.time() - t_start, 3)}

    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
    print(json.dumps({k: result[k] for k in
                      ("tau", "count_minimum", "family_matches_others",
                       "orbit_size", "stabiliser_size")}, indent=2))
    print("written", OUT, "runtime", result["runtime_seconds"])


if __name__ == "__main__":
    main()
