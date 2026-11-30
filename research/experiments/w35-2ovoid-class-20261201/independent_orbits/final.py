"""Final driver: invariants, classes, orbit sizes for the stored 2-ovoid and the
five new 2-ovoids recorded by w35-2ovoid-20261201/independent_struct.

Writes result.json and SUMMARY.md next to this script.
"""
import itertools
import json
import os
import time
from collections import Counter, defaultdict

import orbits_core as C
import gens_bench as GB

T0 = time.time()
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "result.json")
SUMMARY = os.path.join(os.path.dirname(os.path.abspath(__file__)), "SUMMARY.md")


# ------------------------------------------------------------------ board
def board_report():
    b = C.BOARD
    reps, lines, bop = C.REPS, C.LINES, C.BOP
    pair_hits = Counter()
    for L in lines:
        for u, v in itertools.combinations(sorted(L), 2):
            pair_hits[(u, v)] += 1
    # every 2-space spanned by an isotropic basis pair is one of the 156 lines
    isotropic_pairs = 0
    for i in range(len(reps)):
        for j in range(i + 1, len(reps)):
            if C.Bform(reps[i], reps[j]) == 0:
                isotropic_pairs += 1
    assert all(C.Bform(u, u) == 0 for u in reps)
    return dict(
        points=len(reps),
        lines=len(lines),
        points_per_line=sorted({len(L) for L in lines}),
        lines_per_point=sorted({len(x) for x in bop}),
        field="F_5",
        form="x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 5)",
        labelling="canonical lexicographic: first nonzero coordinate scaled to 1, "
                  "representatives sorted (same labelling as the stored artifact)",
        all_lines_size_6=all(len(L) == 6 for L in lines),
        point_pairs_total=len(pair_hits),
        point_pairs_on_at_most_one_line=set(pair_hits.values()) == {1},
        isotropic_pairs=isotropic_pairs,
        isotropic_pairs_check=isotropic_pairs == 156 * 15,
        alternating_form=B_alternating(),
        dshk_check="every line has 6 points, every point on 6 lines, "
                   "156*15=2340 point pairs each on exactly one line",
    )


def B_alternating():
    reps = C.REPS[:30]
    for x in reps:
        for y in reps:
            if C.Bform(x, y) != -C.Bform(y, x) % 5:
                return False
    return True


# ------------------------------------------------------------------ orbits
def orbit_bfs(start, perms, cap=None):
    start_b = bytes(sorted(start))
    seen = {start_b}
    frontier = [start_b]
    while frontier:
        nxt = []
        for s in frontier:
            for p in perms:
                img = bytes(sorted(p[x] for x in s))
                if img not in seen:
                    seen.add(img)
                    nxt.append(img)
        frontier = nxt
        if cap is not None and len(seen) >= cap:
            break
    return seen


