"""Aggregate high-order geometric realization and H-orbit 2-cover results into
small TSV/JSON deliverables under results/."""
from __future__ import annotations
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORK = HERE / "work"
RESULTS = HERE / "results"
RESULTS.mkdir(exist_ok=True)
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import common  # noqa: E402
import analyze_high as a  # noqa: E402


def pcomp(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def perm_order(p):
    seen = set(); x = tuple(range(len(p))); k = 0
    while x not in seen:
        seen.add(x); x = pcomp(p, x); k += 1
    return k


def closure_points(pt_perms, gens):
    n = len(pt_perms[0])
    ident = tuple(range(n))
    G = {ident}
    gs = [pt_perms[g] for g in gens]
    frontier = [ident]
    while frontier:
        new = []
        for x in frontier:
            for g in gs:
                y = pcomp(g, x)
                if y not in G:
                    G.add(y); new.append(y)
        frontier = new
    return G


def normalize_matrix(M, lam):
    nz = next(M[r][c] for r in range(4) for c in range(4) if M[r][c] % 7)
    inv = pow(nz, -1, 7)
    Mn = [[(M[r][c] * inv) % 7 for c in range(4)] for r in range(4)]
    lamn = (lam * inv * inv) % 7
    assert a.gsp_lambda(Mn) == lamn
    return Mn, lamn


def main():
    geo20 = json.load(open(WORK / "high_order_geometry.json"))
    geo2 = json.load(open(WORK / "high_order_geometry_new236.json"))
    orbit = json.load(open(WORK / "orbit_2cover_results.json"))
    orb_by = {(r["idx"], r.get("group_order")): r for r in orbit}
    rows = []
    for rec in geo20 + geo2:
        src = rec.get("source", "r10only82")
        idx = rec["idx"]
        n = rec["line_count"]
        assert n in (24, 60)
        group = "A5" if n == 60 else "S4"
        els = rec["elements"]
        pt_perms = [tuple(e["point_perm"]) for e in els]
        # element order histogram from point permutations
        ph = Counter(perm_order(p) for p in pt_perms)
        exp = {1: 1, 2: 15, 3: 20, 5: 24} if n == 60 else {1: 1, 2: 9, 3: 8, 4: 6}
        assert dict(ph) == exp, (idx, ph)
        # find greedy generating set of H
        gens = []
        cur = closure_points(pt_perms, gens)
        for i in range(1, n):
            if len(cur) == n:
                break
            if i in gens:
                continue
            trial = closure_points(pt_perms, gens + [i])
            if len(trial) > len(cur):
                gens.append(i); cur = trial
        assert len(cur) == n and len(gens) <= 3, (idx, n, len(cur), gens)
        gen_recs = []
        for g in gens:
            e = els[g]
            assert len(e["matrices"]) == 1, (idx, g, len(e["matrices"]))
            m = e["matrices"][0]
            Mn, lamn = normalize_matrix(m["M"], m["gsp_lambda"])
            assert a.gsp_lambda(Mn) == lamn and lamn != 0
            # verify matrix action on all 400 projective points matches point perm
            pts = common.wplane.points_lex(7)
            pp = e["point_perm"]
            for p in range(400):
                v = pts[p]
                img = tuple(sum(Mn[r][c] * v[c] for c in range(4)) % 7 for r in range(4))
                assert a.canon(img) == pts[pp[p]], (idx, g, p)
            gen_recs.append({
                "h_index": g, "perm_order": perm_order(pt_perms[g]),
                "M": Mn, "gsp_lambda": lamn, "lambda_square": lamn in (1, 2, 4),
                "proj_order": a.proj_order(Mn),
                "M_rows_in_row_major": Mn,
            })
        order_hist = dict(sorted(ph.items()))
        o = orb_by[(idx, n)]
        # independent direct cover verification of mask already in analyze; cover orbit count from orbit
        # min defect load hist of chosen subset
        lines, pt_lines = common.geometry()
        md = o["min_defect"]
        loads = [0] * 400
        for oi in md["chosen_orbits"]:
            for l in o["orbits"][oi]:
                for p in lines[l]:
                    loads[p] += 1
        assert sum(abs(x - 2) for x in loads) == md["min_defect"] == 80
        loadhist = dict(sorted(Counter(loads).items()))
        rows.append({
            "source": src, "idx": idx, "pair_id": rec["pair_id"], "member": rec["member"],
            "origin": rec["origin"], "mask_hex": rec["mask_hex"],
            "aut_order": n, "abstract_group": group,
            "perm_order_hist": json.dumps(order_hist, sort_keys=True),
            "pgl_elements": rec["pgl_realized_elements"], "gsp_elements": rec["gsp_realized_elements"],
            "psp_scalar_elements": rec["psp_up_to_scalar_elements"],
            "all_elements_geometric": (rec["pgl_realized_elements"] == rec["gsp_realized_elements"] == rec["psp_up_to_scalar_elements"] == n),
            "matrix_unique_per_element": all(e["pgl_solution_count"] == 1 for e in els),
            "lambda_values": sorted(set(m["gsp_lambda"] for e in els for m in e["matrices"])),
            "orbit_count_on_400_lines": o["orbit_count"], "orbit_size_list": o["orbit_sizes"],
            "cover_orbits_occupied": len(o["cover_orbits"]),
            "h_invariant_2cover_solutions": o["cp_sat_2cover"]["solutions_found"],
            "h_invariant_2cover_exhaustion": "exhausted" if o["cp_sat_2cover"]["exhausted"] else "not_exhausted",
            "min_defect": md["min_defect"], "min_defect_status": md["status"],
            "min_defect_load_hist": json.dumps(loadhist, sort_keys=True),
            "generators": gen_recs,
        })
        print(f"{src:10s} idx {idx:3d} pair {rec['pair_id']:2d} {rec['member']:10s} {group} |H|={n} orders={order_hist} geometric={n}/{n} generators h={gens} orders={[g['proj_order'] for g in gen_recs]} orbits={o['orbit_count']} 2cover={o['cp_sat_2cover']['solutions_found']} minD={md['min_defect']}")
    # write TSV without generators
    cols = ["source", "idx", "pair_id", "member", "origin", "mask_hex", "aut_order", "abstract_group", "perm_order_hist",
            "pgl_elements", "gsp_elements", "psp_scalar_elements", "all_elements_geometric", "matrix_unique_per_element",
            "lambda_values", "orbit_count_on_400_lines", "orbit_size_list", "cover_orbits_occupied", "h_invariant_2cover_solutions",
            "h_invariant_2cover_exhaustion", "min_defect", "min_defect_status", "min_defect_load_hist"]
    with open(RESULTS / "high_order_summary.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("\t".join(cols) + "\n")
        for r in rows:
            vals = []
            for c in cols:
                v = r[c]
                if isinstance(v, (list, dict)):
                    v = json.dumps(v, sort_keys=True)
                elif isinstance(v, bool):
                    v = "true" if v else "false"
                vals.append(str(v))
            f.write("\t".join(vals) + "\n")
    json.dump({"method": "analyze_high.py + analyze_new236_high.py geometric check; orbit_2cover.py CP-SAT; summarize_results.py",
               "wplane_scale": 7, "field": 7, "symplectic_form_J": a.J,
               "matrix_convention": "rows row-major; point vectors are canonical reps from wplane.points_lex(7); M acts as v -> M v mod 7; M^T J M = lambda J",
               "rows": rows}, open(RESULTS / "generators_and_groups.json", "w", encoding="utf-8"), indent=1)
    # aggregates
    by_group = defaultdict(list)
    for r in rows:
        by_group[r["abstract_group"]].append(r)
    summary = {
        "scope": {"r10only82_high_order_masks": 20, "r11new236_high_order_masks": 2, "total_masks": len(rows),
                  "complement_pairs": len(set((r["source"], r["pair_id"]) for r in rows)),
                  "all_masks_are_exact_m4_covers_loads4": True},
        "geometric_realization": {
            "total_group_elements_checked": sum(r["aut_order"] for r in rows),
            "elements_realized_in_PGL(4,7)": sum(r["pgl_elements"] for r in rows),
            "elements_in_GSp(4,7)": sum(r["gsp_elements"] for r in rows),
            "elements_in_PSp_up_to_scalar": sum(r["psp_scalar_elements"] for r in rows),
            "elements_not_geometric": sum(r["aut_order"] - r["gsp_elements"] for r in rows),
            "all_groups_fully_geometric": all(r["all_elements_geometric"] for r in rows),
            "unique_projective_matrix_per_element": all(r["matrix_unique_per_element"] for r in rows),
            "conclusion": "For every one of the 22 high-order covers, the full abstract Aut graph H is induced by projective matrices in PGSp(4,7); in fact all elements are PSp(4,7) up to scalar (lambda in squares {1,2,4}). Thus Aut_graph(C)=Stab_PGSp(C) and no exotic abstract automorphism occurs in this high-order range.",
            "note_PGSp_vs_GSp": "lambda square means each projective class has a representative in Sp(4,7); lambda may be 1,2,4 depending on the reconstructed scalar normalization, but all are squares. Normalized generator matrices in generators_and_groups.json satisfy M^T J M = lambda J.",
        },
        "by_group": {
            g: {"masks": len(rs), "complement_pairs": len(set((r["source"], r["pair_id"]) for r in rs)),
                "aut_order": rs[0]["aut_order"], "perm_order_histogram": json.loads(rs[0]["perm_order_hist"]),
                "sources": dict(Counter(r["source"] for r in rs)),
                "origins": dict(Counter(r["origin"] for r in rs)),
                "all_elements_realized": all(r["all_elements_geometric"] for r in rs),
                "lambda_values_seen": sorted(set(v for r in rs for v in r["lambda_values"])),
                "orbit_count_multiset_on_400_lines": dict(sorted(Counter(r["orbit_count_on_400_lines"] for r in rs).items())),
                "orbit_sizes": {str(k): v for k, v in sorted(Counter(tuple(r["orbit_size_list"]) for r in rs).items())},
                "cover_orbits_occupied": dict(sorted(Counter(r["cover_orbits_occupied"] for r in rs).items()))}
            for g, rs in sorted(by_group.items())},
        "H_invariant_2covers": {
            "models_solved": len(rows), "valid_exact_2covers_found": 0,
            "all_feasibility_searches_INFEASIBLE_exhaustive": all(r["h_invariant_2cover_solutions"] == 0 and r["h_invariant_2cover_exhaustion"] == "exhausted" for r in rows),
            "min_sum_abs_load_minus_2": dict(Counter(r["min_defect"] for r in rows)),
            "min_defect_status": dict(Counter(r["min_defect_status"] for r in rows)),
            "independent_checks": "All 10 A5 rows: brute force over all 2^14 orbit subsets independently gives min defect 80 and 0 exact 2covers. All 22 reported min-defect subsets directly recomputed from lines: defect 80. S4 rows: CP-SAT proof (25 orbit vars, INFEASIBLE for exact==2; OPTIMAL objective80).",
            "conclusion": "No H-invariant line-side 2-cover exists for any of the 22 geometric high-order groups (10 A5, 12 S4). The closest H-invariant line subsets have defect 80 (loads not all 2); no positive 2cover to report.",
        },
        "deliverable_files": ["scripts: common.py, analyze_high.py, analyze_new236_high.py, orbit_2cover.py, summarize_results.py",
                              "results/high_order_summary.tsv", "results/generators_and_groups.json", "results/summary.json",
                              "work/high_order_geometry.json (all 888 projective matrices & point permutations)",
                              "work/high_order_geometry_new236.json", "work/orbit_2cover_results.json", "work/analyze.log", "work/orbit.log"],
    }
    json.dump(summary, open(RESULTS / "summary.json", "w", encoding="utf-8"), indent=1)
    print("\nsummary saved", RESULTS / "summary.json")


if __name__ == "__main__":
    main()
