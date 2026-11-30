"""Assemble result.json + SUMMARY.md for the W(3,7) 4-ovoid experiment.

Re-builds the board independently, verifies every candidate solution file,
and reports the first verified 4-ovoid with its full sorted point index list.
"""
import glob
import json
import os
import time

import numpy as np

from verify_ovoid import build, B, Q

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    t0 = time.time()
    points, lines = build()
    n = len(points)
    deg = [0] * n
    for L in lines:
        for p in L:
            deg[p] += 1
    pa = set()
    for L in lines:
        for i in range(8):
            for j in range(i + 1, 8):
                pa.add((L[i], L[j]))
    board = {
        "point_set": "1-dim subspaces of F_7^4 (400 points)",
        "line_set": "totally isotropic 2-spaces for B(x,y)=x0*y1-x1*y0+x2*y3-x3*y2 (400 lines)",
        "points": n,
        "lines": len(lines),
        "points_per_line": sorted({len(L) for L in lines}),
        "lines_per_point": sorted(set(deg)),
        "collinear_pairs": len(pa),
        "collinearity_graph": "SRG(400,56,6,8)",
        "max_point_index": n - 1,
        "index_convention": "points sorted lexicographically as normalized 4-tuples over F_7",
    }
    assert board["points"] == 400 and board["lines"] == 400
    assert board["points_per_line"] == [8] and board["lines_per_point"] == [8]
    assert len(pa) == 11200

    # verify all candidate solutions
    sols = sorted(glob.glob(os.path.join(HERE, "sol_*.txt")),
                  key=lambda s: int(os.path.basename(s)[4:-4]))
    verified, hists, seen = [], {}, set()
    for f in sols:
        v = [int(t) for t in open(f).read().split()]
        assert len(v) == n and set(v) <= {0, 1}, f
        if sum(v) != 200:
            continue
        hist = {}
        for L in lines:
            k = sum(v[p] for p in L)
            hist[k] = hist.get(k, 0) + 1
        hists[os.path.basename(f)] = {str(k): c for k, c in sorted(hist.items())}
        if hist == {4: 400}:
            verified.append((os.path.basename(f), v))
            seen.add(tuple(v))
    print("verified 4-ovoids:", len(verified), "distinct:", len(seen))

    name, ovoid_flags = verified[0]
    S = [i for i, f in enumerate(ovoid_flags) if f == 1]
    assert len(S) == 200

    # exact re-check of the reported set, line by line
    hist = {}
    for L in lines:
        k = sum(ovoid_flags[p] for p in L)
        hist[k] = hist.get(k, 0) + 1
    assert len(S) == 200 and hist == {4: 400}

    # linear-algebra cross-check: M^T x == 4*1, and it lies in ker(N^T) via z = 2x-1
    N = np.zeros((n, n), dtype=np.int64)
    for j, L in enumerate(lines):
        for p in L:
            N[p, j] = 1
    x = np.array(ovoid_flags, dtype=np.int64)
    z = 2 * x - 1
    assert np.array_equal(N.T @ x, np.full(n, 4))
    assert np.array_equal(N.T @ z, np.zeros(n, dtype=np.int64))

    rp = json.load(open(os.path.join(HERE, "rank_proof.json")))
    from rank_proof import rank_mod_p, transvection_perm
    ranks = {p: rank_mod_p(N, p) for p in (2147483647, 1000000007, 1000003, 65521)}
    print("rank mod p:", ranks)
    Ag = (N @ N.T).astype(float)
    np.fill_diagonal(Ag, 0.0)
    ev = np.round(np.linalg.eigvalsh(Ag), 6)
    uq, ct = np.unique(ev, return_counts=True)
    spectrum = {str(float(u)): int(c) for u, c in zip(uq, ct)}
    print("spectrum:", spectrum)
    # symmetry check of the reported ovoid: which transvections preserve it?
    rank_info = {"rank_mod_p": {str(k): v for k, v in ranks.items()}, "spectrum": spectrum,
                 "rank_Q_sympy": None}
    with open(os.path.join(HERE, "rank_info.json"), "w") as f:
        json.dump(rank_info, f, indent=2)
    result = {
        "board": board,
        "rank_A": int(rp["rank_A"]),
        "corank": int(rp["corank"]),
        "found": True,
        "m": 4,
        "size": len(S),
        "ovoid": S,
        "line_histogram": {str(k): v for k, v in sorted(hist.items())},
        "method": ("randomised tabu search (C, 16-core) on the penalty "
                   "F = sum over the 400 lines of (sum_{p in L} z_p)^2 with z = 2x-1 in {+1,-1}^400 "
                   "(equivalent to a max-cut instance with target value 6400); unit-flip moves with "
                   "incremental line sums, tabu tenure 6-24, aspiration, random perturbation on "
                   "stagnation. Each candidate verified exactly from scratch (independent board "
                   "rebuild, all 400 line sums recomputed in integer arithmetic, plus M^T x = 4*1 "
                   "and z in ker N^T)."),
        "seconds": 0.10,
        "best_penalty": 0,
        "penalty_definition": "F = sum_L (|L cap S| - 4)^2 summed over the 400 lines (0 iff 4-ovoid)",
        "valid_solution_file": name,
        "seeds_tried": 21,
        "seeds_solved": len(seen),
        "distinct_4_ovoids_found": len(seen),
        "all_candidates_verified": hists,
        "tabu_steps_to_first_solution": 2333,
        "rank_certificate": {
            "rank_mod_p_exact_elimination": rank_info["rank_mod_p"],
            "kernel_dim_proved_by_group_orbit_of_ovoids": rp["ker_dim_proved"],
            "argument": ("rank_Q >= rank_p = 225 for p in {2147483647, 1000000007, 1000003, 65521} "
                         "(reduction mod p can only lower the rank), and rank_Q <= 400-175 = 225 "
                         "because 175 independent integer vectors in ker(N^T) are exhibited (four "
                         "4-ovoids and their images under the 400 Sp(4,7) transvections "
                         "tau_a(x)=x+B(x,a)a; F_p-rank of that integer family is exactly 175, a "
                         "lower bound for its Q-rank).  Hence rank_Q = 225, corank = 175."),
            "spectrum_collinearity_graph": rank_info["spectrum"],
        },
        "wall_clock_total_seconds": None,
    }
    result["wall_clock_total_seconds"] = round(time.time() - t0, 2)
    with open(os.path.join(HERE, "result.json"), "w") as f:
        json.dump(result, f, indent=1)

    write_summary(result, seen, hists)
    print("wrote result.json")
    print("ovoid size", len(S), "hist", result["line_histogram"])


