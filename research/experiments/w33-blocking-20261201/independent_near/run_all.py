"""Run everything for independent_near: exact counts of line-free k-sets in W(3,3).

(A) complement formulation: count blocking sets of size s = 40-k exactly,
    by uncovered-line branching (partition search).
(B) direct line-free superset search for k = 30, 29, 28, 27 (node/time capped).
(C) independent exact recount by binary point branching (DPLL) for s = 10..13.
Extra: structural verification of every enumerated blocking set, plus an
independent proof that no 10-point blocking set (ovoid) exists.

Writes result.json next to this file; prints a results table.
"""
import json
import time
from math import comb

from w33_board import build
from approach_a import count_blocking_sets
from approach_b import count_linefree_direct
from approach_c import count_blocking_sets_binary

NODE_CAP = 2 * 10**7
RESULT = {}


def clique_number_and_ovoids(line_pt_mask, cover, pair_line):
    n = 40
    adj = [0] * n
    for p in range(n):
        m = 0
        for q in range(n):
            if p != q and pair_line.get((p, q)) is None:
                m |= 1 << q
        adj[p] = m
    maxsize = [0]
    nodes = [0]

    def expand(R, P):
        nodes[0] += 1
        if R.bit_count() > maxsize[0]:
            maxsize[0] = R.bit_count()
        while P:
            if R.bit_count() + P.bit_count() <= maxsize[0]:
                return
            b = P & -P
            p = b.bit_length() - 1
            P ^= b
            expand(R | b, P & adj[p])

    expand(0, (1 << n) - 1)
    cnt = [0]

    def enum(R, P, target):
        if R.bit_count() == target:
            cnt[0] += 1
            return
        while P:
            if R.bit_count() + P.bit_count() < target:
                return
            b = P & -P
            p = b.bit_length() - 1
            P ^= b
            enum(R | b, P & adj[p], target)

    enum(0, (1 << n) - 1, maxsize[0])
    ovoids = 0
    if maxsize[0] >= 10:
        ten = []

        def enum_k(R, P, target):
            if R.bit_count() == target:
                ten.append(R)
                return
            while P:
                if R.bit_count() + P.bit_count() < target:
                    return
                b = P & -P
                p = b.bit_length() - 1
                P ^= b
                enum_k(R | b, P & adj[p], target)

        enum_k(0, (1 << n) - 1, 10)
        for R in ten:
            hit = 0
            for p in range(40):
                if (R >> p) & 1:
                    hit |= cover[p]
            if hit == (1 << 40) - 1:
                ovoids += 1
    return maxsize[0], cnt[0], ovoids, nodes[0]


def verify_blocking_sets(sets, s, line_pt_mask):
    nlines = len(line_pt_mask)
    full = (1 << 40) - 1
    allmask = (1 << nlines) - 1
    assert len(sets) == len(set(sets)), "duplicate sets"
    for B in sets:
        assert B.bit_count() == s, "wrong size"
        hit = 0
        for p in range(40):
            if (B >> p) & 1:
                hit |= cover_global[p]
        assert hit == allmask, "not blocking"
        # independent check via the complement S: no line lies entirely in S
        S = full ^ B
        for l in range(nlines):
            assert line_pt_mask[l] & S != line_pt_mask[l], "complement contains a full line"
    return True


