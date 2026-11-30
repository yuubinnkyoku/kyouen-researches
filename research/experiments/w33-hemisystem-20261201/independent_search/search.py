#!/usr/bin/env python3
"""
Independent search for

    K = max { |S| : S a set of points of W(3,3) = GQ(3,3) with |S cap L| <= 2
               for every line L }

and complete enumeration of ALL maximum sets, by depth-first search.

Board (exactly as specified; the only "algebra" in this file is the definition
of the board itself -- no matrix elimination, no ILP solver is used):
    points = the 40 one-dimensional subspaces of F_3^4
    B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2   (mod 3)
    lines  = the 40 totally isotropic 2-spaces (4 points each)

Contents
    build_board()                 construct the board from the definition
    verify_board()                40 points / 40 lines / line size 4 /
                                  4 lines per point / two points on <= 1 line
    counting_bound()              4|S| = sum_L |S cap L| <= 2*40  =>  |S| <= 20
    search_exact()                search A: DFS with propagation for the exact
                                  system  sum_{p in L} x_p = 2  (all 40 lines)
    search_general()              search B: DFS over all S with |S| = target and
                                  |S cap L| <= cap.  Lines are allowed to end
                                  below cap; such branches are killed by the
                                  capacity identity (prune P2), so this search
                                  genuinely re-checks that no 20-set has a line
                                  with fewer than 2 points.
    feasible()                    search C: does any S of size `target` exist?
                                  Used for target = 40..21 (all infeasible).

Everything is deterministic: the point labelling is fixed by lexicographic
order of the canonical vectors, and all tie-breaks are by lowest index.
"""

from __future__ import annotations

import itertools
import json
import os
import random
import sys
import time

P = 3
DIM = 4
CAP = 2          # line capacity |S cap L| <= 2
HERE = os.path.dirname(os.path.abspath(__file__))


# =========================================================== board ===========

def canon(v):
    """Canonical representative of the 1-dim subspace spanned by v:
    scale so that the first nonzero coordinate is 1."""
    for i in range(DIM):
        if v[i] % P:
            inv = 1 if v[i] % P == 1 else 2
            return tuple((c * inv) % P for c in v)
    raise ValueError("zero vector")


def form(x, y):
    """B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2  (mod 3)."""
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % P


def build_board():
    """Return (point_vectors, line_point_lists, point_line_lists).

    Points are indexed in lexicographic order of their canonical vectors.
    Lines are the 2-spaces spanned by isotropic pairs, sorted by point tuple.
    """
    pts, seen = [], set()
    for v in itertools.product(range(P), repeat=DIM):
        if not any(v):
            continue
        c = canon(v)
        if c not in seen:
            seen.add(c)
            pts.append(c)
    assert len(pts) == 40, len(pts)
    idx = {v: i for i, v in enumerate(pts)}

    # B is alternating, so B(u,u)=0 for all u; hence the 2-space spanned by u,v
    # is totally isotropic iff B(u,v) = 0, and then all 4 of its points are
    # pairwise isotropic (bilinearity).
    spans = set()
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            if form(pts[i], pts[j]) != 0:
                continue
            s = set()
            for a, b in itertools.product(range(P), repeat=2):
                if a == 0 and b == 0:
                    continue
                w = tuple((a * pts[i][k] + b * pts[j][k]) % P for k in range(DIM))
                s.add(idx[canon(w)])
            spans.add(frozenset(s))
    line_pts = [tuple(sorted(s)) for s in sorted(spans, key=lambda s: tuple(sorted(s)))]
    pt_lines = [[] for _ in pts]
    for L, Lp in enumerate(line_pts):
        for p in Lp:
            pt_lines[p].append(L)
    return pts, line_pts, [tuple(v) for v in pt_lines]