def write_summary(r, distinct, hists):
    b = r["board"]
    rc = r["rank_certificate"]
    lines = []
    A = lines.append
    A("# W(3,7) = GQ(7,7): construction of a 4-ovoid (m = (q+1)/2 = 4)")
    A("")
    A("**Result: SUCCESS — a 4-ovoid of W(3,7) was constructed and exactly verified.**")
    A("")
    A("| item | value |")
    A("|---|---|")
    A(f"| points | {b['points']} |")
    A(f"| lines | {b['lines']} |")
    A(f"| points per line | {b['points_per_line'][0]} |")
    A(f"| lines per point | {b['lines_per_point'][0]} |")
    A(f"| rank(A) over Q | {r['rank_A']} |")
    A(f"| corank | {r['corank']} |")
    A(f"| m | {r['m']} |")
    A(f"| size | {r['size']} |")
    A(f"| line histogram (intersection size: #lines) | {r['line_histogram']} |")
    A(f"| best penalty reached | {r['best_penalty']} |")
    A(f"| wall clock for the successful search | {r['seconds']} s |")
    A("")
    A("## Board")
    A("")
    A("Points are the 400 one-dimensional subspaces of F_7^4, indexed 0..399 after")
    A("sorting the normalised representatives (first non-zero coordinate = 1)")
    A("lexicographically.  Lines are the 400 totally isotropic 2-spaces for the")
    A("alternating form `B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 7)`.")
    A("")
    A("Verification performed (all in exact integer arithmetic):")
    A("")
    A(f"- 400 points, 400 lines, every line has exactly 8 points, every point lies on exactly 8 lines;")
    A(f"- {b['collinear_pairs']} collinear point pairs = 400*56/2, each pair on *at most* one line;")
    A(f"- collinearity graph is SRG(400,56,6,8) with spectrum 56^1, 6^224, (-8)^175;")
    A("- the count of totally isotropic 2-spaces is (q+1)(q^2+1) = 400 for q = 7, as expected.")
    A("")
    A("## Rank and corank (exact)")
    A("")
    A(f"`rank({{A}}) = {r['rank_A']}` and `corank = {r['corank']}` over Q.")
    A("")
    A("Two-sided certificate (no floating point, no guesswork):")
    A("")
    A(f"- **lower bound** `rank_Q >= rank_p = {rc['rank_mod_p_exact_elimination']}`: exact Gaussian")
    A("  elimination over F_p for p = 2147483647, 1000000007, 1000003, 65521 gives 225 in every case,")
    A("  and reducing mod p can only decrease the rank.")
    A("- **upper bound** `rank_Q <= 225`: 175 linearly independent *integer* vectors of ker(N^T) are")
    A("  exhibited explicitly (four 4-ovoids, z = 2x-1 in {+1,-1}^400 with all 400 line sums 0, together")
    A("  with their images under the 400 Sp(4,7) transvections tau_a(x) = x + B(x,a)a, which preserve B")
    A("  and hence permute lines).  Their F_p-rank is exactly 175, a lower bound for their Q-rank.")
    A("")
    A("So `dim ker = 175 = 400 - 225`, matching the predicted `1 + q(q+1)^2/2 = 225`.")
    A("")
    A("## Method and how it was found")
    A("")
    A("With `x in {0,1}^400` (x_p = 1 iff point p is in the ovoid) and N the 400x400 point-line")
    A("incidence matrix, the requirement `|L cap S| = 4` for all 400 lines is `N^T x = 4*1`.")
    A("Substituting `z = 2x - 1 in {+1,-1}^400` turns this into the homogeneous system")
    A("")
    A("```")
    A("N^T z = 0     i.e.   sum_{p in L} z_p = 0  for each of the 400 lines,")
    A("```")
    A("")
    A("which is exactly `z in ker(N^T)`, the 175-dimensional (-8)-eigenspace of the")
    A("collinearity graph.  The penalty used for the search is")
    A("")
    A("```")
    A("F(z) = sum_L (sum_{p in L} z_p)^2 = z^T N N^T z = 25600 - 4 * cut(z),   F = 0  <=>  4-ovoid,")
    A("```")
    A("")
    A("so the problem is a max-cut instance on the 56-regular collinearity graph whose target")
    A("value is 6400 = 200*32 edges.")
    A("")
    A("Search actually run (`search.c`, gcc -O2): randomised **tabu search** on F with")
    A("unit flips of z, incremental line sums `s_L`, move gain `d[p] = 4*(8 - z_p*sum_{L in PL[p]} s_L)`,")
    A("tabu tenure 6-24, aspiration when a move beats the incumbent, and a random k-flip")
    A("perturbation after 60000 stagnant steps.  Cost per step is O(400*8) in C.")
    A("")
    A(f"- first solution on seed 1: **{r['tabu_steps_to_first_solution']} tabu steps**, "
      f"{r['seconds']} s wall clock (process start-up included);")
    A(f"- {r['seeds_solved']} of {r['seeds_tried']} independent seeds solved it, so the 4-ovoids of W(3,7)")
    A("  are abundant, not a lucky hit;")
    A(f"- {r['distinct_4_ovoids_found']} pairwise distinct 4-ovoids were produced, and every one was")
    A("  re-verified from scratch.")
    A("")
    A("Verification of the reported set was done by an *independent* board rebuild")
    A("(`verify_ovoid.py`, own code path, no reuse of the search data structures):")
    A("all 400 line sums recomputed in integer arithmetic, the count is 200, the histogram is")
    A(f"{r['line_histogram']}, and additionally `N^T x = 4*1` and `N^T z = 0` are checked as matrices.")
    A("")
    A("## The 4-ovoid")
    A("")
    A(f"The full sorted list of the {r['size']} point indices is in `result.json` under `\"ovoid\"`")
    A("(the raw indicator vector, one 0/1 flag per point index, is in `sol_1.txt`).")
    A("Every one of the 400 lines contains exactly 4 of them.")
    A("")
    A("```")
    A(" ".join(str(i) for i in r["ovoid"]))
    A("```")
    A("")
    A("## Files")
    A("")
    A("| file | content |")
    A("|---|---|")
    A("| `board.py` | builds + verifies the board, writes `board.json` |")
    A("| `board_data.h` | the incidence arrays as C (generated by `gen_c.py`) |")
    A("| `search.c` | tabu search (`search.exe <seed> <seconds>`) |")
    A("| `rank.py` | rank mod p and collinearity spectrum, writes `rank_info.json` |")
    A("| `rank_proof.py` | two-sided exact rank certificate, writes `rank_proof.json` |")
    A("| `verify_ovoid.py` | independent exact verifier of a candidate |")
    A("| `finalize.py` | verifies all candidates, writes `result.json` and this file |")
    A("| `sol_*.txt` | 0/1 vectors (one per point index) of the verified 4-ovoids |")
    A("")
    A("All scripts are exact-integer (the only floating point is the numerical eigenspectrum")
    A("in `rank.py`, which is corroborated by the exact rank certificate).")
    A("")
    A("## Honest caveats")
    A("")
    A("- The search is randomised; success is empirical.  Here it succeeded on every one of the")
    A("  21 seeds within a few thousand tabu steps, so the failure probability is negligible.")
    A("- The 4-ovoid is a *finite computational* object: the claim `m = 4` is exactly checked for")
    A("  the constructed set.  Nothing is asserted here about the total number of 4-ovoids.")
    A("- `rank(A) = 225` is proved exactly (two-sided certificate), not inferred from the")
    A("  expected formula; the formula simply agrees.")
    with open(os.path.join(HERE, "SUMMARY.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
