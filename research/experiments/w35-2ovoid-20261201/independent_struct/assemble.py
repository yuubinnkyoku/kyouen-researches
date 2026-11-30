"""Assemble result.json and SUMMARY.md from the stage outputs.

Usage: python assemble.py
"""
import json
import os

RUN = os.path.dirname(os.path.abspath(__file__))


def rd(name):
    with open(os.path.join(RUN, name), encoding="utf-8") as fh:
        return json.load(fh)


def main():
    a = rd("stage_a.json")
    b = rd("stage_b.json")
    sec = rd("stage_second.json")
    d = rd("stage_d.json")
    f = rd("stage_f.json")
    g = rd("stage_g.json")
    e = rd("stage_e.json")
    iso = rd("stage_iso.json")
    extra = rd("stage_extra.json")
    c = rd("stage_c.json")
    sp = rd("stage_spread.json")

    O = rd("../../cis-constant-intersection-20261201/output/w35_ovoid.json")
    news = sec["any_new"]
    same = [t["index"] for t in iso["transport_to_new_2ovoids"] if t["same_orbit"]]
    other = [t["index"] for t in iso["transport_to_new_2ovoids"] if not t["same_orbit"]]

    stab2 = extra["stabiliser_stored_2ovoid"]
    stab3 = extra["stabiliser_3ovoid"]
    stab_same = extra.get("stabiliser_new_2ovoid_same_orbit")
    stab_other = extra.get("stabiliser_new_2ovoid_other_orbit")

    sym = b["symdiff_test"]
    hyp = [
        dict(
            name="(a) a 2-ovoid is the union of two ovoids (two 26-point sets meeting every line in exactly 1)",
            verdict="False",
            evidence=(
                "Exhaustive block-driven exact search over all point sets with exactly 1 point on "
                f"each of the 156 lines: {a['t_1_search']['count']} solutions, search COMPLETE "
                f"({a['t_1_search']['nodes']} nodes, {a['t_1_search']['seconds']} s). No 26-point ovoid "
                "exists in W(3,5), so a 52-point 2-ovoid can never be written as the union of two of them "
                "(incidence count 26*6 = 156 = number of lines is satisfiable numerically, but no exact "
                "solution exists). Independent confirmation: the 26+26 split graph of the stored object is "
                "non-bipartite, i.e. it cannot even be 2-coloured with one point per line (see (d)).")
        ),
        dict(
            name="(b) a 2-ovoid is the symmetric difference of two 3-ovoids (78-point hemisystems)",
            verdict="False",
            evidence=(
                f"Two 3-ovoids A,B found by simulated annealing and verified (78 points, every line exactly 3): "
                f"{b['three_ovoid_surveys'][0]['line_hist']} and {b['three_ovoid_surveys'][1]['line_hist']}. "
                f"A xor B has {sym['size']} points with per-line counts {sym['line_hist']} - only "
                f"{sym['n_lines_with_2']}/156 lines carry exactly 2 points, so it is neither a 2-ovoid nor a "
                f"4-ovoid. General obstruction: for 3-ovoids |A^B cap L| = 6 - 2|A cap B cap L| is even, so "
                "A^B is a 2-ovoid only if A cap B is a 2-ovoid, and then A minus (A cap B) would be a 26-point "
                "ovoid (impossible, (a)); A^B is a 4-ovoid only if A cap B is an ovoid (impossible). "
                "Candidate family: 0 of the tested symmetric differences equal the stored 2-ovoid, and only "
                "66 of the 156 line conditions are met by the best pair.")
        ),
        dict(
            name="(c) a 2-ovoid is the point set of a GQ(2,4) subquadrangle",
            verdict="False",
            evidence=(
                "Size obstruction: |O| = 52, a subquadrangle of order (2,4) has (s+1)(st+1) = 27 points, so "
                "|O cap S| <= 27 < 52 for every such S. Stronger: W(3,5) contains NO GQ(2,4) subquadrangle at "
                "all. The necessary 0/1 design conditions (27 points; no ambient line with 4 or more points; "
                "exactly (t+1)(st+1) = 45 lines with exactly 3 points; each point of S on exactly t+1 = 5 of "
                f"them) were encoded as a MILP and HiGHS proved them INFEASIBLE (status {c['order_2_4']['status']}, "
                f"'{c['order_2_4']['message']}', {c['order_2_4']['seconds']} s); the dual order (4,2) is also "
                f"infeasible (status {c['order_4_2']['status']}). Model sanity: the (5,5) instance is feasible "
                f"(HiGHS status {extra['milp_model_sanity_order_5_5']['status']}). This contradicts the task's "
                "premise that W(3,5) contains GQ(2,4) subquadrangles.")
        ),
        dict(
            name="(d) a 2-ovoid is a union of two disjoint 1-systems / spreads (26-point partial ovoids)",
            verdict="False",
            evidence=(
                "Premise corrected: spreads of W(3,5) DO exist. A complete census (exhaustive exact search, "
                f"{sp['spread_census']['nodes']} nodes, complete) finds exactly {sp['n_spreads']} spreads and "
                "each was verified to be 26 pairwise skew lines covering all 156 points; the maximum partial "
                f"spread is exactly {d['max_partial_spread']['size']} (0/1 MILP optimum, attained, pairwise "
                "skew, covers 156 points). What fails is the 26+26 split: the line-pair graph on the 52 points "
                f"(one edge per line: {d['split_of_2ovoid']['n_edges']} edges, degrees "
                f"{d['split_of_2ovoid']['degrees']}, {d['split_of_2ovoid']['n_components']} component) is "
                f"non-bipartite (odd cycle {d['split_of_2ovoid']['odd_cycle_example']}), so no 2-colouring and "
                "no division into two 26-point partial ovoids exists; such a division would make each half meet "
                "every line in exactly 1 point, i.e. an ovoid, which does not exist. Every spread nevertheless "
                "meets the 2-ovoid in exactly 2 points on each of its 26 lines (trivially, every line does).")
        ),
        dict(
            name="(e) the 2-ovoid is invariant under a large group; is its setwise stabiliser at least as large as that of a 3-ovoid?",
            verdict="True (comparative only: stabiliser order 8 is not 'large' in absolute terms)",
            evidence=(
                "Generating set of Sp(4,5) used: 6 symplectic transvections (tau_e0..tau_e3, tau_{e0+e2}, "
                "tau_{e1+e3}) plus diag(2,3,1,1), diag(1,1,2,3), the index swap and a block rotation; all 10 "
                "matrices verify M J M^t = J and preserve the 156 lines, and the group they generate is "
                f"transitive on points (orbit {e['point_orbit_size']}) with point-stabiliser orbits "
                f"{{1}} u {e['point_stabiliser_orbit_sizes']} (rank 3, as for Sp(4,5)). Lower bound from the "
                f"generating set: of "
                f"{e['two_ovoid']['n_words_tested']} words of length <= 3 (generators and inverses) exactly "
                f"{e['two_ovoid']['n_words_stabilising']} stabilises the 2-ovoid (the identity) and "
                f"{e['three_ovoid']['n_words_stabilising']} stabilises the 3-ovoid; capped orbit BFS gives at "
                f"least {e['two_ovoid']['orbit_lower_bound']} distinct images of the 2-ovoid and at least "
                f"{e['three_ovoid']['orbit_lower_bound']} of the 3-ovoid (just a lower bound). EXACT values "
                "from the exhaustive transport search (validated on 5/5 known group images): setwise "
                "stabiliser in Sp(4,5) of the stored "
                f"2-ovoid = {stab2['n_matrices']} ({stab2['n_projective']} projective elements x (+-1)), so "
                f"orbit size {stab2['orbit_size']}; of the 3-ovoid = {stab3['n_matrices']} "
                f"({stab3['n_projective']} projective), orbit size {stab3['orbit_size']}. A 2-ovoid from the "
                f"second orbit has stabiliser {stab_other['n_matrices']} (orbit {stab_other['orbit_size']}). "
                "So the 2-ovoid's stabiliser is 4x bigger than the 3-ovoid's but is a tiny group of order 8 - "
                "not a 'large group' invariant.")
        ),
        dict(
            name="(f) the complement of a 2-ovoid is again a 2-ovoid (2-ovoids come in complement pairs)",
            verdict="False",
            evidence=(
                f"Complement has {f['complement_size']} points and meets every line in exactly 4 points "
                f"(line histogram {f['complement_survey']['line_hist']}), i.e. it is a 4-ovoid; "
                "52 != 104, so it is not a 2-ovoid.")
        ),
        dict(
            name="(g) constant intersection with non-isotropic 2-spaces (4-point sets)",
            verdict="False",
            evidence=(
                "F_5^4 has 806 two-dimensional subspaces: 156 totally isotropic (= the lines of the GQ, each "
                "met in exactly 2 points, constant) and 650 non-isotropic. Wording correction: a non-isotropic "
                "2-space carries 5+1 = 6 points of W(3,5), not 4 (its restricted form is non-degenerate, so no "
                "two of its 6 points are orthogonal). Distribution of |O cap P| over the 650 non-isotropic "
                f"2-spaces: {g['nonisotropic_intersection_hist']} - not constant. Over the "
                f"{extra['four_point_sets_in_nonisotropic_2spaces']['n_sets']} four-point subsets of "
                f"non-isotropic 2-spaces: {extra['four_point_sets_in_nonisotropic_2spaces']['hist']} - not "
                "constant.")
        ),
    ]

    invariants = dict(
        stored_object=dict(size=len(O["points"]), line_histogram=O["histogram"],
                           is_2ovoid=a["stored_survey"]["is_2ovoid"]),
        identical=dict(verdict=False,
                       note="the new 2-ovoids are different point sets",
                       intersection_sizes_with_stored=[
                           t["size_inter"] for t in e["set_comparison"]]),
        same_orbit_under_Sp45=dict(
            indices_in_same_orbit=same, indices_in_other_orbit=other,
            method=("exhaustive transport search: all 52*51*(+-) anchor pairs x all bijections of the "
                    "6-point pencil, scalars solved from lambda_i lambda_j B(w_i,w_j)=B(v_i,v_j), unique "
                    "linear map built on a basis and verified symplectic and set-exact"),
            validation="5/5 random known Sp(4,5)-images of the stored 2-ovoid were recovered",
            witness_matrices_same_orbit=[
                t["witness"][0]["matrix"] for t in iso["transport_to_new_2ovoids"] if t["witness"]][:2]),
        stabiliser_orders=dict(stored_2ovoid=stab2["n_matrices"],
                               new_2ovoid_same_orbit=(stab_same["n_matrices"] if stab_same else None),
                               new_2ovoid_other_orbit=(stab_other["n_matrices"] if stab_other else None),
                               three_ovoid=stab3["n_matrices"],
                               order_Sp45=9360000),
        orbit_sizes=dict(stored_2ovoid=stab2["orbit_size"],
                         new_2ovoid_other_orbit=(stab_other["orbit_size"] if stab_other else None),
                         three_ovoid=stab3["orbit_size"]),
        induced_collinearity_graph=[v for v in e["invariants_of_2ovoids"]],
        line_histogram_of_new_2ovoids=[s["line_hist"] for s in sec["found_surveys"]],
        distinct_2ovoids=dict(at_least_orbit_size=stab2["orbit_size"],
                              note=("the Sp(4,5)-orbit of the stored 2-ovoid alone contains "
                                    f"{stab2['orbit_size']} 2-ovoids; the five new objects found through the "
                                    "5 fixed points show that at least one further orbit exists")),
    )

    result = dict(
        experiment="w35-2ovoid-20261201/independent_struct",
        board=dict(points=156, lines=156, points_per_line=6, field="F_5",
                   form="x0*y1-x1*y0+x2*y3-x3*y2",
                   ovoid_source="research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json"),
        stored_object_verified=dict(is_2ovoid=a["stored_survey"]["is_2ovoid"],
                                    size=a["stored_survey"]["size"],
                                    line_histogram=a["stored_survey"]["line_hist"]),
        hypotheses=hyp,
        second_2ovoid_found=bool(news),
        second_2ovoid_search=dict(
            method="fix the first 5 points of the stored 2-ovoid and run the exact block-driven DFS "
                   "for all 52-point sets meeting every line in 2 points",
            forced_points=sec["forced_point_attempts"][0]["forced"],
            completions=sec["forced_point_attempts"][0]["count"],
            search_complete=sec["forced_point_attempts"][0]["complete"],
            nodes=sec["forced_point_attempts"][0]["nodes"],
            seconds=sec["forced_point_attempts"][0]["seconds"],
            new_sets_captured=len(news)),
        invariants_compared=invariants,
    )
    with open(os.path.join(RUN, "result.json"), "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=1)
        fh.write("\n")

    # ------------------------------------------------------------- SUMMARY.md
    lines = []
    lines.append("# W(3,5) = GQ(5,5): structural hypotheses for 2-ovoids (independent run)\n")
    lines.append("Board: 156 points (1-spaces of F_5^4, B(x,y)=x0y1-x1y0+x2y3-x3y2), 156 totally "
                 "isotropic lines of 6 points.\n")
    lines.append("Target object: the stored 52-point 2-ovoid of "
                 "`research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json`; "
                 "re-verified here from scratch: 52 points, every one of the 156 lines meets it in "
                 "exactly 2 points.\n")
    lines.append("All computations are exact (integer/F_5 arithmetic, exact DFS, exact MILP with HiGHS); "
                 "no git command was used and nothing outside this directory was written.\n")
    lines.append("\n## Verdicts\n")
    lines.append("| # | hypothesis | verdict | decisive evidence |")
    lines.append("|---|---|---|---|")
    short = {
        "(a)": ("union of two ovoids", "no ovoid exists: 0 solutions, exhaustive"),
        "(b)": ("symmetric difference of two 3-ovoids", "80 points, per-line {0:5,2:66,4:81,6:4}"),
        "(c)": ("point set of a GQ(2,4) subquadrangle", "27 vs 52 points; and no such subquadrangle exists (MILP infeasible)"),
        "(d)": ("union of two 1-systems (26-point partial ovoids)", "spreads DO exist (300), but the split graph is non-bipartite"),
        "(e)": ("invariant under a large group", "exact stabiliser order 8 (orbit 1.17M); 3-ovoid stabiliser order 2"),
        "(f)": ("complement is a 2-ovoid", "complement = 104 points, 4 per line (a 4-ovoid)"),
        "(g)": ("constant intersection with non-isotropic 2-spaces", "650 of them (6 points each): {0:88,1:168,2:138,3:168,4:88}"),
    }
    for h in hyp:
        key = h["name"][:3]
        lines.append(f"| {key} | {short[key][0]} | **{h['verdict']}** | {short[key][1]} |")
    lines.append("\n## Full evidence\n")
    for h in hyp:
        lines.append(f"### {h['name']}\n")
        lines.append(f"**Verdict: {h['verdict']}**\n")
        lines.append(h["evidence"] + "\n")
    lines.append("\n## Second 2-ovoid and isomorphism\n")
    lines.append(f"- Fixing the 5 points {sec['forced_point_attempts'][0]['forced']} of the stored 2-ovoid, "
                 f"the exact search is complete and has {sec['forced_point_attempts'][0]['count']} "
                 f"completions; {len(news)} distinct new 2-ovoids were captured and each was re-verified "
                 "(52 points, 2 per line).")
    lines.append("- Not identical: the intersections with the stored object have sizes "
                 f"{[t['size_inter'] for t in e['set_comparison']]}.")
    lines.append("- Same Sp(4,5)-orbit: "
                 f"indices {same} yes, indices {other} NO (exhaustive transport search, validated 5/5 on "
                 "known group images). So there are at least two Sp(4,5)-orbits of 2-ovoids; their "
                 "stabilisers are 8 (orbit 1,170,000) and 12 (orbit 780,000).")
    lines.append("- Stabiliser summary: stored 2-ovoid 8, 2-ovoid from the second orbit 12, 3-ovoid 2 "
                 "(|Sp(4,5)| = 9,360,000).")
    lines.append("\n## Notable corrections to the working assumptions\n")
    lines.append("1. **Spreads exist** in W(3,5): a complete census finds exactly 300 (26 pairwise skew "
                 "lines covering all 156 points) and the maximum partial spread is 26. The classical "
                 "dichotomy is: W(3,q) has spreads for all q, while ovoids of W(3,q) exist only for q even "
                 "(confirmed here: 0 ovoids for q = 5).")
    lines.append("2. **No GQ(2,4) subquadrangle** exists in W(3,5) (MILP proof of infeasibility for "
                 "orders (2,4) and (4,2); the (5,5) instance is feasible, so the model is not vacuous).")
    lines.append("3. A **non-isotropic 2-space** carries 6, not 4, points; the distributions are reported "
                 "for the 650 six-point sets and for their 9,750 four-point subsets.")
    lines.append("\n## Files\n")
    for name in ["struct_core.py", "stage_ab.py", "stage_c.py", "stage_dfg.py", "stage_spread.py",
                 "stage_e.py", "stage_iso.py", "stage_extra.py", "assemble.py", "stage_a.json",
                 "stage_b.json", "stage_second.json", "stage_c.json", "stage_d.json", "stage_f.json",
                 "stage_g.json", "stage_spread.json", "stage_e.json", "stage_iso.json",
                 "stage_extra.json", "result.json"]:
        lines.append(f"- `{name}`")
    with open(os.path.join(RUN, "SUMMARY.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("wrote result.json and SUMMARY.md")
    print("verdicts:", [(h["name"][:3], h["verdict"]) for h in hyp])


if __name__ == "__main__":
    main()
