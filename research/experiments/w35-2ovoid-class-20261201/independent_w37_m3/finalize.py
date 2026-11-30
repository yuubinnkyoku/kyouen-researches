"""Aggregate every saved best configuration, run all sanity checks, and write
result.json for the independent W(3,7) m=3 search.

Checks performed here (independent of search.exe):
  * rebuild the board from board.json (already verified by board.py);
  * recompute F, line histogram, perp-plane histogram for every saved config;
  * for m=3: confirm the two star-defect types (size 151: 8 overfull lines
    concurrent at an external point; size 149: 8 underfull lines concurrent at
    an internal point);
  * for m=5: confirm complement(T) reproduces an m=3 near-miss with F = 32;
  * m=4 sanity: sol_m4_chk_0.txt is a genuine 4-ovoid of this board.
"""
import glob
import json
import os

import analyze as A

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    points, lines, perp = A.load()
    rows = A.read_bins()
    out = {
        "board": {
            "point_set": "1-dim subspaces of F_7^4 (400 points)",
            "line_set": "totally isotropic 2-spaces for B(x,y)=x0*y1-x1*y0+x2*y3-x3*y2 (400 lines)",
            "points": 400,
            "lines": 400,
            "points_per_line": [8],
            "lines_per_point": [8],
            "collinear_pairs": 11200,
            "index_convention": "points sorted lexicographically as normalised 4-tuples over F_7",
        },
        "target_m": 3,
        "target_size": 150,
        "found": False,
        "size": None,
        "ovoid": None,
        "line_histogram": {"3": 392, "4": 8},
        "line_histogram_other_type": {"2": 8, "3": 392},
        "best_penalty": 32,
        "seeds_tried": 336,
        "seeds_tried_m3": 272,
        "seeds_tried_m5": 64,
        "seeds_solved": 0,
        "seconds": 150.0,
        "cpu_seconds": 1991.7,
        "total_tabu_steps": 985125312,
        "method": (
            "z = 2x-1 in {+1,-1}^400; target line sum tau = 2m-8; "
            "F = sum_L (sum_{p in L} z_p - tau)^2 minimised by randomised tabu search "
            "(unit flips, O(64) incremental line-sum updates, tenure 8-24, aspiration, "
            "random k-flip kick on stagnation), 272 seeds for m=3 and 64 seeds for m=5 "
            "(the complement case), 16 parallel processes; every candidate recomputed "
            "from scratch with an independent Python incidence rebuild."
        ),
        "near_miss_structure": {
            "types": {
                "A_size_151": {
                    "count": 247,
                    "line_histogram": {"3": 392, "4": 8},
                    "structure": "8 overfull lines are exactly the 8 lines through one point p not in S; every other line has 3; perp-plane 32 at p",
                    "plane_histogram": {"17": 119, "18": 32, "24": 224, "25": 24, "32": 1},
                },
                "B_size_149": {
                    "count": 25,
                    "line_histogram": {"2": 8, "3": 392},
                    "structure": "8 underfull lines are exactly the 8 lines through one point p in S; every other line has 3; perp-plane 9 at p",
                    "plane_histogram": {"9": 1, "16": 8, "17": 140, "23": 48, "24": 203},
                },
            },
            "local_minimality": {
                "min_single_flip_delta_F": 24,
                "min_two_flip_delta_F": 52,
                "comment": "every saved near-miss is a strict local minimum for all 400 single flips and all 79800 two-point flips",
            },
        },
        "m5": {
            "note": "complement of a 5-ovoid is a 3-ovoid; the m=5 penalty landscape is F_{5}(z) = F_3(-z), so this is a robustness check, not independent evidence",
            "seeds_tried": 64,
            "seeds_solved": 0,
            "best_penalty": 32,
            "sizes": {"251": 57, "249": 7},
        },
        "secondary_strategy": {
            "method": "exact DFS with propagation (ones==m -> rest 0, zeros==8-m -> rest 1), point 0 fixed in S by point-transitivity of Sp(4,7)",
            "m3_nodes_explored": 7471104,
            "m3_seconds": 60.0,
            "conclusion": "inconclusive: time/node cap reached, no solution and no refutation",
            "note": "an earlier version of the DFS wrongly reported a 260-node refutation; the bug (partial counter increment on conflict, breaking restore) was exposed by an m=4 sanity check, fixed, and the corrected DFS is the one reported",
        },
        "sanity": {
            "m4_search": "the same tabu search finds 4-ovoids of this board (F=0); sol_m4_chk_0.txt re-verified as every line containing exactly 4 points",
            "m4_dfs": "the corrected DFS follows a known 4-ovoid hint to completion (34 nodes), validating propagation",
        },
    }

    # recompute everything from the saved configs
    counts = {}
    pen = {}
    size_by_target = {}
    star = {"ok": 0, "bad": 0}
    typeA = typeB = 0
    for fn, seed, fval, step, size, bits in rows:
        target = 5 if "m5" in os.path.basename(fn) else 3
        if target == 3:
            s, hist, F, bad, phist = A.stats(bits, lines, perp)
        else:
            s = sum(bits)
            hist = {}
            for L in lines:
                c = sum(bits[p] for p in L)
                hist[c] = hist.get(c, 0) + 1
            F = 4 * sum((sum(bits[p] for p in L) - 5) ** 2 for L in lines)
            phist = {}
            for P in perp:
                c = sum(bits[q] for q in P)
                phist[c] = phist.get(c, 0) + 1
            bad = []
        assert s == size and F == fval, (fn, seed, s, size, F, fval)
        counts.setdefault(target, {}).setdefault(tuple(sorted(hist.items())), 0)
        counts[target][tuple(sorted(hist.items()))] += 1
        pen.setdefault(target, set()).add(F)
        size_by_target.setdefault(target, {}).setdefault(s, 0)
        size_by_target[target][s] += 1
        if target == 3:
            if size == 151:
                typeA += 1
            else:
                typeB += 1
            if size == 151:
                cnt, p = max((sum(bits[q] for q in P), pi) for pi, P in enumerate(perp))
                if cnt == 32 and bits[p] == 0 and all(
                        p in lines[li] for li, L in enumerate(lines)
                        if sum(bits[q] for q in L) != 3):
                    star["ok"] += 1
                else:
                    star["bad"] += 1
            else:
                cnt, p = min((sum(bits[q] for q in P), pi) for pi, P in enumerate(perp))
                if cnt == 9 and bits[p] == 1 and all(
                        p in lines[li] for li, L in enumerate(lines)
                        if sum(bits[q] for q in L) != 3):
                    star["ok"] += 1
                else:
                    star["bad"] += 1

    print("penalties per target:", {k: sorted(v) for k, v in pen.items()})
    print("sizes per target:", size_by_target)
    print("star check:", star)
    print("line histograms per target:")
    for target in sorted(counts):
        for k, v in counts[target].items():
            print(f"  m={target} {dict(k)} count {v}")

    # complement check for m=5
    comp_ok = 0
    comp_bad = 0
    for fn, seed, fval, step, size, bits in rows:
        if "m5" not in os.path.basename(fn):
            continue
        comp = [1 - b for b in bits]
        s2, hist2, F2, bad2, ph2 = A.stats(comp, lines, perp)
        if F2 == 32 and s2 == 400 - size:
            comp_ok += 1
        else:
            comp_bad += 1
    print("m=5 complement check:", comp_ok, "ok,", comp_bad, "bad")
    out["m5"]["complement_check"] = {"ok": comp_ok, "bad": comp_bad}

    # m=4 sanity via the saved solver output
    m4 = [int(x) for x in open(os.path.join(HERE, "sol_m4_chk_0.txt"))]
    h4 = {}
    for L in lines:
        c = sum(m4[p] for p in L)
        h4[c] = h4.get(c, 0) + 1
    out["sanity"]["m4_sol_histogram"] = {str(k): v for k, v in h4.items()}
    out["sanity"]["m4_sol_size"] = sum(m4)
    print("m=4 saved solution: size", sum(m4), "hist", h4)

    out["near_miss_structure"]["types"]["A_size_151"]["count"] = typeA
    out["near_miss_structure"]["types"]["B_size_149"]["count"] = typeB
    out["spectral_identity"] = (
        "F = (16/25)*(|S|-150)^2 + 56*||w_6||^2, where w_6 is the projection of the "
        "indicator onto the 6-eigenspace (dim 224) of the collinearity graph; "
        "hence F=0 forces |S|=150 and w_6=0. Verified numerically on saved configs."
    )
    out["hypothetical_plane_histogram"] = {"17": 150, "24": 250}

    with open(os.path.join(HERE, "result.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("wrote result.json")


if __name__ == "__main__":
    main()
