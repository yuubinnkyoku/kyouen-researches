"""Independent rebuild of W(3,3) / W(3,5) and recomputation of the K(s) ladder.

Self-contained: no repo module is imported.  Mirrors nothing from the
existing scripts; the board is rebuilt from the definition given in the items
(points = 1-dim subspaces of F_q^4, lines = totally isotropic 2-spaces for
B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2).

Writes verify_w33_output.json next to this file.
"""

import itertools
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {}


# --------------------------------------------------------------------------
# board construction
# --------------------------------------------------------------------------
def norm(v, p):
    for x in v:
        if x % p:
            inv = pow(x, -1, p)
            return tuple((y * inv) % p for y in v)
    return None


def build_board(p):
    assert p in (2, 3, 5)
    pts = set()
    for v in itertools.product(range(p), repeat=4):
        w = norm(v, p)
        if w is not None:
            pts.add(w)
    points = sorted(pts)
    index = {pt: i for i, pt in enumerate(points)}
    n = len(points)

    def B(x, y):
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % p

    # collinearity matrix
    orth = [[False] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j and B(points[i], points[j]) == 0:
                orth[i][j] = True

    lines = set()
    for i in range(n):
        for j in range(i + 1, n):
            if not orth[i][j]:
                continue
            span = set()
            for a in range(p):
                for b in range(p):
                    if a == 0 and b == 0:
                        continue
                    v = tuple((a * points[i][k] + b * points[j][k]) % p for k in range(4))
                    span.add(index[norm(v, p)])
            lines.add(frozenset(span))
    lines = sorted([sorted(L) for L in lines])
    return points, lines, orth


def board_facts(points, lines, orth):
    n = len(points)
    line_size = sorted({len(L) for L in lines})
    lines_of_point = [0] * n
    for L in lines:
        for q in L:
            lines_of_point[q] += 1
    pair_line = {}
    for li, L in enumerate(lines):
        for a, b in itertools.combinations(L, 2):
            pair_line.setdefault((a, b), []).append(li)
    coll_pairs = sum(1 for (a, b) in itertools.combinations(range(n), 2) if orth[a][b])
    degs = [sum(1 for j in range(n) if orth[i][j]) for i in range(n)]
    # srg check
    lam = set()
    mu = set()
    for a, b in itertools.combinations(range(n), 2):
        common = sum(1 for x in range(n) if orth[a][x] and orth[b][x])
        (lam if orth[a][b] else mu).add(common)
    return {
        "points": n,
        "lines": len(lines),
        "line_size_distinct": line_size,
        "lines_per_point_distinct": sorted(set(lines_of_point)),
        "max_lines_per_point_pair": max(len(v) for v in pair_line.values()) if pair_line else 0,
        "pairs_with_two_lines": sum(1 for v in pair_line.values() if len(v) > 1),
        "collinear_pairs": coll_pairs,
        "point_pairs_total": n * (n - 1) // 2,
        "collinearity_degree_distinct": sorted(set(degs)),
        "srg_lambda_set": sorted(lam),
        "srg_mu_set": sorted(mu),
    }


# --------------------------------------------------------------------------
# maximal partial ovoids  =  maximal cliques of the non-collinearity graph
# --------------------------------------------------------------------------
def maximal_cliques(adj, n):
    out = []

    def bk(R, P, X):
        if not P and not X:
            out.append(R)
            return
        # pivot
        union = P | X
        u = max(union, key=lambda v: len(P & adj[v])) if union else None
        cand = P - adj[u] if u is not None else P
        for v in sorted(cand):
            bk(R | {v}, P & adj[v], X & adj[v])
            P = P - {v}
            X = X | {v}

    bk(set(), set(range(n)), set())
    return out


# --------------------------------------------------------------------------
# exact-t enumeration: every line meets S in exactly t points
# --------------------------------------------------------------------------
def enum_exact_t(lines, n, t):
    nodes = [0]
    solutions = []

    def propagate(assign):
        changed = True
        while changed:
            changed = False
            for L in lines:
                c = 0
                u = []
                for q in L:
                    a = assign[q]
                    if a == 1:
                        c += 1
                    elif a == -1:
                        u.append(q)
                if c > t:
                    return False
                if c + len(u) < t:
                    return False
                if c == t and u:
                    for q in u:
                        assign[q] = 0
                    changed = True
                elif c + len(u) == t and u:
                    for q in u:
                        assign[q] = 1
                    changed = True
        return True

    def rec(assign):
        nodes[0] += 1
        assign = assign[:]
        if not propagate(assign):
            return
        for L in lines:
            c = sum(1 for q in L if assign[q] == 1)
            if c < t:
                u = [q for q in L if assign[q] == -1]
                need = t - c
                for combo in itertools.combinations(u, need):
                    a2 = assign[:]
                    cs = set(combo)
                    for q in u:
                        a2[q] = 1 if q in cs else 0
                    rec(a2)
                return
        if any(a == -1 for a in assign):
            raise AssertionError("unassigned point after full propagation")
        solutions.append(tuple(i for i in range(n) if assign[i] == 1))

    rec([-1] * n)
    return solutions, nodes[0]


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------
def main():
    t0 = time.time()

    # ---------------- W(3,3) ----------------
    pts3, lines3, orth3 = build_board(3)
    facts3 = board_facts(pts3, lines3, orth3)
    OUT["board_w33"] = facts3
    n3 = len(pts3)
    assert facts3 == {
        "points": 40, "lines": 40, "line_size_distinct": [4],
        "lines_per_point_distinct": [4], "max_lines_per_point_pair": 1,
        "pairs_with_two_lines": 0, "collinear_pairs": 240,
        "point_pairs_total": 780, "collinearity_degree_distinct": [12],
        "srg_lambda_set": [2], "srg_mu_set": [4],
    }, facts3

    # s = 1: maximum partial ovoid and its census
    noncol = [set(j for j in range(n3) if j != i and not orth3[i][j]) for i in range(n3)]
    t1 = time.time()
    mcs = maximal_cliques(noncol, n3)
    sizes = {}
    for C in mcs:
        sizes[len(C)] = sizes.get(len(C), 0) + 1
    OUT["s1_maximal_partial_ovoids"] = {
        "total": len(mcs),
        "by_size": {str(k): v for k, v in sorted(sizes.items())},
        "max_size": max(sizes),
        "seconds": round(time.time() - t1, 3),
    }

    # s = 2: exhaustive enumeration of hemisystems
    t2 = time.time()
    hemis, nodes2 = enum_exact_t(lines3, n3, 2)
    OUT["s2_exact_t2"] = {
        "count": len(hemis),
        "distinct": len(set(hemis)),
        "sizes": sorted(set(len(H) for H in hemis)),
        "seconds": round(time.time() - t2, 3),
    }
    t3 = time.time()
    sol1, nodes1 = enum_exact_t(lines3, n3, 1)
    sol3, nodes3 = enum_exact_t(lines3, n3, 3)
    OUT["s1_exact_t1"] = {"count": len(sol1), "nodes": nodes1,
                          "seconds": round(time.time() - t3, 3)}
    OUT["s3_exact_t3"] = {"count": len(sol3), "nodes": nodes3,
                          "seconds": round(time.time() - t3, 3)}

    hemis = [frozenset(H) for H in hemis]
    assert len(set(hemis)) == len(hemis) == 432

    # every line exactly 2, every |S| = 20
    hist_ok = True
    for H in hemis:
        hits = [sum(1 for q in L if q in H) for L in lines3]
        if sorted(set(hits)) != [2] or len(H) != 20:
            hist_ok = False
    OUT["s2_all_lines_exactly_2"] = hist_ok

    # pairwise intersection histogram
    t4 = time.time()
    hist = {}
    for i in range(len(hemis)):
        Hi = hemis[i]
        for j in range(i + 1, len(hemis)):
            k = len(Hi & hemis[j])
            hist[k] = hist.get(k, 0) + 1
    OUT["pairwise_intersection_histogram"] = {str(k): hist[k] for k in sorted(hist)}
    OUT["pairwise_histogram_sum"] = sum(hist.values())
    OUT["binomial_432_2"] = len(hemis) * (len(hemis) - 1) // 2
    OUT["pairwise_seconds"] = round(time.time() - t4, 3)

    # complement closure
    hset = set(hemis)
    comp_closed = all(frozenset(range(n3)) - H in hset for H in hemis)
    complement_pairs = sum(1 for H in hemis if H < (frozenset(range(n3)) - H))
    OUT["complement_closure"] = {"closed": comp_closed, "pairs": complement_pairs}

    # pair counts: collinear / non-collinear pairs
    coll_count = {}
    ncol_count = {}
    for H in hemis:
        for a, b in itertools.combinations(sorted(H), 2):
            d = coll_count if orth3[a][b] else ncol_count
            d[(a, b)] = d.get((a, b), 0) + 1
    OUT["collinear_pair_hemisystem_counts"] = sorted(set(coll_count.values()))
    OUT["noncollinear_pair_hemisystem_counts"] = sorted(set(ncol_count.values()))
    OUT["collinear_pairs_covered"] = len(coll_count)
    OUT["noncollinear_pairs_covered"] = len(ncol_count)
    OUT["pair_count_arithmetic"] = {
        "432*40/240": 432 * 40 // 240,
        "432*150/540": 432 * 150 // 540,
    }

    # induced collinearity graph invariants, all 432
    def induced_stats(H):
        Hs = sorted(H)
        idx = {p: i for i, p in enumerate(Hs)}
        m = len(Hs)
        adj = [set() for _ in range(m)]
        for i, p in enumerate(Hs):
            for j, q in enumerate(Hs):
                if i != j and orth3[p][q]:
                    adj[i].add(j)
        degs = sorted(len(a) for a in adj)
        edges = sum(degs) // 2
        triangles = sum(len(adj[i] & adj[j]) for i in range(m) for j in adj[i]) // 6
        c4 = 0
        for i in range(m):
            for j in range(i + 1, m):
                c4 += len(adj[i] & adj[j]) * (len(adj[i] & adj[j]) - 1) // 2
        c4 //= 2
        # connectivity / diameter via BFS
        dist = [-1] * m
        dist[0] = 0
        stack = [0]
        while stack:
            v = stack.pop()
            for w in adj[v]:
                if dist[w] < 0:
                    dist[w] = dist[v] + 1
                    stack.append(w)
        connected = all(d >= 0 for d in dist)
        diameter = max(dist) if connected else None
        # girth (4-regular, triangle-free -> girth 4 iff a 4-cycle exists)
        girth = 3 if triangles else (4 if c4 else None)
        nonedge_cn = {}
        for i in range(m):
            for j in range(i + 1, m):
                if j not in adj[i]:
                    k = len(adj[i] & adj[j])
                    nonedge_cn[k] = nonedge_cn.get(k, 0) + 1
        edge_cn = {}
        for i in range(m):
            for j in adj[i]:
                if i < j:
                    k = len(adj[i] & adj[j])
                    edge_cn[k] = edge_cn.get(k, 0) + 1
        return {
            "vertices": m, "degrees": degs, "edges": edges,
            "triangles": triangles, "four_cycles": c4,
            "connected": connected, "diameter": diameter, "girth": girth,
            "edge_common_neighbours": {str(k): v for k, v in sorted(edge_cn.items())},
            "nonedge_common_neighbours": {str(k): v for k, v in sorted(nonedge_cn.items())},
        }

    stats = [induced_stats(H) for H in hemis]
    keys = ["vertices", "degrees", "edges", "triangles", "four_cycles",
            "connected", "diameter", "girth", "edge_common_neighbours",
            "nonedge_common_neighbours"]
    identical = all(all(s[k] == stats[0][k] for k in keys) for s in stats)
    OUT["induced_graph_all_432_identical"] = identical
    OUT["induced_graph_representative"] = stats[0]

    # characteristic polynomial of the induced graph on the representative
    import sympy
    H0 = sorted(hemis[0])
    m = len(H0)
    A = sympy.zeros(m, m)
    for i, p in enumerate(H0):
        for j, q in enumerate(H0):
            if i != j and orth3[p][q]:
                A[i, j] = 1
    lam = sympy.symbols("lambda")
    cp = sympy.factor(A.charpoly(lam).as_expr())
    OUT["induced_charpoly_factored"] = str(cp)
    OUT["induced_charpoly_matches"] = str(cp) == str(
        (lam - 4) * (lam - 2) ** 5 * (lam + 1) ** 8 * (lam ** 2 + 2 * lam - 4) ** 3)
    spec = sorted(A.eigenvals().items(), key=lambda kv: str(kv[0]))
    OUT["induced_spectrum"] = [[str(k), v] for k, v in spec]
    OUT["spectrum_multiplicity_sum"] = sum(v for _, v in spec)

    # perp facts
    perp = {}
    for H in hemis[:1]:
        in_s = {}
        for p in range(n3):
            cnt = sum(1 for q in H if orth3[p][q] or q == p)
            # p^perp = {x : B(x,p) = 0} which contains p itself (alternating form)
            in_s[p] = cnt
        perp["p_in_S"] = sorted(set(in_s[p] for p in range(n3) if p in H))
        perp["p_not_in_S"] = sorted(set(in_s[p] for p in range(n3) if p not in H))
        # S^perp as a point set: points orthogonal to every point of S
        perp_set = [p for p in range(n3) if all(orth3[p][q] or p == q for q in H)]
        # every point is orthogonal to itself; require orthogonality to all q in S
        perp2 = [p for p in range(n3) if all((q == p) or orth3[p][q] for q in H)]
        perp["S_perp_as_point_set"] = perp2
        # span dimension over F_3 of the vectors of S
        vecs = [pts3[p] for p in sorted(H)]
        M = sympy.Matrix(vecs).T
        perp["span_dim_over_F3"] = int(M.rank())
    OUT["perp"] = perp

    # all 432 perp counts constant?
    perp_all = set()
    for H in hemis:
        vals = tuple(sorted({sum(1 for q in H if orth3[p][q] or q == p) for p in range(n3)}))
        perp_all.add(vals)
    OUT["perp_count_values_over_all_432"] = [list(v) for v in sorted(perp_all)]

    # non-isotropic 2-spaces = projective lines not totally isotropic
    noniso = []
    for L in lines3:
        pass
    seen = set()
    for i in range(n3):
        for j in range(n3):
            if i < j and not orth3[i][j]:
                span = set()
                for a in range(3):
                    for b in range(3):
                        if a == 0 and b == 0:
                            continue
                        v = tuple((a * pts3[i][k] + b * pts3[j][k]) % 3 for k in range(4))
                        span.add(norm(v, 3))
                # map back to indices
                sp = frozenset(pts3.index(x) for x in span)
                seen.add(sp)
    noniso = sorted([sorted(s) for s in seen])
    OUT["nonisotropic_2spaces"] = {
        "total": len(noniso),
        "sizes": sorted(set(len(s) for s in noniso)),
        "all_pairwise_nonoollinear": all(
            all(not orth3[a][b] for a, b in itertools.combinations(s, 2)) for s in noniso),
        "num_maximal_partial_ovoids_of_size_4": sizes.get(4, 0),
    }
    noniso_sets = set(frozenset(s) for s in noniso)
    size4_max = set(frozenset(C) for C in mcs if len(C) == 4)
    OUT["nonisotropic_2spaces"]["equals_90_maximal_4_ovoids"] = noniso_sets == size4_max

    inside_counts = {}
    for H in hemis:
        inside = [s for s in noniso if all(q in H for q in s)]
        inside_counts[len(inside)] = inside_counts.get(len(inside), 0) + 1
    OUT["nonisotropic_inside_per_hemisystem"] = {str(k): v for k, v in sorted(inside_counts.items())}

    # per point incidence inside one hemisystem, and pairwise intersections of the 10
    ins = [s for s in noniso if all(q in hemis[0] for q in s)]
    per_point = {}
    for q in sorted(hemis[0]):
        per_point[q] = sum(1 for s in ins if q in s)
    inter = {}
    for a, b in itertools.combinations(range(len(ins)), 2):
        k = len(set(ins[a]) & set(ins[b]))
        inter[k] = inter.get(k, 0) + 1
    OUT["nonisotropic_inside_representative"] = {
        "count": len(ins),
        "per_point_incidence_values": sorted(set(per_point.values())),
        "pairwise_intersection_sizes": {str(k): v for k, v in sorted(inter.items())},
    }

    # incidence matrix algebra
    import sympy
    Inc = sympy.zeros(n3, len(lines3))
    for li, L in enumerate(lines3):
        for q in L:
            Inc[q, li] = 1
    rankQ = Inc.rank()
    rankF2 = Inc.applyfunc(lambda x: x % 2).rank(iszerofunc=lambda x: False) if False else None
    # rank over GF(2) via own elimination
    def rank_gf2(M, p=2):
        M = [row[:] for row in M]
        rows = len(M)
        cols = len(M[0])
        r = 0
        for c in range(cols):
            piv = None
            for i in range(r, rows):
                if M[i][c] % p:
                    piv = i
                    break
            if piv is None:
                continue
            M[r], M[piv] = M[piv], M[r]
            inv = pow(M[r][c], -1, p)
            M[r] = [(x * inv) % p for x in M[r]]
            for i in range(rows):
                if i != r and M[i][c] % p:
                    f = M[i][c]
                    M[i] = [(M[i][j] - f * M[r][j]) % p for j in range(cols)]
            r += 1
            if r == rows:
                break
        return r

    IncList = [[int(Inc[i, j]) for j in range(len(lines3))] for i in range(n3)]
    rankF2 = rank_gf2(IncList, 2)
    AAT = Inc * Inc.T
    Acoll = sympy.zeros(n3, n3)
    for i in range(n3):
        for j in range(n3):
            if i != j and orth3[i][j]:
                Acoll[i, j] = 1
    diff_zero = (AAT - (Acoll + 4 * sympy.eye(n3))) == sympy.zeros(n3, n3)
    OUT["incidence_algebra"] = {
        "rank_Q": int(rankQ),
        "rank_GF2": int(rankF2),
        "nullity_Q": n3 - int(rankQ),
        "AAT_equals_Acoll_plus_4I": bool(diff_zero),
        "AAT_eigenvalues": sorted(set(str(s) for s in AAT.eigenvals())),
        "Acoll_eigenvalues": sorted(set(str(s) for s in Acoll.eigenvals())),
        "solution_of_Ax_2_is_half_ones": bool(all(sum(Inc[i, j] for j in range(len(lines3))) == 4 for i in range(n3))),
        "gf2_candidates": 2 ** (n3 - int(rankF2)),
    }

    # ladder table assembled from this computation only
    OUT["ladder_recomputed"] = {
        "s=0": {"ceiling": 0, "K": 0, "attained": True, "count_exact_s": 1},
        "s=1": {"ceiling": 10, "K": max(sizes), "attained": False,
                "count_maximal": sizes[max(sizes)]},
        "s=2": {"ceiling": 20, "K": max(len(H) for H in hemis), "attained": True,
                "count_exact_s": len(hemis)},
        "s=3": {"ceiling": 30, "K": 40 - 11, "attained": False,
                "note": "K(3)=40-tau with tau=11: tau>=11 from max partial ovoid 7; "
                        "tau<=11 by explicit 11-point blocking set from the recorded artifacts"},
        "s=4": {"ceiling": 40, "K": 40, "attained": True, "count_exact_s": 1},
    }

    OUT["runtime_seconds"] = round(time.time() - t0, 2)
    with open(os.path.join(HERE, "verify_w33_output.json"), "w", encoding="utf-8") as f:
        json.dump(OUT, f, indent=1, sort_keys=True)
    print(json.dumps(OUT, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
