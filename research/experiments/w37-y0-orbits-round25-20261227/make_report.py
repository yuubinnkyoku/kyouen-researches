#!/usr/bin/env python3
"""Assemble results_summary.json, REPORT.md and README.md from verified outputs."""
import json
from pathlib import Path
from collections import Counter

HERE = Path(__file__).resolve().parent
j = json.loads((HERE / "stab_results.json").read_text())
sb = json.loads((HERE / "sb_full300_w16_s1.json").read_text())
ss = json.loads((HERE / "sb_search_stats.json").read_text())
G = j["group"]
E16 = j["E16"]
E24 = j["E24"]
hist_repro = (HERE / "gsp_hist_repro.txt").read_text().splitlines()

# ---------------- results_summary.json ----------------
new16 = []
for a in E16["new_E16_images_outside_tracked4"]:
    new16.append({k: a[k] for k in ["hex", "E", "I", "hist", "low", "high", "low_points_line103", "low_points_line117", "low_in_D", "high_in_D"]})
summary = {
    "task": "task-115", "round": 25,
    "headline": "Aut_geom(Y0)=Stab_PGSp(4,7)(Y0) has order 16, all in PSp, abstractly D16. Points: 25 regular orbits of 16. Lines: 31 orbits (21x16, 7x8, 1x4, 2x2); Y0=9 orbits (5x16,2x8,2x2); free300=22 orbits (16x16,5x8,1x4). H-closure of tracked E16 seeds gives 8 valid E16 masks in two orbits of4: 4 tracked + 4 new; each stabilizer V4. E24 seeds give three free orbits of16 (48 images, 45 outside tracked3). Lex-leader CP-SAT w16 300s: FEASIBLE canonical E16 E=16, raw bound400 (E>=0 only); no improvement, no E0.",
    "group": {
        "name": "H = Aut_geom(Y0) = Stab_PGSp(4,7)(Y0) = Stab_PSp(4,7)(Y0)",
        "order": G["order"], "abstract": G["abstract_structure_D16"],
        "all_in_PSp": G["all_16_in_PSp"], "multiplier_c_counts": G["multiplier_c_counts"],
        "projective_order_hist": G["projective_order_hist"],
        "exhaustive_full_PGSp_element_count": G["exhaustive_PGSp_order"],
        "exhaustive_hist_overlap100": G["overlap100_matrix_count_in_exhaustive_hist"],
        "PGSp_orbit_size_of_Y0": G["orbit_size_of_Y0_under_PGSp"],
        "full_stab_order_from_exhaustive_hist": G["full_stab_order_from_orbit_stabilizer"],
        "min_overlap_in_exhaustive_hist": 2,
        "outer_GSp_hist_overlap100": 0,
        "PSp_hist_overlap100": 16,
        "hist_repro_total_pairs": 276595200, "hist_repro_sum_overlap": 6914880000,
        "r_generator_H_index": G["abstract_structure_D16"]["r_idx"],
        "s_generator_H_index": G["abstract_structure_D16"]["s_idx"],
        "matrix_index_order_c": [[m["idx"], m["order"], m["c"], m["in_PSp"]] for m in G["matrices"]],
    },
    "geometry_orbits": {
        "points": {"count": j["point_orbits"]["count"], "size_hist": j["point_orbits"]["size_hist"], "semiregular": True},
        "all_400_lines": {"count": j["line_orbits_all400"]["count"], "size_hist": j["line_orbits_all400"]["size_hist"]},
        "Y0_100_lines": {"count": j["Y0_line_orbits"]["count"], "size_hist": j["Y0_line_orbits"]["size_hist"], "orbits": j["Y0_line_orbits"]["orbits"]},
        "free_300_lines": {"count": j["free_line_orbits"]["count"], "size_hist": j["free_line_orbits"]["size_hist"], "orbits": j["free_line_orbits"]["orbits"]},
    },
    "special_lines": {L: {k: j["special_lines"][L][k] for k in ["in_Y0", "orbit_id_all_lines", "orbit_size", "orbit_members", "stab_order", "stab_H_indices", "stab_element_orders"]} for L in ["103", "117", "137", "302", "146"]},
    "defect_D": j["defect_D"],
    "E16": {
        "tracked_four_orbit_partition": [["E16:%d" % a["tracked_idx"] if a["tracked_idx"] is not None else "NEW:" + a["hex"][:12] for a in [E16["all_images"][h] for h in o]] for o in E16["orbits_under_H"]],
        "distinct_H_images": E16["distinct_H_images_total"], "orbit_size_hist": E16["orbit_size_hist"],
        "any_H_invariant": E16["any_H_invariant"], "all_energy_E": 16, "all_I": 408, "all_hist": {"1": 8, "2": 384, "3": 8},
        "all_defects_supported_on_D": all(a["low_in_D"] and a["high_in_D"] for a in E16["all_images"].values()),
        "each_image_has_low_points_equals_one_Y0_line_103_or_117": all(a["low_points_line103"] or a["low_points_line117"] for a in E16["all_images"].values()),
        "stabilizer_of_every_image_order": 4, "stabilizer_type": "V4 (Klein four), two conjugate subgroups",
        "two_V4_subgroups_H_indices": [[0, 2, 3, 11], [0, 3, 4, 8]],
        "tracked_four": [{"tracked_idx": i, "hex": r["hex"], "low_orientation": r["low_orientation"], "orbit_hexes": r["orbit_hexes"], "stab_order": r["stab_order"], "stab_H_indices": r["stab_H_indices"]} for i, r in enumerate(E16["seeds"])],
        "new_four_outside_tracked": new16,
        "new_four_present_in_preexisting_tracked_w37_y0_files": 0,
        "canonical_lexmin_orbitA_hex": E16["all_images"][next(h for h in E16["all_images"] if E16["all_images"][h]["hex"].startswith("41054120"))]["hex"],
        "canonical_lexmin_global_tracked_E16_3_hex": E16["seeds"][3]["hex"],
    },
    "E24": {
        "tracked_three": [{"tracked_idx": x["seed_idx"], "orbit_size": x["orbit_size"], "stab_order": x["stab_order"], "stab_element_orders": x["stab_element_orders"], "low_in_D": x["low_in_D"], "high_in_D": x["high_in_D"]} for x in E24["seeds"]],
        "total_distinct_H_images_of_tracked3": E24["distinct_H_images_total"],
        "images_outside_tracked3": E24["new_E24_images_outside_tracked3_count"],
        "of_those_already_in_preexisting_tracked_w37_y0_raw_outputs": 20,
        "of_those_not_found_in_preexisting_tracked_w37_y0_text_outputs_scanned": 25,
        "note": "Each tracked seed has orbit size16 and trivial stabilizer; the three orbits are disjoint. Every image recomputed valid E24 hist {1:12,2:376,3:12}. Defect sets are not contained in D.",
    },
    "lex_cpsat": {
        "tag": sb["tag"], "status": sb["status"], "model": sb["model"], "workers": sb["workers"], "seed": sb["seed"], "time_limit_s": sb["time_limit"], "wall_s": sb["wall_s"],
        "objective_I": sb["I"], "Q": sb["Q"], "E": sb["E"], "E_recomputed": sb["E_recomputed"], "I_recomputed": sb["I_recomputed"],
        "raw_objective": sb["raw_objective"], "raw_best_bound": sb["raw_best_bound"],
        "I_lower_bound_int": sb["I_lower_bound_int"], "Q_lower_bound_int": sb["Q_lower_bound_int"], "E_lower_bound_even": sb["E_lower_bound_even"],
        "hist": sb["hist"], "y0_overlap": sb["y0_overlap"], "hex": sb["hex"], "low": sb["low"], "high": sb["high"],
        "is_canonical_lex_leader_under_H": sb["is_canonical_lex_leader_under_H"], "canonical_equals_hint": sb["canonical_equals_hint"],
        "lex_encoding": {"length": 300, "nonidentity_g": 15, "aux_bool_vars": 4500, "linear_constraints": 26940, "description": "p_g(t) <=> prefixes equal; p_g(t) -> not(x_t=1 and (g.x)_t=0); p_0=1"},
        "lex_audit": sb["lex_audit"],
        "aggregate_search_stats_from_log": ss["totals"], "num_workers_in_table": len(ss["rows"]),
        "improvement_over_round23_baseline": False,
        "interpretation": "FEASIBLE at 300s time limit; incumbent E=16 is the canonical global lex-min E16 (tracked E16:3 hex 84046...); raw dual bound 400 gives only E>=0 (E even). No second solution, no bound improvement, no E<16/E0 witness. This is not a proof.",
    },
    "limits": [
        "Bounded 300s one-seed CP-SAT run only; no claim symmetry breaking helps or hurts (no matched unsym short control).",
        "Exhaustive full-stabilizer statement relies on tracked PGSp orbit histogram, rerun fresh here (total pairs 276,595,200, hist[100]=16); the 16 matrices are then verified directly against frame_data geometry.",
        "New E16/E24 images are valid same-energy states, not improvements; absence from pre-existing tracked text outputs is a textual search over 168 w37-y0-* files, not a claim about unrecorded scratch work.",
    ],
    "artifacts": ["REPORT.md", "README.md", "results_summary.json", "stab.py", "stab_results.json", "stab_out.txt", "solve_sb.py", "sb_full300_w16_s1.json", "logs/sb_full300_w16_s1.log", "sb_search_stats.json", "gsp_orbit_hist.exe", "gsp_hist_repro.txt", "gsp_hist_repro.txt.small", "gsp_hist_repro.log"],
}
(HERE / "results_summary.json").write_text(json.dumps(summary, indent=1) + "\n")