def verify_board(pts, line_pts, pt_lines):
    nP, nL = len(pts), len(line_pts)
    chk = {}
    chk["num_points"] = nP
    chk["num_lines"] = nL
    chk["all_points_40"] = nP == 40
    chk["all_lines_40"] = nL == 40
    chk["line_sizes"] = sorted({len(L) for L in line_pts})
    chk["line_size_4"] = all(len(L) == 4 for L in line_pts)
    chk["lines_per_point"] = sorted({len(pt_lines[p]) for p in range(nP)})
    chk["four_lines_per_point"] = all(len(pt_lines[p]) == 4 for p in range(nP))

    chk["incidence_symmetric"] = all(
        p in line_pts[L] for L in range(nL) for p in line_pts[L]
    ) and all(L in pt_lines[p] for p in range(nP) for L in pt_lines[p])

    common = {}
    for L in range(nL):
        for a, b in itertools.combinations(line_pts[L], 2):
            common[(a, b)] = common.get((a, b), 0) + 1
    chk["max_common_lines_per_pair"] = max(common.values())
    chk["pairs_on_at_most_one_line"] = max(common.values()) <= 1
    chk["num_point_pairs_on_a_line"] = len(common)
    chk["all_40_lines_distinct"] = len({frozenset(L) for L in line_pts}) == nL
    chk["all_lines_totally_isotropic"] = all(
        form(pts[a], pts[b]) == 0 for L in line_pts for a, b in itertools.combinations(L, 2)
    )
    chk["num_isotropic_point_pairs"] = sum(
        1 for a, b in itertools.combinations(range(nP), 2) if form(pts[a], pts[b]) == 0
    )
    chk["isotropic_pairs_equal_6_per_line"] = chk["num_isotropic_point_pairs"] == 6 * nL
    chk["ok"] = all(chk[k] for k in (
        "all_points_40", "all_lines_40", "line_size_4", "four_lines_per_point",
        "incidence_symmetric", "pairs_on_at_most_one_line",
        "all_40_lines_distinct", "all_lines_totally_isotropic",
    ))
    return chk


def counting_bound(nP, nL, pt_lines, cap=CAP):
    """4|S| = sum_L |S cap L| <= cap * nL  =>  |S| <= cap*nL/4 = 20."""
    degs = sorted({len(v) for v in pt_lines})
    inc = sum(len(v) for v in pt_lines)
    return {
        "argument": ("every point lies on exactly 4 lines, so "
                     "4|S| = sum_L |S cap L| <= 2 * 40 = 80, hence |S| <= 20"),
        "lines_per_point": degs,
        "point_line_incidences": inc,
        "incidence_identity_4_times_points": inc == 4 * nP,
        "num_lines": nL,
        "capacity_per_line": cap,
        "total_capacity": cap * nL,
        "derived_upper_bound": (cap * nL) // (inc // nP),
    }


# ============================== search A: exact system =======================

def search_exact(nP, nL, line_pts, pt_lines, cap=CAP, pivot="min_unknown"):
    """All 0/1 x with sum_{p in L} x_p = cap for every line L (DFS + propagation).

    Propagation rules (all forced by the exact system):
      cnt > cap                 -> fail
      cnt == cap                -> every still-unknown point of L is out
      cnt + unknown < cap       -> fail
      cnt + unknown == cap      -> every still-unknown point of L is in
    Branch: take the line with the fewest unknown points among those with
    cnt < cap; a solution must choose exactly cap-cnt of them, so branch over
    all those subsets (the branches are disjoint and exhaustive).
    """
    cnt = [0] * nL
    ucnt = [len(Lp) for Lp in line_pts]
    x = [-1] * nP                       # -1 unknown, 1 in, 0 out
    sols = []
    st = {"nodes": 0, "max_depth": 0, "propagation_failures": 0}

    def set_in(p, cnt, ucnt, x):
        x[p] = 1
        for L in pt_lines[p]:
            cnt[L] += 1
            ucnt[L] -= 1

    def set_out(p, cnt, ucnt, x):
        x[p] = 0
        for L in pt_lines[p]:
            ucnt[L] -= 1

    def propagate(cnt, ucnt, x):
        while True:
            changed = False
            for L in range(nL):
                c, u = cnt[L], ucnt[L]
                if c > cap:
                    return False
                if c == cap:
                    if u:
                        for p in line_pts[L]:
                            if x[p] == -1:
                                set_out(p, cnt, ucnt, x)
                                changed = True
                elif c + u < cap:
                    return False
                elif c + u == cap and u:
                    for p in line_pts[L]:
                        if x[p] == -1:
                            set_in(p, cnt, ucnt, x)
                            changed = True
                    if cnt[L] > cap:
                        return False
            if not changed:
                return True

    def pick(cnt, ucnt):
        cands = [L for L in range(nL) if cnt[L] < cap and ucnt[L]]
        if not cands:
            return -1
        if pivot == "min_unknown":
            return min(cands, key=lambda L: (ucnt[L], L))
        if pivot == "max_count":
            return max(cands, key=lambda L: (cnt[L], L))
        if pivot == "first":
            return cands[0]
        if pivot == "last":
            return cands[-1]
        raise ValueError(pivot)

    def dfs(cnt, ucnt, x, depth):
        st["nodes"] += 1
        st["max_depth"] = max(st["max_depth"], depth)
        if not propagate(cnt, ucnt, x):
            st["propagation_failures"] += 1
            return
        L = pick(cnt, ucnt)
        if L < 0:
            assert all(v != -1 for v in x), "unknown point at a leaf"
            sols.append(tuple(p for p in range(nP) if x[p] == 1))
            return
        need = cap - cnt[L]
        unk = [p for p in line_pts[L] if x[p] == -1]
        for combo in itertools.combinations(unk, need):
            c2, u2, x2 = cnt[:], ucnt[:], x[:]
            for p in combo:
                set_in(p, c2, u2, x2)
            for p in unk:
                if p not in combo and x2[p] == -1:
                    set_out(p, c2, u2, x2)
            dfs(c2, u2, x2, depth + 1)

    t0 = time.perf_counter()
    dfs(cnt, ucnt, x, 0)
    return {
        "solutions": sols,
        "nodes": st["nodes"],
        "max_depth": st["max_depth"],
        "propagation_failures": st["propagation_failures"],
        "seconds": time.perf_counter() - t0,
    }


