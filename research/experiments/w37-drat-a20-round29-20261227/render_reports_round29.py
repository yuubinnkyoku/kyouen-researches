#!/usr/bin/env python3
"""Render scratch/drat-a20-round29/README.md and REPORT.md from audited results.

Reads the final summary, reverify, postaudit, control, tuple audit, preflight and
run summary/log. Writes only README.md and REPORT.md in this scratch directory.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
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
POST = J(HERE / "postaudit_round29.json")
CTL = J(HERE / "control_audit.json")
AUD = J(HERE / "audit_tuples.json")
PF = J(HERE / "preflight_round29.json")

run_summaries = []
for p in sorted(FULL.glob("run_summary_*.json")):
    d = J(p)
    if d.get("todo") == 16807:
        run_summaries.append((p, d))
assert len(run_summaries) == 1, [p.name for p, _ in run_summaries]
RUN_PATH, RUN = run_summaries[0]
LOG = (FULL / "run_full.log").read_text()
mlog = re.search(r"ROUND29 FULL RUN start=0 end=16807 todo=16807 workers=(\d+) chunk_size=(\d+) time=([0-9: -]+)", LOG)
assert mlog, "start line not found in run log"
workers, chunk_size = int(mlog.group(1)), int(mlog.group(2))
start_dt = dt.datetime.strptime(mlog.group(3), "%Y-%m-%d %H:%M:%S")
elapsed = float(RUN["elapsed_s"])
end_dt = start_dt + dt.timedelta(seconds=elapsed)
expected_end_tag = end_dt.strftime("%Y%m%d_%H%M%S")
# summary filename timestamp is local end time; allow a couple of seconds rounding.
nm = re.search(r"run_summary_(\d{8}_\d{6})\.json", RUN_PATH.name)
assert nm, RUN_PATH.name
assert abs((dt.datetime.strptime(nm.group(1), "%Y%m%d_%H%M%S") - end_dt).total_seconds()) <= 3, (
    nm.group(1), end_dt)
assert RUN["todo"] == RUN["verified_this_run"] == 16807 and RUN["bad_attempts"] == 0
assert RUN["still_missing_count"] == 0
progress_lines = LOG.count("PROGRESS done=")
incomplete_lines = [l for l in LOG.splitlines() if l.startswith("CHUNK ") or "ALERT" in l or "RETRY" in l or "EXCEPTION" in l]
assert not incomplete_lines, incomplete_lines[:5]
assert RUN["bad_rows_count"] == 0

# Assertions coupling the final reports to the audited evidence.
assert S["target_a"] == 20 and S["nn"] == 12 and S["tuples_verified"] == 16807
assert S["all_unsat_verified"] and S["failed_rows"] == 0
assert S["status_counts"] == {"UNSAT_VERIFIED": 16807}
assert A["drat_status_counts"] == {"VERIFIED": 16807} and A["drat_exit_counts"] == {"0": 16807}
assert A["proof_mode_counts"] == {"deletion_free": 16807}
assert A["rat_core_positive_rows"] == 0 and A["drat_rat_core"]["int_sum"] == 0
assert AI["checked"] == 16807 and AI["bad_count"] == 0 and AI["all_xz_and_raw_sha_match"]
assert AI["proof_files_count"] == 16807 and AI["unexpected_files"] == []
assert AI["total_xz_bytes"] == A["proof_xz_bytes"]["int_sum"] == RUN["stored_xz_bytes_this_run"]
assert AI["total_raw_bytes"] == A["proof_raw_bytes"]["int_sum"] == RUN["raw_bytes_this_run"]
assert REV["bad"] == [] and REV["reverified_ok"] == REV["selected"]
assert POST["ok"] and POST["rows_checked"] == 16807 and POST["preflight_cnf_snapshot_all_match_worker"]
assert POST["summary_check"]["checked"] and POST["summary_check"]["artifact_integrity_checked"] == 16807
assert POST["results_sha256"] == S["results_sorted_sha256"]
assert CTL["ok"] and CTL["elapsed_s"] is not None
assert AUD["tuples"] == 16807 and AUD["round23_a20_authoritative_progress_final"]["crossers_mismatches"] == 0
assert PF["preflight_cnf_snapshot"]["count"] == 76
assert RUN_PATH.read_bytes() == (FULL / RUN_PATH.name).read_bytes()

R = AUD["round23_a20_authoritative_progress_final"]
M = AUD["C12_count_distribution"]
TOPL = A["top_drat_time_s"][0]
TOPS = A["top_solve_s"][0]
TOPC = A["top_conflicts"][0]
TOPX = A["top_xz"][0]
RUN_RATE = 16807 / elapsed
A24 = [c for c in CTL["controls"] if c["kind"] == "a24_positive_sat"]
assert len(A24) == 1
A24 = A24[0]
assert TOPS[0] == TOPC[0] == TOPL[0] == TOPX[0] == 9219, (TOPS[0], TOPC[0], TOPL[0], TOPX[0])
SCRIPTS = ["encode.py", "run_all.py", "summarize.py", "reverify_sample.py", "postaudit_round29.py",
           "preflight_round29.py", "control_audit.py", "audit_tuples.py", "render_reports_round29.py",
           "drat-trim.c", "lrat-check.c", "verify_found.py", "common.py"]
SHAS = {name: sha_file(HERE / name) for name in SCRIPTS}
EXE_SHA = sha_file(HERE / "drat-trim.exe")

# ------------------------------------------------------------------ README.md
readme = []
w = readme.append
w("# Round29 a20 DRAT: all 16,807 normalized partial-spread a=20 tuples machine-checked UNSAT")
w("")
w("Scratch worker record for task-134 (root curates the tracked durable record and cleans proof bodies). "
  "All artifacts of this round live only under gitignored `scratch/drat-a20-round29`; no tracked file was edited and no commit was made.")
w("")
w("## Final result")
w("")
w("| quantity | value |")
w("|---|---:|")
w(f"| tuples / indices | 16,807 (`0..16806`) |")
w(f"| `UNSAT_VERIFIED` ledger rows | **{n(S['tuples_verified'])} / 16,807** |")
w(f"| independent drat-trim `VERIFIED`, exit 0 | **{n(A['drat_status_counts']['VERIFIED'])} / 16,807** |")
w("| SAT / proof failure / missing / bad attempts | **0 / 0 / 0 / 0** |")
w(f"| proof mode | **{n(A['proof_mode_counts']['deletion_free'])} / 16,807 deletion-free additions-only** |")
w(f"| RAT core positive rows | **{n(A['rat_core_positive_rows'])}** (sum RAT lemmas in core {n(A['drat_rat_core']['int_sum'])}) |")
w(f"| solve sum | {f(A['solve_s']['sum'])} s (mean {f(A['solve_s']['mean'])} s, median {f(A['solve_s']['median'])} s, max {f(A['solve_s']['max'])} s idx{TOPS[0]}) |")
w(f"| conflicts sum | {n(A['conflicts']['int_sum'])} (mean {f(A['conflicts']['mean'],1)}, max {n(TOPC[1])} idx{TOPC[0]}) |")
w(f"| additions-only raw proof bytes | {n(A['proof_raw_bytes']['int_sum'])} ({mib(A['proof_raw_bytes']['int_sum'])}) |")
w(f"| xz-6 compressed proof bytes | {n(A['proof_xz_bytes']['int_sum'])} ({mib(A['proof_xz_bytes']['int_sum'])}) |")
w(f"| drat-trim time sum | {f(A['drat_time_s']['sum'])} s (mean {f(A['drat_time_s']['mean'])} s, median {f(A['drat_time_s']['median'])} s, max {f(TOPL[1])} s idx{TOPL[0]}) |")
w(f"| all-artifact integrity rehash | checked {n(AI['checked'])}, bad **{AI['bad_count']}** |")
w(f"| deterministic fresh drat-trim sample | {REV['reverified_ok']} / {REV['selected']} VERIFIED, bad {len(REV['bad'])}, {f(REV['elapsed_s'])} s |")
w(f"| postaudit | {POST['rows_checked']:,}/16,807 rows metadata-valid; {POST['preflight_cnf_snapshot_rows']}/{POST['preflight_cnf_snapshot_rows']} pre-run CNF snapshots equal worker CNFs |")
w("")
w(f"Final aggregate/integrity: `full/results_summary_all.json`. Sorted ledger: `full/results_sorted.tsv` SHA256 `{S['results_sorted_sha256']}`. "
  f"Completion-order ledger `full/results.tsv` has the same 16,807 rows (SHA256 `{POST['results_raw_sha256']}`).")
w("")
w("## Encoding")
w("")
w("Generalized the tracked round28 target22 encoder to target **a=20**. Fixed tuple K=(1,13,19,a,b,c,d,e) "
  "(the same 16,807 crossers as rounds23-28). Let Skew0 be the 343 lines skew to line0 and C12 the m lines skew to line0 "
  "and every crosser (m=|C12| in {96,98,99,100,101,102,103,104,111,126}).")
w("")
w("- `x_l` over the 343 lines of Skew0 encodes P\\{line0}: **exact cardinality 19 = a−1** (fresh PySAT mtotalizer, bound 19, aux 3,692, 20,722 clauses).")
w("- `y_l` over the m lines of C12 encodes N_extra: **exact cardinality 12 = a−8** (fresh mtotalizer bound 12 per m; aux 854..1,156, clauses 3,182..4,852).")
w("- Variable layout: `1..343` x; `344..4035` x-cardinality auxiliaries; `4036..4035+m` y in sorted C12 order; then y-cardinality auxiliaries; `nv = 4131+m+y_aux(m) = 4985..5317`.")
w("- Constraints: **A** every point of Z0 (56 off-line0 points of the crossers) is on exactly one selected x-line; **B** exact x count 19; "
  "**C** at each of the 336 outside points AMO over its 7 x-lines, AMO over its y-lines, and mutual implications x_l -> OR y through p / y_m -> OR x through p "
  "(an outside point with no y candidate therefore yields unit ¬x clauses); **D** x_l and y_l disjoint on C12; **E** exact y count 12, redundant by A-D and retained as propagation aid.")
w("- P={line0}∪x and N=K∪y then have 20 lines each. The general direct-selection correspondence (round22-27 reports) applies verbatim with target parameter 20, "
  "matching tracked round23 a20 `TARGET=20 NN=12`; the encoding equivalence is a mathematical argument plus this round's finite audits and SAT controls, not Lean-formalized.")
w("")
w("## Controls/audits (all OK)")
w("")
w(f"- `control_audit.log` / `control_audit.json`: **{CTL['checks']} checks OK** ({f(CTL['elapsed_s'],2)} s). target23 and target24 clauses+metadata byte-identical to tracked round27 encoder, and target22 identical to tracked round28 encoder, on idx 0,1,100,7890,16806. "
  "For target20 at all ten m values (representative tuples 16,8,3,1,4,56,0,60,632,9219): actual x block equals fresh `CardEnc.equals(bound=19)` mtotalizer, y block equals fresh `equals(bound=12)`; "
  "**x count 19 SAT, counts 18 and 20 UNSAT** (three selections each); **y count 12 SAT, counts 11 and 13 UNSAT**; joint cardinality blocks accept (19,12) and reject (18,12),(20,12),(19,11),(19,13); base clauses A,C,D identical across targets20/22/23/24.")
w(f"- `control_verify.log`: target24 idx7890 positive control SAT ({f(A24['wall_s'])} s, {n(A24['stats']['conflicts'])} conflicts) "
  f"decoded P/N24 accepted by tracked round28 `verify_found.py` (partial spread, disjoint, equal incidence, pairwise skew, histogram {{0:208,1:192}}); "
  "decoded JSON `control_a24_idx7890_decoded.json` and verify input retained. Tracked round25 a24 FOUND witness also accepted under forced x/y projection and equals the tracked P,N sets.")
w(f"- `audit_tuples.log` / `audit_tuples.json`: geometry equals tracked round23/24/25 geom.txt; all 16,807 tuples checked ({AUD['elapsed_s']} s). "
  f"The authoritative tracked round23 a20 sound-mix ledger `progress_final.tsv` (SHA256 `{R['sha256']}`) has 16,807 contiguous rows, found=0/capped=0/exactCalls=0 in every row, "
  f"nodes sum {n(R['nodes_sum'])}, Dleaves sum {n(R['Dleaves_sum'])}, sources {R['source_counts']}; encoder crossers mismatch **0** against round23 a20, round24 a21/a22 and round25 a23 ledgers; tracked round25 `audit_report.json` regression_a20 matched 13/13 rows against round23.")
w(f"- `preflight_round29.log` / `preflight_round29.json`: freshly computed target20 mtotalizer totals and recorded **76** deterministic pre-run CNF snapshots spanning the full index range and all ten m values "
  f"(combined row-hash SHA256 `{PF['preflight_cnf_snapshot']['combined_sha256_of_ordered_row_hashes']}`).")
w(f"- `postaudit_round29.log` / `postaudit_round29.json`: all 16,807 ledger rows have a20 additions-only proof paths, exact tuple crossers, the ten-value m distribution {M}, expected nv distribution, "
  f"`nv=4035+m+y_aux(m)`, `nclauses=base_clauses+20,722+y_clauses(m)`, deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0 and RAT core 0; all 76 snapshot rows reproduce the worker's CNF SHA256/metadata exactly.")
w(f"- `summarize.log`: exhaustive distinct coverage, all statuses VERIFIED, every one of 16,807 stored `.xz` proofs re-read, xz SHA256 recomputed, decompressed raw SHA256/length recomputed, format ending in `0` with no deletion lines and exact addition-line count checked: **checked 16,807, bad 0**, no unexpected files.")
w(f"- `reverify_sample.log` / `full/reverify_sample.json`: deterministic {REV['selected']}-tuple sample (every 100th index plus pilot/control-adjacent and top10 xz/solve/conflicts/drat-time indices) regenerated CNF from `encode.py`, required equality with worker `cnf_sha256`, verified xz/raw hashes, and ran a fresh drat-trim: **{REV['reverified_ok']}/{REV['selected']} VERIFIED, bad 0**, {f(REV['elapsed_s'])} s.")
w("")
w("## Full-run provenance and timing")
w("")
w(f"One uninterrupted detached run: PID 31880 started **{start_dt.strftime('%Y-%m-%d %H:%M:%S')} JST** and ended **{end_dt.strftime('%Y-%m-%d %H:%M:%S')} JST** "
  f"(summary `{RUN_PATH.name}`), elapsed **{f(elapsed,2)} s = {elapsed/60:.2f} min**, **{workers} workers**, fresh bounded `ProcessPoolExecutor` **{chunk_size}**-tuple chunks "
  f"(300 tasks per pool generation, at most 25 average tasks per worker lifetime; 57 generations for 16,807 tuples), throughput **{f(RUN_RATE,2)} rows/s**, "
  f"stored xz {mib(RUN['stored_xz_bytes_this_run'])} / raw {mib(RUN['raw_bytes_this_run'])}, **0 alerts, 0 incomplete-chunk/retry lines** (`full/run_full.log`, `full/run_summary` file).")
w("")
w(f"Before the full run, `full/run_pilot_idx0.log` records a separate single-worker pilot on idx0 (raw 94,501 B, xz 23,936 B, UNSAT_VERIFIED). The full run then rewrote `full/results.tsv` and atomically replaced the idx0 proof; only the full run's 16,807 rows are summarized/counted. "
  f"No proof was counted unless CaDiCaL returned UNSAT and drat-trim returned exit0 + `s VERIFIED`.")
w("")
w("**Hard tuple.** idx9219 (m=126, the unique m=126 tuple) dominates the tail: solve {0} s, conflicts {1}, drat-trim {2} s, xz {3} B. See REPORT for top lists.".format(
    TOPS[1], TOPC[1], TOPL[1], TOPX[1]))
w("")
w("## Proof checker provenance")
w("")
w(f"`drat-trim.c` is a copy of tracked round28/round27 source (SHA256 `{SHAS['drat-trim.c']}`), equal to tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c`; upstream drat-trim commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`. "
  f"Compiled locally with GCC 15.2.0: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary SHA256 `{EXE_SHA}` (184,530 B). "
  "Smoke-tested on the tracked round27 pilot CNF+additions-only proof: exit0, `s VERIFIED` (`drat_trim_round27_pilot.log`). All claims use this binary on every target20 proof.")
w("")
w("## Scope and residual trust")
w("")
w("This is machine-checked DRAT for all 16,807 exact target20 CNFs: each fixed-tuple encoding is UNSAT, and under the direct-selection correspondence no normalized partial-spread trade of size a=20 exists. "
  "It is conditional on the prior tracked round23 normalization/sound-mix computation producing exactly these 16,807 tuples, the mathematical soundness/completeness of the direct encoding plus this round's finite audits and a24 controls, "
  "and trusting PySAT's mtotalizer, CaDiCaL 1.9.5, PySAT proof conversion, xz/lzma, drat-trim and OS hashing. It is not a Lean/Coq formalization and does not reprove round23's backtracking certificate, a21/a22/a23 DRAT/LRAT, nonpartial/asymmetric trades, or any general-trade lower bound. Proof bodies are reproducible from the scripts but retained only in scratch pending root curation/cleanup.")
w("")
w("## Scratch file map")
w("")
w("- Encoder/runners: `encode.py`, `run_all.py`, `summarize.py`, `reverify_sample.py`, `preflight_round29.py`, `postaudit_round29.py`, `render_reports_round29.py`; controls/audits: `control_audit.py`, `audit_tuples.py`, `verify_found.py`, `common.py`; checker: `drat-trim.c`, `drat-trim.exe` (compiled from tracked source).")
w("- Results: `full/results.tsv` (completion order), `full/results_sorted.tsv` (idx order), `full/results_summary_all.json`, `full/reverify_sample.json`, `full/run_full.log`, `full/run_summary_20261227_*.json`, `full/proofs/a20_idx00000..16806.additions.drat.xz` (16,807 files).")
w("- Logs/reports: `control_audit.log/json`, `control_verify.log`, `control_a24_idx7890_decoded.json`, `control_a24_idx7890_verify_input.json`, `audit_tuples.log/json`, `preflight_round29.log/json`, `postaudit_round29.log/json`, `summarize.log`, `reverify_sample.log`, `drat_trim_round27_pilot.log`, `drat_compile.log`, `README.md`, `REPORT.md`.")
w(f"- SHA256 at report render time: encode.py `{SHAS['encode.py']}`, run_all.py `{SHAS['run_all.py']}`, summarize.py `{SHAS['summarize.py']}`, reverify_sample.py `{SHAS['reverify_sample.py']}`, postaudit_round29.py `{SHAS['postaudit_round29.py']}`, preflight_round29.py `{SHAS['preflight_round29.py']}`, control_audit.py `{SHAS['control_audit.py']}`, audit_tuples.py `{SHAS['audit_tuples.py']}`, render_reports_round29.py `{SHAS['render_reports_round29.py']}`.")
w("")
readme_text = "\n".join(readme) + "\n"
(HERE / "README.md").write_text(readme_text, newline="\n")

# ------------------------------------------------------------------ REPORT.md
rep = []
w = rep.append
w("# Round29 report: machine-checked DRAT for all 16,807 target20 partial-spread tuple encodings")
w("")
w("## 1. Result")
w("")
w("For **all 16,807** normalized crosser tuples `idx=0..16806` (the same tuple ordering as tracked rounds23-28), the fixed-tuple direct CNF for target **a=20** "
  "with exact x-cardinality bound **a−1=19** over the 343 lines skew to line0 and exact y-cardinality bound **a−8=12** over the tuple's m C12 lines was solved **UNSAT** by PySAT CaDiCaL 1.9.5 with proof logging. "
  "Each trace was reduced to its additions-only (deletion-free) DRAT trace, xz-compressed at preset 6 and retained under `full/proofs/`. "
  "A locally compiled drat-trim from tracked source checked every retained proof against the exact DIMACS CNF CaDiCaL saw: **16,807/16,807 `s VERIFIED`, exit 0, 0 RAT lemmas in any core, 0 failures, 0 missing, 0 SAT**.")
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
    w("| %s | %s | %s | %s | %s | %s |" % (label, n(st["sum"]) if key in ("conflicts", "decisions", "propagations", "restarts",
      "proof_total_lines", "proof_add_lines", "proof_del_lines", "proof_raw_bytes", "proof_xz_bytes", "drat_core_clauses",
      "drat_core_lemmas", "drat_lemmas", "drat_res_steps", "drat_rat_core", "drat_redundant_lits") else f(st["sum"], nd),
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
w("idx9219 (m=126, the unique m=126 tuple) accounts for %.2f%% of stored xz bytes and %.1f s of the %.1f s solve total; excluding it the next largest solve is %s s and next largest xz is %s B." % (
    100.0 * TOPX[1] / A["proof_xz_bytes"]["int_sum"], TOPS[1], A["solve_s"]["sum"], f(A["top_solve_s"][1][1]), n(A["top_xz"][1][1])))
w("")
w("### Distributions")
w("")
w("- m=|C12| -> tuples: `%s`" % json.dumps(M))
w("- nv -> tuples: `%s`" % json.dumps(A["nv_distribution"]))
w("- proof_mode: `%s`; drat_status: `%s`; drat_exit: `%s`; status: `%s`" % (A["proof_mode_counts"], A["drat_status_counts"], A["drat_exit_counts"], S["status_counts"]))
w("")
w("## 2. Target20 encoding and why it corresponds to a=20 trades")
w("")
w("The geometry is W(3,7) with 400 points, 400 lines of 8 points, imported from tracked `w37-quotient-exact-20261207/quotient.py` exactly as in rounds23-28. "
  "A fixed tuple K=(1,13,19,a,b,c,d,e) selects the 8 N-lines crossing line0: lines1,13,19 cut line0 at points0,1,2; the remaining five independently pick one of seven lines through each of points3..7 "
  "(lines 22..28,29..35,36..42,43..49,50..56), giving 7^5=16,807 pairwise-skew crossers. Z0 is the 56 points on K off line0. Skew0 is the 343 lines skew to line0. "
  "C12 is the set of Skew0 lines skew to all eight crossers; its size m depends only on the tuple and ranges over ten values.")
w("")
w("Boolean variables: `x_l` for l in Skew0 (line l belongs to P besides line0) and `y_l` for l in C12 (line l belongs to N extra). Auxiliary variables come only from PySAT's mtotalizer cardinality encodings and are ignored when decoding.")
w("")
w("Clauses of `encode.build_instance(20, idx)`:")
w("")
w("| id | constraint | role |")
w("|---|---|---|")
w("| A | for each p in Z0: at least one and at most one `x_l` among the 7 positive candidates through p | exact-one cover of Z0 |")
w("| B | fresh `CardEnc.equals(x_1..x_343, bound=19, top_id=343, mtotalizer)` | exact x count a−1=19 |")
w("| C | for each p outside line0∪Z0 (336 points): AMO over the 7 x-lines through p; AMO over the y-lines through p; `x_l -> OR_{y through p} y` for each x-line; `y -> OR_{x through p} x` for each y-line | equal incidence away from Z0; empty y-pencil gives unit ¬x_l |")
w("| D | `¬x_l ∨ ¬y_l` for each l in C12 | P and N disjoint |")
w("| E | fresh `CardEnc.equals(y_l : l in C12, bound=12, top_id=4035+m, mtotalizer)` | exact y count a−8=12 (redundant consequence of A-D, kept as propagation aid) |")
w("")
w("With P={line0}∪{l∈Skew0:x_l} and N=K∪{l∈C12:y_l}, B and E give |P|=1+19=20 and |N|=8+12=20. "
  "Conversely a normalized partial-spread trade (P0=line0, 20 lines each side, N crossing line0 exactly on K) has 19 lines of P besides line0, all in Skew0; those meeting Z0 cover each of its 56 points exactly once, "
  "and equal point incidence forces the C-side remaining lines D⊂C12 and N_extra⊂C12\\D to be pairwise skew, disjoint and exact partitions, satisfying A-D (and E). This is the general direct-selection correspondence proved in prior round reports with parameter a; "
  "for a=20 the NUMBERS simplify to k C-covers and 12 N-extra lines, identical to round23's general decomposition. As in round28, the equivalence is a paper proof plus finite audits/controls on the actual target20 CNF, not a proof-assistant formalization.")
w("")
w("## 3. Controls, semantic tests and independent audits")
w("")
w("### 3.1 Encoder regressions (control_audit.py)")
w("")
w("- target23 and target24 clauses and metadata byte-identical to the tracked round27 encoder on idx0,1,100,7890,16806; target22 byte-identical to tracked round28 encoder on the same samples.")
w("- `encode.build_instance(20, idx)` succeeds on all representative tuples and the full run covers all 16,807 indices.")
w("")
w("### 3.2 Target20 cardinality blocks and semantics across all ten m values")
w("")
w("Representative tracked tuples: m96 idx16, m98 idx8, m99 idx3, m100 idx1, m101 idx4, m102 idx56, m103 idx0, m104 idx60, m111 idx632, m126 idx9219. "
  "For each m the target20 CNF was rebuilt, its x block compared literally with a fresh `CardEnc.equals(bound=19)` mtotalizer on literals 1..343 and its y block with a fresh `CardEnc.equals(bound=12)` mtotalizer on that tuple's m sorted C12 variables. "
  "Solving the extracted x block under complete x assignments: every one of 3 selections of size 19 is SAT with model x-count 19; every one of 3 selections of size 18 and 3 of size20 is UNSAT. "
  "On the extracted y block: 3 selections of size12 are SAT with model count12; 3 of size11 and 3 of size13 are UNSAT. "
  "On the joint x+y blocks, pairs (19,12) in two selection patterns are SAT with exact model counts (19,12); (18,12),(20,12),(19,11),(19,13) in two patterns are UNSAT. "
  "Base clauses A,C,D are identical across targets20,22,23,24 for each tuple while x/y blocks differ from target23. Total **%d controls** (timing %s s)." % (CTL["checks"], f(CTL["elapsed_s"], 2)))
w("")
w("| m | idx | nv | clauses | base clauses | x aux (3692) / x clauses (20722) | y aux | y clauses | x19/y12 | x18,20 / y11,13 |")
w("|---:|---:|---:|---:|---:|---|---:|---:|---|---|")
for s in CTL["m_samples"]:
    w("| %d | %d | %s | %s | %s | %d / %d | %d | %d | SAT | UNSAT |" % (s["m"], s["idx"], s["nv"], n(s["nclauses"]), n(s["base_clauses"]), s["x_aux"], s["x_clauses"], s["y_aux"], s["y_clauses"]))
w("")
w("| m | idx | crossers | target20 nv | nclauses | base clauses | base identical targets20/22/23/24 |")
w("|---:|---:|---|---:|---:|---:|---|")
for s in CTL["m_samples"]:
    w("| %d | %d | %s | %d | %s | %s | yes |" % (s["m"], s["idx"], s["crossers"], s["nv"], n(s["nclauses"]), n(s["base_clauses"])))
w("")
w("### 3.3 a24 positive control")
w("")
w("Target24 idx7890 (m=101, nv5060, 36534 clauses) solved SAT with %s conflicts, %s decisions, %s propagations, %s restarts (%s s). "
  "Decoded P24 = `%s`; N24 = `%s`. The tracked round28 `verify_found.py` accepted the decoded certificate (partial spread, disjoint sides, equal point incidence histogram {0:208,1:192}, pairwise skew within both sides, normalization crossers). "
  "The tracked round25 FOUND witness JSON was also accepted by target24 under forced x/y assumptions and decoded to exactly the tracked P,N sets." % (
      n(A24["stats"]["conflicts"]), n(A24["stats"]["decisions"]), n(A24["stats"]["propagations"]), n(A24["stats"]["restarts"]), f(A24["wall_s"]),
      ", ".join(map(str, A24["P"])), ", ".join(map(str, A24["N"]))))
w("")
w("### 3.4 Tuple/geometry audit (audit_tuples.py, all 16,807 tuples)")
w("")
w("- Geometry equals tracked round23/24/25 `geom.txt` in line order.")
w("- Authoritative a20 ledger `research/experiments/w37-partial-exhaustive-round23-20261227/progress_final.tsv` SHA256 `%s`: 16,807 idx-sorted contiguous rows; found=0, capped=0, exactCalls=0 every row; nodes sum %s and Dleaves sum %s equal its tracked results_summary; sound-mix sources %s." % (R["sha256"], n(R["nodes_sum"]), n(R["Dleaves_sum"]), json.dumps(R["source_counts"])))
w("- `crossers_for_idx(idx)` mismatches **0** against round23 a20 progress_final, round24 a21 progress_final, round24 a22 progress_a22_final and round25 a23 progress_final. Tracked round25 audit_report regression_a20 (13 rows against round23) has ok/mismatches=[].")
w("- Per tuple: crossers pairwise skew; line0 intersection points exactly0..7 with1,13,19 at0,1,2; |Z0|=56; C12 equals Skew0 minus lines meeting Z0 and equals lines skew to all crossers; C12 avoids Z0/line0; every Z0 point has exactly7 positive x-candidates; every outside point has exactly7 x-candidates; total y incidences 8m. m distribution `%s`." % json.dumps(M))
w("- Positive-candidate r distribution `%s`; outside points with zero y candidates: %s point-tuple incidences in %s tuples (these yield the unit ¬x clauses of C)." % (json.dumps(AUD["r_distribution"]), n(AUD["outside_points_with_zero_y_incidences"]), n(AUD["tuples_with_zero_y_point"])))
w("")
w("### 3.5 Preflight (preflight_round29.py)")
w("")
w("Fresh PySAT mtotalizer reference totals: x bound19 on343 lits `top_id=343`: aux3692, clauses20722, xtop4035. For each m, y bound12 on m lits `top_id=4035+m`:")
w("")
w("| m | y literals range | base_nv | y aux | y clauses | nv |")
w("|---:|---|---:|---:|---:|---:|")
for ms in sorted(PF["target20_structural"]["ymap"], key=int):
    y = PF["target20_structural"]["ymap"][ms]
    w("| %s | %d..%d | %d | %d | %d | %d |" % (ms, y["ystart"], y["base_nv"], y["base_nv"], y["aux"], y["clauses"], y["top"]))
w("")
w("A deterministic **76-row** CNF snapshot (indices 0,263,526,...,16569 plus special1,2,3,4,8,16,56,60,100,632,7890,9219,16806) recorded exact DIMACS SHA256 and metadata before the run; combined ordered-row-hash SHA256 `%s`." % PF["preflight_cnf_snapshot"]["combined_sha256_of_ordered_row_hashes"])
w("")
w("## 4. Full-run execution and provenance")
w("")
w("Runner `run_all.py` (generalized from tracked round28): each worker builds `encode.build_instance(20, idx)`, calls `Cadical195(bootstrap_with=clauses, with_proof=True)`, requires `False` (UNSAT), extracts deletion-free addition lines ending in `0`, writes DIMACS and proof to a per-process temp dir, runs `drat-trim.exe`, and only then xz-compresses and atomically stores the proof and emits a row. SAT writes `ALERT_SAT_idx*.json`, unknown `UNKNOWN_UNEXPECTED`, rejected proof `ALERT_PROOF_FAIL_idx*.json` + REJECTED artifacts, exception `ALERT_EXCEPTION_idx*.json`; none occurred.")
w("")
w("- Detached full run PID **31880**, launched 2026-12-27 %s JST; finished %s JST. One `ProcessPoolExecutor(max_workers=12)` is created fresh for each consecutive chunk of at most 300 tuples (average 25 tasks per worker lifetime, max 25 for full chunks), so Windows process handle/temp accumulation cannot span chunks. Summary `full/run_summary_%s.json`: `%s`." % (
    start_dt.strftime("%H:%M:%S"), end_dt.strftime("%H:%M:%S"), nm.group(1), json.dumps({k: v for k, v in RUN.items() if k not in ("bad_rows",)})))
w("- Run log `full/run_full.log`: start line + %d progress lines + final END line; stderr `full/run_full.err.log` 0 bytes; no CHUNK/RETRY/ALERT/EXCEPTION lines; final ledger 16,807 contiguous distinct indices 0..16806 with all UNSAT_VERIFIED and drat VERIFIED exit0." % progress_lines)
w("- Timing was solo for the proof run (only short single-core control/preflight/audit work overlapped early; stopwatch wall durations include that host load), whereas solve_s/drat_time_s/worker_wall_s are per-row wall durations recorded by workers. Total wall elapsed %s s, mean throughput %s rows/s, runner arithmetic sum of solve_s %s s and drat trims %s s aggregated across parallel workers." % (f(elapsed, 2), f(RUN_RATE, 2), f(A["solve_s"]["sum"], 2), f(A["drat_time_s"]["sum"], 2)))
w("- The separate single-worker idx0 pilot (`full/run_pilot_idx0.log`, raw 94,501 B xz 23,936 B) preceded and is superseded by the full run; `full/results.tsv` was reopened fresh and the idx0 proof replaced. No row/proof from a prior task was reused or counted.")
w("")
w("## 5. Post-run integrity")
w("")
w("1. **summarize.py**: validates 16,807 rows, statuses, drat statuses/exits, modes; sorts ledger; recomputes for every row xz file size and SHA256, lzma-decompresses, checks raw byte length and SHA256, ascii ending in `0`, no `d ` line, equal addition-line count, exact proof path; compares proof-file directory to expected set. Result: **checked %s, bad %d**, xz total %s B, raw total %s B, proof files %d, unexpected %s. `results_sorted.tsv` SHA256 `%s`. Summary `full/results_summary_all.json`." % (n(AI["checked"]), AI["bad_count"], n(AI["total_xz_bytes"]), n(AI["total_raw_bytes"]), AI["proof_files_count"], AI["unexpected_files"], S["results_sorted_sha256"]))
w("2. **reverify_sample.py**: selects %d indices = every 100th index over the full range (169) plus 0,1,7855,7873,7874,7886,7890,16806 and top10 xz/solve/conflicts/drat-time indices. For each it regenerates the target20 CNF from `encode.py`, checks SHA256 equals worker `cnf_sha256`, checks stored xz SHA256, decompresses and checks raw SHA256 and terminating `0`, then runs a fresh drat-trim process on the regenerated CNF+proof. Result: **%d/%d VERIFIED, bad %d, %s s**; details `full/reverify_sample.json`." % (REV["selected"], REV["reverified_ok"], REV["selected"], len(REV["bad"]), f(REV["elapsed_s"], 2)))
w("3. **postaudit_round29.py**: every row's crossers match tuple map; m distribution exact; nv/base_nv/card-clause contribution constant per m with fresh mtotalizer expectations; all proof paths `full/proofs/a20_idx%%05d.additions.drat.xz`, all deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0, RAT core0, raw>0, xz<=raw, add lines>0; all 76 preflight snapshot rows reproduce worker `cnf_sha256,nv,base_nv,nclauses,base_clauses,c12_count,crossers`; raw/sorted ledgers identical row-for-row; summary cross-checked. Result: **%d rows OK, snapshot %d/%d, errors %d, bad patterns %d**, %s s." % (POST["rows_checked"], POST["preflight_cnf_snapshot_rows"], POST["preflight_cnf_snapshot_rows"], len(POST["errors"]), len(POST["pattern_mismatches"]), f(POST["elapsed_s"], 2)))
w("4. **RAT core**: sum of `drat_rat_core` = %d; positive rows %d. Every verified core is RUP-only." % (A["drat_rat_core"]["int_sum"], A["rat_core_positive_rows"]))
w("")
w("## 6. drat-trim provenance and pilot smoke")
w("")
w("- Source copied from tracked round28 `drat-trim.c`, SHA256 `%s`, equal to tracked round27 and tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c` (upstream commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`)." % SHAS["drat-trim.c"])
w("- Compiled with `gcc (Rev8, Built by MSYS2 project) 15.2.0`: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary 184,530 B SHA256 `%s`. Its hash differs from round27/round28 scratch builds of the same source/flags, as expected for path/toolchain-dependent builds; correctness is evidenced by the checker's `s VERIFIED` outputs on the tracked round27 pilot and all 16,807 target20 proofs + fresh sample." % EXE_SHA)
w("- Pilot smoke `drat_trim_round27_pilot.log`: tracked round27 `a23_idx0_mtotalizer.cnf` + `a23_idx0_additions_only.drat` parsed 5078 vars/36672 clauses, core 2971 clauses/748 lemmas/27616 resolution steps, 0 RAT lemmas, `s VERIFIED`, exit0, 0.150 s. The tracked round27 pilot CNF has the same target23 structural shape as round28, not target20; it is only a checker smoke test.")
w("")
w("## 7. Trusted base and scope")
w("")
w("What is certified: for each of the 16,807 tuples, the exact target20 CNF listed by `encode.py` is UNSAT by a CaDiCaL proof checked independently by drat-trim. What bridges to mathematics: (i) tracked round23 WLOG normalization and a20 exhaustive sound-mix certificate; (ii) the direct-selection correspondence between target20 models and normalized partial-spread trades of size20; (iii) correctness of the tuple map/geometry (audited all16,807); (iv) PySAT mtotalizer semantics (fresh-block checks and SAT/UNSAT boundary tests across all m), CaDiCaL, proof conversion, xz integrity and drat-trim. Items (i),(ii),(iv) are trusted/paper-level, not machine-formalized. "
  "Consequently no normalized partial-spread trade with a=20 exists, conditional on this base. This round does not address nonpartial/asymmetric trades, a≥24 (apart from the a24 SAT control), or a reproof of tracked a21/a22/a23 results; it supplies the a20 machine-checked DRAT leg. Proof bodies are retained only in scratch until root curation/cleanup; compact ledgers/hashes/scripts/reports are the durable artifacts.")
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
w("- `postaudit_round29.json`: `%s`; `control_audit.json`: `%s`; `audit_tuples.json`: `%s`; `preflight_round29.json`: `%s`" % (sha_file(HERE / "postaudit_round29.json"), sha_file(HERE / "control_audit.json"), sha_file(HERE / "audit_tuples.json"), sha_file(HERE / "preflight_round29.json")))
w("")
(HERE / "REPORT.md").write_text("\n".join(rep) + "\n", newline="\n")
print("RENDERED README.md (%d bytes) REPORT.md (%d bytes)" % ((HERE / "README.md").stat().st_size, (HERE / "REPORT.md").stat().st_size))
print("README lines", len(readme), "REPORT lines", len(rep))