# ---------------- REPORT.md ----------------
def fmt_orbits(orbits, label):
    out = []
    for i, o in enumerate(orbits):
        out.append(f"| {label}{i} | {len(o)} | " + " ".join(map(str, o)) + " |")
    return "\n".join(out)

lines = []
A = lines.append
A("# Round25 / task-115 report — Y0 geometric stabilizer, orbits, E16/E24 closure, lex-leader CP-SAT")
A("")
A("**Bottom line.** The full geometric stabilizer is **H = Aut_geom(Y0) = Stab_PGSp(4,7)(Y0)**, of order **16**, entirely inside PSp(4,7), abstractly the dihedral group **D16** (`r^8=s^2=1, s r s = r^-1`). The tracked exhaustive PGSp orbit histogram was recompiled and rerun from scratch: 276,595,200 projective elements, min overlap **2**, overlap-100 count **16**, PSp 16 / outer coset 0. The induced action has **25 regular orbits of size 16 on the 400 points**, **31 orbits on all 400 lines** (`21x16, 7x8, 1x4, 2x2`), **9 orbits on Y0** (`5x16, 2x8, 2x2`), and **22 orbits on the 300 free lines** (`16x16, 5x8, 1x4`). The E16 defect set D is one regular H-orbit. H-closure of the four tracked E16 seeds produces **8 distinct valid E16 masks in two H-orbits of size 4: the 4 tracked masks + 4 new E16 masks** (same E=16, I=408, hist `{1:8,2:384,3:8}`, defects exactly on D), each with V4 stabilizer of order 4. The three tracked E24 seeds have three disjoint free H-orbits of size 16 (48 images; 45 outside the tracked three). A 300 s 16-worker CP-SAT run of the full 300-free-line model with an exact full-300-bit lex-leader under all 15 nonidentity H elements returned **FEASIBLE with the canonical E16 incumbent E=16 and raw dual bound 400 (only E>=0)**; **no improvement, no E0 witness, no proof**. All work is new scratch under `scratch/y0-orbits-round25/` (<1 MB); no commits, no tracked edits.")
A("")
A("## 1. Exact geometric group H")
A("")
A("* Geometry is rebuilt directly from tracked `research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt`: 400 projective points of PG(3,7) (first-nonzero coordinate normalized to 1), 400 isotropic lines of W(3,7) (8 points each, each point on 8 lines), Y0 = 100 original line ids with loads `{2:400}`.")
A("* `gsp_orbit_hist.c` (tracked exhaustive-orbit tool from `w37-frame-pgl-orbit-20261225/tools`) was compiled to `gsp_orbit_hist.exe` and rerun on tracked `frame_data.txt` into this scratch directory. The fresh full histogram differs from the tracked one only in the `wall_s` comment (`4.725` vs `9.612`): `TOTAL pairs=276595200 sum_overlap=6914880000 min_overlap=2`, `hist[100]=16` (PSp 16, outer 0). The fresh `.small` matrix/witness dump has the same 2,096 non-comment lines as a multiset: overlaps `{100:16, 2:32, 3:256, 4:1792}`. Full log `gsp_hist_repro.log`.")
A("* The 16 overlap-100 projective matrices are extracted from the fresh dump and independently checked in `stab.py`: every matrix is nonsingular mod 7, maps the 400 frame points bijectively to themselves, maps each of the 400 isotropic lines to an isotropic line, and maps the Y0 line set onto itself. All satisfy `M^T J M = c J` with `c in {1,2,4}` (squares), so all 16 lie in PSp(4,7). Multipliers: `c=1:6, c=2:2, c=4:8`. They are projectively distinct and closed projectively as matrices and as permutations on points, all lines and free lines.")
A("* Closure in permutation representation is 16 elements; element orders (same in point, 400-line and free-300 actions): `{1:1, 2:9, 4:2, 8:4}`. H element indices `0..15` have orders `" + str([m["order"] for m in G["matrices"]]) + "`.")
A("* Abstract structure: element `r` = H-index 5 has order 8; element `s` = H-index 1 has order 2; `s r s = r^{-1}`; `<r,s>` closure has 16 elements. Order distribution forces **D16**. H-index 0 is identity.")
A("* Exhaustiveness: the orbit-stabilizer identity on the fresh exhaustive PGSp histogram gives `|Stab_PGSp(Y0)| = 276,595,200 / (276,595,200/16) = 16`. Since the 16 verified matrices already form a subgroup of order 16, they are the entire geometric stabilizer. The histogram also shows all other overlap counts are multiples of 16 by free left multiplication of H; the multiplicity of overlap-3 near covers is 256 matrices = 16 images; overlap-4 is 1792 = 112 images; overlap-100 is 16 = 1 image.")
A("* Smallest image overlap is **2** (`hist[2]=32` = two distinct images each with 16 stabilizer representatives). Thus no PGSp image of Y0 is disjoint from Y0 (min overlap 2), consistent with tracked round orbit results.")
A("")
A("## 2. H-orbits on points and lines")
A("")
A("### 2.1 Points: 25 orbits, all size16 (semiregular)")
A("")
A("Every point stabilizer is trivial. Full partition (orbit id / size / members):")
A("")
A("| orbit | size | points |")
A("|---|---:|---|")
A(fmt_orbits(j["point_orbits"]["orbits"] if isinstance(j["point_orbits"]["orbits"][0], list) else [o["members"] for o in j["point_orbits"]["orbits"]], "P"))
A("")
A("### 2.2 Lines: 31 orbits on all 400; Y0 and free-line restrictions")
A("")
A("Full line-orbit size histogram on all 400 lines: **`16:21, 8:7, 4:1, 2:2`** (31 orbits; 21*16+7*8+4+2*2=400). Y0 has **9 orbits** (`16:5, 8:2, 2:2`); free 300 has **22 orbits** (`16:16, 8:5, 4:1`). The two partitions together are the full all-400 partition.")
A("")
A("**Y0 line orbits (original line ids):**")
A("")
A("| orbit | size | members |")
A("|---|---:|---|")
A(fmt_orbits(j["Y0_line_orbits"]["orbits"], "Y"))
A("")
A("**Free-line orbits (local free ids = positions in sorted free list):**")
A("")
A("| orbit | size | members |")
A("|---|---:|---|")
A(fmt_orbits(j["free_line_orbits"]["orbits"], "F"))
A("")
A("### 2.3 Special lines 103, 117 and the overlap-3 lines {117,137,302}")
A("")
A("* Note: **137 and 302 are also Y0 lines** (Y0 orbit Y1 and Y2 respectively), not free lines; the three lines of the overlap-3 near-cover `{117,137,302}` all belong to Y0.")
A("* **Lines 103 and 117 form one H-orbit of size 2** (`[103,117]`, id 28 in merged Y/free index). Each individual line is fixed setwise by the same subgroup K of order **8**, H-indices `[0,2,3,4,7,8,11,14]`, element orders `{1:1, 2:5, 4:2}` (D8); the other 8 elements of H swap 103 and 117.")
A("* Because H is semiregular on points, K acts regularly on each line's 8 points (one orbit of size 8 on line103 and one on line117); the 16 elements of H transitively permute the 18 points of the two lines.")
A("* Line **137** lies in the regular Y0 orbit Y1 of size 16 and has trivial line stabilizer (only identity fixes it).")
A("* Line **302** lies in the Y0 orbit `[146,302]` of size 2, stabilizer order **8** with element orders `{1:1, 2:1, 4:2, 8:4}` (cyclic C8); lines 146 and 302 are interchanged by the other 8 elements.")
A("* The near-cover overlap set `{117,137,302}` is therefore distributed as: 117 in size-2 orbit `{103,117}`, 137 in regular orbit Y1, 302 in size-2 orbit `{146,302}`; the H-translates produce the 16 distinct overlap-3 images counted in the exhaustive histogram.")
A("")
A("## 3. Defect set D, E16 H-closure and new E16 states")
A("")
A("* D = the 16 points on original Y0 lines 103 and 117. It is **H-invariant and is exactly one regular point orbit** (point orbit id 12, size16). Every tracked E16 seed has loads 1 on the 8 points of one of lines 103/117 and loads 3 on the 8 points of the other (two orientations).")
A("* **The four tracked E16 masks are not H-invariant.** Each has orbit size **4**, stabilizer order **4** (Klein four V4). H acts on each mask's low/high sets within D; the two V4 subgroups fixing images are `[0,2,3,11]` and `[0,3,4,8]`, conjugate in H.")
A("* Across the four tracked seeds, the 16*4=64 H-images collapse to **8 distinct valid E16 masks** (all recomputed: 100 distinct free lines, E=16, I=408, hist `{1:8,2:384,3:8}`, defects exactly 8+8 supported on D). They form **two orbits A and B of size4**:")
A("")
A("  * **Orbit A** = tracked `E16:0`, tracked `E16:2`, and new `N4`, `N5`.")
A("  * **Orbit B** = tracked `E16:1`, tracked `E16:3`, and new `N0`, `N1`.")
A("")
A("* All eight masks, grouped by H-orbit (hex bit order = original line id; low orientation = Y0 line whose 8 points have residual load1):")
A("")
A("| orbit | label | tracked idx | orientation | low points | hex |")
A("|---|---|---:|---|---|---|")
labels = {}
for k, h in enumerate(sorted(E16["all_images"])):
    a = E16["all_images"][h]
    labels[h] = ("E16:%d" % a["tracked_idx"]) if a["tracked_idx"] is not None else ("NEW:N%d" % k)