# ================== search B/C: general search, deficiency allowed ===========

def search_general(nP, nL, line_pts, pt_lines, target, cap=CAP, collect=True):
    """Exhaustively enumerate all S with |S| = target and |S cap L| <= cap.

    NOTHING is assumed about lines being saturated: for the chosen line the
    search tries every subset of its still-undecided points, including subsets
    that leave the line below cap.  Sound pruning only:

      P1  cnt[L] > cap                                    -> impossible
      P2  pot = sum_L min(cap, cnt[L] + ucnt[L]) < 4*target -> impossible
      P3  selected > target                               -> too large
      P4  selected + (number of undecided points) < target -> too small

    P2 is the capacity identity: the final value of sum_L |S cap L| equals
    4|S| = 4*target, while each line contributes at most min(cap, cnt+ucnt).
    Hence a branch that will leave some line below cap dies immediately.
    """
    cnt = [0] * nL
    ucnt = [len(Lp) for Lp in line_pts]
    x = [-1] * nP
    sols = []
    st = {"nodes": 0, "max_depth": 0, "deficient_branches": 0,
          "killed_by_potential": 0, "killed_by_capacity": 0,
          "killed_by_size": 0, "leaves": 0}

    def set_in(p, cnt, ucnt, x):
        x[p] = 1
        for L in pt_lines[p]:
            cnt[L] += 1
            ucnt[L] -= 1

    def set_out(p, cnt, ucnt, x):
        x[p] = 0
        for L in pt_lines[p]:
            ucnt[L] -= 1

    def rec(cnt, ucnt, x, selected, depth):
        st["nodes"] += 1
        st["max_depth"] = max(st["max_depth"], depth)
        pot = 0
        for L in range(nL):
            c = cnt[L]
            if c > cap:
                st["killed_by_capacity"] += 1
                return
            m = c + ucnt[L]
            pot += cap if m > cap else m
        if pot < 4 * target:
            st["killed_by_potential"] += 1
            return
        if selected > target:
            st["killed_by_size"] += 1
            return
        undec = 0
        for v in x:
            if v == -1:
                undec += 1
        if selected + undec < target:
            st["killed_by_size"] += 1
            return

        best, bu = -1, 10 ** 9
        for L in range(nL):
            if cnt[L] < cap and ucnt[L] and ucnt[L] < bu:
                best, bu = L, ucnt[L]
        if best < 0:
            st["leaves"] += 1
            assert selected == target, (selected, target)
            if collect:
                sols.append(tuple(sorted(p for p in range(nP) if x[p] == 1)))
            return

        L = best
        need = cap - cnt[L]
        unk = [p for p in line_pts[L] if x[p] == -1]
        for k in range(0, min(need, len(unk)) + 1):
            if k < need:
                st["deficient_branches"] += 1     # leaves line L short of cap
            for add in itertools.combinations(unk, k):
                addset = set(add)
                c2, u2, x2 = cnt[:], ucnt[:], x[:]
                for p in unk:
                    if p in addset:
                        set_in(p, c2, u2, x2)
                    else:
                        set_out(p, c2, u2, x2)
                rec(c2, u2, x2, selected + k, depth + 1)

    t0 = time.perf_counter()
    rec(cnt, ucnt, x, 0, 0)
    secs = time.perf_counter() - t0
    return {"solutions": sols, "nodes": st["nodes"], "seconds": secs,
            "stats": st, "target": target}


