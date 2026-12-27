#!/usr/bin/env python3
"""Cross-check Python census against the independent C++ DLX/bitmask run."""
from __future__ import annotations
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRATCH = HERE.parent
RES = SCRATCH / "results"


def main():
    py = json.loads((RES / "census_results.json").read_text())
    cc = json.loads((RES / "cpp_results.json").read_text())
    checks = []
    # targets
    for key, pv in py["sides"].items():
        cv = cc["TARGET_" + key]
        assert cv["candidate_count"] == pv["candidate_count"]
        assert cv["candidate_lines"] == pv["candidate_lines"]
        assert {str(k): v for k, v in cv["degree_hist"].items()} == pv["candidate_point_degree_hist"]
        assert cv["covered_by_candidates"] == pv["points_covered_by_candidates"]
        assert cv["candidate_graph"]["edges"] == pv["candidate_intersection_graph"]["edges"]
        assert cv["candidate_graph"]["degree_hist"] == pv["candidate_intersection_graph"]["degree_hist"]
        pd, cd = pv["exact_cover"]["dlx"], cv["dlx"]
        pb, cb = pv["exact_cover"]["bitmask"], cv["bitmask"]
        assert pd["solution_count"] == cd["solution_count"] == 0
        assert pd["nodes"] == cd["nodes"] and pd["rows_tried"] == cd["rows_tried"] and pd["dead_columns"] == cd["dead_columns"]
        assert pb["solution_count"] == cb["solution_count"] == 0
        assert pb["nodes"] == cb["nodes"] and pb["branches"] == cb["branches"] and pb["dead_points"] == cb["dead_points"]
        assert cv["max_skew_subset"] == pv["pairwise_skew_candidate_subsets"]["max_size"]
        assert cv["max_skew_subset_coverage"] == pv["pairwise_skew_candidate_subsets"]["max_covered_points"]
        assert cv["skew_subset_size_hist"] == pv["pairwise_skew_candidate_subsets"]["size_histogram"]
        checks.append(dict(kind="target", label=key, candidate_count=cv["candidate_count"],
                           dlx_solutions=cd["solution_count"], bitmask_solutions=cb["solution_count"],
                           dlx_nodes=cd["nodes"], bitmask_nodes=cb["nodes"],
                           max_skew_subset=cv["max_skew_subset"], max_skew_coverage=cv["max_skew_subset_coverage"],
                           python_cpp_identical_json_fields=True))
    # controls: match by spread index in label suffix
    pyctrl = {c["spread_index"]: c for c in py["controls"]}
    nctrl = 0
    for label, cv in cc.items():
        if not label.startswith("CONTROL_"):
            continue
        si = int(label.rsplit("spread", 1)[1])
        pc = pyctrl[si]
        assert cv["candidate_count"] == pc["candidate_count"]
        assert cv["candidate_lines"] == pc["candidate_lines"]
        assert cv["covered_by_candidates"] == 208
        assert cv["dlx"]["solution_count"] == pc["dlx"]["solution_count"] == 1
        assert cv["bitmask"]["solution_count"] == pc["bitmask"]["solution_count"] == 1
        assert cv["dlx"]["nodes"] == pc["dlx"]["nodes"] == 27
        assert cv["dlx"]["rows_tried"] == pc["dlx"]["rows_tried"] == 26
        assert cv["bitmask"]["nodes"] == pc["bitmask"]["nodes"] == 27
        assert cv["bitmask"]["branches"] == pc["bitmask"]["branches"] == 26
        checks.append(dict(kind="control", label=label, spread_index=si,
                           candidate_count=cv["candidate_count"], completions=cv["dlx"]["solution_count"],
                           dlx_nodes=cv["dlx"]["nodes"], bitmask_nodes=cv["bitmask"]["nodes"],
                           python_cpp_identical_json_fields=True))
        nctrl += 1
    assert nctrl == 4 and len(checks) == 8
    out = dict(crosscheck_passed=True, target_sides=4, controls=4,
               python_script_sha256=py["script_sha256"], checks=checks)
    (RES / "crosscheck_results.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