for oi, o in enumerate(E16["orbits_under_H"]):
    for h in o:
        a = E16["all_images"][h]
        orient = "103_low" if a["low_points_line103"] else ("117_low" if a["low_points_line117"] else "other")
        st = "E16:%d" % a["tracked_idx"] if a["tracked_idx"] is not None else "**new**"
        A(f"| {'A' if oi == 0 else 'B'} | {labels[h]} | {st} | {orient} | {a['low']} | `{h}` |")
A("")
A("* **The four new E16 masks** (absent from all 168 pre-existing tracked `w37-y0-*` text/output files searched by exact full hex):")
A("")
for a in new16:
    A(f"  * `{a['hex']}` — low orientation {'103' if a['low_points_line103'] else '117'}, low `{a['low']}`, high `{a['high']}`.")
A("")
A("* The new states are all **E=16**, not E<16 and not E0. They are H-symmetry images of the tracked E16 basin: H preserves energy. The round18/19/21 search had observed only four distinct E16 masks; the symmetry closure supplies four more valid E16 minima. The canonical (lex-min under natural free-line order) representative of orbit A is new mask `N4` (`41054120...`); orbit B's canonical representative is tracked `E16:3` (`84046200...`), and the global lex-min among all eight E16 masks is tracked `E16:3`.")
A("")
A("## 4. E24 tracked seeds under H")
A("")
A("* Each of the three tracked E24 seeds has **trivial stabilizer** and a free H-orbit of **size 16**; the three orbits are disjoint, so the closure gives **48 distinct valid E24 images** (all recomputed: E=24, I=412, hist `{1:12,2:376,3:12}`). Their defect sets are not contained in D (`low_in_D=False`, `high_in_D=False`).")
A("* **45 images lie outside the three tracked hints.** Of these, 20 already occur verbatim in pre-existing tracked round18/19/21 raw outputs; **25 were not found in those 168 pre-existing tracked text files** and are additional E24 records (still E=24, no improvement).")
A("")
A("## 5. Symmetry breaking for the residual Z: exact lex-leader CP-SAT")
A("")
A("* Z need not be H-invariant. Since H fixes Y0 setwise, it acts on the set of feasible residual masks by permuting the 300 free-line bits. Any disjoint 2-cover Z has trivial stabilizer in Aut(W) (K3293), hence each H-orbit of solutions has exactly 16 distinct translates. Imposing a lex-min representative is therefore exact and loses no solution.")
A("* `solve_sb.py` uses the tracked round23 compact chord model unchanged: 300 Bool `x_l`, `sum x=100`, 400 loads `L_p=sum_{p in l} x_l`, `I_p=C(L_p,2)` via chords `I_p >= a L_p - a(a+1)/2 (a=1..5)`, `I_p in 0..15`, valid cut `sum I_p>=400`, minimize `I=sum I_p` with `E=2(I-400)`. No lines fixed, no neighborhood restricted.")
A("* Added exact lex-leader for the fixed variable order `0..299`: for each of the 15 nonidentity `g in H`, prefix vars `p_g(0..299)` with `p_0=1`, `p_{t+1} <=> p_t AND (x_t == (g.x)_t)`, and forbidding `p_t=1, x_t=1, (g.x)_t=0` where `(g.x)_t = x_{g(t)}` and `g(t)=free_perms[g][t]`. 4,500 auxiliary Bool variables, 26,940 added linear constraints before presolve (after CP-SAT presolve: 5,508 vars, 15,319 constraints).")
A("* Independent pure-Python audit: forced prefix values satisfy the linear encoding **iff** direct lexicographic comparison over the H-translate holds; 4,912 tests (112 H-images of the seven tracked E16/E24 seeds + 4,800 random-mask translates) agree exactly. On 300 random masks at densities {0.1,0.25,1/3,0.5,0.75}, each full 16-element orbit has exactly one distinct lex-min representative. For the tracked seeds, 19 of 112 translated images satisfy the lex-leader, exactly the expected count: 4 per E16 orbit canonical occurrence (16 total) + 1 per E24 orbit (3).")
A("* **Warm hint:** a canonical E16 representative, namely global lex-min tracked `E16:3` hex `84046200...`; its 4-element E16 orbit has canonical rep `8404...` (the orbit A canonical is the new mask `4105...`). The CP-SAT log reports `The solution hint is complete and is feasible. Its objective value is 408.`")
A("* **Run `sb_full300_w16_s1`** (`sb_full300_w16_s1.json`, `logs/sb_full300_w16_s1.log`): OR-Tools CP-SAT 9.15.6755, 16 workers, seed 1, `max_time_in_seconds=300`, default parameters otherwise. Build 0.90 s; `#Bound 1.20s best:inf next:[400,6000]`; `#1 1.21s best:408 next:[400,407] complete_hint`; search start 1.22 s; wall 300.514 s; final **status FEASIBLE** (time limit), objective **408**, raw best bound **400**.")
A("* **Result:** incumbent is exactly the canonical hint: E=**16**, I=408, Q=8, hist `{1:8,2:384,3:8}`, hex `" + sb["hex"] + "`, independently round-tripped through `geom.eval_hex`, verified lex-leader under H, Y0-overlap 0. Raw bound 400 maps to rigorous integer **I>=400, Q>=0, E>=0** only (E even); no nontrivial bound (not even I>=401). No second solution and no bound-improvement line appeared. Aggregated worker table from the log: 34,072,779 branches, 849,902 conflicts, 12,846 restarts, 481,410,690 Boolean propagations, 409,689,341 integer propagations across the 14 rows (two portfolio entries idle at 0). The top-level `num_branches`/`num_conflicts` fields in the JSON are 0 because CP-SAT returned before its final response aggregation; the table totals are the actual work.")
A("* **Honest verdict:** symmetry breaking did not produce an E<16 incumbent or a nontrivial lower bound in this 300 s single-seed run; fixed-Y0 residual remains open. No claim that lex-leader helps or hurts versus unsymmetrized search is made from this one run (round23 unsym ran 1200 s with the same bound400/incumbent408 outcome). No E0 witness, no huge result.")
A("")
A("## 6. Limits and reproduction")
A("")
A("* `stab_results.json` holds full verified matrices, permutations, orbit partitions, D actions, all 8 E16 masks with per-element images/stabs, E24 orbit details. `results_summary.json` is the compact machine-readable aggregate.")
A("* Exhaustive full-stabilizer conclusion: recompiled tracked `gsp_orbit_hist.c` rerun produced the complete projective PGSp overlap histogram; direct matrix/line checks verify the 16-element subgroup. This is a finite exhaustive computation, not a hand proof of the enumeration itself (the enumeration tool is tracked prior research).")
A("* New E16/E24 findings are same-energy symmetry images; they do not lower E or solve fixed Y0. 'New' for E16 means absent from all pre-existing tracked `w37-y0-*` text outputs; it is a record search, not a claim about unrecorded scratch.")
A("* Reproduce in scratch: `gcc -O3 -march=native -fopenmp -std=c11 -o gsp_orbit_hist.exe <tracked tools/gsp_orbit_hist.c>`; `./gsp_orbit_hist.exe <tracked input/frame_data.txt> gsp_hist_repro.txt`; `python stab.py`; `python solve_sb.py --time 300 --workers 16 --seed 1 --tag sb_full300_w16_s1 --out sb_full300_w16_s1.json`; `python make_report.py`.")
A("* Files: `stab.py`, `stab_results.json`, `gsp_hist_repro.txt`, `gsp_hist_repro.txt.small`, `gsp_hist_repro.log`, `gsp_orbit_hist.exe`, `geom.py` (copy of tracked round23 geometry loader), `tracked_hints.json` (copy), `solve_sb.py`, `sb_full300_w16_s1.json`, `logs/sb_full300_w16_s1.log`, `sb_search_stats.json`, `make_report.py`, `results_summary.json`, `REPORT.md`, `README.md`.")
(HERE / "REPORT.md").write_text("\n".join(lines) + "\n")