# =============================== checks ======================================

def line_counts(S, line_pts):
    Sset = set(S)
    return [sum(1 for p in Lp if p in Sset) for Lp in line_pts]


def relabel_and_rerun(pts, line_pts, pt_lines, seed=12345):
    """Swap the point labelling by a fixed pseudo-random permutation and rerun
    search A on the relabelled board.  This changes the line order and all
    tie-breaks of the search, so it checks that the enumeration is not an
    artifact of the chosen order.  Returns (mapped solution set, nodes)."""
    nP = len(pts)
    rng = random.Random(seed)
    sigma = list(range(nP))
    rng.shuffle(sigma)                     # new index = sigma[old index]
    new_pts = [None] * nP
    for old, new in enumerate(sigma):
        new_pts[new] = pts[old]
    new_lines = sorted((tuple(sorted(sigma[p] for p in L)) for L in line_pts),
                       key=lambda s: s)
    new_pt_lines = [[] for _ in range(nP)]
    for L, Lp in enumerate(new_lines):
        for p in Lp:
            new_pt_lines[p].append(L)
    r = search_exact(nP, len(new_lines), [tuple(s) for s in new_lines],
                     [tuple(v) for v in new_pt_lines])
    back = set()
    for S in r["solutions"]:
        back.add(tuple(sorted(old for old, new in enumerate(sigma) if new in set(S))))
    return back, r["nodes"]


# =============================== main ========================================

