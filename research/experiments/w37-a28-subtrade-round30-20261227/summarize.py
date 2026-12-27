#!/usr/bin/env python3
"""Re-read all result artifacts, assert the combined conclusion, and write
results/summary.json.  Does not run any solver."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
R = HERE / "results"
TRADE = ROOT / "research/experiments/w37-trades25-20261226/output/a28_trade.json"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    c = json.loads((R / "cpsat_results.json").read_text(encoding="utf-8"))
    s = json.loads((R / "sat_results.json").read_text(encoding="utf-8"))
    m = json.loads((R / "milp_results.json").read_text(encoding="utf-8"))
    g = json.loads((R / "connectivity_certificate.json").read_text(encoding="utf-8"))
    cp_primary = [r for r in c["results"] if r["tag"] == "primary_fixed_k"]
    cp_agg = [r for r in c["results"] if r["tag"] == "primary_aggregate_1_to_14"]
    cp_ctrl = [r for r in c["results"] if r["tag"] == "control_fixed_k"]
    cp_ext = [r for r in c["results"] if r["tag"] == "symmetry_extension_fixed_k"]
    assert sorted(r["k"] for r in cp_primary) == list(range(1, 15))
    assert all(r["status"] == "INFEASIBLE" for r in cp_primary)
    assert len(cp_agg) == 1 and cp_agg[0]["status"] == "INFEASIBLE"
    assert all(r["status"] == "INFEASIBLE" for r in cp_ext)
    assert sorted(r["k"] for r in cp_ctrl) == [0, 28]
    for r in cp_ctrl:
        assert r["status"] in ("OPTIMAL", "FEASIBLE")
        assert r["verified"]["k_matches"] and r["verified"]["incidence_equal"]
        assert r["verified"]["sizes"] == [r["k"], r["k"]]
        assert r["verified"]["A_subset_A"] and r["verified"]["R_subset_R"] and r["verified"]["disjoint"]
        assert r["solution"]["x_indices"] == list(range(28)) if r["k"] == 28 else r["solution"]["x_indices"] == []
        assert r["solution"]["y_indices"] == list(range(28)) if r["k"] == 28 else r["solution"]["y_indices"] == []
    cp_primary = sorted(cp_primary, key=lambda r: r["k"])

    sat_primary = [r for r in s["results"] if 1 <= r["k"] <= 14]
    sat_ctrl = [r for r in s["results"] if r["k"] in (0, 28)]
    sat_ext = [r for r in s["results"] if 15 <= r["k"] <= 27]
    assert sorted(r["k"] for r in sat_primary) == list(range(1, 15))
    assert all(r["status"] == "UNSAT" for r in sat_primary)
    assert all(r["status"] == "UNSAT" for r in sat_ext)
    assert sorted(r["k"] for r in sat_ctrl) == [0, 28]
    for r in sat_ctrl:
        assert r["status"] == "SAT" and r["sizes"] == [r["k"], r["k"]]
        assert r["x_indices"] == (list(range(28)) if r["k"] == 28 else [])
        assert r["y_indices"] == (list(range(28)) if r["k"] == 28 else [])
    sat_primary = sorted(sat_primary, key=lambda r: r["k"])

    milp_primary = sorted([r for r in m["results"] if "role" not in r and 1 <= r["k"] <= 14], key=lambda r: r["k"])
    milp_ctrl = [r for r in m["results"] if r.get("role") == "control"]
    milp_ext = [r for r in m["results"] if r.get("role") == "symmetry_extension"]
    assert sorted(r["k"] for r in milp_primary) == list(range(1, 15))
    assert all(r["status_code"] == 2 and r["status"] == "INFEASIBLE" for r in milp_primary)
    assert all(r["status_code"] == 2 and r["status"] == "INFEASIBLE" for r in milp_ext)
    assert sorted(r["k"] for r in milp_ctrl) == [0, 28]
    for r in milp_ctrl:
        assert r["status_code"] == 0 and r["status"] == "OPTIMAL"
        assert r["sizes"] == [r["k"], r["k"]] and r["incidence_equal"] and r["integral"]
        assert r["x_indices"] == (list(range(28)) if r["k"] == 28 else [])
        assert r["y_indices"] == (list(range(28)) if r["k"] == 28 else [])

    assert g["G1_connected"] is True
    assert g["G1_vertices"] == 56 and g["G1_edges"] == 192 and g["spanning_tree_edges"] == 55
    assert g["single_points"] == 192 and g["double_points"] == 16
    assert g["incidence_hist"] == {"0": 192, "1": 192, "2": 16}
    assert g["trade_sha256"] == sha(TRADE)
    # Required k<=14 range is closed under complement (28-k); also the
    # elementary connectivity proof covers every k directly.
    assert set(range(1, 15)) | {28 - k for k in range(1, 15)} == set(range(1, 28))

    summary = {
        "generated_by": "summarize.py",
        "verdict": "NO_PROPER_SUBTRADE",
        "k_tested_primary": list(range(1, 15)),
        "cpsat": {
            "solver": c["solver"], "ortools_version": c["ortools_version"],
            "primary_status_by_k": {str(r["k"]): r["status"] for r in cp_primary},
            "primary_all_infeasible": True,
            "primary_total_seconds_wall": round(sum(r["seconds_wall"] for r in cp_primary), 6),
            "primary_max_seconds_wall": max(r["seconds_wall"] for r in cp_primary),
            "primary_branches_by_k": {str(r["k"]): r["num_branches"] for r in cp_primary},
            "primary_conflicts_by_k": {str(r["k"]): r["num_conflicts"] for r in cp_primary},
            "aggregate_1_to_14_status": cp_agg[0]["status"],
            "aggregate_seconds_wall": cp_agg[0]["seconds_wall"],
            "controls": {str(r["k"]): {"status": r["status"], "seconds_wall": r["seconds_wall"],
                                       "sizes": r["verified"]["sizes"]} for r in sorted(cp_ctrl, key=lambda r: r["k"])},
            "extension_15_to_27_status": {str(r["k"]): r["status"] for r in sorted(cp_ext, key=lambda r: r["k"])},
        },
        "sat": {
            "solver": "PySAT CaDiCaL 1.95", "pysat_version": s["pysat_version"],
            "base_cnf_clauses": s["base_cnf_clauses"], "row_hist": s["base_row_hist"],
            "primary_status_by_k": {str(r["k"]): r["status"] for r in sat_primary},
            "primary_all_unsat": True,
            "primary_total_seconds_wall": round(sum(r["seconds_wall"] for r in sat_primary), 6),
            "primary_max_seconds_wall": max(r["seconds_wall"] for r in sat_primary),
            "controls": {str(r["k"]): {"status": r["status"], "sizes": r["sizes"]} for r in sorted(sat_ctrl, key=lambda r: r["k"])},
            "extension_15_to_27_status": {str(r["k"]): r["status"] for r in sorted(sat_ext, key=lambda r: r["k"])},
        },
        "milp": {
            "solver": m["solver"], "scipy_version": m["scipy_version"],
            "primary_status_by_k": {str(r["k"]): r["status"] for r in milp_primary},
            "primary_all_infeasible": True,
            "primary_total_seconds_wall": round(sum(r["seconds_wall"] for r in milp_primary), 6),
            "primary_max_seconds_wall": max(r["seconds_wall"] for r in milp_primary),
            "controls": {str(r["k"]): {"status": r["status"], "sizes": r["sizes"], "incidence_equal": r["incidence_equal"]}
                         for r in sorted(milp_ctrl, key=lambda r: r["k"])},
            "extension_15_to_27_status": {str(r["k"]): r["status"] for r in sorted(milp_ext, key=lambda r: r["k"])},
        },
        "elementary_certificate": {
            "single_points": g["single_points"], "double_points": g["double_points"],
            "G1_vertices": g["G1_vertices"], "G1_edges": g["G1_edges"],
            "G1_degree_hist": g["G1_degree_hist"], "G1_connected": g["G1_connected"],
            "spanning_tree_edges": g["spanning_tree_edges"],
            "conclusion": g["conclusion"],
        },
        "input_hashes_sha256": {
            "a28_trade.json": sha(TRADE),
            "geom30.py": sha(HERE / "geom30.py"),
            "common.py (unchanged tracked copy)": sha(HERE / "common.py"),
            "tracked common.py": sha(ROOT / "research/experiments/w37-drat-a20-round29-20261227/common.py"),
        },
        "all_assertions_passed": True,
    }
    assert summary["input_hashes_sha256"]["common.py (unchanged tracked copy)"] == summary["input_hashes_sha256"]["tracked common.py"]
    (R / "summary.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