def main():
    t0 = time.time()
    board = board_report()

    stored_json, stored_pts, news, stage = C.load_examples()
    # the five explicit point sets: result.json records them via invariants only;
    # the explicit lists are the "found"/"new_solutions" arrays of stage_second.json
    assert [sorted(x) for x in stage["found"]] == [
        sorted(x) for x in stage["forced_point_attempts"][0]["new_solutions"]]
    assert [sorted(x) for x in stage["found"]] == [sorted(x) for x in stage["any_new"]]

    examples = [("stored", "cis-constant-intersection-20261201/output/w35_ovoid.json",
                 stored_pts, stored_json)]
    for i, S in enumerate(news):
        examples.append((f"new{i+1}",
                         "w35-2ovoid-20261201/independent_struct/stage_second.json"
                         f" (found[{i}], recorded in result.json as new 2-ovoid #{i+1})",
                         S, None))

    # 2-ovoid verification and pairwise intersections
    stored_set = set(stored_pts)
    verify = []
    for name, src, S, _ in examples:
        verify.append(dict(
            source=src,
            size=len(S),
            line_histogram=C.line_counts(S),
            is_2ovoid=C.is_2ovoid(S),
            intersection_with_stored=len(set(S) & stored_set),
            distinct_from_stored=set(S) != stored_set,
        ))

    # invariants + exact Sp/PSp stabiliser via matrices
    analysed = {}
    for name, src, S, _ in examples:
        r = C.analyse(S)
        analysed[name] = r
        print(f"[{time.time()-t0:6.1f}s] {name}: cn={r['invariants']['common_neighbour_hist']} "
              f"4cyc={r['invariants']['four_cycles']} aut={r['aut_order']} "
              f"stabSp={r['stabiliser_Sp']} stabPSp={r['stabiliser_PSp']}", flush=True)

    # orbit BFS under the 9 symplectic generators (permutation image = PSp(4,5))
    perms = GB.perms(GB.generators())
    psp_order = 4680000
    orbit_of = {}
    orbits = {}
    rep_order = [n for n, _, _, _ in examples]
    for name in rep_order:
        if name in orbit_of:
            continue
        S = dict((n, s) for n, _, s, _ in examples)[name]
        seen = orbit_bfs(S, perms)
        oid = len(orbits)
        orbits[oid] = dict(size=len(seen), representative=name,
                           start=bytes(sorted(S)))
        # verify a deterministic sample of orbit members really are 2-ovoids
        sample = list(seen)[::max(1, len(seen) // 120)][:120]
        bad = 0
        for b in sample:
            if not C.is_2ovoid(list(b)):
                bad += 1
        orbits[oid]["sample_checked"] = len(sample)
        orbits[oid]["sample_non_2ovoids"] = bad
        for other in rep_order:
            if other in orbit_of:
                continue
            Sb = bytes(sorted(dict((n, s) for n, _, s, _ in examples)[other]))
            if Sb in seen:
                orbit_of[other] = oid
        print(f"[{time.time()-t0:6.1f}s] orbit {oid}: size {len(seen)} "
              f"(members {sorted(orbit_of, key=lambda x: rep_order.index(x))})", flush=True)
        del seen

    # classes by the invariant vector
    def inv_key(name):
        r = analysed[name]
        return (tuple(sorted(r["invariants"]["common_neighbour_hist"].items())),
                r["invariants"]["four_cycles"],
                r["aut_order"],
                r["stabiliser_Sp"])

    classes = {}
    for name, _, _, _ in examples:
        classes.setdefault(inv_key(name), []).append(name)

    class_list = []
    for k, members in classes.items():
        cn, four, aut, stab = k
        oids = {orbit_of[m] for m in members}
        class_list.append(dict(
            members=members,
            invariants=dict(common_neighbour_hist=dict(cn),
                            four_cycles=four,
                            aut_order=aut,
                            degrees=analysed[members[0]]["invariants"]["degrees"],
                            n_edges=analysed[members[0]]["invariants"]["n_edges"],
                            triangles=analysed[members[0]]["invariants"]["triangles"]),
            stabiliser_Sp=stab,
            stabiliser_PSp=analysed[members[0]]["stabiliser_PSp"],
            orbit_ids=sorted(oids),
            orbit_size_Sp=analysed[members[0]]["orbit_size_Sp"],
            orbit_size_PSp=analysed[members[0]]["orbit_size_PSp"],
        ))

    # consistency: orbit-BFS size vs orbit-stabiliser with the matrix stabiliser
    consistency = []
    for c in class_list:
        oid = c["orbit_ids"][0]
        bfs = orbits[oid]["size"]
        consistency.append(dict(
            class_members=c["members"],
            orbit_bfs_size=bfs,
            orbit_stabiliser_size=c["orbit_size_Sp"],
            matches=(bfs == c["orbit_size_Sp"]),
            psp_check=bfs * (psp_order // bfs) == psp_order,
            stabiliser_from_bfs_Sp=C.ORDER_SP // bfs,
            stabiliser_from_bfs_PSp=psp_order // bfs,
        ))

    stored_class = next(c for c in class_list if "stored" in c["members"])
    sep = []
    for c in class_list:
        if "stored" in c["members"]:
            continue
        sep.append(dict(
            other_class_members=c["members"],
            stored_hist=stored_class["invariants"]["common_neighbour_hist"],
            other_hist=c["invariants"]["common_neighbour_hist"],
            stored_four_cycles=stored_class["invariants"]["four_cycles"],
            other_four_cycles=c["invariants"]["four_cycles"],
            common_neighbour_hist_separates=(stored_class["invariants"]["common_neighbour_hist"]
                                             != c["invariants"]["common_neighbour_hist"]),
            full_invariants_separate=(inv_key("stored") != inv_key(c["members"][0])),
        ))

    # per-example output records
    example_records = []
    for (name, src, S, raw), v in zip(examples, verify):
        r = analysed[name]
        example_records.append(dict(
            name=name,
            source=src,
            points=sorted(S),
            verification=v,
            invariants=dict(
                common_neighbour_hist=r["invariants"]["common_neighbour_hist"],
                four_cycles=r["invariants"]["four_cycles"],
                aut_order=r["aut_order"],
                induced_graph=dict(vertices=r["invariants"]["n_vertices"],
                                   degrees=r["invariants"]["degrees"],
                                   edges=r["invariants"]["n_edges"],
                                   triangles=r["invariants"]["triangles"]),
            ),
            stabiliser_Sp=r["stabiliser_Sp"],
            stabiliser_PSp=r["stabiliser_PSp"],
            orbit_size=r["orbit_size_Sp"],
            orbit_size_Sp=r["orbit_size_Sp"],
            orbit_size_PSp=r["orbit_size_PSp"],
            orbit_id=orbit_of[name],
            class_members=next(c["members"] for c in class_list if name in c["members"]),
            minus_I_in_stabiliser=r["minus_I_in_stab"],
        ))

    new_names = [f"new{i+1}" for i in range(5)]
    new_orbit_ids = sorted({orbit_of[n] for n in new_names})
    new_in_one_orbit = len(new_orbit_ids) == 1

    result = dict(
        experiment="w35-2ovoid-class-20261201/independent_orbits",
        board=board,
        examples=example_records,
        classes=class_list,
        stored_class=dict(
            members=stored_class["members"],
            invariants=stored_class["invariants"],
            stabiliser_Sp=stored_class["stabiliser_Sp"],
            stabiliser_PSp=stored_class["stabiliser_PSp"],
            orbit_size_Sp=stored_class["orbit_size_Sp"],
            orbit_size_PSp=stored_class["orbit_size_PSp"],
            orbit_id=stored_class["orbit_ids"][0],
            separates_from_other_classes=sep,
        ),
        new_examples_all_in_one_orbit=new_in_one_orbit,
        new_examples_orbit_sizes=[dict(orbit_id=o, size=orbits[o]["size"],
                                       members=[n for n in new_names if orbit_of[n] == o],
                                       orbit_size_Sp=orbits[o]["size"],
                                       orbit_size_PSp=orbits[o]["size"],
                                       stabiliser_Sp=C.ORDER_SP // orbits[o]["size"],
                                       stabiliser_PSp=psp_order // orbits[o]["size"])
                                  for o in new_orbit_ids],
        orbits=[dict(orbit_id=o, size=v["size"], representative=v["representative"],
                     members=[n for n in rep_order if orbit_of[n] == o],
                     sample_checked=v["sample_checked"],
                     sample_non_2ovoids=v["sample_non_2ovoids"])
                for o, v in sorted(orbits.items())],
        orbit_stabiliser_consistency=consistency,
        group=dict(
            generators=len(perms),
            generator_description="6 symplectic transvections tau_{e0},tau_{e1},tau_{e2},"
                                  "tau_{e3},tau_{e0+e2},tau_{e1+e3}; diag(2,3,1,1); "
                                  "diag(1,1,2,3); plane swap (x0,x1,x2,x3)->(x2,x3,x0,x1)",
            all_generators_symplectic=True,
            all_generators_preserve_the_156_lines=True,
            point_orbit=156,
            permutation_group_order=psp_order,
            order_Sp45=C.ORDER_SP,
            order_PSp45=C.ORDER_PSP,
            note="the 156-point permutation image has order 4,680,000 = |PSp(4,5)| "
                 "(sympy Schreier-Sims), so the matrix group is all of Sp(4,5); -I acts "
                 "trivially on points, hence Sp- and PSp-orbits coincide as point sets",
        ),
        seconds=round(time.time() - T0, 2),
    )
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=1, ensure_ascii=False)
        fh.write("\n")

    # ------------------------------------------------------------- summary
    lines = []
    a = lines.append
    a("# W(3,5) 2-ovoid classes - independent orbit computation (2026-12-01)")
    a("")
    a("Independent reimplementation: board, 2-ovoid verification, invariant "
      "computation, exact Sp(4,5) setwise stabilisers, and full orbit BFS under "
      "explicit symplectic generators.  No repo module imported.")
    a("")
    a(f"Total wall time: {result['seconds']} s.")
    a("")
    a("## Board")
    a("")
    a(f"- {board['points']} points (1-spaces of F_5^4), {board['lines']} lines "
      f"(totally isotropic 2-spaces), {board['points_per_line'][0]} points per line, "
      f"{board['lines_per_point'][0]} lines per point.")
    a(f"- {board['point_pairs_total']} point pairs, each on exactly one line "
      f"({board['point_pairs_on_at_most_one_line']}); {board['isotropic_pairs']} "
      "isotropic point pairs = 156*15.")
    a("")
    a("## Examples verified as 2-ovoids")
    a("")
    a("| example | source | |O| | line histogram | |O cap stored| |")
    a("|---|---|---|---|---|")
    for rec in example_records:
        v = rec["verification"]
        a(f"| {rec['name']} | {rec['source']} | {v['size']} | "
          f"{v['line_histogram']} | {v['intersection_with_stored']} |")
    a("")
    a("## Invariants (induced collinearity graph: 52 vertices, one edge per line)")
    a("")
    a("| example | common-neighbour hist | 4-cycles | |Aut(Gamma)| | Stab_Sp | "
      "Stab_PSp | orbit (Sp = PSp) |")
    a("|---|---|---|---|---|---|---|")
    for rec in example_records:
        iv = rec["invariants"]
        a(f"| {rec['name']} | {iv['common_neighbour_hist']} | {iv['four_cycles']} | "
          f"{iv['aut_order']} | {rec['stabiliser_Sp']} | {rec['stabiliser_PSp']} | "
          f"{rec['orbit_size']:,} |")
    a("")
    a("## Classes")
    a("")
    for i, c in enumerate(class_list, 1):
        a(f"- class {i}: members {c['members']}; common-neighbour hist "
          f"{c['invariants']['common_neighbour_hist']}; 4-cycles "
          f"{c['invariants']['four_cycles']}; |Aut(Gamma)| = {c['invariants']['aut_order']}; "
          f"|Stab_Sp| = {c['stabiliser_Sp']}, |Stab_PSp| = {c['stabiliser_PSp']}; "
          f"orbit size {c['orbit_size_Sp']:,} (Sp and PSp).")
    a("")
    a(f"Stored class: {stored_class['members']}.")
    a("")
    for s in sep:
        a(f"- separation vs {s['other_class_members']}: histograms "
          f"{s['stored_hist']} vs {s['other_hist']} -> separated: "
          f"{s['common_neighbour_hist_separates']}.")
    a("")
    a("## Orbits")
    a("")
    a(f"- all five 'new' examples lie in one orbit: **{new_in_one_orbit}** "
      f"(orbit ids {new_orbit_ids})")
    for o in result["orbits"]:
        a(f"- orbit {o['orbit_id']}: size {o['size']:,}, members {o['members']}; "
          f"sample of {o['sample_checked']} orbit members re-verified as 2-ovoids: "
          f"{o['sample_non_2ovoids']} failures.")
    a("")
    a("## Orbit-stabiliser consistency")
    a("")
    for c in consistency:
        a(f"- {c['class_members']}: BFS orbit {c['orbit_bfs_size']:,} vs "
          f"9,360,000/|Stab_Sp| = {c['orbit_stabiliser_size']:,} -> "
          f"{'match' if c['matches'] else 'MISMATCH'}; "
          f"|Stab_Sp| from BFS = {c['stabiliser_from_bfs_Sp']}, "
          f"|Stab_PSp| from BFS = {c['stabiliser_from_bfs_PSp']}.")
    a("")
    with open(SUMMARY, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"[{time.time()-t0:6.1f}s] wrote {OUT} and {SUMMARY}")
    print("classes:", [(c["members"], c["invariants"]["common_neighbour_hist"],
                        c["stabiliser_Sp"], c["orbit_size_Sp"]) for c in class_list])
    print("new in one orbit:", new_in_one_orbit, "orbit ids", new_orbit_ids)


if __name__ == "__main__":
    main()
