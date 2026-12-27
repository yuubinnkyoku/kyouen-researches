#!/usr/bin/env python3
"""Round28 finalizer: compact top-level results_summary.json + provenance.json."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
FULL = HERE / "full"
ROOT = HERE.parents[1]


def sha_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load_json(p):
    return json.loads(Path(p).read_text())


def main():
    summ = load_json(FULL / "results_summary_all.json")
    rev = load_json(FULL / "reverify_sample.json")
    post = load_json(HERE / "postaudit_round28.json")
    pre = load_json(HERE / "preflight_round28.json")
    agg = summ["aggregate"]
    integ = agg["artifact_integrity"]
    log = (FULL / "run_round28.log").read_text()
    start = re.search(r"ROUND28 a21 FULL RUN start=.*? time=(\S+ \S+)", log)
    end = re.search(r"ROUND28 a21 FULL RUN END (\{.*\})", log)
    run_summary = {}
    if end:
        try:
            run_summary = json.loads(end.group(1))
        except Exception:
            run_summary = {"raw": end.group(1)}
    runs = sorted(FULL.glob("run_summary_*.json"))
    run_files = {p.name: sha_file(p) for p in runs}
    compact = {
        "round": 28, "task": "task-128", "target_a": 21, "nn": 13,
        "bounds": {"x_sum": 20, "y_sum": 13},
        "tuples_expected": summ["tuples_expected"],
        "tuples_unsat_verified": summ["tuples_verified"],
        "sat": 0, "proof_failures": 0, "missing": 0,
        "drat_verified": summ["status_counts"]["UNSAT_VERIFIED"],
        "status_counts": summ["status_counts"],
        "proof_mode": agg["proof_mode_counts"],
        "drat_status_counts": agg["drat_status_counts"],
        "drat_exit_counts": agg["drat_exit_counts"],
        "proof_files": integ["proof_files_count"],
        "proof_xz_bytes": integ["total_xz_bytes"],
        "proof_raw_bytes": integ["total_raw_bytes"],
        "solve_s_sum": agg["solve_s"]["sum"],
        "conflicts_sum": int(agg["conflicts"]["int_sum"]),
        "drat_time_s_sum": agg["drat_time_s"]["sum"],
        "drat_res_steps_sum": int(agg["drat_res_steps"]["int_sum"]),
        "drat_rat_core_sum": int(agg["drat_rat_core"]["int_sum"]),
        "rat_core_positive_rows": agg["rat_core_positive_rows"],
        "c12_count_distribution": agg["c12_count_distribution"],
        "nv_distribution": agg["nv_distribution"],
        "artifact_integrity": integ,
        "reverify_sample": {"selected": rev["selected"], "ok": rev["reverified_ok"], "bad": len(rev["bad"])},
        "preflight": {"ok": pre["ok"], "target23_regression": pre["target23_regression"]["sample"],
                      "target21_m_values_tested": pre["target21_structural"]["m_values_tested"],
                      "a24_control_verified": pre["control_a24"]["verify_ok"],
                      "a24_forced_projection_target21_unsat": pre["control_a24"]["forced_projection_target21_idx7890_unsat"]},
        "postaudit": {"ok": post["ok"], "rows_checked": post["rows_checked"],
                      "preflight_cnf_snapshot_rows": post["preflight_cnf_snapshot_rows"],
                      "preflight_cnf_snapshot_all_match_worker": post["preflight_cnf_snapshot_all_match_worker"]},
        "results_sorted_sha256": summ["results_sorted_sha256"],
        "results_summary_all_sha256": sha_file(FULL / "results_summary_all.json"),
        "reverify_sample_json_sha256": sha_file(FULL / "reverify_sample.json"),
        "postaudit_json_sha256": sha_file(HERE / "postaudit_round28.json"),
        "run_log_sha256": sha_file(FULL / "run_round28.log"),
        "run_start_time_jst": start.group(1) if start else None,
        "run_end_line": run_summary,
        "run_summary_files": run_files,
        "ledger": "full/results_sorted.tsv",
        "summary": "full/results_summary_all.json",
        "proofs_dir": "full/proofs",
    }
    (HERE / "results_summary.json").write_text(json.dumps(compact, indent=1) + "\n")

    def h(rel):
        return sha_file(ROOT / rel)

    def hh(name):
        return sha_file(HERE / name)

    gcc = subprocess.run(["gcc", "--version"], capture_output=True, text=True).stdout.splitlines()[0]
    xz = subprocess.run(["xz", "--version"], capture_output=True, text=True).stdout.splitlines()[0]
    prov = {
        "round": 28, "task": "task-128", "date_jst": "2026-12-27",
        "target_a": 21, "nn": 13, "x_sum": 20, "y_sum": 13,
        "deliverable": "scratch/drat-a21-round28/ (scratch-only; no commits, no tracked edits)",
        "tools": {
            "python": sys.version.split()[0],
            "pysat": load_json(HERE / "preflight_round28.json")["tools"]["pysat"],
            "solver": "pysat.solvers.Cadical195 (CaDiCaL 1.9.5 via PySAT 1.9.dev27), with_proof=True",
            "gcc": gcc, "xz_cli": xz, "lzma": "python stdlib lzma preset=6 (XZ container)",
            "os": "Windows",
        },
        "scratch_scripts_sha256": {name: hh(name) for name in [
            "encode.py", "encode_worker_snapshot_round28.py", "run_all.py", "summarize.py",
            "reverify_sample.py", "preflight_round28.py", "postaudit_round28.py",
            "finalize_round28.py", "render_reports_round28.py", "audit_tuples.py", "common.py", "verify_found.py",
            "drat-trim.c", "drat-trim.exe"]},
        "scratch_evidence_sha256": {name: hh(name) for name in [
            "preflight_round28.json", "preflight_round28.log", "audit_tuples.json", "audit_tuples.log",
            "postaudit_round28.json", "results_summary.json", "control_a24_idx7890_verify_input.json",
            "control_verify.log", "drat_trim_round27_pilot.log"]},
        "outputs_sha256": {rel: hh(rel) for rel in [
            "full/results.tsv", "full/results_sorted.tsv", "full/results_summary_all.json",
            "full/reverify_sample.json", "full/run_round28.log"]},
        "tracked_inputs_sha256": {
            "research/experiments/w37-lrat-a23-round27-20261227/full/results_sorted.tsv": h("research/experiments/w37-lrat-a23-round27-20261227/full/results_sorted.tsv"),
            "research/experiments/w37-lrat-a23-round27-20261227/encode.py": h("research/experiments/w37-lrat-a23-round27-20261227/encode.py"),
            "research/experiments/w37-lrat-a23-round27-20261227/run_all.py": h("research/experiments/w37-lrat-a23-round27-20261227/run_all.py"),
            "research/experiments/w37-lrat-a23-round27-20261227/summarize.py": h("research/experiments/w37-lrat-a23-round27-20261227/summarize.py"),
            "research/experiments/w37-lrat-a23-round27-20261227/reverify_sample.py": h("research/experiments/w37-lrat-a23-round27-20261227/reverify_sample.py"),
            "research/experiments/w37-partial-a23-round25-20261227/geom.txt": h("research/experiments/w37-partial-a23-round25-20261227/geom.txt"),
            "research/experiments/w37-partial-a23-round25-20261227/progress_final.tsv": h("research/experiments/w37-partial-a23-round25-20261227/progress_final.tsv"),
            "research/experiments/w37-partial-a23-round25-20261227/pback_general.cpp": h("research/experiments/w37-partial-a23-round25-20261227/pback_general.cpp"),
            "research/experiments/w37-partial-a23-round25-20261227/control24_progress.tsv.FOUND.json": h("research/experiments/w37-partial-a23-round25-20261227/control24_progress.tsv.FOUND.json"),
            "research/experiments/w37-partial-a23-round25-20261227/verify_found.py": h("research/experiments/w37-partial-a23-round25-20261227/verify_found.py"),
            "research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c": h("research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c"),
            "research/experiments/w37-quotient-exact-20261206/quotient.py": h("research/experiments/w37-quotient-exact-20261206/quotient.py"),
            "research/experiments/w37-lrat-a23-round27-20261227/drat-trim.c": h("research/experiments/w37-lrat-a23-round27-20261227/drat-trim.c"),
        },
        "tracked_reference_notes": {
            "round24_a21_target": "tracked round25 pback_general.cpp dispatch mode a21 => TARGET=21, NN=13; tuple enumeration identical 16807 (a=22..28,b=29..35,c=36..42,d=43..49,e=50..56); round25 README regressions confirm a21 matches tracked round24",
            "round22_normalization": "tracked prior input, not reproved here; same 8-crosser normalization and 16807 tuples as round27 a23",
            "drat_trim_exe": "scratch-built from tracked round27 copy of vendor drat-trim.c; source SHA256 equals tracked vendor; exe hash differs from round27's locally built exe hash, smoke-verified on tracked round27 pilot",
        },
        "frozen_encoder": {
            "encode_py_sha256": hh("encode.py"),
            "snapshot_sha256": hh("encode_worker_snapshot_round28.py"),
            "identical": hh("encode.py") == hh("encode_worker_snapshot_round28.py"),
        },
        "generated_at_jst": time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    assert prov["frozen_encoder"]["identical"]
    (HERE / "provenance.json").write_text(json.dumps(prov, indent=1) + "\n")
    print("FINALIZE OK compact results_summary.json + provenance.json written")


if __name__ == "__main__":
    main()