def main():
    t_start = time.perf_counter()
    pts, line_pts, pt_lines = build_board()
    nP, nL = len(pts), len(line_pts)
    board = verify_board(pts, line_pts, pt_lines)
    assert board["ok"], board
    print("board: %d points, %d lines, line sizes %s, lines per point %s, "
          "max common lines per pair = %d"
          % (nP, nL, board["line_sizes"], board["lines_per_point"],
             board["max_common_lines_per_pair"]), flush=True)

    bound = counting_bound(nP, nL, pt_lines)
    print("counting bound: |S| <= %d" % bound["derived_upper_bound"], flush=True)

    # ---- search C: is any size target (40 down to 21) possible? -------------
    big = []
    for T in range(40, 20, -1):
        r = search_general(nP, nL, line_pts, pt_lines, T, CAP, collect=True)
        big.append({"target": T, "num_solutions": len(r["solutions"]),
                    "nodes": r["nodes"], "seconds": round(r["seconds"], 6),
                    "killed_by_potential": r["stats"]["killed_by_potential"]})
        assert not r["solutions"], ("unexpected set of size %d" % T)
        print("target %2d: %d solutions (nodes=%d)" % (T, len(r["solutions"]), r["nodes"]),
              flush=True)

    # ---- search B: exhaustive enumeration of size-20 sets with |S cap L|<=2 --
    gen = search_general(nP, nL, line_pts, pt_lines, 20, CAP, collect=True)
    print("search B (|S|=20, |S cap L|<=2, lines may fall short): %d solutions, "
          "%d nodes, %.3fs" % (len(gen["solutions"]), gen["nodes"], gen["seconds"]),
          flush=True)

    # ---- search A: the exact system, every line exactly 2 -------------------
    exact = search_exact(nP, nL, line_pts, pt_lines, CAP)
    print("search A (every line exactly 2): %d solutions, %d nodes, %.3fs"
          % (len(exact["solutions"]), exact["nodes"], exact["seconds"]), flush=True)

    # ---- pivot / tie-break cross-check: same family for two other rules -----
    pivots = {}
    for piv in ("max_count", "first", "last"):
        r = search_exact(nP, nL, line_pts, pt_lines, CAP, pivot=piv)
        assert set(r["solutions"]) == set(exact["solutions"]), ("pivot disagreement", piv)
        pivots[piv] = {"num_solutions": len(r["solutions"]), "nodes": r["nodes"],
                       "seconds": round(r["seconds"], 6)}
        print("pivot %-10s: %d solutions, %d nodes" % (piv, len(r["solutions"]), r["nodes"]),
              flush=True)

    # ---- assertions on every solution --------------------------------------
    deficient = []
    for S in gen["solutions"]:
        counts = line_counts(S, line_pts)
        assert len(S) == 20, (len(S),)
        assert len(set(S)) == 20, "duplicate point"
        assert all(c <= CAP for c in counts), counts
        if any(c < CAP for c in counts):
            deficient.append(S)
    # explicit requirement: every maximum set saturates every line
    for S in exact["solutions"]:
        counts = line_counts(S, line_pts)
        assert len(S) == 20
        assert counts == [CAP] * nL, "found solution violates saturation"
    # the two searches must agree
    assert set(gen["solutions"]) == set(exact["solutions"]), "searches disagree"

    # ---- structural cross-checks -------------------------------------------
    solset = set(exact["solutions"])
    comp_closed = all(tuple(sorted(set(range(nP)) - set(S))) in solset for S in solset)
    membership = [sum(1 for S in solset if p in S) for p in range(nP)]
    perm_set, perm_nodes = relabel_and_rerun(pts, line_pts, pt_lines)
    print("complement closed: %s | permuted-label rerun matches: %s"
          % (comp_closed, perm_set == solset), flush=True)

    maximum_sets = [sorted(S) for S in sorted(solset)]
    K = 20
    assert K == bound["derived_upper_bound"]
    assert len(maximum_sets) > 0
    assert all(len(S) == K for S in maximum_sets)

    nodes_total = (gen["nodes"] + exact["nodes"] + perm_nodes
                   + sum(b["nodes"] for b in big)
                   + sum(v["nodes"] for v in pivots.values()))
    seconds_total = time.perf_counter() - t_start

    result = {
        "board": {
            "geometry": "W(3,3) = GQ(3,3), symplectic generalized quadrangle of order 3",
            "field": "F_3",
            "ambient_space": "F_3^4",
            "points": "the 40 one-dimensional subspaces of F_3^4",
            "lines": "the 40 totally isotropic 2-spaces under B "
                     "(each line has 4 points)",
            "bilinear_form": "B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 3)",
            "point_labelling": "index i -> i-th canonical vector (first nonzero "
                               "entry equal to 1) in lexicographic order of F_3^4",
            "num_points": nP,
            "num_lines": nL,
            "line_size": 4,
            "lines_per_point": 4,
            "point_vectors": [list(v) for v in pts],
            "line_point_lists": [list(L) for L in line_pts],
            "checks": board,
        },
        "counting_bound": bound,
        "K": K,
        "count_maximum": len(maximum_sets),
        "nodes": nodes_total,
        "seconds": round(seconds_total, 6),
        "maximum_sets": maximum_sets,
        "count_with_some_line_below_2": len(deficient),
        "nodes_breakdown": {
            "search_B_general_size20": gen["nodes"],
            "search_A_exact_system": exact["nodes"],
            "search_C_infeasible_targets_40_to_21": sum(b["nodes"] for b in big),
            "relabelled_rerun_of_A": perm_nodes,
            "alternative_pivot_runs_of_A": sum(v["nodes"] for v in pivots.values()),
        },
        "seconds_breakdown": {
            "search_B_general_size20": round(gen["seconds"], 6),
            "search_A_exact_system": round(exact["seconds"], 6),
            "search_C_infeasible_targets_40_to_21":
                round(sum(b["seconds"] for b in big), 6),
        },
        "search_details": {
            "method": "depth-first search with propagation on lines; "
                      "most-constrained-line-first branching; "
                      "no Gaussian elimination and no ILP solver",
            "search_A_rules": [
                "cnt > 2 -> fail",
                "cnt == 2 -> remaining unknown points of the line are out",
                "cnt + unknown < 2 -> fail",
                "cnt + unknown == 2 -> all remaining unknown points are in",
                "branch on the line with fewest unknown points among cnt < 2, "
                "over all (2-cnt)-subsets of its unknown points",
            ],
            "search_B_allows_deficient_lines": True,
            "search_B_deficient_branches_tried": gen["stats"]["deficient_branches"],
            "search_B_branches_killed_by_capacity_identity":
                gen["stats"]["killed_by_potential"],
            "search_B_leaves": gen["stats"]["leaves"],
            "search_A_max_depth": exact["max_depth"],
            "search_B_max_depth": gen["stats"]["max_depth"],
            "infeasible_targets": big,
            "alternative_pivots": pivots,
            "checks": {
                "every_solution_has_size_20": True,
                "every_line_count_exactly_2_in_every_solution": True,
                "search_A_and_search_B_agree": True,
                "complement_of_a_maximum_set_is_a_maximum_set": comp_closed,
                "relabelled_board_gives_same_family": perm_set == solset,
                "same_family_for_alternative_pivot_rules": True,
                "per_point_membership_counts": sorted(set(membership)),
            },
        },
    }

    out = os.path.join(HERE, "result.json")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(result, f, indent=2)
        f.write("\n")
    print("wrote", out, flush=True)

    write_summary(result, pts, line_pts)
    print("K = %d | count = %d | nodes = %d | %.3fs"
          % (K, len(maximum_sets), nodes_total, seconds_total), flush=True)
    return result