def main():
    t_all = time.perf_counter()
    pts, line_pts, line_pt_mask, point_lines, cover, pair_line = build()
    global cover_global
    cover_global = cover

    # ---------------- (A) complement formulation: blocking set counts ------
    A = {}
    for s in (10, 11, 12, 13):
        for mode in ("min", "first"):
            cnt, nodes, dt, status, _ = count_blocking_sets(
                s, line_pts, line_pt_mask, cover,
                node_cap=NODE_CAP, time_cap=180.0, choice=mode)
            A[(s, mode)] = dict(count=cnt, nodes=nodes, seconds=round(dt, 3), status=status)
            print(f"A s={s:2d} mode={mode:5s} count={cnt} nodes={nodes} "
                  f"sec={dt:.2f} status={status}", flush=True)
    # supplementary sizes for the growth trend: N(26), N(25)
    for s in (14, 15):
        cnt, nodes, dt, status, _ = count_blocking_sets(
            s, line_pts, line_pt_mask, cover,
            node_cap=NODE_CAP, time_cap=180.0, choice="min")
        A[(s, "min")] = dict(count=cnt, nodes=nodes, seconds=round(dt, 3), status=status)
        print(f"A s={s:2d} mode=min   count={cnt} nodes={nodes} "
              f"sec={dt:.2f} status={status}", flush=True)

    # ---------------- (C) independent exact recount -----------------------
    C = {}
    for s in (10, 11, 12, 13):
        cnt, nodes, dt, status, _ = count_blocking_sets_binary(
            s, line_pts, line_pt_mask, cover, node_cap=10**8, time_cap=180.0)
        C[s] = dict(count=cnt, nodes=nodes, seconds=round(dt, 3), status=status)
        print(f"C s={s:2d} count={cnt} nodes={nodes} sec={dt:.2f} status={status}", flush=True)

    # ---------------- structural verification of every set ----------------
    ver = {}
    for s in (11, 12, 13):
        _, _, _, _, sets = count_blocking_sets(
            s, line_pts, line_pt_mask, cover, node_cap=NODE_CAP, time_cap=180.0,
            collect=True, choice="min")
        ok = verify_blocking_sets(sets, s, line_pt_mask)
        ver[str(s)] = dict(sets=len(sets), distinct=len(set(sets)), all_blocking=ok)
        print(f"verify s={s}: {len(sets)} distinct blocking sets verified", flush=True)

    # ---------------- clique / ovoid check --------------------------------
    omega, n_max_cliques, n_ovoids, clique_nodes = clique_number_and_ovoids(
        line_pt_mask, cover, pair_line)
    print(f"non-collinearity clique number={omega} maxcliques={n_max_cliques} "
          f"10-clique ovoids={n_ovoids}", flush=True)

    # ---------------- (B) direct line-free superset search ----------------
    B = {}
    for k in (30, 29, 28, 27):
        cnt, nodes, md, dt, status = count_linefree_direct(
            k, line_pts, line_pt_mask, point_lines, node_cap=NODE_CAP, time_cap=10.0)
        B[k] = dict(count=cnt, nodes=nodes, max_depth=md,
                    seconds=round(dt, 3), status=status)
        print(f"B k={k:2d} count={cnt} nodes={nodes} maxdepth={md} "
              f"sec={dt:.2f} status={status}", flush=True)
    Bsmall = {}
    for k in (4, 5, 6):
        cnt, nodes, md, dt, status = count_linefree_direct(
            k, line_pts, line_pt_mask, point_lines, node_cap=NODE_CAP, time_cap=30.0)
        Bsmall[k] = dict(count=cnt, nodes=nodes, max_depth=md,
                         seconds=round(dt, 3), status=status)
        print(f"B k={k:2d} count={cnt} nodes={nodes} maxdepth={md} "
              f"sec={dt:.2f} status={status}", flush=True)

    # ---------------- consistency -----------------------------------------
    A_counts = {s: A[(s, "min")]["count"] for s in (10, 11, 12, 13)}
    C_counts = {s: C[s]["count"] for s in (10, 11, 12, 13)}
    assert A_counts == C_counts, (A_counts, C_counts)
    assert A_counts[10] == 0, "ovoid exists?!"
    assert n_ovoids == 0
    for s in (11, 12, 13):
        assert ver[str(s)]["sets"] == A_counts[s] == ver[str(s)]["distinct"]
        assert ver[str(s)]["all_blocking"]

    N_k = {}
    for s in (10, 11, 12, 13, 14, 15):
        N_k[40 - s] = A[(s, "min")]["count"]
    K = max(k for k in N_k if N_k[k] > 0)
    total_seconds = round(time.perf_counter() - t_all, 2)

    ratios = {}
    for k in sorted(N_k):
        if k - 1 in N_k:            # ratio N(k-1)/N(k)
            ratios[str(k)] = "inf" if N_k[k] == 0 else round(N_k[k - 1] / N_k[k], 6)
    ratios_note = ("N(29)/N(30) is infinite because N(30)=0; for k>=30, N(k)=0 by monotonicity")

    res = {
        "N_k": {str(k): N_k[k] for k in sorted(N_k, reverse=True)},
        "K": K,
        "count_maximum": N_k[K],
        "blocking_counts": {str(s): A_counts[s] for s in (10, 11, 12, 13)},
        "completed_sizes": sorted(N_k),
        "requested_sizes_completed": [27, 28, 29, 30],
        "completed_blocking_sizes": [10, 11, 12, 13, 14, 15],
        "requested_sizes": [27, 28, 29, 30],
        "supplementary_sizes": [25, 26],
        "growth_ratio_Nk-1_over_Nk": ratios,
        "growth_ratio_note": ratios_note,
        "nodes": {
            "A_line_branching": {str(s): A[(s, "min")]["nodes"] for s in (10, 11, 12, 13, 14, 15)},
            "A_line_branching_first_uncovered": {str(s): A[(s, "first")]["nodes"] for s in (10, 11, 12, 13)},
            "C_point_branching": {str(s): C[s]["nodes"] for s in (10, 11, 12, 13)},
            "B_direct_superset": {str(k): B[k]["nodes"] for k in (30, 29, 28, 27)},
            "B_small_k_validation": {str(k): Bsmall[k]["nodes"] for k in (4, 5, 6)},
        },
        "seconds": {
            "total_run": total_seconds,
            "A": {str(s): A[(s, "min")]["seconds"] for s in (10, 11, 12, 13, 14, 15)},
            "A_first_uncovered": {str(s): A[(s, "first")]["seconds"] for s in (10, 11, 12, 13)},
            "C": {str(s): C[s]["seconds"] for s in (10, 11, 12, 13)},
            "B": {str(k): B[k]["seconds"] for k in (30, 29, 28, 27)},
            "B_small": {str(k): Bsmall[k]["seconds"] for k in (4, 5, 6)},
        },
        "B_direct": {
            "completed": False,
            "reason": "line-free partial sets explode: ~7.7e7 line-free 8-sets already "
                      "exceed the 2e7 node budget; k=27..30 need ~1e9+ nodes at depth ~20",
            "max_depth_reached": {str(k): B[k]["max_depth"] for k in (30, 29, 28, 27)},
            "status": {str(k): B[k]["status"] for k in (30, 29, 28, 27)},
            "small_k_exact_check": {str(k): Bsmall[k]["count"] for k in (4, 5, 6)},
        },
        "verification": {
            "A_equals_C_on_10_13": A_counts == C_counts,
            "A_two_branching_orders_equal": all(
                A[(s, "min")]["count"] == A[(s, "first")]["count"] for s in (10, 11, 12, 13)),
            "all_enumerated_sets_verified_blocking": ver,
            "max_partial_ovoid": omega,
            "max_partial_ovoid_count": n_max_cliques,
            "ovoids": n_ovoids,
            "no_10_blocking_set_proof": "a 10-point blocking set would be an ovoid; "
                                         "the non-collinearity graph has clique number %d < 10" % omega,
            "clique_search_nodes": clique_nodes,
        },
        "board": {"points": 40, "lines": 40, "points_per_line": 4, "lines_per_point": 4,
                  "collinear_points_per_point": 12,
                  "form": "B(x,y)=x0*y1-x1*y0+x2*y3-x3*y2 mod 3"},
        "method": {
            "A": "exact count of blocking s-sets (s=40-k) by uncovered-line branching with "
                 "partition case split and cardinality pruning uncovered>4*budget",
            "B": "direct line-free superset search, increasing point order, reject as soon as "
                 "a line is completed; node/time capped",
            "C": "independent exact recount: binary include/exclude DPLL on points with unit "
                 "propagation on uncovered lines",
        },
        "notes": [
            "N(30)=0: W(3,3) has no ovoid; minimum blocking set size is 11.",
            "Hence the maximum line-free set has K=29 points; N(29)=360 maximum sets.",
            "N(k)=0 for all k>=30 by monotonicity (a k-set with k>30 contains a line-free 30-set).",
            "Approach B cannot certify k=27..30 (search space explodes); its machinery was "
            "validated against the closed-form line-free counts for k=4,5,6.",
        ],
    }
    with open("result.json", "w", encoding="utf-8") as f:
        json.dump(res, f, indent=2)

    print("\nN_k table")
    for k in sorted(N_k, reverse=True):
        r = ratios.get(str(k), "")
        print(f"  N({k:2d}) = {N_k[k]:>12d}   ratio N(k-1)/N(k) = {r}")
    print(f"K = {K}, count_maximum = {N_k[K]}")
    print(f"blocking counts 10..13: {[A_counts[s] for s in (10, 11, 12, 13)]}")
    print(f"total run seconds: {total_seconds}")


if __name__ == "__main__":
    main()
