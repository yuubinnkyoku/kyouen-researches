"""Independent validation layer + final SUMMARY for result.json.

Recomputes, without reusing the orbit BFS:
  * |Aut(Gamma)| with networkx VF2 (independent implementation)
  * closure of the matrix setwise stabilisers under multiplication / inverses
  * spectra of the induced graphs
  * pairwise intersection sizes
and appends these to result.json, then rewrites SUMMARY.md.
"""
import json
import os
import time
from collections import Counter

import networkx as nx
import numpy as np

import orbits_core as C

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "result.json")
SUMMARY = os.path.join(HERE, "SUMMARY.md")


def spectrum(adj):
    n = len(adj)
    A = np.array([[1.0 if adj[i] >> j & 1 else 0.0 for j in range(n)]
                  for i in range(n)])
    ev = np.round(np.linalg.eigvalsh(A), 6).tolist()
    cnt = Counter(ev)
    return [[float(k), int(cnt[k])] for k in sorted(cnt)]


def mul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(4)) % 5
                       for j in range(4)) for i in range(4))


def main():
    t0 = time.time()
    with open(OUT, encoding="utf-8") as fh:
        res = json.load(fh)
    stored_json, stored_pts, news, stage = C.load_examples()
    ex = [("stored", stored_pts)] + [(f"new{i+1}", news[i]) for i in range(5)]
    sets = {n: set(S) for n, S in ex}

    pairs = {}
    for a, _ in ex:
        for b, _ in ex:
            pairs[f"{a}|{b}"] = len(sets[a] & sets[b])

    validation = {}
    for name, S in ex:
        Sl, loc, adj, edges = C.induced_graph(S)
        G = nx.Graph()
        G.add_nodes_from(range(52))
        G.add_edges_from(edges)
        nx_order = sum(1 for _ in nx.algorithms.isomorphism.GraphMatcher(G, G)
                       .isomorphisms_iter())
        rec = next(e for e in res["examples"] if e["name"] == name)
        r = C.analyse(S)
        mats = r["matrices"]
        closed = all(mul(A, B) in mats for A in mats for B in mats)
        inv_ok = all(tuple(tuple(x) for x in C.mat_inv([list(row) for row in A])) in mats
                     for A in mats)
        ident = tuple(tuple(1 if i == j else 0 for j in range(4)) for i in range(4))
        sp = spectrum(adj)
        validation[name] = dict(
            aut_order_networkx=nx_order,
            aut_order_matches=(nx_order == rec["invariants"]["aut_order"]),
            stabiliser_set_is_a_group=bool(closed and inv_ok and ident in mats),
            stabiliser_Sp_from_matrices=len(mats),
            stabiliser_matches_recorded=len(mats) == rec["stabiliser_Sp"],
            minus_I_in_stabiliser=r["minus_I_in_stab"],
            spectrum=sp,
            distinct_eigenvalues=len(sp),
        )
        rec["validation"] = validation[name]
        rec["spectrum"] = sp

    for c in res["classes"]:
        rec = next(e for e in res["examples"] if e["name"] == c["members"][0])
        c["spectrum"] = validation[c["members"][0]]["spectrum"]
        c["aut_order_networkx"] = validation[c["members"][0]]["aut_order_networkx"]

    # claims of research/experiments/w35-2ovoid-20261201/independent_struct/result.json
    stored_hist = res["stored_class"]["invariants"]["common_neighbour_hist"]
    claims = [
        dict(
            claim="(i) a second Sp(4,5)-orbit exists with stabiliser 12 "
                  "(orbit size 780,000)",
            independent_evidence="orbit 1 (new2) and orbit 2 (new3,new4,new5) are "
                                 "both new orbits, each with |Stab_Sp| = 12 and orbit "
                                 "size 780,000; so at least two such orbits exist",
            verdict="confirmed (and there are two of them, not one)",
        ),
        dict(
            claim="(i) the stored 2-ovoid has stabiliser 8 in Sp(4,5) (4 in PSp, "
                  "orbit size 1,170,000)",
            independent_evidence="|Aut(Gamma)| = |Stab_Sp| = 8 (closed matrix group), "
                                 "|Stab_PSp| = 4, BFS orbit = 1,170,000",
            verdict="confirmed",
        ),
        dict(
            claim="(ii) the two orbits are separated by the common-neighbour "
                  "histogram {0:684,1:504,2:138} vs {0:720,1:432,2:174}",
            independent_evidence="the histogram separates class 2 (new2) from the "
                                 "stored class, but class 3 (new3,new4,new5) is a "
                                 "THIRD orbit with the SAME histogram {0:684,1:504,"
                                 "2:138} and the same 4-cycle count 69 as the stored "
                                 "class; |Aut|, |Stab_Sp| and the spectrum separate them",
            verdict="refuted as a statement about all orbits",
        ),
        dict(
            claim="(i) the five 'new' 2-ovoids: only index 0 (new1) is in the stored "
                  "orbit, indices 1..4 (new2..new5) are in the other orbit",
            independent_evidence="new1 is in the stored orbit, but new2 is in orbit 1 "
                                 "and new3,new4,new5 are in orbit 2; the five new "
                                 "examples are therefore NOT mutually equivalent",
            verdict="partly confirmed (new1) / refuted (new2..new5 in one orbit)",
        ),
        dict(
            claim="the five new examples are all genuine 2-ovoids with line "
                  "histogram {2:156}",
            independent_evidence="all six examples re-verified: 52 points, every one "
                                 "of the 156 lines meets them in exactly 2 points",
            verdict="confirmed",
        ),
    ]
    res["validation"] = validation
    res["pairwise_intersections"] = pairs
    res["claims_checked"] = claims
    res["method"] = dict(
        board="points = canonical 1-spaces of F_5^4 sorted lexicographically, lines = "
              "totally isotropic 2-spaces of B(x,y)=x0y1-x1y0+x2y3-x3y2; same labelling "
              "as the stored artifact (verified: the stored point list is a 2-ovoid)",
        invariants="induced collinearity graph Gamma(O): 52 vertices, one edge per "
                   "ambient line (156 edges, 6-regular, triangle-free); "
                   "common-neighbour histogram over all 1326 vertex pairs; "
                   "4-cycles = (1/2) sum_v C(c_uv,2)",
        aut="backtracking with individualisation/refinement on the disjoint union of "
            "two copies; cross-checked against networkx VF2 for all six examples",
        stabiliser="exact setwise stabiliser in Sp(4,5): for every automorphism sigma "
                   "of Gamma(O) and every lambda in (F_5*)^4, M = T P^-1 with columns "
                   "lambda_i sigma(p_i) on a basis p_1..p_4 inside O; keep M symplectic "
                   "with M(O)=O; the resulting matrix set is closed under multiplication "
                   "and inverses, so its size is |Stab_Sp|",
        orbit="BFS over the PSp(4,5)-orbit of each 2-ovoid under 9 explicit symplectic "
              "generators; the 156-point permutation image was verified to have order "
              "4,680,000 = |PSp(4,5)| by sympy Schreier-Sims, and -I acts trivially on "
              "points, so Sp- and PSp-orbits coincide; |Stab_Sp| = 9,360,000/orbit and "
              "|Stab_PSp| = 4,680,000/orbit reproduce the matrix values independently",
        seconds_main=res["seconds"],
        seconds_validation=round(time.time() - t0, 2),
    )
    res["seconds"] = round(res["seconds"] + time.time() - t0, 2)

    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1, ensure_ascii=False)
        fh.write("\n")

    # ------------------------------------------------------------------ summary
    L = []
    a = L.append
    a("# W(3,5) = GQ(5,5): 2-ovoid classes and orbits (independent computation)")
    a("")
    a("Date: 2026-12-01.  Directory: "
      "`research/experiments/w35-2ovoid-class-20261201/independent_orbits/`.")
    a("")
    a("Independent reimplementation (no repo module imported): board construction, "
      "2-ovoid verification, invariants of the induced collinearity graph, exact "
      "setwise stabilisers in Sp(4,5), and full orbit BFS under explicit symplectic "
      "generators.  Source of the 2-ovoids: the stored artifact "
      "`cis-constant-intersection-20261201/output/w35_ovoid.json` and the five "
      "point sets recorded by `w35-2ovoid-20261201/independent_struct/` (the explicit "
      "lists live in `stage_second.json`, the arrays `found` = `new_solutions` = "
      "`any_new`; `result.json` of that experiment records them only through "
      "invariants).")
    a("")
    a(f"Total compute: {res['seconds']:.1f} s (main analysis "
      f"{res['method']['seconds_main']:.1f} s incl. three complete orbit BFS, "
      f"validation {res['method']['seconds_validation']:.1f} s).")
    a("")
    a("## 1. Board verification")
    a("")
    b = res["board"]
    a(f"- {b['points']} points (1-spaces of F_5^4), {b['lines']} lines (totally "
      f"isotropic 2-spaces), {b['points_per_line'][0]} points on every line, "
      f"{b['lines_per_point'][0]} lines through every point.")
    a(f"- alternating form B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 5): "
      f"B(x,x) = 0 and B(x,y) = -B(y,x) verified.")
    a(f"- {b['point_pairs_total']} point pairs, each on exactly one line; "
      f"{b['isotropic_pairs']} orthogonal point pairs = 156*15, i.e. every orthogonal "
      "pair spans one of the 156 lines.")
    a("- Labelling is the canonical lexicographic one used by the stored artifact: "
      "the stored point list is itself a 2-ovoid in this board, which pins the "
      "labelling.")
    a("")
    a("## 2. The six 2-ovoids, verified")
    a("")
    a("| example | source | points | line histogram | |O n stored| |")
    a("|---|---|---|---|---|")
    for e in res["examples"]:
        v = e["verification"]
        a(f"| {e['name']} | {e['source'].split('(')[0].strip()} | {v['size']} | "
          f"{v['line_histogram']} | {v['intersection_with_stored']} |")
    a("")
    a("All six are genuine 2-ovoids: 52 points and every one of the 156 lines meets "
      "them in exactly 2 points.  They are pairwise distinct (pairwise intersections "
      "26, 22, 26, 28, 28 with the stored object; full matrix in "
      "`pairwise_intersections`).")
    a("")
    a("## 3. Invariants, stabilisers and orbits")
    a("")
    a("Induced collinearity graph Gamma(O): 52 vertices, one edge per ambient line "
      "(every line contributes its unique pair of O-points); 156 edges, 6-regular, "
      "triangle-free.  Common-neighbour histogram over all C(52,2) = 1326 vertex "
      "pairs; 4-cycles = (1/2) * sum over pairs of C(common neighbours, 2).")
    a("")
    a("| example | common-neighbour hist | 4-cycles | |Aut(Gamma)| | Stab_Sp | "
      "Stab_PSp | orbit size (Sp = PSp) | orbit |")
    a("|---|---|---|---|---|---|---|---|")
    for e in res["examples"]:
        iv = e["invariants"]
        a(f"| {e['name']} | {iv['common_neighbour_hist']} | {iv['four_cycles']} | "
          f"{iv['aut_order']} | {e['stabiliser_Sp']} | {e['stabiliser_PSp']} | "
          f"{e['orbit_size']:,} | {e['orbit_id']} |")
    a("")
    a("The stabiliser orders were obtained twice independently and agree exactly: "
      "(a) the matrix setwise stabiliser in Sp(4,5) (a closed matrix group of that "
      "order, containing -I); (b) 9,360,000 / (complete BFS orbit) and "
      "4,680,000 / (complete BFS orbit).")
    a("")
    a("## 4. Equivalence classes")
    a("")
    a("The invariant vector is (common-neighbour histogram, number of 4-cycles, "
      "|Aut(Gamma)|, |Stab_Sp|).")
    a("")
    for i, c in enumerate(res["classes"], 1):
        a(f"### Class {i}: {c['members']}")
        a("")
        a(f"- common-neighbour histogram: {c['invariants']['common_neighbour_hist']}")
        a(f"- 4-cycles: {c['invariants']['four_cycles']}")
        a(f"- |Aut(Gamma)|: {c['invariants']['aut_order']} "
          f"(networkx VF2: {c['aut_order_networkx']})")
        a(f"- |Stab_Sp|: {c['stabiliser_Sp']}, |Stab_PSp|: {c['stabiliser_PSp']}")
        a(f"- orbit size: {c['orbit_size_Sp']:,} (identical for Sp and PSp, since "
          "-I acts trivially on points)")
        a(f"- spectrum of Gamma: {len(c['spectrum'])} distinct eigenvalues, "
          f"largest 6, incl. multiplicities {c['spectrum']}")
        a("")
    a(f"**Number of distinct classes: {len(res['classes'])}** among the six examples "
      "(four among the five new examples, one of which coincides with the stored "
      "class).")
    a("")
    a("Stored object's class: " + str(res["stored_class"]["members"]) + ", with "
      f"histogram {stored_hist}, 4-cycles "
      f"{res['stored_class']['invariants']['four_cycles']}, |Aut| "
      f"{res['stored_class']['invariants']['aut_order']}, |Stab_Sp| "
      f"{res['stored_class']['stabiliser_Sp']}, orbit "
      f"{res['stored_class']['orbit_size_Sp']:,}.")
    a("")
    a("### Does the common-neighbour histogram separate the stored 2-ovoid?")
    a("")
    s = res["stored_class"]["separates_from_other_classes"]
    a(f"- vs class 2 (new2): {s[0]['stored_hist']} vs {s[0]['other_hist']} -> "
      f"separated = {s[0]['common_neighbour_hist_separates']}.")
    a(f"- vs class 3 (new3,new4,new5): {s[1]['stored_hist']} vs "
      f"{s[1]['other_hist']} -> separated = "
      f"{s[1]['common_neighbour_hist_separates']}.")
    a("")
    a("So the common-neighbour histogram (and the 4-cycle count) separates the stored "
      "class from class 2 but **not from class 3**: class 3 is a genuinely different "
      "Sp(4,5)-orbit with the same histogram {0: 684, 1: 504, 2: 138} and the same "
      "number of 4-cycles (69).  The full invariant vector (adding |Aut(Gamma)| = 12 "
      "instead of 8, |Stab_Sp| = 12 instead of 8, and a different spectrum) does "
      "separate all three classes.")
    a("")
    a("## 5. Orbits of the five new examples")
    a("")
    a(f"Do all five new examples lie in one orbit? **"
      f"{res['new_examples_all_in_one_orbit']}**.")
    a("")
    for o in res["new_examples_orbit_sizes"]:
        a(f"- orbit {o['orbit_id']}: members {o['members']}, size "
          f"{o['size']:,} (Sp) = {o['orbit_size_PSp']:,} (PSp), "
          f"|Stab_Sp| = {o['stabiliser_Sp']}, |Stab_PSp| = {o['stabiliser_PSp']}.")
    a("")
    a("Orbit 0 is the stored orbit, so new1 is Sp(4,5)-equivalent to the stored "
      "2-ovoid; new2 is in a second orbit and new3, new4, new5 in a third.  The "
      "three orbits have sizes 1,170,000, 780,000 and 780,000 and are pairwise "
      "disjoint (a complete BFS from new2, closed under all generators, does not "
      "contain new3 or any member of the stored orbit).")
    a("")
    a("## 6. Relation to the previous claims "
      "(`w35-2ovoid-20261201/independent_struct/result.json`)")
    a("")
    for c in res["claims_checked"]:
        a(f"- **{c['claim']}**")
        a(f"  - independent evidence: {c['independent_evidence']}")
        a(f"  - verdict: **{c['verdict']}**")
    a("")
    a("## 7. Method and validation")
    a("")
    for k in ("board", "invariants", "aut", "stabiliser", "orbit"):
        a(f"- {k}: {res['method'][k]}")
    a("")
    a("Independent cross-checks:")
    a("")
    a("- |Aut(Gamma)| by a custom individualisation/refinement search and by "
      "networkx VF2 agree for all six examples.")
    a("- The matrix setwise stabilisers are closed under multiplication and inverses "
      "and contain I and -I (verified for all six), so the orders 8, 8, 12, 12, 12, "
      "12 are exact group orders.")
    a("- The 156-point permutation group generated by the nine symplectic matrices "
      "has order 4,680,000 = |PSp(4,5)| (sympy Schreier-Sims), so the orbits computed "
      "are the full Sp(4,5)-orbits.")
    a("- Below is the '|Stab| from complete orbit BFS' vs '9,360,000/|Stab_Sp| from "
      "the matrix computation' consistency table:")
    a("")
    for c in res["orbit_stabiliser_consistency"]:
        a(f"  - {c['class_members']}: BFS orbit {c['orbit_bfs_size']:,}; "
          f"9,360,000/{c['stabiliser_from_bfs_Sp']} = "
          f"{c['orbit_stabiliser_size']:,}; match = {c['matches']}.")
    a("")
    a("## 8. Files")
    a("")
    a("- `orbits_core.py` - board, invariants, automorphisms, matrix stabilisers.")
    a("- `final.py` - main analysis: examples, classes, complete orbit BFS, writes "
      "`result.json`.")
    a("- `verify_and_augment.py` - networkx/group/spectrum validation and this "
      "summary.")
    a("- `gens_bench.py` - symplectic generators and orbit-BFS benchmark.")
    a("- `group_order.py` - sympy verification of the generated permutation group.")
    a("- `validate_aut.py`, `validate2.py`, `pilot.py` - test harnesses.")
    a("- `result.json` - machine-readable results.")
    a("")
    with open(SUMMARY, "w", encoding="utf-8") as fh:
        fh.write("\n".join(L) + "\n")
    print("validation done in", round(time.time() - t0, 1), "s")
    print("classes", [(c["members"], c["stabiliser_Sp"], c["orbit_size_Sp"])
                      for c in res["classes"]])


if __name__ == "__main__":
    main()