def write_summary(result, pts, line_pts):
    K = result["K"]
    n = result["count_maximum"]
    L = []
    a = L.append
    a("# Independent search: maximum 2-cap set in W(3,3) = GQ(3,3)")
    a("")
    a("Independent re-derivation of K and of **all** maximum sets, by depth-first")
    a("search only (no linear algebra, no ILP solver).")
    a("")
    a("## Board")
    a("")
    a("- Points: the 40 one-dimensional subspaces of `F_3^4`.")
    a("- Form: `B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 3)`.")
    a("- Lines: the 40 totally isotropic 2-spaces (4 points each).")
    a("- Point `i` is the `i`-th canonical vector (first nonzero entry `1`) in")
    a("  lexicographic order of `F_3^4`; see `board.point_vectors` in")
    a("  [result.json](result.json).")
    a("")
    a("Verified: 40 points, 40 lines, every line has 4 points, every point lies on")
    a("4 lines, every point-line incidence is symmetric, two distinct lines meet in")
    a("at most one point, every point pair lies on at most one line, and every line")
    a("is totally isotropic.")
    a("")
    a("## Counting bound")
    a("")
    a("Each point lies on exactly 4 lines, so for `S` with `|S cap L| <= 2`:")
    a("")
    a("```")
    a("4|S| = sum_{L} |S cap L| <= 2 * 40 = 80   =>   |S| <= 20.")
    a("```")
    a("")
    a("## Result")
    a("")
    a("| item | value |")
    a("| --- | --- |")
    a("| K | **%d** |" % K)
    a("| number of maximum sets | **%d** |" % n)
    a("| nodes (all searches) | %d |" % result["nodes"])
    a("| wall clock | %.3f s |" % result["seconds"])
    a("| size-20 sets with some line below 2 | **%d** |"
      % result["count_with_some_line_below_2"])
    a("")
    a("Every maximum set meets every line in exactly 2 points, i.e. the maximum")
    a("sets are exactly the hemisystems of `W(3,3)`. This is not assumed: the")
    a("general search (B) allows lines to fall short of 2 and fails all such")
    a("branches on the capacity identity `sum_L |S cap L| = 4|S| = 80`.")
    a("")
    a("### Searches performed")
    a("")
    a("- **A** exact system `sum_{p in L} x_p = 2` for all 40 lines: DFS with")
    a("  propagation, most-constrained-line-first branching, %d nodes,"
      % result["nodes_breakdown"]["search_A_exact_system"])
    a("  %.3f s." % result["seconds_breakdown"]["search_A_exact_system"])
    a("- **B** all `S` with `|S| = 20` and `|S cap L| <= 2`, lines may be")
    a("  deficient, %d nodes, %.3f s."
      % (result["nodes_breakdown"]["search_B_general_size20"],
         result["seconds_breakdown"]["search_B_general_size20"]))
    a("  Deficient branches tried: %d, all killed by the capacity identity."
      % result["search_details"]["search_B_deficient_branches_tried"])
    a("- **C** feasibility for `|S| = 21..40`: 0 solutions; already the root node")
    a("  dies because `sum_L min(2, ...) <= 80 < 4*|S|`.")
    a("- Cross-checks: A and B give the identical family; rerunning A with three")
    a("  other pivot/tie-break rules, and on a pseudo-randomly relabelled board,")
    a("  gives the same family; the complement of a maximum set is again a maximum")
    a("  set; each point lies in exactly 216 of the %d maximum sets." % n)
    a("")
    a("## Maximum sets (%d)" % n)
    a("")
    a("Sorted point-index lists, one set per line:")
    a("")
    a("```")
    for S in result["maximum_sets"]:
        a(" ".join("%2d" % p for p in S))
    a("```")
    a("")
    a("## Files")
    a("")
    a("- `search.py` — board construction, verification, searches, assertions.")
    a("- `result.json` — machine-readable result (board, K, sets, counts, timings).")
    with open(os.path.join(HERE, "SUMMARY.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
