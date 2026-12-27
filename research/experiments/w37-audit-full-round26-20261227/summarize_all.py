#!/usr/bin/env python3
"""Aggregate the three full-round26 independent runs (a23, a21, a22) into one
machine-readable result and list SHA256 for the principal scratch artifacts."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODES = ["a23", "a21", "a22"]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


out = {
    "task": "task-118 round26 full independent re-enumeration of a23 (+ a21/a22 bonus)",
    "verdict": None,
    "targets": {},
    "combined": {},
}
combined = dict(rows_compared=0, rows_equal=0, mismatch_count=0, total_nodes=0,
                leaves_by_k={}, total_leaves=0, completionsTried=0, Dleaves=0,
                exactCoverN_invocations=0, exactCalls=0, exactNodes=0, found=0,
                wall_seconds_sequential_sum=0.0, worker_wall_seconds_sum=0.0)
ok_all = True
for mode in MODES:
    j = json.loads((HERE / f"full_independent_{mode}_comparison.json").read_text())
    rm = j["run_metadata"]
    agg = j["aggregate_indep"]
    ok = (j["mismatch_count"] == 0 and j["all_fields_equal"] is True
          and j["normalized_col0_9_exact_text_mismatch_count"] == 0
          and j["tuple_formula_mismatch_count"] == 0 and j["problem_count"] == 0
          and j["indep_invariant_violation_count"] == 0
          and j["indep_zero_field_violation_count"] == 0
          and not j["aggregate_mismatches"] and j["summary_crosscheck_all_ok"] is True
          and rm["all_exit_zero"] is True and rm["all_err_empty"] is True)
    ok_all = ok_all and ok
    out["targets"][mode] = dict(
        target_a=j["target_a"], NN=j["NN"], ok=ok,
        tracked_rows=j["tracked_rows"], indep_rows=j["indep_rows"], rows_compared=j["rows_compared"],
        fields_compared=j["fields_compared"], mismatch_count=j["mismatch_count"],
        normalized_col0_9_text_mismatch_count=j["normalized_col0_9_exact_text_mismatch_count"],
        tuple_formula_mismatch_count=j["tuple_formula_mismatch_count"],
        total_nodes=agg["total_nodes"], leaves_by_k=agg["leaves_by_k"],
        total_leaves=agg["total_leaves"], completionsTried=agg["tried"],
        Dleaves=agg["dleaves"], exactCoverN_invocations=agg["invocations"],
        exactCalls=agg["exactCalls"], exactNodes=agg["exactNodes"],
        found=agg["found"], capped=agg["capped"],
        rows_with_leaves=j["row_classes"]["rows_with_leaves"],
        rows_with_klt_a_minus_1_leaves=j["row_classes"]["rows_with_klt_a_minus_1_leaves"],
        rows_with_Dleaves=j["row_classes"]["rows_with_Dleaves"],
        rows_only_k_a_minus_1_leaves=j["row_classes"]["rows_only_k_a_minus_1_leaves"],
        rows_with_no_leaf=j["row_classes"]["rows_with_no_leaf"],
        extrema=j["extrema"],
        threads_processes=rm["workers"], wall_seconds=rm["wall_seconds"],
        worker_wall_seconds_sum=rm["worker_wall_seconds_sum"],
        min_worker_wall_seconds=rm["min_worker_wall_seconds"],
        max_worker_wall_seconds=rm["max_worker_wall_seconds"],
        utc_start=rm["utc_start"], utc_end=rm["utc_end"],
        tracked_progress_final=j["hashes"]["tracked_progress_final"],
        indep_rows_all_sha256=j["hashes"]["indep_rows_all"],
        indep_progress_all_sha256=j["hashes"]["indep_progress_all"],
        comparison_json=f"full_independent_{mode}_comparison.json",
    )
    combined["rows_compared"] += j["rows_compared"]
    combined["rows_equal"] += j["rows_compared"] - j["mismatch_count"]
    combined["mismatch_count"] += j["mismatch_count"]
    combined["total_nodes"] += agg["total_nodes"]
    for k, v in agg["leaves_by_k"].items():
        combined["leaves_by_k"][k] = combined["leaves_by_k"].get(k, 0) + v
    combined["total_leaves"] += agg["total_leaves"]
    combined["completionsTried"] += agg["tried"]
    combined["Dleaves"] += agg["dleaves"]
    combined["exactCoverN_invocations"] += agg["invocations"]
    combined["exactCalls"] += agg["exactCalls"]
    combined["exactNodes"] += agg["exactNodes"]
    combined["found"] += agg["found"]
    combined["wall_seconds_sequential_sum"] += rm["wall_seconds"]
    combined["worker_wall_seconds_sum"] += rm["worker_wall_seconds_sum"]
combined["leaves_by_k"] = {k: combined["leaves_by_k"][k] for k in sorted(combined["leaves_by_k"], key=int)}
combined["wall_seconds_sequential_sum"] = round(combined["wall_seconds_sequential_sum"], 3)
combined["worker_wall_seconds_sum"] = round(combined["worker_wall_seconds_sum"], 3)
out["combined"] = combined
out["verdict"] = ("FULL INDEPENDENT REPRODUCTION: all 3*16,807=50,421 rows of a23/a21/a22 match tracked "
                  "worker certificates on all eight fields (plus capped), zero mismatches; totals and summaries exact. "
                  "Computational, not formal." if ok_all and combined["mismatch_count"] == 0 else "CHECK FAILED")

artifacts = [HERE / name for name in [
    "indep_enumerator_tracked.cpp", "geom.txt", "indep_unmodified.exe",
    "run_full.py", "compare_full.py", "summarize_all.py",
    "rows_all_a23.tsv", "progress_all_a23.tsv", "rows_all_a21.tsv", "progress_all_a21.tsv",
    "rows_all_a22.tsv", "progress_all_a22.tsv",
    "run_a23.json", "run_a21.json", "run_a22.json",
    "full_independent_a23_comparison.json", "full_independent_a21_comparison.json",
    "full_independent_a22_comparison.json",
    "compare_a23.log", "compare_a21.log", "compare_a22.log",
    "bench_idx0.tsv", "control_rows_unmodified.tsv", "control_a24_idx7890_unmodified.tsv",
]]
artifacts += sorted((HERE / "runs_a23").glob("worker_*.tsv"))
artifacts += sorted((HERE / "runs_a21").glob("worker_*.tsv"))
artifacts += sorted((HERE / "runs_a22").glob("worker_*.tsv"))
hashes = {}
for p in artifacts:
    assert p.exists(), p
    hashes[p.relative_to(HERE).as_posix()] = sha256(p)
out["artifact_sha256"] = hashes
(HERE / "results_full_round26.json").write_text(json.dumps(out, indent=1) + "\n")
(HERE / "SHA256SUMS.txt").write_text("".join(f"{h}  {name}\n" for name, h in hashes.items()))
print("verdict:", out["verdict"])
print("combined:", json.dumps(combined))
for m in MODES:
    t = out["targets"][m]
    print(m, "ok=", t["ok"], "rows=", t["rows_compared"], "mismatches=", t["mismatch_count"], "wall=", round(t["wall_seconds"], 3),
          "nodes=", t["total_nodes"], "worker_sum=", round(t["worker_wall_seconds_sum"], 3),
          "utc=", t["utc_start"], t["utc_end"], "min/max worker=", round(t["min_worker_wall_seconds"], 3), round(t["max_worker_wall_seconds"], 3))
print("artifact files hashed:", len(hashes))
