#!/usr/bin/env python3
"""Round21: aggregate all saved outputs into results_summary.json, with strict
cross-file consistency assertions.  Read-only on result files; writes only
output/results_summary.json and output/sha256_manifest.txt."""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
OUT = HERE / "output"


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    verified = json.loads((OUT / "elements_verified.json").read_text())
    calib = json.loads((OUT / "calibration.json").read_text())
    elems = verified["elements"]
    assert len(elems) == 8
    elements_summary = []
    for m in elems:
        c = calib["per_element"][m["index"]]
        elements_summary.append(dict(
            index=m["index"], seed=m["seed"], matrix_mod7=m["M"],
            symplectic=m["symplectic"], projective_order=m["projective_order"], scalar=m["scalar"],
            point_cycle_type=m["point_cycle_type"], line_cycle_type=m["line_cycle_type"],
            stored_line_orbits_match=m["stored_line_orbits_match"],
            long_line_orbits=m["long_line_orbits"], long_lines=m["long_lines"],
            short_orbits=m["short_orbits"], short_lines=m["short_lines"],
            short_line_pool_size=m["short_line_pool_size"], short_choice_count=m["short_choice_count"],
            short_pair_intersection_hist=m["short_pair_intersection_hist"],
            short_pair_intersections_all_zero=m["short_pair_intersections_all_zero"],
            point_short_degree_hist=m["point_short_degree_hist"],
            short_point_count=m["short_point_count"],
            whole_short_point_orbits=m["whole_short_point_orbits"],
            partial_short_point_orbits=m["partial_short_point_orbits"],
            t_short_line_cycles_mapping=m["t_short_line_cycles"],
            t_short_line_cycles_sizes=dict(sorted(Counter(len(o) for o in m["t_short_line_cycles"]).items())),
            t_choice_orbit_sizes=dict(sorted(Counter(len(o) for o in m["t_choice_cycles"]).items())),
            t_choice_orbit_count=m["t_choice_orbit_count"],
            o0_sequence=m["o0_sequence"],
        ))

    calibration_summary = []
    for c in calib["per_element"]:
        calibration_summary.append(dict(
            element_index=c["element_index"], total_masks=c["total_masks"],
            distinct_masks=c["distinct_masks"],
            balanced_all_98_long_weights_equal_1=c["balanced_all_98_long_weights_equal_1"],
            balanced_masks_hex=c["balanced_masks_hex"],
            deviant_long_orbits_count_min=c["deviant_long_orbits_count_min"],
            deviant_long_orbits_count_max=c["deviant_long_orbits_count_max"],
            distinct_weight_multiset_patterns=c["distinct_weight_multiset_patterns"],
            weight_value_histogram=c["weight_value_histogram"],
            short_selected_count_histogram=c["short_selected_count_histogram"],
            old1428_total=c["old1428_total"], old1428_balanced=c["old1428_balanced"],
            old1428_deviant_min=min(int(k) for k in c["old1428_deviant_histogram"]),
            old1428_deviant_max=max(int(k) for k in c["old1428_deviant_histogram"]),
        ))

    cpsat = []
    tot_infeas = tot_feas = tot_unknown = tot_sol = 0
    for i in range(8):
        p = OUT / f"c4_e{i}_direct_results.json"
        d = json.loads(p.read_text())
        rs = d["results"]
        assert d["element_index"] == i and d["tag"] == f"e{i}_direct"
        assert len(rs) == 28 and {r["choice_index"] for r in rs} == set(range(28))
        expected_choices = [list(c) for c in __import__("itertools").combinations(range(8), 2)]
        for r in rs:
            assert r["choice"] == expected_choices[r["choice_index"]]
        statuses = Counter(r["status"] for r in rs)
        walls = [r["elapsed"] for r in rs]
        n_found = sum(len(r["solutions"]) for r in rs)
        assert n_found == 0 and len(d["solutions_validated"]) == 0
        tot_infeas += statuses.get("INFEASIBLE", 0)
        tot_feas += statuses.get("FEASIBLE", 0) + statuses.get("OPTIMAL", 0)
        tot_unknown += statuses.get("UNKNOWN", 0)
        tot_sol += n_found
        cpsat.append(dict(
            element_index=i, element_seed=elems[i]["seed"], tag=d["tag"], file=f"output/{p.name}",
            solver="OR-Tools CP-SAT 9.15.6755", time_limit_s=d["time_limit"], workers=d["workers"],
            procs=d["procs"], cpsat_random_seed=d["seed"], max_solutions=d["max_solutions"], symbreak=d["symbreak"],
            choices_run=len(rs), statuses=dict(statuses), feasible=statuses.get("FEASIBLE", 0) + statuses.get("OPTIMAL", 0),
            unknown_timeout=statuses.get("UNKNOWN", 0), solutions_found=n_found,
            elapsed_s=d["elapsed"], per_case_elapsed_min_s=min(walls), per_case_elapsed_max_s=max(walls),
            per_case_elapsed_sum_s=round(sum(walls), 3),
            max_case_choice_index=walls.index(max(walls)), max_case_short_lines=[elems[i]["short_lines"][j] for j in rs[walls.index(max(walls))]["choice"]],
        ))

    milp = []
    m_infeas = 0
    for i in range(8):
        p = OUT / f"crosscheck_milp_e{i}.json"
        d = json.loads(p.read_text())
        rs = d["results"]
        assert d["element_index"] == i and d["tag"] == f"e{i}"
        assert len(rs) == 28 and {r["choice_index"] for r in rs} == set(range(28))
        assert len(d["solutions_validated"]) == 0
        labels = Counter(r["label"] for r in rs)
        assert all(r["scipy_status"] == 2 for r in rs), "unexpected HiGHS status"
        m_infeas += labels.get("INFEASIBLE", 0)
        milp.append(dict(
            element_index=i, seed=elems[i]["seed"], tag=d["tag"], file=f"output/{p.name}",
            solver="SciPy 1.18.0 milp / HiGHS (independent solver stack)",
            model="392 binary vars, 98 orbit + 400 point equality rows, zero objective",
            time_limit_s=d["time_limit"], choices_run=len(rs), label_counts=dict(labels),
            scipy_infeasible_status_2=sum(1 for r in rs if r["scipy_status"] == 2),
            solutions_found=len(d["solutions_validated"]), elapsed_s=d["elapsed"],
            per_case_elapsed_min_s=min(r["elapsed"] for r in rs),
            per_case_elapsed_max_s=max(r["elapsed"] for r in rs),
        ))

    assert tot_infeas == 224 and tot_feas == 0 and tot_unknown == 0 and tot_sol == 0
    assert m_infeas == 224
    assert all(c["balanced_all_98_long_weights_equal_1"] == 0 and c["old1428_balanced"] == 0 for c in calibration_summary)

    manifest = []
    for p in sorted(OUT.iterdir()):
        if p.is_file() and p.name not in ("results_summary.json", "sha256_manifest.txt"):
            manifest.append(dict(file=f"output/{p.name}", bytes=p.stat().st_size, sha256=sha256(p)))
    (OUT / "sha256_manifest.txt").write_text("".join(f"{x['sha256']}  {x['file']}\n" for x in manifest))

    total_bytes = 0
    for root, dirs, files in __import__("os").walk(HERE):
        for fn in files:
            total_bytes += (Path(root) / fn).stat().st_size
    result = dict(
        round=21, task="task-93 balanced C4 slices for W(3,7) line-side 2-covers",
        directory="scratch/balanced-c4-round21", status="EXACT FINITE NEGATIVE for all 8 explicit elements x all 28 actual short choices",
        no_tracked_edits=True,
        directory_bytes_excluding_this_summary_and_manifest=total_bytes,
        calibration=dict(
            known_mask_source=calib["known_source"], known_count=calib["known_count"],
            old1428_count=calib["old1428_count"],
            balanced_definition=calib["balanced_definition"],
            per_element=calibration_summary,
        ),
        elements=elements_summary,
        cpsat=dict(solver="OR-Tools CP-SAT 9.15.6755, max_time_in_seconds=15, 2 workers/process, 8 processes, max 1 solution, no symmetry breaking (symbreak=none)",
                   total_cases=224, total_infeasible=tot_infeas, total_feasible=tot_feas,
                   total_unknown_or_timeout=tot_unknown, total_solutions=tot_sol, per_element=cpsat),
        milp_crosscheck=dict(total_cases=224, total_infeasible=m_infeas, total_feasible=0,
                             total_timeout=0, per_element=milp),
        candidate_validation=dict(feasible_solutions=0, new_or_asymmetric_candidates=0,
                                  profile_aut_known_orbit_membership="not applicable: no feasible solution was produced by either solver"),
        limits=[
            "Statement is exact for the eight explicit point-semiregular order-4 elements in round19 output/order4_elements.json and all 28 short choices each (224 cases).",
            "All eight concrete elements have line type 2^4 4^98, hence an 8-line short pool and C(8,2)=28 choices; the 16-line/120-choice expectation does not match the artifact.",
            "No element of line type 1^8 4^98 was present in the artifact; unsampled order-4 elements and non-balanced selections were not tested.",
            "No balanced 2-cover exists in these slices; this does not classify all 2-covers or order-4 elements.",
        ],
        artifacts=manifest,
    )
    (OUT / "results_summary.json").write_text(json.dumps(result, indent=1) + "\n")
    print(json.dumps(dict(
        cpsat=[(x["element_index"], x["statuses"], x["elapsed_s"], x["per_case_elapsed_max_s"]) for x in cpsat],
        milp=[(x["element_index"], x["label_counts"], x["elapsed_s"]) for x in milp],
        totals=dict(cpsat_infeasible=tot_infeas, cpsat_feasible=tot_feas, cpsat_unknown=tot_unknown, milp_infeasible=m_infeas),
        directory_bytes=total_bytes,
        calibration=[(c["element_index"], c["deviant_long_orbits_count_min"], c["deviant_long_orbits_count_max"], c["distinct_weight_multiset_patterns"]) for c in calibration_summary],
    ), indent=1))


if __name__ == "__main__":
    main()
