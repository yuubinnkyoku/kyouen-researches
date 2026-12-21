"""Artifact cross-checks and YAML validation for the K1468 / K1469 audit.

Reads (never writes) the recorded artifacts, re-validates their internal
identities, checks the recorded witnesses against this audit's own board, and
validates the two knowledge items' front matter.

Writes audit_raw.json next to this file.
"""

import json
import os
import re
import sys
from fractions import Fraction

import yaml

import verify_w33 as V

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(EXP, "..", "..", ".."))
OUT = {}

K1468 = "research/knowledge/items/K1468-gq-kyouen-ceiling-ladder.md"
K1469 = "research/knowledge/items/K1469-w33-hemisystem-census.md"


def rp(p):
    return os.path.join(REPO, p.replace("/", os.sep))


def load(p):
    with open(rp(p), encoding="utf-8") as f:
        return json.load(f)


# ------------------------------------------------------------------ boards
def main():
    pts3, lines3, orth3 = V.build_board(3)
    n = len(pts3)
    hemis, _ = V.enum_exact_t(lines3, n, 2)
    hemis = [frozenset(H) for H in hemis]
    hset = set(hemis)
    full = frozenset(range(n))

    # ---------------- artifacts ----------------
    ladder = load("research/experiments/w33-hemisystem-20261201/output/w33_ladder.json")
    hem = load("research/experiments/w33-hemisystem-20261201/output/w33_hemisystem.json")
    inv = load("research/experiments/w33-hemisystem-20261201/output/w33_hemisystem_invariants.json")
    doily = load("research/experiments/w33-hemisystem-20261201/output/doily_ladder.json")
    spec = load("research/experiments/w33-ovoid-20261201/output/w33_s1_spectrum.json")
    blk = load("research/experiments/w33-blocking-20261201/output/w33_blocking_family.json")
    ilad = load("research/experiments/w33-hemisystem-20261201/independent_ladder/result.json")
    ibnd = load("research/experiments/w33-hemisystem-20261201/independent_bound/result.json")
    ido = load("research/experiments/w33-hemisystem-20261201/independent_doily/result.json")
    iq5 = load("research/experiments/w33-hemisystem-20261201/independent_q5/result.json")
    ist = load("research/experiments/w33-hemisystem-20261201/independent_structure/result.json")
    isx = load("research/experiments/w33-hemisystem-20261201/independent_structure/structure_extra.json")

    # ---------- A. recorded ladder internal consistency ----------
    rows = {}
    for s in range(5):
        r = ladder["ladder"][str(s)]
        rows[str(s)] = {
            "ceiling": r["ceiling"],
            "ceiling_equals_10s": r["ceiling"] == 10 * s,
            "K": r["K"],
            "attained": r["attained"],
            "attained_equals_K_eq_ceiling": r["attained"] == (r["K"] == r["ceiling"]),
            "count": r["count"],
        }
    OUT["w33_ladder_rows"] = rows
    OUT["w33_ladder_rows_all_consistent"] = all(
        v["ceiling_equals_10s"] and v["attained_equals_K_eq_ceiling"] for v in rows.values())
    OUT["w33_ladder_K_matches_my_computation"] = [rows[str(s)]["K"] for s in range(5)] == [0, 7, 20, 29, 40]
    OUT["w33_ladder_counts_match"] = {str(s): rows[str(s)]["count"] for s in range(5)} == {
        "0": 1, "1": 2880, "2": 432, "3": 360, "4": 1}

    # ---------- B. doily ladder internal consistency ----------
    drows = {}
    for s in range(4):
        r = doily["ladder"][str(s)]
        drows[str(s)] = {
            "ceiling": r["ceiling"], "ceiling_equals_5s": r["ceiling"] == 5 * s,
            "K": r["K"], "attained": r["attained_ceiling"],
            "attained_equals_K_eq_ceiling": r["attained_ceiling"] == (r["K"] == r["ceiling"]),
            "count_extremal": r["count_extremal"],
            "count_exact_s": r["count_with_every_line_exactly_s"],
            "counts_agree": r["count_extremal"] == r["count_with_every_line_exactly_s"],
        }
    OUT["doily_ladder_rows"] = drows
    OUT["doily_ladder_all_consistent"] = all(
        v["ceiling_equals_5s"] and v["attained_equals_K_eq_ceiling"] and v["counts_agree"]
        for v in drows.values())

    # ---------- C. s=1 spectrum ----------
    nb = {int(k): v for k, v in spec["N_by_size"].items()}
    OUT["s1_spectrum"] = {
        "N_total": sum(nb.values()),
        "N_by_size": {str(k): v for k, v in sorted(nb.items())},
        "recorded_n_positions": spec["n_positions"],
        "max_size": max(nb),
        "maximal_by_size": spec["maximal_by_size"],
    }
    mg = spec["M_by_size_grundy"]
    per_size = {int(k): sum(v.values()) for k, v in mg.items()}
    OUT["s1_spectrum"]["M_sums_equal_N"] = per_size == nb
    gt = {int(k): v for k, v in spec["grundy_totals"].items()}
    OUT["s1_spectrum"]["grundy_totals_sum"] = sum(gt.values())
    OUT["s1_spectrum"]["grundy_totals_match_M"] = {
        g: sum(mg[s].get(g, 0) for s in mg) for g in (0, 1, 2)} == gt

    # ---------- D. exact_t ----------
    OUT["exact_t"] = {
        str(t): {"count": hem["exact_t"][str(t)]["count"],
                 "expected_size": hem["exact_t"][str(t)]["expected_size"],
                 "nodes": hem["exact_t"][str(t)]["nodes"]}
        for t in (1, 2, 3)}
    OUT["exact_t_histogram_first_solution"] = hem["hemisystem_check"]["line_intersection_histogram"]

    # ---------- E. invariants ----------
    hist = {int(k): v for k, v in inv["pairwise_intersection_histogram"].items()}
    OUT["invariants"] = {
        "count_hemisystems": inv["count_hemisystems"],
        "complement_closed": inv["complement_closed"],
        "histogram": {str(k): v for k, v in sorted(hist.items())},
        "histogram_sum": sum(hist.values()),
        "C432_2": 432 * 431 // 2,
        "histogram_sum_equals_C432_2": sum(hist.values()) == 432 * 431 // 2,
        "nonisotropic_total": inv["nonisotropic_2spaces_total"],
        "nonisotropic_inside": inv["nonisotropic_2spaces_inside"],
        "degree_sequence_keys": list(inv["collinearity_degree_sequences"].keys()),
        "degree_sequence_value": list(inv["collinearity_degree_sequences"].values()),
        "degree_sequence_is_20_fours": all(
            [int(x) for x in k.split("|")] == [4] * 20 for k in inv["collinearity_degree_sequences"]),
    }

    # ---------- F. blocking family ----------
    tau = blk["tau"]
    OUT["blocking"] = {
        "K": blk["K"], "tau": tau, "40_minus_tau": 40 - tau,
        "count_minimum": blk["count_minimum"], "count_maximum_line_free": blk["count_maximum_line_free"],
        "counts_equal": blk["count_minimum"] == blk["count_maximum_line_free"],
        "lower_bound_tau_ge": blk["lower_bound"]["tau_ge"],
        "max_partial_ovoid": blk["lower_bound"]["max_partial_ovoid"],
        "complements_line_free_verified": blk["complements_line_free_verified"],
        "parametrisation": blk["upper_bound"]["parametrisation"],
        "distinct_sets": blk["upper_bound"]["distinct_sets"],
    }

    # ---------- G. witnesses from independent_ladder ----------
    def line_hits(S):
        return [sum(1 for q in L if q in S) for L in lines3]

    w1 = set(ilad["witness"]["1"]["points"])
    w3 = list(ilad["witness"]["3"]["points"])
    w2 = frozenset(ilad["witness"]["2"]["points"])
    OUT["witnesses"] = {
        "s1_size": len(w1),
        "s1_is_partial_ovoid": all(sum(1 for q in L if q in w1) <= 1 for L in lines3),
        "s1_line_histogram": {str(k): line_hits(w1).count(k) for k in sorted(set(line_hits(w1)))},
        "s2_size": len(w2),
        "s2_is_one_of_my_432": w2 in hset,
        "s2_histogram": {str(k): line_hits(w2).count(k) for k in sorted(set(line_hits(w2)))},
        "s3_size": len(w3),
        "s3_max_line_intersection": max(line_hits(set(w3))),
        "s3_line_free": max(line_hits(set(w3))) <= 3,
        "s3_histogram": {str(k): line_hits(set(w3)).count(k) for k in sorted(set(line_hits(set(w3))))},
        "s3_complement_size": 40 - len(w3),
        "s3_complement_blocks_all_lines": all(
            sum(1 for q in L if q not in set(w3)) >= 1 for L in lines3),
        "s3_complement": sorted(set(range(40)) - set(w3)),
    }

    # ---------- H. the C(P,U) construction of 360 blocking sets ----------
    def B(x, y):
        return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % 3

    perp = {}
    for P in range(n):
        perp[P] = [x for x in range(n) if B(pts3[x], pts3[P]) == 0]
    planes = {}
    for P in range(n):
        plane = perp[P]
        # all 2-dim subspaces inside the 13-point plane
        pset = set(plane)
        plines = set()
        for a in plane:
            for b in plane:
                if a >= b:
                    continue
                span = set()
                for al in range(3):
                    for be in range(3):
                        if al == 0 and be == 0:
                            continue
                        v = tuple((al * pts3[a][k] + be * pts3[b][k]) % 3 for k in range(4))
                        span.add(pts3.index(V.norm(v, 3)))
                if span <= pset:
                    plines.add(frozenset(span))
        planes[P] = plines
    construction = []
    for P in range(n):
        U_lines = [U for U in planes[P] if P not in U]
        for U in U_lines:
            Uperp = frozenset(q for q in range(n) if all(B(pts3[q], pts3[u]) == 0 for u in U))
            C = frozenset((set(perp[P]) - (set(U) | {P})) | (set(Uperp) - {P}))
            construction.append((P, U, C))
    sizes = sorted({len(C) for _, _, C in construction})
    distinct = len({C for _, _, C in construction})
    all_block = all(all(sum(1 for q in L if q in C) >= 1 for L in lines3) for _, _, C in construction)
    all_comp_line_free = all(all(sum(1 for q in L if q in C) <= 3 for L in lines3)
                             for _, _, C in construction)
    OUT["blocking_construction"] = {
        "num_pairs": len(construction),
        "sizes": sizes,
        "distinct_sets": distinct,
        "all_blocking": all_block,
        "all_complements_line_free": all_comp_line_free,
        "lines_per_plane_distinct": sorted({len(v) for v in planes.values()}),
        "lines_not_through_P_distinct": sorted({len([U for U in planes[P] if P not in U])
                                                for P in range(n)}),
        "equals_recorded_360": distinct == 360 and len(construction) == 360,
    }

    # ---------- I. compare recorded values with my recomputation ----------
    my_hist = {}
    for i in range(len(hemis)):
        for j in range(i + 1, len(hemis)):
            k = len(hemis[i] & hemis[j])
            my_hist[k] = my_hist.get(k, 0) + 1
    OUT["compare"] = {
        "histogram_identical_to_artifact": {str(k): my_hist[k] for k in sorted(my_hist)} ==
                                           {str(k): hist[k] for k in sorted(hist)},
        "my_histogram": {str(k): my_hist[k] for k in sorted(my_hist)},
        "count_432": len(hemis) == 432,
        "complement_pairs": sum(1 for H in hemis if tuple(sorted(H)) < tuple(sorted(full - H))),
        "degree4_all": all(
            all(sum(1 for q in H if orth3[p][q]) == 4 for p in H) for H in hemis),
        "edges_all_40": all(sum(1 for p in H for q in H if p < q and orth3[p][q]) == 40 for H in hemis),
        "board_matches_independent_structure_points": [list(map(list, pts3))][0] == ist["board"]["point_labels"],
        "board_matches_independent_structure_lines": [sorted(L) for L in lines3] ==
                                                     sorted([sorted(L) for L in ist["board"]["lines"]]),
        "board_matches_independent_structure_facts": {
            "num_nonisotropic_2spaces": ist["board"]["num_nonisotropic_2spaces"],
            "num_collinear_pairs": ist["board"]["num_collinear_pairs"],
            "all_points_absolute": ist["board"]["all_points_absolute_B_xx_0"],
        },
        "structure_count_matches": ist["count_hemisystems"] == len(hemis),
        "structure_hemisystems_identical": {frozenset(H) for H in ist["hemisystems"]} == hset,
        "extra_matches": {
            "stabiliser_order": isx["stabiliser"]["order_in_PSp43_acting_on_40_points"],
            "stabiliser_order_Sp": isx["stabiliser"]["order_in_Sp43"],
            "profile": isx["stabiliser"]["element_order_profile"],
            "orbits_on_S": isx["stabiliser"]["orbits_on_S"],
            "point_stabiliser_order": isx["stabiliser"]["point_stabiliser_order"],
            "point_stabiliser_orbits": isx["stabiliser"]["point_stabiliser_orbits_on_S"],
            "swap": isx["stabiliser"]["num_g_swapping_S_with_complement"],
            "pair_order": isx["stabiliser"]["setwise_stabiliser_of_pair_order"],
            "pair_profile": isx["stabiliser"]["setwise_stabiliser_order_profile"],
            "four_cycles": isx["induced_collinearity_graph_on_S"]["four_cycles"],
            "charpoly": isx["induced_collinearity_graph_on_S"]["characteristic_polynomial"],
            "spectrum": isx["induced_collinearity_graph_on_S"]["spectrum"],
            "nonedge_cn": isx["induced_collinearity_graph_on_S"]["common_neighbours_on_nonedges"],
            "diameter": isx["induced_collinearity_graph_on_S"]["diameter"],
            "girth": isx["induced_collinearity_graph_on_S"]["girth"],
            "triangles": isx["induced_collinearity_graph_on_S"]["triangles"],
            "pair_counts": isx["pair_counts"],
            "nonisotropic": isx["nonisotropic_2spaces"],
            "perp5": ist["perp_and_polarity"]["perp_intersection_size_when_p_in_S"],
            "perp8": ist["perp_and_polarity"]["perp_intersection_size_when_p_not_in_S"],
            "S_perp_empty": ist["perp_and_polarity"]["perp_of_S_is_empty"],
            "rank_Q": ist["rank_of_incidence_matrix_over_Q"],
            "rank_GF2": ist["rank_of_incidence_matrix_over_GF2"],
            "kerGF2": ist["kernel_over_GF2_dimension"],
            "solution_dim": ist["solution_space_dimension"],
            "dfs_nodes": ist["dfs_nodes"],
            "independent_counts": ist["independent_counts"],
            "group_order_key": ist["group_order_Sp43"],
            "orbit_stabiliser_product": ist["orbit_stabiliser_product"],
        },
    }

    # independent ladder / bound / doily / q5 cross-checks
    OUT["compare_independent"] = {
        "ladder_K": [ilad["K"][str(s)] for s in range(5)],
        "ladder_ceilings": [ilad["ceilings"][str(s)] for s in range(5)],
        "ladder_attained": [ilad["attained"][str(s)] for s in range(5)],
        "ladder_count_attaining": [ilad["count_attaining"][str(s)] for s in range(5)],
        "ladder_count_exact_s": [ilad["count_exact_s"][str(s)] for s in range(5)],
        "ladder_ceiling_defect": [ilad["ceiling_defect"][str(s)] for s in range(5)],
        "ladder_defect_plus_K_eq_ceiling": all(
            ilad["ceiling_defect"][str(s)] + ilad["K"][str(s)] == ilad["ceilings"][str(s)]
            for s in range(5)),
        "bound_ceiling_table": [(r["board"], r["s"], r.get("ceiling"), r.get("actual_K"),
                                 r.get("attained")) for r in ibnd["ceiling_table"]],
        "doily_ladder": [(d["s"], d["ceiling"], d["K"], d["attained"], d["count"])
                         for d in ido["ladder"]],
        "doily_safe_totals": [d["num_sets_satisfying_constraint"] for d in ido["ladder"]],
        "doily_ovoids": ido["ovoids"]["count"],
        "doily_complements": ido["ovoid_complements"]["count"],
        "q5_size": iq5["size"],
        "q5_verified": iq5["verification"],
    }

    # ---------- J. YAML checks ----------
    VOCAB = yaml.safe_load(open(rp("research/knowledge/VOCABULARY.yaml"), encoding="utf-8"))
    item_files = sorted(os.listdir(rp("research/knowledge/items")))
    existing_ids = {f.split("-")[0] for f in item_files}
    fm_re = re.compile(r"---\r?\n(.*?)\r?\n---\r?\n(.*)", re.S)
    REQUIRED = ["id", "title", "kind", "status", "topics", "aliases", "relations", "artifacts"]

    def check_item(path):
        text = open(rp(path), encoding="utf-8-sig").read()
        m = fm_re.fullmatch(text)
        res = {"path": path, "front_matter_parses": bool(m), "errors": [], "warnings": []}
        if not m:
            res["errors"].append("no front matter")
            return res
        fm_text, body = m.group(1), m.group(2)
        # duplicate keys
        try:
            seen = []

            class L(yaml.SafeLoader):
                pass

            def unique(loader, node, deep=False):
                out = {}
                for k, v in node.value:
                    key = loader.construct_object(k, deep=deep)
                    if key in out:
                        raise ValueError(f"duplicate key {key}")
                    out[key] = loader.construct_object(v, deep=deep)
                return out

            L.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique)
            item = yaml.load(fm_text, Loader=L)
        except Exception as exc:  # noqa: BLE001
            res["errors"].append(f"yaml error: {exc}")
            return res
        res["id"] = item.get("id")
        res["kind"] = item.get("kind")
        res["status"] = item.get("status")
        missing = [k for k in REQUIRED if k not in item]
        if missing:
            res["errors"].append(f"missing required fields: {missing}")
        if item.get("kind") not in VOCAB["kinds"]:
            res["errors"].append(f"illegal kind {item.get('kind')!r}")
        elif item.get("status") not in VOCAB["status_by_kind"][item["kind"]]:
            res["errors"].append(f"status {item.get('status')!r} illegal for kind {item.get('kind')!r}")
        for t in item.get("topics") or []:
            if t not in VOCAB["topics"]:
                res["errors"].append(f"illegal topic {t!r}")
        for a in item.get("artifacts") or []:
            role = a.get("role")
            if role not in VOCAB["artifact_roles"]:
                res["errors"].append(f"illegal artifact role {role!r}")
            ap = a.get("path", "")
            if ap.startswith("/") or ap.startswith("http"):
                res["errors"].append(f"absolute/external artifact path {ap!r}")
            elif not os.path.exists(rp(ap)):
                res["errors"].append(f"missing artifact path {ap!r}")
            if not os.path.isfile(rp(ap)) and os.path.exists(rp(ap)):
                res["warnings"].append(f"artifact path is a directory: {ap!r}")
        for r in item.get("relations") or []:
            if r.get("type") not in VOCAB["relations"]:
                res["errors"].append(f"illegal relation type {r.get('type')!r}")
            tgt = r.get("target")
            if tgt == item.get("id"):
                res["errors"].append("self relation")
            if tgt not in existing_ids:
                res["errors"].append(f"missing relation target {tgt!r}")
            if not r.get("note"):
                res["warnings"].append(f"relation to {tgt} without note")
        # YAML hygiene: unquoted colon-space / tabs / trailing spaces in the front matter
        for lineno, line in enumerate(fm_text.splitlines(), start=2):
            if "\t" in line:
                res["errors"].append(f"line {lineno}: tab character in YAML")
            m2 = re.match(r"^\s*(?:-\s+)?([A-Za-z_][\w-]*):\s+(.*)$", line)
            if m2:
                val = m2.group(2)
                quoted = val[:1] in "\"'[{&*|>"
                if not quoted and ": " in val:
                    res["errors"].append(f"line {lineno}: unquoted colon-space in {m2.group(1)}")
                if not quoted and " #" in val:
                    res["errors"].append(f"line {lineno}: unquoted ' #' in {m2.group(1)}")
            elif line.rstrip() != line:
                res["warnings"].append(f"line {lineno}: trailing whitespace")
        # body must not contain a second front matter marker
        res["body_lines"] = len(body.splitlines())
        res["artifact_count"] = len(item.get("artifacts") or [])
        res["relation_count"] = len(item.get("relations") or [])
        res["artifact_paths"] = [a.get("path") for a in item.get("artifacts") or []]
        res["relation_targets"] = [r.get("target") for r in item.get("relations") or []]
        res["topics"] = item.get("topics")
        return res

    OUT["yaml"] = {"K1468": check_item(K1468), "K1469": check_item(K1469)}
    # relation targets that do exist and are readable
    OUT["relation_target_files"] = {
        t: [f for f in item_files if f.startswith(t + "-")] for t in
        ["K1365", "K1463", "K1465", "K1468", "K1469"]}

    with open(os.path.join(HERE, "audit_raw.json"), "w", encoding="utf-8") as f:
        json.dump(OUT, f, indent=1, sort_keys=True, ensure_ascii=False)
    print(json.dumps(OUT, indent=1, sort_keys=True, ensure_ascii=False))


if __name__ == "__main__":
    main()
