#!/usr/bin/env python3
"""Render scratch/drat-a13-round37 README.md and REPORT.md from audited results.

Every number in the reports is read from the final artifacts after asserting
that the summary, postaudit, preflight, controls, tuple audit and fresh-sample
reverification all agree with the target13 claim.  No network, no tracked writes.
"""
from __future__ import annotations
import hashlib
import json
import re
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FULL = HERE / "full"
N = 16807
M_VALUES = [96, 98, 99, 100, 101, 102, 103, 104, 111, 126]
REP = {96: 16, 98: 8, 99: 3, 100: 1, 101: 4, 102: 56, 103: 0, 104: 60, 111: 632, 126: 9219}


def J(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def sha_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def n(x):
    return f"{int(round(float(x))):,}"


def f4(x):
    return f"{float(x):.4f}"


def mib(b):
    return f"{float(b) / 1048576:.2f} MiB"


t0 = time.time()
S = J(FULL / "results_summary_all.json")
POST = J(HERE / "postaudit_round37.json")
PF = J(HERE / "preflight_round37.json")
CTL = J(HERE / "control_audit.json")
AUD = J(HERE / "audit_tuples.json")
REV = J(FULL / "reverify_sample.json")
LOG = (FULL / "run_full.log").read_text(encoding="utf-8")
PLOG = (FULL / "run_pilot_idx0.log").read_text(encoding="utf-8")
PLOG_STDERR = (FULL / "run_pilot_idx0.err.log").read_text(encoding="utf-8") if (FULL / "run_pilot_idx0.err.log").exists() else ""
A = S["aggregate"]
STRUCT = PF["target13_structural"]
YMAP = {int(k): v for k, v in STRUCT["ymap"].items()}
AI = A["artifact_integrity"]

# ------------------------------------------------------------------ assertions
assert S["round"] == 37 and S["task"] == "task-174" and S["target_a"] == 13 and S["nn"] == 10
assert S["bounds"] == {"x_sum_exact": 12, "y_sum_exact": 5}
assert S["tuples_expected"] == S["tuples_verified"] == N and S["failed_rows"] == 0
assert S["all_unsat_verified"] is True and S["status_counts"] == {"UNSAT_VERIFIED": N}
assert S["distinct_indices"] == N and S["indices_min"] == 0 and S["indices_max"] == N - 1
assert AI["checked"] == N and AI["bad_count"] == 0 and AI["all_xz_and_raw_sha_match"]
assert AI["proof_files_count"] == N and AI["unexpected_files"] == [] and AI["expected_files"] == N
assert A["proof_mode_counts"] == {"deletion_free": N}
assert A["drat_status_counts"] == {"VERIFIED": N}
assert A["drat_exit_counts"] == {"0": N}
assert A["rat_core_positive_rows"] == 0 and A["drat_rat_core"]["int_sum"] == 0
assert A["proof_xz_bytes"]["int_sum"] == AI["total_xz_bytes"]
assert A["proof_raw_bytes"]["int_sum"] == AI["total_raw_bytes"]

assert POST["ok"] and POST["round"] == 37 and POST["task"] == "task-174" and POST["target_a"] == 13
assert POST["nn"] == 10 and POST["bounds"] == {"x_sum_exact": 12, "y_sum_exact": 5}
assert POST["rows_checked"] == N and POST["errors"] == [] and POST["pattern_mismatches"] == [] and POST["snapshot_mismatches"] == []
assert POST["results_and_sorted_same_rows"] and POST["crossers_all_match_tuple_map"]
assert POST["per_m_metadata_constant"] and POST["all_deletion_free"]
assert POST["proof_paths_all_a13_additions_only"]
assert POST["preflight_cnf_snapshot_rows"] == 76 and POST["preflight_cnf_snapshot_all_match_worker"]
assert POST["summary_check"]["checked"] and POST["summary_check"]["target_a"] == 13
assert POST["summary_check"]["tuples_verified"] == N and POST["summary_check"]["artifact_integrity_checked"] == N
assert POST["summary_check"]["artifact_integrity_bad"] == 0
assert POST["summary_check"]["results_sorted_sha256"] == S["results_sorted_sha256"]
assert POST["results_sha256"] == S["results_sorted_sha256"]
assert POST["results_raw_sha256"] == sha_file(FULL / "results.tsv")
assert POST["all_rat_core_zero"] and POST["rat_core_positive_rows"] == 0

assert PF["round"] == 37 and PF["task"] == "task-174" and PF["target"] == 13
assert PF["bounds"] == {"x_sum_exact": 12, "y_sum_exact": 5}
assert STRUCT["x_bound"] == 12 and STRUCT["y_bound"] == 5 and STRUCT["x_lits"] == 343
assert STRUCT["x_card_aux"] == 3692 and STRUCT["x_card_clauses"] == 20705 and STRUCT["x_top"] == 4035
assert sorted(YMAP) == M_VALUES
for m, ys in YMAP.items():
    assert ys["bound"] == 5 and ys["m"] == m and ys["base_nv"] == 4035 + m and ys["ystart"] == 4036
    assert ys["top"] == ys["base_nv"] + ys["aux"] == STRUCT["expected_nv_by_m"][str(m)]
    assert ys["clauses"] == POST["expected_y_clauses_by_m"][str(m)]
    assert ys["aux"] == POST["expected_y_aux_by_m"][str(m)]
Y_AUX_MIN = min(ys["aux"] for ys in YMAP.values())
Y_AUX_MAX = max(ys["aux"] for ys in YMAP.values())
Y_CL_MIN = min(ys["clauses"] for ys in YMAP.values())
Y_CL_MAX = max(ys["clauses"] for ys in YMAP.values())
NV_MIN = min(ys["top"] for ys in YMAP.values())
NV_MAX = max(ys["top"] for ys in YMAP.values())
assert (Y_AUX_MIN, Y_AUX_MAX, Y_CL_MIN, Y_CL_MAX, NV_MIN, NV_MAX) == (854, 1156, 3182, 4852, 4985, 5317)
assert len(PF["preflight_cnf_snapshot"]["rows"]) == 76
assert PF["preflight_cnf_snapshot"]["combined_sha256_of_ordered_row_hashes"] == "653bf20268f45e288eca20b9e6e1a723aff44d539ff5c7be31814c490ee04d23"

assert CTL["ok"] and CTL["round"] == 37 and CTL["task"] == "task-174" and CTL["target"] == 13
assert CTL["bounds"] == {"x": 12, "y": 5}
assert CTL["checks"] == sum(CTL["counts"].values()) == 112
assert CTL["counts"]["target13_semantic_m"] == 10
for t in (14, 15, 16, 17, 18):
    assert CTL["counts"]["target%d_regression_semantic_m" % t] == 10
    assert len(CTL["target%d_regression_samples" % t]) == 10
BYTECOUNT = sum(v for k, v in CTL["counts"].items() if k.startswith("regression_target") and "_vs_tracked_" in k)
assert BYTECOUNT == 50, BYTECOUNT
assert len(CTL["m_samples"]) == 10
assert CTL["target13_forced_projection"]["available"] is False
POS = [c for c in CTL["controls"] if c["kind"] == "a24_positive_sat"][0]
FORCED = [c for c in CTL["controls"] if c["kind"] == "tracked_round25_a24_forced_projection"][0]
assert POS["sat"] is True and POS["decoded_valid_by_tracked_verify_found"] is True
assert FORCED["sat"] is True and FORCED["projected_equals_tracked"] is True
X13B = CTL["target13_x_block"]
assert X13B == {"bound": 12, "lits": 343, "top_id": 343, "top": 4035, "aux": 3692, "clauses": 20705}
assert all(CTL["target%s_x_block_differs_from_target%s" % (ta, tb)] for ta in ("13", "14", "15", "16", "17") for tb in ("14", "15", "16", "17", "18") if ta < tb)
for row in CTL["m_samples"]:
    assert row["x_bound"] == 12 and row["y_bound"] == 5
for t, (xb, yb) in ((14, (13, 6)), (15, (14, 7)), (16, (15, 8)), (17, (16, 9)), (18, (17, 10))):
    for row in CTL["target%d_regression_samples" % t]:
        assert row["x_bound"] == xb and row["y_bound"] == yb

assert AUD["tuples"] == N and AUD["geom_matches_tracked_round23_24_25"] is True
assert AUD["round23_a20_authoritative_progress_final"]["rows"] == N
assert AUD["round23_a20_authoritative_progress_final"]["crossers_mismatches"] == 0
assert AUD["C12_count_distribution"] == {str(k): v for k, v in POST["c12_count_distribution"].items()}
assert all(v["mismatches"] == 0 for v in AUD["other_tuple_maps"].values())

EXPECTED_REV = set(range(0, N, 100)) | {0, 1, 2, 3, 4, 8, 16, 56, 60, 100, 632, 7890, 9219, 16806}
for _topkey in ("top_xz", "top_solve_s", "top_conflicts", "top_drat_time_s"):
    EXPECTED_REV.update(x[0] for x in A[_topkey][:10])
assert REV["selected"] == len(REV["rows"]) == len(EXPECTED_REV)
assert {r["idx"] for r in REV["rows"]} == EXPECTED_REV
assert REV["reverified_ok"] == REV["selected"] and REV["bad"] == []
for r in REV["rows"]:
    assert r["drat_verified"] and r["drat_exit"] == 0 and r["cnf_sha_matches_worker"]
    assert r["xz_sha_matches"] and r["raw_sha_matches"] and r["raw_ends_empty_clause"]

# ------------------------------------------------------------------ run provenance
lines = LOG.splitlines()
start_lines = [l for l in lines if l.startswith("ROUND37 FULL RUN start=")]
end_lines = [l for l in lines if l.startswith("ROUND37 FULL RUN END ")]
assert len(start_lines) == 1 and len(end_lines) == 1
mlog = re.match(r"ROUND37 FULL RUN start=0 end=16807 todo=16807 workers=(\d+) chunk_size=(\d+) time=([0-9: -]+)$", start_lines[0])
assert mlog and mlog.group(1) == "12" and mlog.group(2) == "300"
START_STR = mlog.group(3).strip()
RUN_END = json.loads(end_lines[0].split("ROUND37 FULL RUN END ", 1)[1])
RUNFILES = sorted(FULL.glob("run_summary_*.json"))
assert len(RUNFILES) == 1, RUNFILES
RUN = J(RUNFILES[0])
assert {k: v for k, v in RUN.items() if k != "bad_rows"} == RUN_END
assert RUN.get("bad_rows") == []
RUNFILE = RUNFILES[0].name
assert RUN["todo"] == N and RUN["verified_this_run"] == N and RUN["bad_attempts"] == 0
assert RUN["bad_rows_count"] == 0 and RUN["still_missing"] == [] and RUN["still_missing_count"] == 0
assert RUN["workers"] == 12 and RUN["chunk_size"] == 300
assert RUN["stored_xz_bytes_this_run"] == AI["total_xz_bytes"] and RUN["raw_bytes_this_run"] == AI["total_raw_bytes"]
assert all(not l.startswith(("ALERT", "CHUNK", "RETRY", "EXCEPTION")) for l in lines)
N_PROGRESS = sum(1 for l in lines if l.startswith("PROGRESS "))
assert N_PROGRESS == N // 25 + 1
RUN_ERR = (FULL / "run_full.err.log").read_text(encoding="utf-8")
assert RUN_ERR == ""
start_dt = datetime.strptime(START_STR, "%Y-%m-%d %H:%M:%S")
summary_dt = datetime.strptime(RUNFILE[len("run_summary_"):-len(".json")], "%Y%m%d_%H%M%S")
end_dt = start_dt + timedelta(seconds=RUN["elapsed_s"])
assert abs((summary_dt - end_dt).total_seconds()) <= 2.0
END_STR = end_dt.strftime("%Y-%m-%d %H:%M:%S")
RATE = N / RUN["elapsed_s"]
N_CHUNKS = (RUN["todo"] + RUN["chunk_size"] - 1) // RUN["chunk_size"]
mps = re.findall(r"pool_gen=(\d+)", "\n".join(lines))
assert mps
GEN = max(map(int, mps))
assert GEN == N_CHUNKS == 57
assert len([l for l in lines if l.startswith("PROGRESS ") and " pool_gen=%d " % GEN in l + " "]) >= 1

# pilot (single worker, superseded and not counted)
PILOTFILES = sorted(FULL.glob("pilot_run_summary_*.json"))
assert len(PILOTFILES) == 1, PILOTFILES
PILOTFILE = PILOTFILES[0].name
PILOT = J(PILOTFILES[0])
pstart = [l for l in PLOG.splitlines() if l.startswith("ROUND37 FULL RUN start=")]
pend = [l for l in PLOG.splitlines() if l.startswith("ROUND37 FULL RUN END ")]
assert len(pstart) == 1 and len(pend) == 1
assert pstart[0].startswith("ROUND37 FULL RUN start=0 end=1 todo=1 workers=1 chunk_size=1 ")
pend_obj = json.loads(pend[0].split("ROUND37 FULL RUN END ", 1)[1])
assert {k: v for k, v in PILOT.items() if k != "bad_rows"} == pend_obj
assert PILOT["todo"] == 1 and PILOT["verified_this_run"] == 1 and PILOT["bad_attempts"] == 0
assert PILOT["bad_rows_count"] == 0 and PILOT["still_missing"] == [] and PILOT["still_missing_count"] == 0
assert PILOT["workers"] == 1 and PILOT["chunk_size"] == 1
assert PILOT["raw_bytes_this_run"] == 161896
assert PILOT["stored_xz_bytes_this_run"] == 28212
assert PLOG_STDERR == ""
orig_pid_txt = (FULL / "run.pid").read_text().strip()
assert orig_pid_txt.isdigit()
PID = orig_pid_txt

TOPXZ = A["top_xz"]
TOPSOLVE = A["top_solve_s"]
TOPCONF = A["top_conflicts"]
TOPDRAT = A["top_drat_time_s"]

SCRIPTS = ["encode.py", "run_all.py", "summarize.py", "reverify_sample.py", "postaudit_round37.py",
           "preflight_round37.py", "control_audit.py", "audit_tuples.py", "render_reports_round37.py",
           "drat-trim.c", "verify_found.py", "common.py", "drat-trim.exe"]
SHAS = {name: sha_file(HERE / name) for name in SCRIPTS}
for name in ("encode.py", "run_all.py", "preflight_round37.py", "drat-trim.c"):
    assert PF["source_hashes"][name] == SHAS[name], ("preflight source hash changed after preflight", name)
assert PF["drat_trim_exe"]["sha256"] == SHAS["drat-trim.exe"]
assert PF["drat_trim_exe"]["bytes"] == (HERE / "drat-trim.exe").stat().st_size
VENDOR_SHA = sha_file(ROOT / "research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c")
R35_SHA = sha_file(ROOT / "research/experiments/w37-drat-a15-round35-20261227/drat-trim.c")
R36_SHA = sha_file(ROOT / "research/experiments/w37-drat-a14-round36-20261227/drat-trim.c")
assert SHAS["drat-trim.c"] == VENDOR_SHA == R35_SHA == R36_SHA
REF36 = ROOT / "research/experiments/w37-drat-a14-round36-20261227"
assert CTL["controls"][0]["kind"] == "regression_target14_vs_tracked_round36"
assert CTL["controls"][0]["reference_encode_sha256"] == sha_file(REF36 / "encode.py")
assert all(c["byte_identical"] for c in CTL["controls"] if c["kind"].startswith("regression_target"))
OUT_HASHES = {
    "full/results_sorted.tsv": sha_file(FULL / "results_sorted.tsv"),
    "full/results.tsv": sha_file(FULL / "results.tsv"),
    "full/results_summary_all.json": sha_file(FULL / "results_summary_all.json"),
    "full/reverify_sample.json": sha_file(FULL / "reverify_sample.json"),
    "full/run_full.log": sha_file(FULL / "run_full.log"),
    "full/" + RUNFILE: sha_file(FULL / RUNFILE),
    "postaudit_round37.json": sha_file(HERE / "postaudit_round37.json"),
    "control_audit.json": sha_file(HERE / "control_audit.json"),
    "audit_tuples.json": sha_file(HERE / "audit_tuples.json"),
    "preflight_round37.json": sha_file(HERE / "preflight_round37.json"),
    "control_a24_idx7890_decoded.json": sha_file(HERE / "control_a24_idx7890_decoded.json"),
    "control_a24_idx7890_verify_input.json": sha_file(HERE / "control_a24_idx7890_verify_input.json"),
}
assert OUT_HASHES["full/results_sorted.tsv"] == S["results_sorted_sha256"] == POST["results_sha256"]
assert S["results_sorted_sha256"] != OUT_HASHES["full/results.tsv"], "unexpectedly identical completion/sorted ledgers"

# ------------------------------------------------------------------ README
R = []


def w(s=""):
    R.append(s)


w("# Round37 a13 DRAT: all 16,807 normalized partial-spread a=13 tuples machine-checked UNSAT")
w("")
w("Scratch worker record for task-174 (root curates the tracked durable record and cleans proof bodies). All artifacts of this round live only under gitignored `scratch/drat-a13-round37`; no tracked file was edited by this worker and no commit was made.")
w("")
w("## Final result")
w("")
w("| quantity | value |")
w("|---|---:|")
w(f"| tuples / indices | {N:,} (`0..{N-1}`) |")
w(f"| `UNSAT_VERIFIED` ledger rows | **{n(S['tuples_verified'])} / {N:,}** |")
w(f"| independent drat-trim `VERIFIED`, exit 0 | **{n(A['drat_status_counts']['VERIFIED'])} / {N:,}** |")
w("| SAT / proof failure / missing / bad attempts | **0 / 0 / 0 / 0** |")
w(f"| proof mode | **{n(A['proof_mode_counts']['deletion_free'])} / {N:,} deletion-free additions-only** |")
w(f"| RAT core positive rows | **{A['rat_core_positive_rows']}** (sum RAT lemmas in core {n(A['drat_rat_core']['int_sum'])}) |")
w(f"| solve sum | {f4(A['solve_s']['sum'])} s (mean {f4(A['solve_s']['mean'])} s, median {f4(A['solve_s']['median'])} s, max {f4(A['solve_s']['max'])} s idx{TOPSOLVE[0][0]}) |")
w(f"| conflicts sum | {n(A['conflicts']['int_sum'])} (mean {n(A['conflicts']['mean'])}, max {n(A['conflicts']['max'])} idx{TOPCONF[0][0]}) |")
w(f"| additions-only raw proof bytes | {n(A['proof_raw_bytes']['int_sum'])} ({mib(A['proof_raw_bytes']['int_sum'])}) |")
w(f"| xz-6 compressed proof bytes | {n(A['proof_xz_bytes']['int_sum'])} ({mib(A['proof_xz_bytes']['int_sum'])}) |")
w(f"| drat-trim time sum | {f4(A['drat_time_s']['sum'])} s (mean {f4(A['drat_time_s']['mean'])} s, median {f4(A['drat_time_s']['median'])} s, max {f4(A['drat_time_s']['max'])} s idx{TOPDRAT[0][0]}) |")
w(f"| all-artifact integrity rehash | checked {n(AI['checked'])}, bad **{AI['bad_count']}** |")
w(f"| deterministic fresh drat-trim sample | {REV['reverified_ok']} / {REV['selected']} VERIFIED, bad {len(REV['bad'])}, {f4(REV['elapsed_s'])} s |")
w(f"| postaudit | {n(POST['rows_checked'])}/{N:,} rows metadata-valid; {POST['preflight_cnf_snapshot_rows']}/{POST['preflight_cnf_snapshot_rows']} pre-run CNF snapshots equal worker CNFs |")
w(f"| controls | **{CTL['checks']} / {CTL['checks']} OK** in {f4(CTL['elapsed_s'])} s |")
w("")
w(f"Final aggregate/integrity: `full/results_summary_all.json`. Sorted ledger: `full/results_sorted.tsv` SHA256 `{OUT_HASHES['full/results_sorted.tsv']}`. Completion-order ledger `full/results.tsv` has the same {N:,} rows (SHA256 `{OUT_HASHES['full/results.tsv']}`).")
w("")
w("## Encoding")
w("")
w("Generalized the corrected tracked round36 target14 encoder (`w37-drat-a14-round36-20261227`) to target **a=13** (fixed tuple map and variable layout unchanged; target14 retained and byte-regressed against tracked round36; targets15-24 retained and byte-regressed where tracked). Fixed tuple K=(1,13,19,a,b,c,d,e) is the same 16,807 crossers as rounds23-36. Let Skew0 be the 343 lines skew to line0 and C12 the m lines skew to line0 and every crosser (m=|C12| in {96, 98, 99, 100, 101, 102, 103, 104, 111, 126}).")
w("")
w(f"- `x_l` over the 343 lines of Skew0 encodes P\\{{line0}}: **exact cardinality 12 = a-1 = target-1** (fresh PySAT mtotalizer, bound 12, aux {n(X13B['aux'])}, {n(X13B['clauses'])} clauses, top {n(X13B['top'])}).")
w(f"- `y_l` over the m lines of C12 encodes N_extra: **exact cardinality 5 = a-8 = target-8** (fresh mtotalizer bound 5 per m; aux {n(Y_AUX_MIN)}..{n(Y_AUX_MAX)}, clauses {n(Y_CL_MIN)}..{n(Y_CL_MAX)}).")
w(f"- Variable layout: `1..343` x; `344..4035` x-cardinality auxiliaries; `4036..4035+m` y in sorted C12 order; then y-cardinality auxiliaries; `nv = 4035+m+y_aux(m) = {NV_MIN}..{NV_MAX}`.")
w("- Constraints: **A** every point of Z0 (56 off-line0 points of the crossers) is on exactly one selected x-line; **B** exact x count 12; **C** at each of the 336 outside points AMO over its 7 x-lines, AMO over its y-lines, and mutual implications x_l -> OR y through p / y_m -> OR x through p (an outside point with no y candidate therefore yields unit not-x clauses); **D** not(x_l and y_l) for each l in C12; **E** exact y count 5, redundant by A-D and retained as propagation aid.")
w("- P={line0} union x and N=K union y then have **1+12=13** and **8+5=13** lines respectively. The general direct-selection correspondence (round22-35 reports; round36 a14 report; normalization WLOG for every partial-spread trade with a>=8, tracked round25 normalization audit) applies verbatim with target parameter 13. The equivalence is a mathematical argument plus this round's finite audits and SAT controls, not Lean-formalized.")
w("")
w("## Controls/audits (all OK)")
w("")
w(f"- `control_audit.log` / `control_audit.json`: **{CTL['checks']} checks OK** ({f4(CTL['elapsed_s'])} s). DIMACS-byte regressions, each on idx 0,1,100,7890,16806: target14 vs tracked round36 encoder; target15 vs tracked round35 encoder; target16 vs tracked round34 encoder; target17 vs tracked round33 encoder; target18 vs tracked round32 encoder; target19 vs tracked round31 encoder; target20 vs corrected tracked round29 encoder; target22 vs tracked round28 encoder; target23 and target24 vs tracked round27 encoder ({BYTECOUNT} comparisons). At all ten m values (representative tuples 16,8,3,1,4,56,0,60,632,9219): for target13 actual x block equals fresh `CardEnc.equals(bound=12)` mtotalizer with aux 3,692, 20,705 clauses, top 4,035 and y block equals fresh `CardEnc.equals(bound=5)` with aux {Y_AUX_MIN}..{Y_AUX_MAX}, clauses {Y_CL_MIN}..{Y_CL_MAX}; **x count 12 SAT, counts 11 and 13 UNSAT** (three selections each); **y count 5 SAT, counts 4 and 6 UNSAT** (three selections each); joint cardinality blocks accept only (12,5) and reject (11,5),(13,5),(12,4),(12,6) in first/spread patterns. As regressions, target14 semantic controls at all ten m pass with fresh bounds x=13 (13 SAT,12/14 UNSAT), y=6 (6 SAT,5/7 UNSAT), joint (13,6) only; target15 with bounds x=14 (14 SAT,13/15 UNSAT), y=7 (7 SAT,6/8 UNSAT), joint (14,7) only; target16 with bounds x=15 (15 SAT,14/16 UNSAT), y=8 (8 SAT,7/9 UNSAT), joint (15,8) only; target17 with x=16 (16 SAT,15/17 UNSAT), y=9 (9 SAT,8/10 UNSAT), joint (16,9) only; target18 with x=17 (17 SAT,16/18 UNSAT), y=10 (10 SAT,9/11 UNSAT), joint (17,10) only. Base clauses A,C,D are identical across targets13/14/15/16/17/18/19/20/22/23/24; for every m the target13 x and y blocks differ from each of the other ten targets, and likewise for the target14/15/16/17/18 regression samples. Fresh x blocks for target13 bound12, target14 bound13, target15 bound14, target16 bound15, target17 bound16 and target18 bound17 all have 3,692 auxiliaries, 20,705 clauses and top4035 but differ pairwise in content (all 15 pairs).")
w("- `control_verify.log`: target24 idx7890 positive control SAT (" + f"{POS['wall_s']:.4f} s, {POS['stats']['conflicts']:,} conflicts" + ") decoded P/N24 accepted by tracked round28 `verify_found.py` (partial spread, disjoint, equal incidence, pairwise skew). Decoded JSON `control_a24_idx7890_decoded.json` and verify input retained. Tracked round25 a24 FOUND witness also accepted under forced x/y projection and equals the tracked P,N sets. No target13 forced-projection positive witness is claimed: none is known (and all 16,807 target13 instances are the UNSAT claim); the positive satisfiability control is target24.")
w(
    "- `audit_tuples.log` / `audit_tuples.json`: geometry equals tracked round23/24/25 geom.txt; all 16,807 tuples checked ("
    + f"{AUD['elapsed_s']:.2f} s). The tracked round23 ledger `progress_final.tsv` (SHA256 `{AUD['round23_a20_authoritative_progress_final']['sha256']}`) is the same 16,807-tuple map used for a20: contiguous rows, found=0/capped=0/exactCalls=0 in every row, nodes sum 13,200,615,552, Dleaves sum 161,532, sources "
    + json.dumps(AUD['round23_a20_authoritative_progress_final']['source_counts'])
    + "; encoder crossers mismatches **0** against round24 a21/a22 and round25 a23 ledgers."
)
w(f"- `preflight_round37.log` / `preflight_round37.json`: freshly computed target13 mtotalizer totals and recorded **76** deterministic pre-run CNF snapshots spanning the full index range and all ten m values (combined row-hash SHA256 `{PF['preflight_cnf_snapshot']['combined_sha256_of_ordered_row_hashes']}`).")
w(f"- `postaudit_round37.log` / `postaudit_round37.json`: all {N:,} ledger rows have a13 additions-only proof paths, exact tuple crossers, the ten-value m distribution `{json.dumps(POST['c12_count_distribution'], separators=(', ', ': '))}`, expected nv distribution, `nv = 4035+m+y_aux(m)`, `nclauses = base_clauses+20,705+y_clauses(m)`, deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0, RAT core counts recorded; all 76 snapshot rows reproduce the worker's CNF SHA256/metadata exactly. Elapsed {POST['elapsed_s']} s.")
w(f"- `summarize.log`: exhaustive distinct coverage, all statuses VERIFIED, every one of 16,807 stored `.xz` proofs re-read, xz SHA256 recomputed, decompressed raw SHA256/length recomputed, format ending in `0` with no deletion lines and exact addition-line count checked: **checked {n(AI['checked'])}, bad {AI['bad_count']}**, no unexpected files.")
w(f"- `reverify_sample.log` / `full/reverify_sample.json`: deterministic {REV['selected']}-tuple sample (every 100th index plus preflight special/representative indices 0,1,2,3,4,8,16,56,60,100,632,7890,9219,16806 and top10 xz/solve/conflicts/drat-time indices) regenerated CNF from `encode.py`, required equality with worker `cnf_sha256`, verified xz/raw hashes, and ran a fresh drat-trim: **{REV['reverified_ok']}/{REV['selected']} VERIFIED, bad {len(REV['bad'])}, {REV['elapsed_s']} s**.")
w("")
w("## Full-run provenance and timing")
w("")
w(f"One uninterrupted detached run: PID {PID} started **{START_STR} JST** and ended **{END_STR} JST** (summary `full/{RUNFILE}`), elapsed **{RUN['elapsed_s']:.2f} s = {RUN['elapsed_s']/60:.2f} min**, **12 workers**, fresh bounded `ProcessPoolExecutor` **300**-tuple chunks (at most 25 tasks per pool generation; {N_CHUNKS} chunks for 16,807 tuples; {GEN} pool generations observed in progress lines), throughput **{RATE:.2f} rows/s**, stored xz {mib(RUN['stored_xz_bytes_this_run'])} / raw {mib(RUN['raw_bytes_this_run'])}, **0 alerts, 0 incomplete-chunk/retry lines** (`full/run_full.log`, run summary file); stderr `full/run_full.err.log` 0 bytes. Timing includes the single-core controls/preflight/audit work overlapped with the proof workers and any concurrent unrelated workload on the shared host; it affects elapsed time only, not row checks or proof statuses.")
w("")
w("Before the full run, `full/run_pilot_idx0.log` records a separate single-worker pilot on idx0 (" + f"raw {PILOT['raw_bytes_this_run']:,} B, xz {PILOT['stored_xz_bytes_this_run']:,} B, elapsed {f4(PILOT['elapsed_s'])} s, verified_this_run=1, bad_attempts=0" + "). The full run then rewrote `full/results.tsv` and atomically replaced the idx0 proof; only the full run's 16,807 rows are summarized/counted. No proof was counted unless CaDiCaL returned UNSAT and drat-trim returned exit0 + `s VERIFIED`.")
w("")
HARDIDX = TOPSOLVE[0][0]
_hdr = S["results_columns"]
_hrow = next(dict(zip(_hdr, l.split("\t"))) for l in (FULL / "results_sorted.tsv").read_text().splitlines()[1:] if l.split("\t")[0] == str(HARDIDX))
HARD_M = int(_hrow["c12_count"])
w(f"**Hardest tuple by solve time.** idx{HARDIDX} (m={HARD_M}): solve {f4(_hrow['solve_s'])} s, conflicts {n(_hrow['conflicts'])}, drat-trim {f4(_hrow['drat_time_s'])} s, xz {n(_hrow['proof_xz_bytes'])} B. Largest xz proof: idx{TOPXZ[0][0]} ({n(TOPXZ[0][1])} B, {n(TOPXZ[0][2])} conflicts, {f4(TOPXZ[0][3])} s solve); longest drat-trim: idx{TOPDRAT[0][0]} ({f4(TOPDRAT[0][1])} s, {n(TOPDRAT[0][2])} B xz). See REPORT for top lists.")
w("")
w("## Proof checker provenance")
w("")
w(f"`drat-trim.c` is a copy of the tracked round36 source (SHA256 `{SHAS['drat-trim.c']}`), identical to the tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c` (upstream commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`) and to tracked round35/round36 sources. Compiled locally with GCC 15.2.0: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary SHA256 `{SHAS['drat-trim.exe']}` ({n((HERE / 'drat-trim.exe').stat().st_size)} B). Binary SHA256 may differ between scratch build directories/toolchains even with identical source and flags; correctness is evidenced by the checker's `s VERIFIED` outputs. Smoke-tested on the tracked round27 pilot CNF+additions-only proof: `s VERIFIED` (`drat_trim_round27_pilot.log`; observed exit0). All claims use this binary on every target13 proof plus the fresh sample.")
w("")
w("## Scope and residual trust")
w("")
w("This is machine-checked DRAT for all 16,807 exact target13 CNFs: each fixed-tuple encoding is UNSAT, and under the direct-selection correspondence no normalized partial-spread trade of size a=13 exists. It is conditional on the prior tracked round22-25 normalization/sound-mix computation (WLOG for partial-spread trades with a>=8) producing exactly these 16,807 tuples, the mathematical soundness/completeness of the direct encoding plus this round's finite audits and a24 controls, and trusting PySAT's mtotalizer, CaDiCaL 1.9.5, PySAT proof conversion, xz/lzma, drat-trim and OS hashing. It does not reprove round23's backtracking certificate nor the already tracked a14..a23 DRAT results (rounds27-36, including round36's a14 run); it adds machine-checked DRAT coverage for a=13 and does not change the existing conditional minimum trade size (a24 example). Proof bodies are reproducible from the scripts but retained only in scratch pending root curation/cleanup.")
w("")
w("## Scratch file map")
w("")
w("- Encoder/runners: `encode.py`, `run_all.py`, `summarize.py`, `reverify_sample.py`, `preflight_round37.py`, `postaudit_round37.py`, `render_reports_round37.py`; controls/audits: `control_audit.py`, `audit_tuples.py`, `verify_found.py`, `common.py`; checker: `drat-trim.c`, `drat-trim.exe` (compiled in scratch from tracked source).")
w("- Results: `full/results.tsv` (completion order), `full/results_sorted.tsv` (idx order), `full/results_summary_all.json`, `full/reverify_sample.json`, `full/run_full.log`, `full/run_full.err.log`, `full/run_pilot_idx0.log`, `full/run_pilot_idx0.err.log`, `full/pilot_run_summary_*.json` (superseded pilot), `full/run_summary_*.json` (full run), `full/run.pid`, `full/proofs/a13_idx00000..16806.additions.drat.xz` (16,807 files).")
w("- Logs/reports: `control_audit.log/json`, `control_verify.log`, `control_a24_idx7890_decoded.json`, `control_a24_idx7890_verify_input.json`, `audit_tuples.log/json`, `preflight_round37.log/json`, `postaudit_round37.log/json`, `summarize.log`, `reverify_sample.log`, `drat_trim_round27_pilot.log`, `drat_compile.log`, `README.md`, `REPORT.md`.")
w("- SHA256 at report render time: " + ", ".join(f"`{k}` `{v}`" for k, v in [(name, SHAS[name]) for name in SCRIPTS] + [(name, h) for name, h in OUT_HASHES.items()]) + ".")
w("")
w(f"_Rendered {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} from final audited artifacts in {time.time()-t0:.2f} s._")
w("")
(HERE / "README.md").write_text("\n".join(R), encoding="utf-8")
README_LINES = len(R)

# ------------------------------------------------------------------ REPORT
R = []


def r(s=""):
    R.append(s)


def metric_row(label, key, isint):
    v = A[key]
    if isint:
        return f"| {label} | {n(v['sum'])} | {f4(v['mean'])} | {n(v['median'])} | {n(v['min'])} | {n(v['max'])} |"
    return f"| {label} | {f4(v['sum'])} | {f4(v['mean'])} | {f4(v['median'])} | {f4(v['min'])} | {f4(v['max'])} |"


r("# Round37 report: machine-checked DRAT for all 16,807 target13 partial-spread tuple encodings")
r("")
r("## 1. Result")
r("")
r(f"For **all {N:,}** normalized crosser tuples `idx=0..16806` (same tuple ordering as tracked rounds23-36), the fixed-tuple direct CNF for target **a=13** with exact x-cardinality bound **a-1=12** over the 343 lines skew to line0 and exact y-cardinality bound **a-8=5** over the tuple's m C12 lines was solved **UNSAT** by PySAT CaDiCaL 1.9.5 with proof logging. Each trace was reduced to its additions-only (deletion-free) DRAT trace, xz-compressed at preset 6 and retained under `full/proofs/`. A locally compiled drat-trim from tracked source checked every retained proof against the exact DIMACS CNF CaDiCaL saw: **16,807/16,807 `s VERIFIED`, exit 0, 0 RAT lemmas in any core, 0 failures, 0 missing, 0 SAT**.")
r("")
r("| metric | total | mean | median | min | max |")
r("|---|---:|---:|---:|---:|---:|")
for label, key, isint in [
    ("solve seconds", "solve_s", False), ("drat-trim seconds", "drat_time_s", False),
    ("conflicts", "conflicts", True), ("decisions", "decisions", True),
    ("propagations", "propagations", True), ("restarts", "restarts", True),
    ("proof total lines", "proof_total_lines", True), ("proof addition lines", "proof_add_lines", True),
    ("proof deletion lines", "proof_del_lines", True), ("raw proof bytes", "proof_raw_bytes", True),
    ("xz proof bytes", "proof_xz_bytes", True), ("drat core clauses", "drat_core_clauses", True),
    ("drat core lemmas", "drat_core_lemmas", True), ("drat lemmas", "drat_lemmas", True),
    ("drat resolution steps", "drat_res_steps", True), ("drat RAT lemmas in core", "drat_rat_core", True),
    ("drat redundant literals", "drat_redundant_lits", True), ("worker wall seconds", "worker_wall_s", False),
]:
    r(metric_row(label, key, isint))
r("")
r(f"Proof line counts include CaDiCaL's deletion lines (recorded from the raw solver trace); the stored/checked proof is the deletion-free subsequence of addition lines. The certificates are the 16,807 xz files totalling **{n(A['proof_xz_bytes']['int_sum'])} bytes ({mib(A['proof_xz_bytes']['int_sum'])})**, raw {n(A['proof_raw_bytes']['int_sum'])} bytes ({mib(A['proof_raw_bytes']['int_sum'])}).")
r("")
r("### Hardest tuples")
r("")
r("| rank | top xz bytes (idx, xz, conflicts, solve_s) | top solve_s (idx, solve, conflicts, xz) |")
r("|---:|---|---|")
for i in range(5):
    x = TOPXZ[i]
    s = TOPSOLVE[i]
    r(f"| {i+1} | idx{x[0]}: {n(x[1])} B, {n(x[2])} conflicts, {f4(x[3])} s | idx{s[0]}: {f4(s[1])} s, {n(s[2])} conflicts, {n(s[3])} B |")
r("")
if TOPXZ[0][0] == TOPSOLVE[0][0]:
    r(f"The solve-hardest tuple idx{TOPSOLVE[0][0]} is also the largest-xz tuple: it accounts for {100.0*TOPXZ[0][1]/A['proof_xz_bytes']['int_sum']:.2f}% of stored xz bytes and {f4(TOPSOLVE[0][1])} s of the {f4(A['solve_s']['sum'])} s solve total.")
else:
    r(f"The solve-hardest tuple is idx{TOPSOLVE[0][0]} ({n(TOPSOLVE[0][3])} B xz, {f4(TOPSOLVE[0][1])} s = {100.0*TOPSOLVE[0][1]/A['solve_s']['sum']:.2f}% of the {f4(A['solve_s']['sum'])} s solve total); the largest-xz tuple is idx{TOPXZ[0][0]} ({n(TOPXZ[0][1])} B xz = {100.0*TOPXZ[0][1]/A['proof_xz_bytes']['int_sum']:.2f}% of stored xz bytes, {n(TOPXZ[0][2])} conflicts, {f4(TOPXZ[0][3])} s solve).")
r("")
r("### Distributions")
r("")
r("- m=|C12| -> tuples: `" + json.dumps(A["c12_count_distribution"]) + "`")
r("- nv -> tuples: `" + json.dumps(A["nv_distribution"]) + "`")
r(f"- proof_mode: `{A['proof_mode_counts']}`; drat_status: `{A['drat_status_counts']}`; drat_exit: `{A['drat_exit_counts']}`; status: `{S['status_counts']}`")
r(f"- RAT core positive rows: {A['rat_core_positive_rows']}; sum drat_rat_core = {n(A['drat_rat_core']['int_sum'])} (every verified proof core is RUP-only)")
r("")
r("## 2. Target13 encoding and why it corresponds to a=13 trades")
r("")
r("The geometry is W(3,7) with 400 points and 400 lines of 8 points, imported from tracked `w37-quotient-exact-20261207/quotient.py` exactly as in rounds23-36. A fixed tuple K=(1,13,19,a,b,c,d,e) selects the 8 N-lines crossing line0: lines1,13,19 cut line0 at points0,1,2; the remaining five independently pick one of seven lines through each of points3..7 (lines 22..28,29..35,36..42,43..49,50..56), giving 7^5=16,807 pairwise-skew crossers. Z0 is the 56 points on K off line0. Skew0 is the 343 lines skew to line0. C12 is the set of Skew0 lines skew to all eight crossers; its size m depends only on the tuple and takes the ten values in the distribution above.")
r("")
r("Boolean variables: `x_l` for l in Skew0 (line l belongs to P besides line0) and `y_l` for l in C12 (line l belongs to N extra). Auxiliary variables come only from PySAT's mtotalizer cardinality encodings and are ignored when decoding.")
r("")
r("Clauses of `encode.build_instance(13, idx)`:")
r("")
r("| id | constraint | role |")
r("|---|---|---|")
r("| A | for each p in Z0: at least one and at most one `x_l` among the 7 positive candidates through p | exact-one cover of Z0 |")
r("| B | fresh `CardEnc.equals(x_1..x_343, bound=12, top_id=343, mtotalizer)` | exact x count a-1=12 |")
r("| C | for each p outside line0 union Z0 (336 points): AMO over the 7 x-lines through p; AMO over the y-lines through p; `x_l -> OR_{y through p} y` for each x-line; `y -> OR_{x through p} x` for each y-line | equal incidence away from Z0; empty y-pencil gives unit not-x_l |")
r("| D | `not x_l or not y_l` for each l in C12 | P and N disjoint |")
r("| E | fresh `CardEnc.equals(y_l : l in C12, bound=5, top_id=4035+m, mtotalizer)` | exact y count a-8=5 (redundant consequence of A-D, kept as propagation aid) |")
r("")
r("With P={line0} union {l in Skew0 : x_l} and N=K union {l in C12 : y_l}, B and E give |P|=1+12=13 and |N|=8+5=13.")
r("")
r("**Forward (trade -> assignment).** In a normalized partial-spread trade (line0 in P, |P|=|N|=13, pairwise skew within each side, equal point incidence, N crossing line0 exactly in K), every other P line is skew to line0 and hence in Skew0. Put x_l=1 iff l is in P besides line0, and y_l=1 iff l is in N and l is not a crosser. Each point of Z0 lies on its unique crosser in N, so equal incidence gives exactly one selected x-line through it (A); |P|-1=12 gives B. Any other N line is skew to all K and to line0, hence lies in C12, and |N|-8=5 gives E. At an outside point each side is on at most one of its lines, and equal incidence forces the two 0/1 counts to coincide, giving all implications and AMOs of C. Disjointness of P,N gives D. This direction is the general direct-selection correspondence for normalized partial-spread trades with a>=8 from the prior round reports.")
r("")
r("**Backward (assignment -> trade).** Any assignment satisfying A-D with E defines P,N of size13 by B,E. Within P, x-lines are skew to line0; two x-lines cannot meet at Z0 by the AMO in A, nor at an outside point by the AMO in C, so P is a partial spread. Within N, K is pairwise skew; y-lines lie in C12 and are skew to line0 and all K; two y-lines cannot meet outside by the AMO in C and cannot meet at Z0 or line0 because C12 avoids both, so N is a partial spread. The only possible common line of P and N is a line of C12 selected in both x and y, excluded by D; line0 is not in N and K is not in P. Incidence counts agree on line0 (one line from each side), on Z0 (one from A versus the unique crosser), and outside (C AMOs plus mutual implications force both counts to be 0 or both 1). E is even redundant: summing outside-point incidences gives 8|y|=8*12-56=96-56=40=8*5, but bound5 is retained explicitly as a propagation aid.")
r("")
r("For a=13 the numbers are 1+12=13 and 8+5=13 lines; this is the general direct-selection correspondence proved in prior round reports with parameter a, specialized to one x-line and one y-line fewer than target14 (two fewer than target15). The equivalence is a paper argument plus finite audits/controls on the actual target13 CNF, not a proof-assistant formalization.")
r("")
r("The normalization P0=line0 and N containing lines1,13,19 crossing line0 at points0,1,2 is the tracked round22-25 WLOG reduction. Tracked `w37-audit-backtrack-round25-20261227/normalization_check_result.json` records `checked_expected_orders: true` and concludes WLOG for every partial-spread trade with a>=8; a=13 meets this precondition. That normalization and the tracked round23 tuple-map computation are inputs to, not consequences of, this round's DRAT certificates.")
r("")
r("## 3. Controls, semantic tests and independent audits")
r("")
r("### 3.1 Exact-byte encoder regressions (`control_audit.py`)")
r("")
r("On idx 0,1,100,7890,16806, scratch `encode.py` generated DIMACS bytes identical to the tracked references: target14 equals tracked round36 `encode.py` (the immediately prior main encoder); target15 equals tracked round35 `encode.py`; target16 equals tracked round34 `encode.py`; target17 equals tracked round33 `encode.py`; target18 equals tracked round32 `encode.py`; target19 equals tracked round31 `encode.py`; target23 and target24 equal tracked round27 `encode.py`; target22 equals tracked round28; target20 equals corrected tracked round29. Each of the 50 target/sample regression comparisons records identical clauses, identical metadata and equal CNF SHA256 (`regression_target14_vs_tracked_round36` through `regression_target24_vs_tracked_round27` in `control_audit.json`). The round37 fenced bounds are `x_bound=target-1=12`, `y_bound=target-8=5`, while regression targets retain their prior values (14:13/6, 15:14/7, 16:15/8, 17:16/9, 18:17/10, 19:18/11, 20:19/12, 22:21/14, 23/24:22/15).")
r("")
_fx = CTL["tracked_round27_on_disk_cnf_fixtures_diagnostic"]
_fa, _fb = _fx["a23_idx0_mtotalizer.cnf"], _fx["a24_idx7890_mtotalizer.cnf"]
r(f"Diagnostic on the only on-disk tracked reference CNFs: `a23_idx0_mtotalizer.cnf` is {_fa['tracked_bytes']} bytes (old pilot layout with nclauses {_fa['tracked_pilot_layout_nclauses']}) while the final encoder emits {_fa['generated_bytes']} bytes (nclauses {_fa['generated_nclauses']}), first differing byte {_fa['first_differing_byte']}; `a24_idx7890_mtotalizer.cnf` is {_fb['tracked_bytes']} bytes (old pilot layout nclauses {_fb['tracked_pilot_layout_nclauses']}) while the final encoder emits {_fb['generated_bytes']} bytes (nclauses {_fb['generated_nclauses']}), first differing byte {_fb['first_differing_byte']}. These tracked round27 files are not byte references; the target23/24 byte regressions against tracked round27 `encode.py` outputs above are exact.")
r("")
r("### 3.2 Target13 cardinality blocks and semantics across all ten m values")
r("")
r("Representative tuples: m96 idx16, m98 idx8, m99 idx3, m100 idx1, m101 idx4, m102 idx56, m103 idx0, m104 idx60, m111 idx632, m126 idx9219. For each m the target13 CNF was rebuilt, its x block compared literally with a fresh `CardEnc.equals(bound=12)` mtotalizer on literals 1..343 and its y block with a fresh `CardEnc.equals(bound=5)` mtotalizer on that tuple's m sorted C12 variables. Solving the extracted x block under complete x assignments: every one of 3 selections of size 12 is SAT with model x-count 12; every one of 3 selections of size 11 and 3 of size 13 is UNSAT. On the extracted y block: 3 selections of size 5 are SAT with model count 5; 3 of size 4 and 3 of size 6 are UNSAT. On the joint x+y blocks, (12,5) in two selection patterns is SAT with exact model counts (12,5); (11,5),(13,5),(12,4),(12,6) in two patterns are UNSAT. Base clauses A,C,D are identical across targets13,14,15,16,17,18,19,20,22,23,24 for each tuple while target13 x/y blocks differ from each of the other ten targets. Fresh x blocks for target13 bound12, target14 bound13, target15 bound14, target16 bound15, target17 bound16 and target18 bound17 all have 3,692 auxiliaries, 20,705 clauses and top4035 but differ pairwise in content (all 15 pairs).")
r("")
r("| m | idx | nv | clauses | base clauses | x aux / x clauses | y aux | y clauses | x12/y5 | x11,13 / y4,6 |")
r("|---:|---:|---:|---:|---:|---|---:|---:|---|---|")
for s in CTL["m_samples"]:
    r(f"| {s['m']} | {s['idx']} | {n(s['nv'])} | {n(s['nclauses'])} | {n(s['base_clauses'])} | {n(s['x_aux'])} / {n(s['x_clauses'])} | {n(s['y_aux'])} | {n(s['y_clauses'])} | SAT | UNSAT |")
r("")
r("| m | idx | crossers | target13 nv | nclauses | base clauses | base identical targets13-20,22-24 |")
r("|---:|---:|---|---:|---:|---:|---|")
for s in CTL["m_samples"]:
    r(f"| {s['m']} | {s['idx']} | {s['crossers']} | {s['nv']} | {n(s['nclauses'])} | {n(s['base_clauses'])} | yes |")
r("")
r(f"As regression checks against the prior encoder, the **target14** CNF was rebuilt at all ten m values with fresh bounds x=13 and y=6: every x block equals fresh bound13, every y block equals fresh bound6, x13 is SAT while x12/x14 are UNSAT, y6 is SAT while y5/y7 are UNSAT, and joint (13,6) is accepted while (12,6),(14,6),(13,5),(13,7) are rejected (10 controls under `target14_regression_samples`). Likewise **target15** at all ten m values with fresh bounds x=14,y=7: x14 SAT while x13/x15 UNSAT, y7 SAT while y6/y8 UNSAT, joint (14,7) only; **target16** with x=15,y=8: x15 SAT while x14/x16 UNSAT, y8 SAT while y7/y9 UNSAT, joint (15,8) only; **target17** with x=16,y=9: x16 SAT while x15/x17 UNSAT, y9 SAT while y8/y10 UNSAT, joint (16,9) only; **target18** with x=17,y=10: x17 SAT while x16/x18 UNSAT, y10 SAT while y9/y11 UNSAT, joint (17,10) only. Total **{CTL['checks']} controls**, elapsed {f4(CTL['elapsed_s'])} s.")
r("")
r("### 3.3 a24 positive control and forced projection")
r("")
r(f"Target24 idx7890 (m={POS.get('m', 101)}, nv {POS['nv']}, {n(POS['nclauses'])} clauses) solved SAT with {n(POS['stats']['conflicts'])} conflicts, {n(POS['stats']['decisions'])} decisions, {n(POS['stats']['propagations'])} propagations, {POS['stats']['restarts']} restarts ({POS['wall_s']:.4f} s). Decoded P24 = `{', '.join(map(str, POS['P']))}`; N24 = `{', '.join(map(str, POS['N']))}`. The tracked round28 `verify_found.py` accepted the decoded certificate (partial spread, disjoint sides, equal point incidence, pairwise skew within both sides, normalization crossers). The tracked round25 FOUND witness JSON was also accepted by target24 under forced x/y assumptions and decoded to exactly the tracked P,N sets; `control_verify.log` retains the verifier output.")
r("")
r("No target13 forced-projection positive test was performed because no a13 SAT witness is known or expected: the full-run claim is that all 16,807 target13 instances are UNSAT. The satisfiability direction of the generalized encoder is exercised by target24 (both a fresh SAT model and a forced known witness). Explicitly recorded in `control_audit.json` as `target13_forced_projection.available = false`.")
r("")
r("### 3.4 Tuple/geometry audit (`audit_tuples.py`, all 16,807 tuples)")
r("")
r(f"- Geometry equals tracked round23/24/25 `geom.txt` in line order.")
r(f"- Tracked round23 tuple-map ledger `research/experiments/w37-partial-exhaustive-round23-20261227/progress_final.tsv` SHA256 `{AUD['round23_a20_authoritative_progress_final']['sha256']}`: 16,807 idx-sorted contiguous rows; found=0, capped=0, exactCalls=0 every row; nodes sum 13,200,615,552 and Dleaves sum 161,532 equal its tracked results_summary; sources {json.dumps(AUD['round23_a20_authoritative_progress_final']['source_counts'])}.")
r(f"- `crossers_for_idx(idx)` mismatches **0** against round24 a21 progress_final, round24 a22 progress_a22_final and round25 a23 progress_final. Tracked round25 audit_report regression_a20 (13 rows against round23) has ok and mismatches=[].")
r("- Per tuple: crossers pairwise skew; line0 intersection points exactly0..7 with1,13,19 at0,1,2; |Z0|=56; C12 equals Skew0 minus lines meeting Z0 and equals lines skew to all crossers; C12 avoids Z0/line0; every Z0 point has exactly7 positive x-candidates; every outside point has exactly7 x-candidates; total y incidences 8m.")
r(f"- m distribution `{json.dumps(AUD['C12_count_distribution'])}`.")
r(f"- Positive-candidate r distribution `{json.dumps(AUD['r_distribution'])}`; outside points with zero y candidates: {AUD['outside_points_with_zero_y_incidences']:,} point-tuple incidences in {AUD['tuples_with_zero_y_point']:,} tuples (these yield the unit not-x clauses of C).")
r(f"- Elapsed {AUD['elapsed_s']} s; full JSON in `audit_tuples.json`.")
r("")
r("### 3.5 Preflight (`preflight_round37.py`)")
r("")
r(f"Fresh PySAT mtotalizer reference totals: x bound12 on 343 lits `top_id=343`: aux3692, clauses20,705, xtop4035. For each m, y bound5 on m lits `top_id=4035+m`:")
r("")
r("| m | y literals range | base_nv | y aux | y clauses | nv |")
r("|---:|---|---:|---:|---:|---:|")
for m in M_VALUES:
    ys = YMAP[m]
    r(f"| {m} | 4036..{ys['base_nv']} | {ys['base_nv']} | {ys['aux']} | {n(ys['clauses'])} | {ys['top']} |")
r("")
r(f"A deterministic **76-row** CNF snapshot (indices 0,263,526,...,16569 plus special1,2,3,4,8,16,56,60,100,632,7890,9219,16806) recorded exact DIMACS SHA256 and metadata before the run; combined ordered-row-hash SHA256 `{PF['preflight_cnf_snapshot']['combined_sha256_of_ordered_row_hashes']}`.")
r("")
r("## 4. Full-run execution and provenance")
r("")
r("Runner `run_all.py` (generalized from corrected tracked round36): each worker builds `encode.build_instance(13, idx)`, calls `Cadical195(bootstrap_with=clauses, with_proof=True)`, requires `False` (UNSAT), extracts deletion-free addition lines ending in `0`, writes DIMACS and proof to a per-process temp dir, runs `drat-trim.exe`, and only then xz-compresses and atomically stores the proof and emits a row. SAT writes `ALERT_SAT_idx*.json`, unknown `UNKNOWN_UNEXPECTED`, rejected proof `ALERT_PROOF_FAIL_idx*.json` + REJECTED artifacts, exception `ALERT_EXCEPTION_idx*.json`; none occurred.")
r("")
r(f"- Detached full run PID **{PID}**, launched {START_STR} JST; finished {END_STR} JST. One `ProcessPoolExecutor(max_workers=12)` is created fresh for each consecutive chunk of at most 300 tuples (average <=25 tasks per worker lifetime), so Windows process handle/temp accumulation cannot span chunks. Summary `full/{RUNFILE}`: `{json.dumps(RUN, separators=(', ', ': '))}`.")
r(f"- Run log `full/run_full.log`: start line + {N_PROGRESS} progress lines + final END line; stderr `full/run_full.err.log` 0 bytes; no CHUNK/RETRY/ALERT/EXCEPTION lines; final ledger 16,807 contiguous distinct indices 0..16806 with all UNSAT_VERIFIED and drat VERIFIED exit0; {GEN} pool generations observed.")
r(f"- Timing includes the single-core control/preflight/audit work overlapped with the proof workers (and any concurrent unrelated workload on the shared host); solve_s/drat_time_s/worker_wall_s are per-row wall durations recorded by workers. Total wall elapsed {RUN['elapsed_s']:.2f} s, mean throughput {RATE:.2f} rows/s, aggregate sum of solve_s {f4(A['solve_s']['sum'])} s and drat trims {f4(A['drat_time_s']['sum'])} s across parallel workers.")
r(f"- The separate single-worker idx0 pilot (`full/run_pilot_idx0.log`, raw {PILOT['raw_bytes_this_run']:,} B, xz {PILOT['stored_xz_bytes_this_run']:,} B, elapsed {f4(PILOT['elapsed_s'])} s, verified_this_run=1, bad_attempts=0; summary retained as `full/{PILOTFILE}`) preceded and is superseded by the full run; `full/results.tsv` was opened fresh and the idx0 proof replaced. No row/proof from a prior task was reused or counted.")
r("")
r("## 5. Post-run integrity")
r("")
r(f"1. **summarize.py**: validates 16,807 rows, statuses, drat statuses/exits, modes; sorts ledger; recomputes for every row xz file size and SHA256, lzma-decompresses, checks raw byte length and SHA256, ascii ending in `0`, no `d ` line, equal addition-line count, exact proof path; compares proof-file directory to expected set. Result: **checked 16,807, bad 0**, xz total {n(AI['total_xz_bytes'])} B, raw total {n(AI['total_raw_bytes'])} B, proof files {n(AI['proof_files_count'])}, unexpected {AI['unexpected_files']}. `results_sorted.tsv` SHA256 `{OUT_HASHES['full/results_sorted.tsv']}`. Summary `full/results_summary_all.json` (integrity+aggregate elapsed {S['artifact_integrity_elapsed_s']} s).")
r(f"2. **reverify_sample.py**: selects {REV['selected']} indices = every 100th index over the full range plus preflight special/representative indices 0,1,2,3,4,8,16,56,60,100,632,7890,9219,16806 and top10 xz/solve/conflicts/drat-time indices. For each it regenerates the target13 CNF from `encode.py`, checks SHA256 equals worker `cnf_sha256`, checks stored xz SHA256, decompresses and checks raw SHA256 and terminating `0`, then runs a fresh drat-trim process on the regenerated CNF+proof. Result: **{REV['reverified_ok']}/{REV['selected']} VERIFIED, bad {len(REV['bad'])}, {REV['elapsed_s']} s**; details `full/reverify_sample.json`.")
r(f"3. **postaudit_round37.py**: every row's crossers match tuple map; m distribution exact; nv/base_nv/card-clause contribution constant per m with fresh mtotalizer expectations; all proof paths `full/proofs/a13_idx%05d.additions.drat.xz`, all deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0, RAT core counts recorded nonnegative, raw>0, xz<=raw, add lines>0; all 76 preflight snapshot rows reproduce worker `cnf_sha256,nv,base_nv,nclauses,base_clauses,c12_count,crossers`; raw/sorted ledgers identical row-for-row; summary cross-checked. Result: **16807 rows OK, snapshot 76/76, errors 0, bad patterns 0**, {POST['elapsed_s']} s.")
r(f"4. **RAT core**: sum of `drat_rat_core` = {n(A['drat_rat_core']['int_sum'])}; positive rows 0. Every verified core is RUP-only.")
r("")
r("## 6. drat-trim provenance and smoke")
r("")
r(f"- Source copied from tracked round36 `drat-trim.c`, SHA256 `{SHAS['drat-trim.c']}`, equal to tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c` (upstream commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`) and tracked round35/round36 copies.")
r(f"- Compiled with `gcc (Rev8, Built by MSYS2 project) 15.2.0`: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary {n((HERE / 'drat-trim.exe').stat().st_size)} B SHA256 `{SHAS['drat-trim.exe']}`. Its hash may differ from earlier scratch builds (same source hash and flags) because builds are path/toolchain-dependent; correctness is evidenced by the checker's `s VERIFIED` outputs on the tracked round27 pilot smoke and all 16,807 target13 proofs plus the fresh sample.")
r("- Pilot smoke `drat_trim_round27_pilot.log`: tracked round27 `a23_idx0_mtotalizer.cnf` + `a23_idx0_additions_only.drat`, `s VERIFIED` (observed exit0). That tracked CNF is target23-shaped, not target13; it only smoke-tests the compiled checker. The target13 idx0 pilot is separately recorded in `full/run_pilot_idx0.log`.")
r("")
r("## 7. Trusted base and scope")
r("")
r("What is certified: for each of the 16,807 tuples, the exact target13 CNF listed by `encode.py` is UNSAT by a CaDiCaL proof checked independently by drat-trim. What bridges to mathematics: (i) tracked round22-25 WLOG normalization for partial-spread trades with a>=8 and the tracked round23 exhaustive tuple-map/sound-mix certificate; (ii) the direct-selection correspondence between target13 models and normalized partial-spread trades of size13; (iii) correctness of the tuple map/geometry (audited all16,807); (iv) PySAT mtotalizer semantics (fresh-block checks and SAT/UNSAT boundary tests across all m, for target13 and target14/target15/target16/target17/target18 regression), CaDiCaL, proof conversion, xz integrity and drat-trim. Items (i),(ii),(iv) are trusted/paper-level, not machine-formalized. Consequently no normalized partial-spread trade with a=13 exists, conditional on this base. This round extends machine-checked DRAT coverage to a=13 (alongside the already tracked a14, a15, a16, a17, a18, a19, a20, a21, a22 and a23 DRAT results, including round36's a14 run); it does not change the existing conditional minimum trade size (a24 example), does not address nonpartial/asymmetric trades, and does not reprove fixed-Y0/new-2cover questions. Proof bodies are retained only in scratch until root curation/cleanup; compact ledgers/hashes/scripts/reports are the durable artifacts.")
r("")
r("## 8. Scratch artifacts and SHA256")
r("")
for name in SCRIPTS:
    r(f"- `{name}`: `{SHAS[name]}`")
for name, h in OUT_HASHES.items():
    r(f"- `{name}`: `{h}`")
r("")
r(f"_Rendered {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} from final audited artifacts in {time.time()-t0:.2f} s._")
r("")
(HERE / "REPORT.md").write_text("\n".join(R), encoding="utf-8")
print("RENDER OK README.md lines=%d REPORT.md lines=%d elapsed=%.2fs" % (README_LINES, len(R), time.time() - t0), flush=True)