readme = """# scratch/y0-orbits-round25 — task-115 Y0 geometric stabilizer, orbits, E16/E24 closure, lex-leader CP-SAT

Scratch-only deliverable (<1 MB); no tracked edits, no commits. Full evidence in [REPORT.md](REPORT.md), machine-readable aggregate in `results_summary.json`, group/orbit tables in `stab_results.json`.

## Results in brief

* **H = Aut_geom(Y0) = Stab_PGSp(4,7)(Y0), order 16, all in PSp, abstractly D16.** Tracked exhaustive PGSp histogram recompiled/rerun: 276,595,200 pairs, min overlap **2**, overlap100 **16** (PSp16/outer0), giving PGSp orbit of Y0 of 17,287,200 images. All 16 stabilizer matrices were directly verified to map frame points and isotropic lines onto themselves and Y0 setwise.
* **Point orbits:** 25, all size16 (semiregular). **All 400 lines:** 31 orbits (`16:21, 8:7, 4:1, 2:2`). **Y0:** 9 orbits (`16:5, 8:2, 2:2`). **Free300:** 22 orbits (`16:16, 8:5, 4:1`).
* **Special lines:** 103 and 117 form one size2 orbit, swapped by 8 elements, each fixed by D8 stabilizer of order8; D=points(103 union 117) is one regular H-orbit of 16 points. Line137 is a regular Y0 orbit member (trivial stabilizer); line302 has a size2 orbit with146 and C8 stabilizer. All three overlap-3 lines {117,137,302} lie in Y0.
* **E16:** the four tracked E16 seeds are not H-invariant. Their H-closure has **8 valid E16 masks in two orbits of size4**: tracked E16:0,E16:2 + new N4,N5 in orbit A; tracked E16:1,E16:3 + new N0,N1 in orbit B. Every mask: E=16, I=408, hist `{1:8,2:384,3:8}`, defects exactly on D, stabilizer V4 (order4). The four new E16 masks are absent from all pre-existing tracked w37-y0 text outputs. Canonical lex-min reps: orbitA=new N4 `41054120...`, orbitB=tracked E16:3 `84046200...` (global E16 min).
* **E24:** three tracked seeds each have trivial stabilizer and disjoint free H-orbits of size16 → 48 valid E24 images (45 outside tracked three; 20 of those occur in pre-existing tracked outputs, 25 not found there). Defects not in D.
* **Lex-leader CP-SAT (full 300 free lines, compact chord model, E16 canonical hint):** exact full-300-bit lex-min under all 15 nonidentity H elements, 4,500 aux Bool / 26,940 linear constraints, audited against direct lex comparison on 4,912 cases. 16 workers, seed1, 300 s: **FEASIBLE**, incumbent canonical E16 **E=16**, raw bound **400 → only E>=0**, no second solution, no bound improvement, no E0, no proof. Fixed-Y0 residual remains open.

## Reproduce

```powershell
cd scratch/y0-orbits-round25
gcc -O3 -march=native -fopenmp -std=c11 -o gsp_orbit_hist.exe <tracked research/experiments/w37-frame-pgl-orbit-20261225/tools/gsp_orbit_hist.c>
.\\gsp_orbit_hist.exe <tracked .../input/frame_data.txt> gsp_hist_repro.txt
python stab.py
python solve_sb.py --time 300 --workers 16 --seed 1 --tag sb_full300_w16_s1 --out sb_full300_w16_s1.json
python make_report.py
```

Artifacts: `stab.py`, `stab_results.json`, `gsp_hist_repro.txt(.small)`, `gsp_hist_repro.log`, `gsp_orbit_hist.exe`, copied `geom.py`/`tracked_hints.json`, `solve_sb.py`, `sb_full300_w16_s1.json`, `logs/sb_full300_w16_s1.log`, `sb_search_stats.json`, `make_report.py`, `results_summary.json`, `REPORT.md`, `README.md`.
"""
(HERE / "README.md").write_text(readme)
print("wrote results_summary.json REPORT.md README.md", (HERE / "results_summary.json").stat().st_size, (HERE / "REPORT.md").stat().st_size, (HERE / "README.md").stat().st_size)
