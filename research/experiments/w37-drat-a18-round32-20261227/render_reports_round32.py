#!/usr/bin/env python3
"""Render scratch/drat-a18-round32/README.md and REPORT.md from audited results.

Reads the final summary, fresh sample reverify, postaudit, controls, tuple audit,
preflight, run summary/log and pilot log. Writes only README.md and REPORT.md in
this scratch directory. All numeric claims in the rendered reports come from
these audited artifacts; the hard assertions below couple report text to them.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import csv
import datetime as dt
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
FULL = HERE / "full"
ROOT = HERE.parents[1]


def J(p):
    return json.loads(Path(p).read_text())


def sha_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def n(x):
    return format(int(float(x)), ",")


def f(x, nd=4):
    return format(float(x), ".%df" % nd)


def mib(b):
    return "%.2f MiB" % (float(b) / 1048576)


S = J(FULL / "results_summary_all.json")
A = S["aggregate"]
AI = A["artifact_integrity"]
REV = J(FULL / "reverify_sample.json")
POST = J(HERE / "postaudit_round32.json")
CTL = J(HERE / "control_audit.json")
AUD = J(HERE / "audit_tuples.json")
PF = J(HERE / "preflight_round32.json")

all_sums = []
for p in sorted(FULL.glob("run_summary_*.json")):
    d = J(p)
    all_sums.append((p, d))
run_summaries = [(p, d) for p, d in all_sums if d.get("todo") == 16807]
pilot_summaries = [(p, d) for p, d in all_sums if d.get("todo") == 1]
assert len(run_summaries) == 1, [p.name for p, _ in run_summaries]
assert len(pilot_summaries) == 1, [p.name for p, _ in pilot_summaries]
RUN_PATH, RUN = run_summaries[0]
PILOT_PATH, PILOT = pilot_summaries[0]
LOG = (FULL / "run_full.log").read_text()
ERR_BYTES = (FULL / "run_full.err.log").read_bytes()
mlog = re.search(r"ROUND32 FULL RUN start=0 end=16807 todo=16807 workers=(\d+) chunk_size=(\d+) time=([0-9: -]+)", LOG)
assert mlog, "start line not found in run log"
workers, chunk_size = int(mlog.group(1)), int(mlog.group(2))
start_dt = dt.datetime.strptime(mlog.group(3), "%Y-%m-%d %H:%M:%S")
elapsed = float(RUN["elapsed_s"])
end_dt = start_dt + dt.timedelta(seconds=elapsed)
expected_end_tag = end_dt.strftime("%Y%m%d_%H%M%S")
nm = re.search(r"run_summary_(\d{8}_\d{6})\.json", RUN_PATH.name)
assert nm, RUN_PATH.name
assert abs((dt.datetime.strptime(nm.group(1), "%Y%m%d_%H%M%S") - end_dt).total_seconds()) <= 3, (nm.group(1), end_dt, elapsed)
assert RUN["todo"] == RUN["verified_this_run"] == 16807 and RUN["bad_attempts"] == 0
assert RUN["still_missing_count"] == 0 and RUN["bad_rows_count"] == 0
progress_lines = LOG.count("PROGRESS done=")
incomplete_lines = [l for l in LOG.splitlines() if l.startswith("CHUNK ") or "ALERT" in l or "RETRY" in l or "EXCEPTION" in l]
assert not incomplete_lines, incomplete_lines[:5]
assert ERR_BYTES == b""
assert PILOT["verified_this_run"] == 1 and PILOT["bad_attempts"] == 0 and PILOT["still_missing_count"] == 0
pilot_log = (FULL / "run_pilot_idx0.log").read_text()
assert "PROGRESS done=1/1 bad=0" in pilot_log and "ROUND32 FULL RUN END" in pilot_log
assert not (FULL / "ALERT_SAT_idx00000.json").exists() and not (FULL / "ALERT_PROOF_FAIL_idx00000.json").exists()
PID = (FULL / "run.pid").read_text().strip()
assert PID.isdigit()

# Assertions coupling report text to audited evidence.
assert S["round"] == 32 and S["task"] == "task-153" and S["target_a"] == 18 and S["nn"] == 10
assert S["bounds"] == {"x_sum_exact": 17, "y_sum_exact": 10}
assert S["tuples_expected"] == S["tuples_verified"] == 16807 and S["distinct_indices"] == 16807
assert S["indices_min"] == 0 and S["indices_max"] == 16806
assert S["all_unsat_verified"] and S["failed_rows"] == 0
assert S["status_counts"] == {"UNSAT_VERIFIED": 16807}
assert A["drat_status_counts"] == {"VERIFIED": 16807} and A["drat_exit_counts"] == {"0": 16807}
assert A["proof_mode_counts"] == {"deletion_free": 16807}
assert isinstance(A["rat_core_positive_rows"], int) and 0 <= A["rat_core_positive_rows"] <= 16807
assert A["drat_rat_core"]["int_sum"] >= A["rat_core_positive_rows"] >= 0
assert AI["checked"] == 16807 and AI["bad_count"] == 0 and AI["all_xz_and_raw_sha_match"]
assert AI["proof_files_count"] == 16807 and AI["unexpected_files"] == []
assert AI["total_xz_bytes"] == A["proof_xz_bytes"]["int_sum"] == RUN["stored_xz_bytes_this_run"]
assert AI["total_raw_bytes"] == A["proof_raw_bytes"]["int_sum"] == RUN["raw_bytes_this_run"]
assert REV["bad"] == [] and REV["reverified_ok"] == REV["selected"] and REV["selected"] == len(REV["rows"])
assert all(r.get("drat_verified") and r["drat_exit"] == 0 and r["cnf_sha_matches_worker"] and r["xz_sha_matches"] and r["raw_sha_matches"] and r["raw_ends_empty_clause"] for r in REV["rows"])
assert POST["ok"] and POST["round"] == 32 and POST["target_a"] == 18 and POST["nn"] == 10
assert POST["bounds"] == {"x_sum_exact": 17, "y_sum_exact": 10}
assert POST["rows_checked"] == 16807 and POST["preflight_cnf_snapshot_all_match_worker"]
assert POST["preflight_cnf_snapshot_rows"] == 76 and POST["errors"] == [] and POST["pattern_mismatches"] == [] and POST["snapshot_mismatches"] == []
assert POST["summary_check"]["checked"] and POST["summary_check"]["artifact_integrity_checked"] == 16807
assert POST["results_sha256"] == S["results_sorted_sha256"] and POST["results_raw_sha256"] == sha_file(FULL / "results.tsv")
assert POST["results_and_sorted_same_rows"] and POST["all_deletion_free"] and POST["proof_paths_all_a18_additions_only"]
assert POST["rat_core_positive_rows"] == A["rat_core_positive_rows"]
assert POST["all_rat_core_zero"] == (A["rat_core_positive_rows"] == 0)
assert POST["y_card_bound"] == 10
assert CTL["ok"] and CTL["target"] == 18 and CTL["bounds"] == {"x": 17, "y": 10}
assert CTL["checks"] == len(CTL["controls"])
for t, refname, cnt in ((19, "round31", 5), (20, "round29_corrected", 5), (22, "round28", 5), (23, "round27", 5), (24, "round27", 5)):
    assert CTL["counts"].get("regression_target%d_vs_tracked_%s" % (t, refname)) == cnt, (t, refname)
assert CTL["counts"].get("target18_semantic_m") == 10
assert CTL["target18_forced_projection"]["available"] is False
for c in CTL["controls"]:
    if c["kind"].startswith("regression_"):
        assert c["byte_identical"] and c["identical_clauses"] and c["identical_metadata"]
assert AUD["tuples"] == 16807 and AUD["geom_matches_tracked_round23_24_25"]
assert AUD["round23_a20_authoritative_progress_final"]["crossers_mismatches"] == 0
assert AUD["round23_a20_authoritative_progress_final"]["rows"] == 16807
assert len(AUD["other_tuple_maps"]) == 3 and all(v["mismatches"] == 0 for v in AUD["other_tuple_maps"].values())
assert PF["round"] == 32 and PF["target"] == 18 and PF["bounds"] == {"x_sum_exact": 17, "y_sum_exact": 10}
assert PF["preflight_cnf_snapshot"]["count"] == len(PF["preflight_cnf_snapshot"]["rows"]) == 76
assert RUN_PATH.read_bytes() == (FULL / RUN_PATH.name).read_bytes()
assert RUN_PATH.name != PILOT_PATH.name

R = AUD["round23_a20_authoritative_progress_final"]
M = AUD["C12_count_distribution"]
with open(FULL / "results_sorted.tsv", newline="") as fh:
    ROWS = {int(r["idx"]): r for r in csv.DictReader(fh, delimiter="\t")}
assert len(ROWS) == 16807 and sorted(ROWS) == list(range(16807))
STRUCT = PF["target18_structural"]
YMAP = {int(k): v for k, v in STRUCT["ymap"].items()}
Y_AUX_MIN = min(v["aux"] for v in YMAP.values())
Y_AUX_MAX = max(v["aux"] for v in YMAP.values())
Y_CL_MIN = min(v["clauses"] for v in YMAP.values())
Y_CL_MAX = max(v["clauses"] for v in YMAP.values())
NV_MIN = min(v["top"] for v in YMAP.values())
NV_MAX = max(v["top"] for v in YMAP.values())
assert STRUCT["x_bound"] == 17 and STRUCT["y_bound"] == 10 and STRUCT["x_lits"] == 343
assert STRUCT["x_card_aux"] == 3692 and STRUCT["x_card_clauses"] == 20705 and STRUCT["x_top"] == 4035
assert (Y_AUX_MIN, Y_AUX_MAX, Y_CL_MIN, Y_CL_MAX, NV_MIN, NV_MAX) == (854, 1156, 3182, 4842, 4985, 5317)
TOPL = A["top_drat_time_s"][0]
TOPS = A["top_solve_s"][0]
TOPC = A["top_conflicts"][0]
TOPX = A["top_xz"][0]
RUN_RATE = 16807 / elapsed
A24 = [c for c in CTL["controls"] if c["kind"] == "a24_positive_sat"]
assert len(A24) == 1
A24 = A24[0]
assert A24["sat"] and len(A24["P"]) == len(A24["N"]) == 24
assert CTL["m_samples"][0]["x_semantics"]["accepted_counts"] == [17]
assert CTL["m_samples"][0]["y_semantics"]["accepted_counts"] == [10]
RAT0 = A["rat_core_positive_rows"] == 0
HARD_ROW = ROWS[TOPS[0]]
assert float(HARD_ROW["solve_s"]) == TOPS[1]
HARD_M = int(HARD_ROW["c12_count"])
HARD_XZ = int(HARD_ROW["proof_xz_bytes"])
HARD_CONF = int(HARD_ROW["conflicts"])
HARD_DRAT = float(HARD_ROW["drat_time_s"])
SCRIPTS = ["encode.py", "run_all.py", "summarize.py", "reverify_sample.py", "postaudit_round32.py",
           "preflight_round32.py", "control_audit.py", "audit_tuples.py", "render_reports_round32.py",
           "drat-trim.c", "lrat-check.c", "verify_found.py", "common.py"]
SHAS = {name: sha_file(HERE / name) for name in SCRIPTS}
EXE_SHA = sha_file(HERE / "drat-trim.exe")
assert SHAS["drat-trim.c"] == sha_file(ROOT / "research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c")
assert (HERE / "drat-trim.exe").stat().st_size == 184530
FIX = CTL.get("tracked_round27_on_disk_cnf_fixtures_diagnostic", {})

# ------------------------------------------------------------------ README.md
readme = []
w = readme.append
w("# Round32 a18 DRAT: all 16,807 normalized partial-spread a=18 tuples machine-checked UNSAT")
w("")
w("Scratch worker record for task-153 (root curates the tracked durable record and cleans proof bodies). "
  "All artifacts of this round live only under gitignored `scratch/drat-a18-round32`; no tracked file was edited and no commit was made.")
w("")
w("## Final result")
w("")
w("| quantity | value |")
w("|---|---:|")
w("| tuples / indices | 16,807 (`0..16806`) |")
w("| `UNSAT_VERIFIED` ledger rows | **%s / 16,807** |" % n(S["tuples_verified"]))
w("| independent drat-trim `VERIFIED`, exit 0 | **%s / 16,807** |" % n(A["drat_status_counts"]["VERIFIED"]))
w("| SAT / proof failure / missing / bad attempts | **0 / 0 / 0 / 0** |")
w("| proof mode | **%s / 16,807 deletion-free additions-only** |" % n(A["proof_mode_counts"]["deletion_free"]))
w("| RAT core positive rows | **%s** (sum RAT lemmas in core %s) |" % (n(A["rat_core_positive_rows"]), n(A["drat_rat_core"]["int_sum"])))
w("| solve sum | %s s (mean %s s, median %s s, max %s s idx%d) |" % (f(A["solve_s"]["sum"]), f(A["solve_s"]["mean"]), f(A["solve_s"]["median"]), f(A["solve_s"]["max"]), TOPS[0]))
w("| conflicts sum | %s (mean %s, max %s idx%d) |" % (n(A["conflicts"]["int_sum"]), f(A["conflicts"]["mean"], 1), n(TOPC[1]), TOPC[0]))
w("| additions-only raw proof bytes | %s (%s) |" % (n(A["proof_raw_bytes"]["int_sum"]), mib(A["proof_raw_bytes"]["int_sum"])))
w("| xz-6 compressed proof bytes | %s (%s) |" % (n(A["proof_xz_bytes"]["int_sum"]), mib(A["proof_xz_bytes"]["int_sum"])))
w("| drat-trim time sum | %s s (mean %s s, median %s s, max %s s idx%d) |" % (f(A["drat_time_s"]["sum"]), f(A["drat_time_s"]["mean"]), f(A["drat_time_s"]["median"]), f(TOPL[1]), TOPL[0]))
w("| all-artifact integrity rehash | checked %s, bad **%d** |" % (n(AI["checked"]), AI["bad_count"]))
w("| deterministic fresh drat-trim sample | %d / %d VERIFIED, bad %d, %s s |" % (REV["reverified_ok"], REV["selected"], len(REV["bad"]), f(REV["elapsed_s"])))
w("| postaudit | %s/16,807 rows metadata-valid; %d/%d pre-run CNF snapshots equal worker CNFs |" % (n(POST["rows_checked"]), POST["preflight_cnf_snapshot_rows"], POST["preflight_cnf_snapshot_rows"]))
w("")
w("Final aggregate/integrity: `full/results_summary_all.json`. Sorted ledger: `full/results_sorted.tsv` SHA256 `%s`. "
  "Completion-order ledger `full/results.tsv` has the same 16,807 rows (SHA256 `%s`)." % (S["results_sorted_sha256"], POST["results_raw_sha256"]))
w("")
w("## Encoding")
w("")
w("Generalized the corrected tracked round31 target19 encoder to target **a=18** (fixed tuple map and layout unchanged). "
  "Fixed tuple K=(1,13,19,a,b,c,d,e) is the same 16,807 crossers as rounds23-31. Let Skew0 be the 343 lines skew to line0 and C12 the m lines skew to line0 "
  "and every crosser (m=|C12| in {96,98,99,100,101,102,103,104,111,126}).")
w("")
w("- `x_l` over the 343 lines of Skew0 encodes P\\{line0}: **exact cardinality 17 = a-1 = target-1** (fresh PySAT mtotalizer, bound 17, aux %s, %s clauses, top %s)." % (n(STRUCT["x_card_aux"]), n(STRUCT["x_card_clauses"]), n(STRUCT["x_top"])))
w("- `y_l` over the m lines of C12 encodes N_extra: **exact cardinality 10 = a-8 = target-8** (fresh mtotalizer bound 10 per m; aux %s..%s, clauses %s..%s)." % (n(Y_AUX_MIN), n(Y_AUX_MAX), n(Y_CL_MIN), n(Y_CL_MAX)))
w("- Variable layout: `1..343` x; `344..%d` x-cardinality auxiliaries; `%d..%d+m` y in sorted C12 order; then y-cardinality auxiliaries; `nv = %d+m+y_aux(m) = %d..%d`." % (STRUCT["x_top"], STRUCT["x_top"] + 1, STRUCT["x_top"], STRUCT["x_top"], NV_MIN, NV_MAX))
w("- Constraints: **A** every point of Z0 (56 off-line0 points of the crossers) is on exactly one selected x-line; **B** exact x count 17; "
  "**C** at each of the 336 outside points AMO over its 7 x-lines, AMO over its y-lines, and mutual implications x_l -> OR y through p / y_m -> OR x through p "
  "(an outside point with no y candidate therefore yields unit not-x clauses); **D** not(x_l and y_l) for each l in C12; **E** exact y count 10, redundant by A-D and retained as propagation aid.")
w("- P={line0} union x and N=K union y then have **1+17=18** and **8+10=18** lines respectively. The general direct-selection correspondence (round22-31 reports; normalization WLOG for every partial-spread trade with a>=8, tracked round25 normalization audit) "
  "applies verbatim with target parameter 18. The equivalence is a mathematical argument plus this round's finite audits and SAT controls, not Lean-formalized.")
w("")
w("## Controls/audits (all OK)")
w("")
w("- `control_audit.log` / `control_audit.json`: **%d checks OK** (%s s). DIMACS-byte regressions, each on idx 0,1,100,7890,16806: target19 vs tracked round31 encoder; target23 and target24 vs tracked round27 encoder; target22 vs tracked round28 encoder; target20 vs corrected tracked round29 encoder. "
  "For target18 at all ten m values (representative tuples 16,8,3,1,4,56,0,60,632,9219): actual x block equals fresh `CardEnc.equals(bound=17)` mtotalizer, y block equals fresh `equals(bound=10)`; "
  "**x count 17 SAT, counts 16 and 18 UNSAT** (three selections each); **y count 10 SAT, counts 9 and 11 UNSAT**; joint cardinality blocks accept only (17,10) and reject (16,10),(18,10),(17,9),(17,11); base clauses A,C,D identical across targets18/19/20/22/23/24; cardinality blocks differ from target19, target20 and target23." % (CTL["checks"], f(CTL["elapsed_s"], 2)))
w("- Only the two tracked round27 on-disk CNFs (`a23_idx0_mtotalizer.cnf`, `a24_idx7890_mtotalizer.cnf`) are earlier pilot-layout files and differ from final optimized encoder output (%s); the byte references for target23/24 regressions are the tracked round27 `encode.py` outputs, which match exactly." % (
    "; ".join("%s: tracked %d bytes old pilot layout nclauses %d vs generated %d bytes nclauses %d" % (k, v["tracked_bytes"], v["tracked_pilot_layout_nclauses"], v["generated_bytes"], v["generated_nclauses"]) for k, v in sorted(FIX.items())) if FIX else "diagnostic recorded"))
w("- `control_verify.log`: target24 idx7890 positive control SAT (%s s, %s conflicts) decoded P/N24 accepted by tracked round28 `verify_found.py` (partial spread, disjoint, equal incidence, pairwise skew, histogram {0:208,1:192}); "
  "decoded JSON `control_a24_idx7890_decoded.json` and verify input retained. Tracked round25 a24 FOUND witness also accepted under forced x/y projection and equals the tracked P,N sets. "
  "No target18 forced-projection positive witness is claimed: none is known (and all 16,807 target18 instances are the UNSAT claim); the positive satisfiability control is target24." % (f(A24["wall_s"]), n(A24["stats"]["conflicts"])))
w("- `audit_tuples.log` / `audit_tuples.json`: geometry equals tracked round23/24/25 geom.txt; all 16,807 tuples checked (%s s). "
  "The tracked round23 ledger `progress_final.tsv` (SHA256 `%s`) is the same 16,807-tuple map used for a20: contiguous rows, found=0/capped=0/exactCalls=0 in every row, nodes sum %s, Dleaves sum %s, sources %s; encoder crossers mismatch **0** against round23 a20, round24 a21/a22 and round25 a23 ledgers. Tracked round25 `audit_report.json` regression_a20 matched 13/13 rows against round23." % (AUD["elapsed_s"], R["sha256"], n(R["nodes_sum"]), n(R["Dleaves_sum"]), R["source_counts"]))
w("- `preflight_round32.log` / `preflight_round32.json`: freshly computed target18 mtotalizer totals and recorded **76** deterministic pre-run CNF snapshots spanning the full index range and all ten m values "
  "(combined row-hash SHA256 `%s`)." % PF["preflight_cnf_snapshot"]["combined_sha256_of_ordered_row_hashes"])
w("- `postaudit_round32.log` / `postaudit_round32.json`: all 16,807 ledger rows have a18 additions-only proof paths, exact tuple crossers, the ten-value m distribution `%s`, expected nv distribution, "
  "`nv = %d+m+y_aux(m)`, `nclauses = base_clauses+%s+y_clauses(m)`, deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0, RAT core counts recorded; all 76 snapshot rows reproduce the worker's CNF SHA256/metadata exactly." % (json.dumps(M), STRUCT["x_top"], n(STRUCT["x_card_clauses"])))
w("- `summarize.log`: exhaustive distinct coverage, all statuses VERIFIED, every one of 16,807 stored `.xz` proofs re-read, xz SHA256 recomputed, decompressed raw SHA256/length recomputed, format ending in `0` with no deletion lines and exact addition-line count checked: **checked %s, bad %d**, no unexpected files." % (n(AI["checked"]), AI["bad_count"]))
w("- `reverify_sample.log` / `full/reverify_sample.json`: deterministic %d-tuple sample (every 100th index plus pilot/control-adjacent and top10 xz/solve/conflicts/drat-time indices) regenerated CNF from `encode.py`, required equality with worker `cnf_sha256`, verified xz/raw hashes, and ran a fresh drat-trim: **%d/%d VERIFIED, bad 0**, %s s." % (REV["selected"], REV["reverified_ok"], REV["selected"], f(REV["elapsed_s"])))
w("")
w("## Full-run provenance and timing")
w("")
w("One uninterrupted detached run: PID %s started **%s JST** and ended **%s JST** "
  "(summary `%s`), elapsed **%s s = %.2f min**, **%d workers**, fresh bounded `ProcessPoolExecutor` **%d**-tuple chunks "
  "(at most %d tasks per pool generation; %d generations for 16,807 tuples), throughput **%s rows/s**, "
  "stored xz %s / raw %s, **0 alerts, 0 incomplete-chunk/retry lines** (`full/run_full.log`, run summary file)." % (
      PID, start_dt.strftime("%Y-%m-%d %H:%M:%S"), end_dt.strftime("%Y-%m-%d %H:%M:%S"), RUN_PATH.name, f(elapsed, 2), elapsed / 60.0,
      workers, chunk_size, chunk_size // workers, (16807 + chunk_size - 1) // chunk_size, f(RUN_RATE, 2), mib(RUN["stored_xz_bytes_this_run"]), mib(RUN["raw_bytes_this_run"])))
w("")
w("Before the full run, `full/run_pilot_idx0.log` records a separate single-worker pilot on idx0 (raw %s B, xz %s B, UNSAT_VERIFIED). The full run then rewrote `full/results.tsv` and atomically replaced the idx0 proof; only the full run's 16,807 rows are summarized/counted. "
  "No proof was counted unless CaDiCaL returned UNSAT and drat-trim returned exit0 + `s VERIFIED`." % (n(PILOT["raw_bytes_this_run"]), n(PILOT["stored_xz_bytes_this_run"])))
w("")
w("**Hardest tuple by solve time.** idx%d (m=%d): solve %s s, conflicts %s, drat-trim %s s, xz %s B (%.2f%% of stored xz bytes; %.1f s of the %.1f s solve total). See REPORT for top lists." % (
    TOPS[0], HARD_M, f(TOPS[1]), n(HARD_CONF), f(HARD_DRAT), n(HARD_XZ), 100.0 * HARD_XZ / A["proof_xz_bytes"]["int_sum"], TOPS[1], A["solve_s"]["sum"]))
w("")
w("## Proof checker provenance")
w("")
w("`drat-trim.c` is a copy of the tracked round31 source (SHA256 `%s`), equal to tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c`; upstream drat-trim commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`. "
  "Compiled locally with GCC 15.2.0: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary SHA256 `%s` (184,530 B). "
  "Smoke-tested on the tracked round27 pilot CNF+additions-only proof: exit0, `s VERIFIED` (`drat_trim_round27_pilot.log`). All claims use this binary on every target18 proof." % (SHAS["drat-trim.c"], EXE_SHA))
w("")
w("## Scope and residual trust")
w("")
w("This is machine-checked DRAT for all 16,807 exact target18 CNFs: each fixed-tuple encoding is UNSAT, and under the direct-selection correspondence no normalized partial-spread trade of size a=18 exists. "
  "It is conditional on the prior tracked round22-25 normalization/sound-mix computation (WLOG for partial-spread trades with a>=8) producing exactly these 16,807 tuples, the mathematical soundness/completeness of the direct encoding plus this round's finite audits and a24 controls, "
  "and trusting PySAT's mtotalizer, CaDiCaL 1.9.5, PySAT proof conversion, xz/lzma, drat-trim and OS hashing. It is not a Lean/Coq formalization and does not reprove round23's backtracking certificate nor the already tracked a19/a20/a21/a22/a23 DRAT results, nonpartial/asymmetric trades, or any general-trade lower bound; in particular it adds machine-checked DRAT coverage for a=18, it does not improve the conditional minimum trade size beyond the existing a24 example. Proof bodies are reproducible from the scripts but retained only in scratch pending root curation/cleanup.")
w("")
w("## Scratch file map")
w("")
w("- Encoder/runners: `encode.py`, `run_all.py`, `summarize.py`, `reverify_sample.py`, `preflight_round32.py`, `postaudit_round32.py`, `render_reports_round32.py`; controls/audits: `control_audit.py`, `audit_tuples.py`, `verify_found.py`, `common.py`; checker: `drat-trim.c`, `drat-trim.exe` (compiled from tracked source).")
w("- Results: `full/results.tsv` (completion order), `full/results_sorted.tsv` (idx order), `full/results_summary_all.json`, `full/reverify_sample.json`, `full/run_full.log`, `full/run_summary_*.json`, `full/proofs/a18_idx00000..16806.additions.drat.xz` (16,807 files).")
w("- Logs/reports: `control_audit.log/json`, `control_verify.log`, `control_a24_idx7890_decoded.json`, `control_a24_idx7890_verify_input.json`, `audit_tuples.log/json`, `preflight_round32.log/json`, `postaudit_round32.log/json`, `summarize.log`, `reverify_sample.log`, `drat_trim_round27_pilot.log`, `drat_compile.log`, `README.md`, `REPORT.md`.")
w("- SHA256 at report render time: " + ", ".join("`%s` `%s`" % (name, SHAS[name]) for name in SCRIPTS[:9]) + ".")
w("")
readme_text = "\n".join(readme) + "\n"
(HERE / "README.md").write_text(readme_text, newline="\n")

# ------------------------------------------------------------------ REPORT.md
rep = []
w = rep.append
w("# Round32 report: machine-checked DRAT for all 16,807 target18 partial-spread tuple encodings")
w("")
w("## 1. Result")
w("")
w("For **all 16,807** normalized crosser tuples `idx=0..16806` (same tuple ordering as tracked rounds23-31), the fixed-tuple direct CNF for target **a=18** "
  "with exact x-cardinality bound **a-1=17** over the 343 lines skew to line0 and exact y-cardinality bound **a-8=10** over the tuple's m C12 lines was solved **UNSAT** by PySAT CaDiCaL 1.9.5 with proof logging. "
  "Each trace was reduced to its additions-only (deletion-free) DRAT trace, xz-compressed at preset 6 and retained under `full/proofs/`. "
  "A locally compiled drat-trim from tracked source checked every retained proof against the exact DIMACS CNF CaDiCaL saw: **16,807/16,807 `s VERIFIED`, exit 0, %d RAT lemmas in any core, 0 failures, 0 missing, 0 SAT**." % A["drat_rat_core"]["int_sum"])
w("")
w("| metric | total | mean | median | min | max |")
w("|---|---:|---:|---:|---:|---:|")
for label, key, nd in (("solve seconds", "solve_s", 4), ("drat-trim seconds", "drat_time_s", 4),
                       ("conflicts", "conflicts", 1), ("decisions", "decisions", 1),
                       ("propagations", "propagations", 1), ("restarts", "restarts", 1),
                       ("proof total lines", "proof_total_lines", 1), ("proof addition lines", "proof_add_lines", 1),
                       ("proof deletion lines", "proof_del_lines", 1),
                       ("raw proof bytes", "proof_raw_bytes", 1), ("xz proof bytes", "proof_xz_bytes", 1),
                       ("drat core clauses", "drat_core_clauses", 1), ("drat core lemmas", "drat_core_lemmas", 1),
                       ("drat lemmas", "drat_lemmas", 1), ("drat resolution steps", "drat_res_steps", 1),
                       ("drat RAT lemmas in core", "drat_rat_core", 1), ("drat redundant literals", "drat_redundant_lits", 1),
                       ("worker wall seconds", "worker_wall_s", 4)):
    st = A[key]
    w("| %s | %s | %s | %s | %s | %s |" % (label, f(st["sum"], nd) if key in ("solve_s", "drat_time_s", "worker_wall_s") else n(st["sum"]),
      f(st["mean"], nd), f(st["median"], nd), f(st["min"], nd), f(st["max"], nd)))
w("")
w("Proof line counts include CaDiCaL's deletion lines (recorded from the raw solver trace); the stored/checked proof is the deletion-free subsequence of addition lines. "
  "The certificates are the 16,807 xz files totalling **%s bytes (%s)** raw %s bytes (%s)." % (n(A["proof_xz_bytes"]["int_sum"]), mib(A["proof_xz_bytes"]["int_sum"]), n(A["proof_raw_bytes"]["int_sum"]), mib(A["proof_raw_bytes"]["int_sum"])))
w("")
w("### Hardest tuples")
w("")
w("| rank | top xz bytes (idx, xz, conflicts, solve_s) | top solve_s (idx, solve, conflicts, xz) |")
w("|---:|---|---|")
for r in range(5):
    a = A["top_xz"][r]; b = A["top_solve_s"][r]
    w("| %d | idx%d: %s B, %s conflicts, %s s | idx%d: %s s, %s conflicts, %s B |" % (r + 1, a[0], n(a[1]), n(a[2]), f(a[3]), b[0], f(b[1]), n(b[2]), n(b[3])))
w("")
if TOPX[0] == TOPS[0]:
    w("The solve-hardest tuple idx%d (m=%d) is also the largest-xz tuple: it accounts for %.2f%% of stored xz bytes and %.1f s of the %.1f s solve total. Excluding it, the next largest solve is %s s (idx%d) and the next largest xz is %s B (idx%d)." % (
        TOPS[0], HARD_M, 100.0 * HARD_XZ / A["proof_xz_bytes"]["int_sum"], TOPS[1], A["solve_s"]["sum"],
        f(A["top_solve_s"][1][1]), A["top_solve_s"][1][0], n(A["top_xz"][1][1]), A["top_xz"][1][0]))
else:
    w("The solve-hardest tuple idx%d (m=%d) accounts for %.2f%% of stored xz bytes and %.1f s of the %.1f s solve total. Excluding it, the next largest solve is %s s (idx%d); the largest xz is %s B at idx%d." % (
        TOPS[0], HARD_M, 100.0 * HARD_XZ / A["proof_xz_bytes"]["int_sum"], TOPS[1], A["solve_s"]["sum"],
        f(A["top_solve_s"][1][1]), A["top_solve_s"][1][0], n(TOPX[1]), TOPX[0]))
w("")
w("### Distributions")
w("")
w("- m=|C12| -> tuples: `%s`" % json.dumps(M))
w("- nv -> tuples: `%s`" % json.dumps(A["nv_distribution"]))
w("- proof_mode: `%s`; drat_status: `%s`; drat_exit: `%s`; status: `%s`" % (A["proof_mode_counts"], A["drat_status_counts"], A["drat_exit_counts"], S["status_counts"]))
w("- RAT core positive rows: %d; sum drat_rat_core = %d%s" % (A["rat_core_positive_rows"], A["drat_rat_core"]["int_sum"], " (every verified proof core is RUP-only)" if RAT0 else " (RAT lemmas are permitted by DRAT; all proofs independently VERIFIED)"))
w("")
w("## 2. Target18 encoding and why it corresponds to a=18 trades")
w("")
w("The geometry is W(3,7) with 400 points and 400 lines of 8 points, imported from tracked `w37-quotient-exact-20261207/quotient.py` exactly as in rounds23-31. "
  "A fixed tuple K=(1,13,19,a,b,c,d,e) selects the 8 N-lines crossing line0: lines1,13,19 cut line0 at points0,1,2; the remaining five independently pick one of seven lines through each of points3..7 "
  "(lines 22..28,29..35,36..42,43..49,50..56), giving 7^5=16,807 pairwise-skew crossers. Z0 is the 56 points on K off line0. Skew0 is the 343 lines skew to line0. "
  "C12 is the set of Skew0 lines skew to all eight crossers; its size m depends only on the tuple and takes the ten values in the distribution above.")
w("")
w("Boolean variables: `x_l` for l in Skew0 (line l belongs to P besides line0) and `y_l` for l in C12 (line l belongs to N extra). Auxiliary variables come only from PySAT's mtotalizer cardinality encodings and are ignored when decoding.")
w("")
w("Clauses of `encode.build_instance(18, idx)`:")
w("")
w("| id | constraint | role |")
w("|---|---|---|")
w("| A | for each p in Z0: at least one and at most one `x_l` among the 7 positive candidates through p | exact-one cover of Z0 |")
w("| B | fresh `CardEnc.equals(x_1..x_343, bound=17, top_id=343, mtotalizer)` | exact x count a-1=17 |")
w("| C | for each p outside line0 union Z0 (336 points): AMO over the 7 x-lines through p; AMO over the y-lines through p; `x_l -> OR_{y through p} y` for each x-line; `y -> OR_{x through p} x` for each y-line | equal incidence away from Z0; empty y-pencil gives unit not-x_l |")
w("| D | `not x_l or not y_l` for each l in C12 | P and N disjoint |")
w("| E | fresh `CardEnc.equals(y_l : l in C12, bound=10, top_id=%d+m, mtotalizer)` | exact y count a-8=10 (redundant consequence of A-D, kept as propagation aid) |" % STRUCT["x_top"])
w("")
w("With P={line0} union {l in Skew0 : x_l} and N=K union {l in C12 : y_l}, B and E give |P|=1+17=18 and |N|=8+10=18.")
w("")
w("**Forward (trade -> assignment).** In a normalized partial-spread trade (line0 in P, |P|=|N|=18, pairwise skew within each side, equal point incidence, N crossing line0 exactly in K), every other P line is skew to line0 and hence in Skew0. Put x_l=1 iff l is in P besides line0, and y_l=1 iff l is in N and l is not a crosser. Each point of Z0 lies on its unique crosser in N, so equal incidence gives exactly one selected x-line through it (A); |P|-1=17 gives B. Any other N line is skew to all K and to line0, hence lies in C12, and |N|-8=10 gives E. At an outside point each side is on at most one of its lines, and equal incidence forces the two 0/1 counts to coincide, giving all implications and AMOs of C. Disjointness of P,N gives D. This direction is the general direct-selection correspondence for normalized partial-spread trades with a>=8 from the prior round reports.")
w("")
w("**Backward (assignment -> trade).** Any assignment satisfying A-D with E defines P,N of size18 by B,E. Within P, x-lines are skew to line0; two x-lines cannot meet at Z0 by the AMO in A, nor at an outside point by the AMO in C, so P is a partial spread. Within N, K is pairwise skew; y-lines lie in C12 and are skew to line0 and all K; two y-lines cannot meet outside by the AMO in C and cannot meet at Z0 or line0 because C12 avoids both, so N is a partial spread. The only possible common line of P and N is a line of C12 selected in both x and y, excluded by D; line0 is not in N and K is not in P. Incidence counts agree on line0 (one line from each side), on Z0 (one from A versus the unique crosser), and outside (C AMOs plus mutual implications force both counts to be 0 or both 1). E is even redundant: summing outside-point incidences gives 8|y|=8(a-1)-56=8(a-8)=80 (using A for the 56 Z0 incidences), but bound10 is retained explicitly as a propagation aid.")
w("")
w("For a=18 the numbers are 1+17=18 and 8+10=18 lines; this is the general direct-selection correspondence proved in prior round reports with parameter a, specialized to one fewer x-line and one fewer y-line than target19. The equivalence is a paper argument plus finite audits/controls on the actual target18 CNF, not a proof-assistant formalization.")
w("")
w("The normalization P0=line0 and N containing lines1,13,19 crossing line0 at points0,1,2 is the tracked round22-25 WLOG reduction. Tracked `w37-audit-backtrack-round25-20261227/normalization_check_result.json` records `checked_expected_orders: true` and concludes WLOG for every partial-spread trade with a>=8; a=18 meets this precondition. "
  "That normalization and the tracked round23 tuple-map computation are inputs to, not consequences of, this round's DRAT certificates.")
w("")
w("## 3. Controls, semantic tests and independent audits")
w("")
w("### 3.1 Exact-byte encoder regressions (`control_audit.py`)")
w("")
w("On idx 0,1,100,7890,16806, scratch `encode.py` generated DIMACS bytes identical to the tracked references: target19 equals tracked round31 `encode.py`; target23 and target24 equal tracked round27 `encode.py`; target22 equals tracked round28; target20 equals corrected tracked round29. "
  "Each of the 25 target/sample comparisons records identical clauses, identical metadata and equal CNF SHA256. The fenced target18 bounds were `x_bound=target-1=17`, `y_bound=target-8=10`, while the regression targets retain their prior values (19: 18/11, 20: 19/12, 22: 21/14, 23/24: 22/15).")
w("")
if FIX:
    w("Diagnostic on the only on-disk tracked reference CNFs: " + "; ".join("%s is %d bytes (SHA256 `%s`, old pilot layout with nclauses %d) while the final encoder emits %d bytes (SHA256 `%s`, nclauses %d), first differing byte %s; this tracked round27 file predates the optimized layout and is not a byte reference" % (
        k, v["tracked_bytes"], v["tracked_sha256"], v["tracked_pilot_layout_nclauses"], v["generated_bytes"], v["generated_sha256"], v["generated_nclauses"], v["first_differing_byte"]) for k, v in sorted(FIX.items())) + ". The target23/24 byte regressions against tracked round27 `encode.py` above are exact.")
    w("")
w("### 3.2 Target18 cardinality blocks and semantics across all ten m values")
w("")
w("Representative tuples: %s. " % ", ".join("m%d idx%d" % (m, {96: 16, 98: 8, 99: 3, 100: 1, 101: 4, 102: 56, 103: 0, 104: 60, 111: 632, 126: 9219}[m]) for m in sorted(YMAP, key=int)))
w("For each m the target18 CNF was rebuilt, its x block compared literally with a fresh `CardEnc.equals(bound=17)` mtotalizer on literals 1..343 and its y block with a fresh `CardEnc.equals(bound=10)` mtotalizer on that tuple's m sorted C12 variables. "
  "Solving the extracted x block under complete x assignments: every one of 3 selections of size 17 is SAT with model x-count 17; every one of 3 selections of size 16 and 3 of size 18 is UNSAT. "
  "On the extracted y block: 3 selections of size 10 are SAT with model count 10; 3 of size 9 and 3 of size 11 are UNSAT. "
  "On the joint x+y blocks, (17,10) in two selection patterns is SAT with exact model counts (17,10); (16,10),(18,10),(17,9),(17,11) in two patterns are UNSAT. "
  "Base clauses A,C,D are identical across targets18,19,20,22,23,24 for each tuple while target18 x/y blocks differ from target19, target20 and target23. Total **%d controls** (timing %s s)." % (CTL["checks"], f(CTL["elapsed_s"], 2)))
w("")
w("| m | idx | nv | clauses | base clauses | x aux (%s) / x clauses (%s) | y aux | y clauses | x17/y10 | x16,18 / y9,11 |" % (n(STRUCT["x_card_aux"]), n(STRUCT["x_card_clauses"])))
w("|---:|---:|---:|---:|---:|---|---:|---:|---|---|")
for s in CTL["m_samples"]:
    w("| %d | %d | %s | %s | %s | %d / %d | %d | %d | SAT | UNSAT |" % (s["m"], s["idx"], n(s["nv"]), n(s["nclauses"]), n(s["base_clauses"]), s["x_aux"], s["x_clauses"], s["y_aux"], s["y_clauses"]))
w("")
w("| m | idx | crossers | target18 nv | nclauses | base clauses | base identical targets18/19/20/22/23/24 |")
w("|---:|---:|---|---:|---:|---:|---|")
for s in CTL["m_samples"]:
    w("| %d | %d | %s | %d | %s | %s | yes |" % (s["m"], s["idx"], s["crossers"], s["nv"], n(s["nclauses"]), n(s["base_clauses"])))
w("")
w("### 3.3 a24 positive control and forced projection")
w("")
w("Target24 idx7890 (m=101, nv%d, %d clauses) solved SAT with %s conflicts, %s decisions, %s propagations, %s restarts (%s s). "
  "Decoded P24 = `%s`; N24 = `%s`. The tracked round28 `verify_found.py` accepted the decoded certificate (partial spread, disjoint sides, equal point incidence histogram {0:208,1:192}, pairwise skew within both sides, normalization crossers). "
  "The tracked round25 FOUND witness JSON was also accepted by target24 under forced x/y assumptions and decoded to exactly the tracked P,N sets." % (
      A24["nv"], A24["nclauses"], n(A24["stats"]["conflicts"]), n(A24["stats"]["decisions"]), n(A24["stats"]["propagations"]), n(A24["stats"]["restarts"]), f(A24["wall_s"]),
      ", ".join(map(str, A24["P"])), ", ".join(map(str, A24["N"]))))
w("")
w("No target18 forced-projection positive test was performed because no a18 SAT witness is known or expected: the full-run claim is that all 16,807 target18 instances are UNSAT. "
  "The satisfiability direction of the generalized encoder is exercised by target24 (both a fresh SAT model and a forced known witness). Explicitly recorded in `control_audit.json` as `target18_forced_projection.available = false`.")
w("")
w("### 3.4 Tuple/geometry audit (`audit_tuples.py`, all 16,807 tuples)")
w("")
w("- Geometry equals tracked round23/24/25 `geom.txt` in line order.")
w("- Tracked round23 tuple-map ledger `research/experiments/w37-partial-exhaustive-round23-20261227/progress_final.tsv` SHA256 `%s`: 16,807 idx-sorted contiguous rows; found=0, capped=0, exactCalls=0 every row; nodes sum %s and Dleaves sum %s equal its tracked results_summary; sources %s." % (R["sha256"], n(R["nodes_sum"]), n(R["Dleaves_sum"]), json.dumps(R["source_counts"])))
w("- `crossers_for_idx(idx)` mismatches **0** against round23 a20 progress_final, round24 a21 progress_final, round24 a22 progress_a22_final and round25 a23 progress_final. Tracked round25 audit_report regression_a20 (13 rows against round23) has ok and mismatches=[].")
w("- Per tuple: crossers pairwise skew; line0 intersection points exactly0..7 with1,13,19 at0,1,2; |Z0|=56; C12 equals Skew0 minus lines meeting Z0 and equals lines skew to all crossers; C12 avoids Z0/line0; every Z0 point has exactly7 positive x-candidates; every outside point has exactly7 x-candidates; total y incidences 8m. m distribution `%s`." % json.dumps(M))
w("- Positive-candidate r distribution `%s`; outside points with zero y candidates: %s point-tuple incidences in %s tuples (these yield the unit not-x clauses of C)." % (json.dumps(AUD["r_distribution"]), n(AUD["outside_points_with_zero_y_incidences"]), n(AUD["tuples_with_zero_y_point"])))
w("")
w("### 3.5 Preflight (`preflight_round32.py`)")
w("")
w("Fresh PySAT mtotalizer reference totals: x bound17 on 343 lits `top_id=343`: aux%s, clauses%s, xtop%s. For each m, y bound10 on m lits `top_id=%s+m`:" % (STRUCT["x_card_aux"], n(STRUCT["x_card_clauses"]), STRUCT["x_top"], STRUCT["x_top"]))
w("")
w("| m | y literals range | base_nv | y aux | y clauses | nv |")
w("|---:|---|---:|---:|---:|---:|")
for ms in sorted(YMAP, key=int):
    y = YMAP[ms]
    w("| %s | %d..%d | %d | %d | %d | %d |" % (ms, y["ystart"], y["base_nv"], y["base_nv"], y["aux"], y["clauses"], y["top"]))
w("")
w("A deterministic **76-row** CNF snapshot (indices 0,263,526,...,16569 plus special1,2,3,4,8,16,56,60,100,632,7890,9219,16806) recorded exact DIMACS SHA256 and metadata before the run; combined ordered-row-hash SHA256 `%s`." % PF["preflight_cnf_snapshot"]["combined_sha256_of_ordered_row_hashes"])
w("")
w("## 4. Full-run execution and provenance")
w("")
w("Runner `run_all.py` (generalized from corrected tracked round31): each worker builds `encode.build_instance(18, idx)`, calls `Cadical195(bootstrap_with=clauses, with_proof=True)`, requires `False` (UNSAT), extracts deletion-free addition lines ending in `0`, writes DIMACS and proof to a per-process temp dir, runs `drat-trim.exe`, and only then xz-compresses and atomically stores the proof and emits a row. SAT writes `ALERT_SAT_idx*.json`, unknown `UNKNOWN_UNEXPECTED`, rejected proof `ALERT_PROOF_FAIL_idx*.json` + REJECTED artifacts, exception `ALERT_EXCEPTION_idx*.json`; none occurred.")
w("")
w("- Detached full run PID **%s**, launched %s JST; finished %s JST. One `ProcessPoolExecutor(max_workers=%d)` is created fresh for each consecutive chunk of at most %d tuples (average <=%d tasks per worker lifetime), so Windows process handle/temp accumulation cannot span chunks. Summary `full/run_summary_%s.json`: `%s`." % (
    PID, start_dt.strftime("%Y-%m-%d %H:%M:%S"), end_dt.strftime("%Y-%m-%d %H:%M:%S"), workers, chunk_size, chunk_size // workers, nm.group(1), json.dumps({k: v for k, v in RUN.items() if k not in ("bad_rows",)})))
w("- Run log `full/run_full.log`: start line + %d progress lines + final END line; stderr `full/run_full.err.log` 0 bytes; no CHUNK/RETRY/ALERT/EXCEPTION lines; final ledger 16,807 contiguous distinct indices 0..16806 with all UNSAT_VERIFIED and drat VERIFIED exit0." % progress_lines)
w("- Timing includes short single-core control/preflight/audit work overlapped early while the 12 proof workers ran; solve_s/drat_time_s/worker_wall_s are per-row wall durations recorded by workers. Total wall elapsed %s s, mean throughput %s rows/s, aggregate sum of solve_s %s s and drat trims %s s across parallel workers." % (f(elapsed, 2), f(RUN_RATE, 2), f(A["solve_s"]["sum"], 2), f(A["drat_time_s"]["sum"], 2)))
w("- The separate single-worker idx0 pilot (`full/run_pilot_idx0.log`, raw %s B, xz %s B, UNSAT_VERIFIED drat VERIFIED exit0) preceded and is superseded by the full run; `full/results.tsv` was reopened fresh and the idx0 proof replaced. No row/proof from a prior task was reused or counted." % (n(PILOT["raw_bytes_this_run"]), n(PILOT["stored_xz_bytes_this_run"])))
w("")
w("## 5. Post-run integrity")
w("")
w("1. **summarize.py**: validates 16,807 rows, statuses, drat statuses/exits, modes; sorts ledger; recomputes for every row xz file size and SHA256, lzma-decompresses, checks raw byte length and SHA256, ascii ending in `0`, no `d ` line, equal addition-line count, exact proof path; compares proof-file directory to expected set. Result: **checked %s, bad %d**, xz total %s B, raw total %s B, proof files %d, unexpected %s. `results_sorted.tsv` SHA256 `%s`. Summary `full/results_summary_all.json`." % (n(AI["checked"]), AI["bad_count"], n(AI["total_xz_bytes"]), n(AI["total_raw_bytes"]), AI["proof_files_count"], AI["unexpected_files"], S["results_sorted_sha256"]))
w("2. **reverify_sample.py**: selects %d indices = every 100th index over the full range plus 0,1,7855,7873,7874,7886,7890,16806 and top10 xz/solve/conflicts/drat-time indices. For each it regenerates the target18 CNF from `encode.py`, checks SHA256 equals worker `cnf_sha256`, checks stored xz SHA256, decompresses and checks raw SHA256 and terminating `0`, then runs a fresh drat-trim process on the regenerated CNF+proof. Result: **%d/%d VERIFIED, bad %d, %s s**; details `full/reverify_sample.json`." % (REV["selected"], REV["reverified_ok"], REV["selected"], len(REV["bad"]), f(REV["elapsed_s"], 2)))
w("3. **postaudit_round32.py**: every row's crossers match tuple map; m distribution exact; nv/base_nv/card-clause contribution constant per m with fresh mtotalizer expectations; all proof paths `full/proofs/a18_idx%%05d.additions.drat.xz`, all deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0, RAT core counts recorded nonnegative, raw>0, xz<=raw, add lines>0; all 76 preflight snapshot rows reproduce worker `cnf_sha256,nv,base_nv,nclauses,base_clauses,c12_count,crossers`; raw/sorted ledgers identical row-for-row; summary cross-checked. Result: **%d rows OK, snapshot %d/%d, errors %d, bad patterns %d**, %s s." % (POST["rows_checked"], POST["preflight_cnf_snapshot_rows"], POST["preflight_cnf_snapshot_rows"], len(POST["errors"]), len(POST["pattern_mismatches"]), f(POST["elapsed_s"], 2)))
w("4. **RAT core**: sum of `drat_rat_core` = %d; positive rows %d.%s" % (A["drat_rat_core"]["int_sum"], A["rat_core_positive_rows"], " Every verified core is RUP-only." if RAT0 else " RAT lemmas are allowed by DRAT and every proof was independently verified."))
w("")
w("## 6. drat-trim provenance and smoke")
w("")
w("- Source copied from tracked round31 `drat-trim.c`, SHA256 `%s`, equal to tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c` (upstream commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`)." % SHAS["drat-trim.c"])
w("- Compiled with `gcc (Rev8, Built by MSYS2 project) 15.2.0`: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary 184,530 B SHA256 `%s`. Its hash may differ from earlier scratch builds (same source hash and flags) because builds are path/toolchain-dependent; correctness is evidenced by the checker's `s VERIFIED` outputs on the tracked round27 pilot smoke and all 16,807 target18 proofs plus the fresh sample." % EXE_SHA)
w("- Pilot smoke `drat_trim_round27_pilot.log`: tracked round27 `a23_idx0_mtotalizer.cnf` + `a23_idx0_additions_only.drat`, `s VERIFIED`, exit0. That tracked CNF is target23-shaped, not target18; it only smoke-tests the compiled checker. The target18 idx0 pilot is separately recorded in `full/run_pilot_idx0.log`.")
w("")
w("## 7. Trusted base and scope")
w("")
w("What is certified: for each of the 16,807 tuples, the exact target18 CNF listed by `encode.py` is UNSAT by a CaDiCaL proof checked independently by drat-trim. What bridges to mathematics: (i) tracked round22-25 WLOG normalization for partial-spread trades with a>=8 and the tracked round23 exhaustive tuple-map/sound-mix certificate; (ii) the direct-selection correspondence between target18 models and normalized partial-spread trades of size18; (iii) correctness of the tuple map/geometry (audited all16,807); (iv) PySAT mtotalizer semantics (fresh-block checks and SAT/UNSAT boundary tests across all m), CaDiCaL, proof conversion, xz integrity and drat-trim. Items (i),(ii),(iv) are trusted/paper-level, not machine-formalized. "
  "Consequently no normalized partial-spread trade with a=18 exists, conditional on this base. This round extends machine-checked DRAT coverage to a=18 (alongside the already tracked a19, a20, a21, a22 and a23 DRAT results); it does not change the existing conditional minimum trade size (a24 example), does not address nonpartial/asymmetric trades, and does not reprove fixed-Y0/new-2cover questions. Proof bodies are retained only in scratch until root curation/cleanup; compact ledgers/hashes/scripts/reports are the durable artifacts.")
w("")
w("## 8. Scratch artifacts and SHA256")
w("")
for name in SCRIPTS:
    w("- `%s`: `%s`" % (name, SHAS[name]))
w("- `drat-trim.exe` (compiled): `%s`" % EXE_SHA)
w("- `full/results_sorted.tsv`: `%s`" % sha_file(FULL / "results_sorted.tsv"))
w("- `full/results.tsv`: `%s`" % sha_file(FULL / "results.tsv"))
w("- `full/results_summary_all.json`: `%s`" % sha_file(FULL / "results_summary_all.json"))
w("- `full/reverify_sample.json`: `%s`" % sha_file(FULL / "reverify_sample.json"))
w("- `full/run_full.log`: `%s`; `%s`: `%s`" % (sha_file(FULL / "run_full.log"), RUN_PATH.name, sha_file(RUN_PATH)))
w("- `postaudit_round32.json`: `%s`; `control_audit.json`: `%s`; `audit_tuples.json`: `%s`; `preflight_round32.json`: `%s`" % (sha_file(HERE / "postaudit_round32.json"), sha_file(HERE / "control_audit.json"), sha_file(HERE / "audit_tuples.json"), sha_file(HERE / "preflight_round32.json")))
w("")
(HERE / "REPORT.md").write_text("\n".join(rep) + "\n", newline="\n")
print("RENDERED README.md (%d bytes) REPORT.md (%d bytes)" % ((HERE / "README.md").stat().st_size, (HERE / "REPORT.md").stat().st_size))
print("README lines", len(readme), "REPORT lines", len(rep))
