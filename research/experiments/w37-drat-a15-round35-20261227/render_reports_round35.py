#!/usr/bin/env python3
"""Render scratch/drat-a15-round35 README.md and REPORT.md from audited results.

Asserts all final artifacts agree before emitting the two markdown reports.
"""
from __future__ import annotations
import hashlib
import json
import re
import sys
import time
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
POST = J(HERE / "postaudit_round35.json")
PF = J(HERE / "preflight_round35.json")
CTL = J(HERE / "control_audit.json")
AUD = J(HERE / "audit_tuples.json")
REV = J(FULL / "reverify_sample.json")
LOG = (FULL / "run_full.log").read_text(encoding="utf-8")
A = S["aggregate"]
STRUCT = PF["target15_structural"]
YMAP = {int(k): v for k, v in STRUCT["ymap"].items()}
AI = A["artifact_integrity"]

# ------------------------------------------------------------------ assertions
assert S["round"] == 35 and S["task"] == "task-166" and S["target_a"] == 15 and S["nn"] == 10
assert S["bounds"] == {"x_sum_exact": 14, "y_sum_exact": 7}
assert S["tuples_expected"] == S["tuples_verified"] == N and S["failed_rows"] == 0
assert S["all_unsat_verified"] is True and S["status_counts"] == {"UNSAT_VERIFIED": N}
assert AI["checked"] == N and AI["bad_count"] == 0 and AI["all_xz_and_raw_sha_match"]
assert AI["proof_files_count"] == N and AI["unexpected_files"] == []
assert A["proof_mode_counts"] == {"deletion_free": N}
assert A["drat_status_counts"] == {"VERIFIED": N}
assert A["drat_exit_counts"] == {"0": N}
assert A["rat_core_positive_rows"] == 0 and A["drat_rat_core"]["int_sum"] == 0

assert POST["ok"] and POST["round"] == 35 and POST["task"] == "task-166" and POST["target_a"] == 15
assert POST["nn"] == 10 and POST["bounds"] == {"x_sum_exact": 14, "y_sum_exact": 7}
assert POST["rows_checked"] == N and POST["errors"] == [] and POST["pattern_mismatches"] == [] and POST["snapshot_mismatches"] == []
assert POST["results_and_sorted_same_rows"] and POST["crossers_all_match_tuple_map"]
assert POST["per_m_metadata_constant"] and POST["all_deletion_free"]
assert POST["proof_paths_all_a15_additions_only"] and POST["all_rat_core_zero"]
assert POST["preflight_cnf_snapshot_rows"] == 76 and POST["preflight_cnf_snapshot_all_match_worker"]
assert POST["summary_check"]["checked"] and POST["summary_check"]["target_a"] == 15
assert POST["summary_check"]["tuples_verified"] == N and POST["summary_check"]["artifact_integrity_checked"] == N
assert POST["summary_check"]["artifact_integrity_bad"] == 0
assert POST["summary_check"]["results_sorted_sha256"] == S["results_sorted_sha256"]

assert PF["round"] == 35 and PF["task"] == "task-166" and PF["target"] == 15
assert PF["bounds"] == {"x_sum_exact": 14, "y_sum_exact": 7}
assert STRUCT["x_bound"] == 14 and STRUCT["y_bound"] == 7 and STRUCT["x_lits"] == 343
assert STRUCT["x_card_aux"] == 3692 and STRUCT["x_card_clauses"] == 20705 and STRUCT["x_top"] == 4035
assert sorted(YMAP) == M_VALUES
for m, ys in YMAP.items():
    assert ys["bound"] == 7 and ys["m"] == m and ys["base_nv"] == 4035 + m and ys["ystart"] == 4036
    assert ys["top"] == ys["base_nv"] + ys["aux"] == STRUCT["expected_nv_by_m"][str(m)]
    assert ys["clauses"] == POST["expected_y_clauses_by_m"][str(m)]
    assert ys["aux"] == POST["expected_y_aux_by_m"][str(m)]
Y_AUX_MIN = min(ys["aux"] for ys in YMAP.values())
Y_AUX_MAX = max(ys["aux"] for ys in YMAP.values())
Y_CL_MIN = min(ys["clauses"] for ys in YMAP.values())
Y_CL_MAX = max(ys["clauses"] for ys in YMAP.values())
NV_MIN = min(ys["top"] for ys in YMAP.values())
NV_MAX = max(ys["top"] for ys in YMAP.values())
assert (Y_AUX_MIN, Y_AUX_MAX, Y_CL_MIN, Y_CL_MAX, NV_MIN, NV_MAX) == (854, 1156, 3174, 4842, 4985, 5317)
assert len(PF["preflight_cnf_snapshot"]["rows"]) == 76

assert CTL["ok"] and CTL["round"] == 35 and CTL["task"] == "task-166" and CTL["target"] == 15
assert CTL["bounds"] == {"x": 14, "y": 7}
assert CTL["checks"] == sum(CTL["counts"].values()) == 82
for t, ref in ((16, "round34"), (17, "round33"), (18, "round32"), (19, "round31"), (20, "round29_corrected"), (22, "round28"), (23, "round27"), (24, "round27")):
    assert CTL["counts"]["regression_target%d_vs_tracked_%s" % (t, ref)] == 5
assert CTL["counts"]["target15_semantic_m"] == 10
assert CTL["counts"]["target16_regression_semantic_m"] == 10
assert CTL["counts"]["target17_regression_semantic_m"] == 10
assert CTL["counts"]["target18_regression_semantic_m"] == 10
assert CTL["counts"]["a24_positive_sat"] == 1
assert CTL["counts"]["tracked_round25_a24_forced_projection"] == 1
assert CTL["target15_forced_projection"]["available"] is False
assert CTL["target15_x_block_differs_from_target16"] is True
assert CTL["target15_x_block_differs_from_target17"] is True
assert CTL["target15_x_block_differs_from_target18"] is True
assert CTL["target16_x_block_differs_from_target17"] is True
assert CTL["target16_x_block_differs_from_target18"] is True
assert CTL["target17_x_block_differs_from_target18"] is True
X15B, X16B, X17B, X18B = CTL["target15_x_block"], CTL["target16_x_block"], CTL["target17_x_block"], CTL["target18_regression_x_block"]
assert (X15B["bound"], X15B["aux"], X15B["clauses"], X15B["top"]) == (14, 3692, 20705, 4035)
assert (X16B["bound"], X16B["aux"], X16B["clauses"], X16B["top"]) == (15, 3692, 20705, 4035)
assert (X17B["bound"], X17B["aux"], X17B["clauses"], X17B["top"]) == (16, 3692, 20705, 4035)
assert (X18B["bound"], X18B["aux"], X18B["clauses"], X18B["top"]) == (17, 3692, 20705, 4035)
SAMPLES15 = sorted(CTL["m_samples"], key=lambda r: r["m"])
SAMPLES16 = sorted(CTL["target16_regression_samples"], key=lambda r: r["m"])
SAMPLES17 = sorted(CTL["target17_regression_samples"], key=lambda r: r["m"])
SAMPLES18 = sorted(CTL["target18_regression_samples"], key=lambda r: r["m"])
for SAMPLES_T, xb, yb in ((SAMPLES15, 14, 7), (SAMPLES16, 15, 8), (SAMPLES17, 16, 9), (SAMPLES18, 17, 10)):
    assert [r["m"] for r in SAMPLES_T] == M_VALUES
    for r in SAMPLES_T:
        assert r["x_bound"] == xb and r["y_bound"] == yb
        xs, ys, js = r["x_semantics"], r["y_semantics"], r["joint_cardinality_semantics"]
        assert xs["accepted_counts"] == [xb] and xs["rejected_counts"] == [xb - 1, xb + 1]
        assert ys["accepted_counts"] == [yb] and ys["rejected_counts"] == [yb - 1, yb + 1]
        assert js["accepted_pairs"] == [[xb, yb]] and js["rejected_pairs"] == [[xb - 1, yb], [xb + 1, yb], [xb, yb - 1], [xb, yb + 1]]
        assert len(xs["trials"]) == 9 and len(ys["trials"]) == 9 and len(js["trials"]) == 10
        assert all(t["sat"] for t in xs["trials"] if t["requested_true"] == xb)
        assert all(not t["sat"] for t in xs["trials"] if t["requested_true"] in (xb - 1, xb + 1))
        assert all(t["sat"] for t in ys["trials"] if t["requested_true"] == yb)
        assert all(not t["sat"] for t in ys["trials"] if t["requested_true"] in (yb - 1, yb + 1))
        assert sum(t["sat"] for t in js["trials"]) == 2
        assert r["base_identical_all_targets"] and r["x_block_matches_fresh_mtotalizer"] and r["y_block_matches_fresh_mtotalizer"]
        diff = r["x_y_blocks_differ_from_targets"]
        assert len(diff) == 8 and all(d["x_block_differs"] and d["y_block_differs"] for d in diff.values())
for r in SAMPLES15:
    ys = YMAP[r["m"]]
    assert (r["x_aux"], r["x_clauses"]) == (3692, 20705)
    assert (r["y_aux"], r["y_clauses"], r["nv"], r["base_nv"], r["nclauses"], r["base_clauses"]) == (
        ys["aux"], ys["clauses"], ys["top"], ys["base_nv"], r["base_clauses"] + 20705 + ys["clauses"], r["base_clauses"])
A24 = next(x for x in CTL["controls"] if x["kind"] == "a24_positive_sat")
A24F = next(x for x in CTL["controls"] if x["kind"] == "tracked_round25_a24_forced_projection")
assert A24["sat"] and A24["decoded_valid_by_tracked_verify_found"] and A24["P"][0] == 0 and len(A24["P"]) == len(A24["N"]) == 24
assert A24F["sat"] and A24F["projected_equals_tracked"]

assert AUD["tuples"] == N and AUD["geom_matches_tracked_round23_24_25"]
assert AUD["round23_a20_authoritative_progress_final"]["rows"] == N and AUD["round23_a20_authoritative_progress_final"]["sha256"] == "a9a7d0d8450f3d39c2f5ded10796ee34c915550b465e8a2a674a417a0b19b9d0"
assert AUD["round23_a20_authoritative_progress_final"]["crossers_mismatches"] == 0
assert all(v["rows"] == N and v["mismatches"] == 0 for v in AUD["other_tuple_maps"].values())
assert AUD["skew0"] == 343 and AUD["Z0"] == 56 and AUD["outside"] == 336
assert AUD["C12_count_distribution"] == dict(A["c12_count_distribution"])

assert REV["reverified_ok"] == REV["selected"] and REV["bad"] == []

# ------------------------------------------------------------------ run log
lines = LOG.splitlines()
start_lines = [l for l in lines if l.startswith("ROUND35 FULL RUN start=")]
end_lines = [l for l in lines if l.startswith("ROUND35 FULL RUN END ")]
assert len(start_lines) == 1 and len(end_lines) == 1
mlog = re.match(r"ROUND35 FULL RUN start=0 end=16807 todo=16807 workers=(\d+) chunk_size=(\d+) time=([0-9: -]+)$", start_lines[0])
assert mlog, start_lines[0]
WORKERS, CHUNK, START_TIME = int(mlog.group(1)), int(mlog.group(2)), mlog.group(3)
assert WORKERS == 12 and CHUNK == 300
RUN = json.loads(end_lines[0].split("ROUND35 FULL RUN END ", 1)[1])
assert RUN["todo"] == N and RUN["verified_this_run"] == N and RUN["bad_attempts"] == 0 and RUN["bad_rows_count"] == 0
assert RUN["still_missing"] == [] and RUN["still_missing_count"] == 0
assert RUN["workers"] == 12 and RUN["chunk_size"] == 300
assert RUN["stored_xz_bytes_this_run"] == AI["total_xz_bytes"] == A["proof_xz_bytes"]["int_sum"]
assert RUN["raw_bytes_this_run"] == AI["total_raw_bytes"] == A["proof_raw_bytes"]["int_sum"]
bad_lines = [l for l in lines if any(tok in l for tok in ("ALERT", "CHUNK", "RETRY ROUND", "EXCEPTION"))]
assert bad_lines == []
assert (FULL / "run_full.err.log").read_bytes() == b""
PROGRESS = [l for l in lines if l.startswith("PROGRESS ")]
assert len(PROGRESS) > 0
GENS = [int(re.search(r"pool_gen=(\d+)", l).group(1)) for l in PROGRESS]
NCHUNKS = (N + CHUNK - 1) // CHUNK
assert max(GENS) == NCHUNKS == 57 and min(GENS) == 1
ELAPSED = float(RUN["elapsed_s"])
THROUGHPUT = N / ELAPSED
SUMS = []
for p in sorted(FULL.glob("run_summary_*.json")):
    d = J(p)
    if d.get("verified_this_run") == N:
        SUMS.append((p, d))
assert len(SUMS) == 1, SUMS
SUMP, SRUN = SUMS[0]
for k in RUN:
    assert SRUN[k] == RUN[k], k
mend = re.match(r"run_summary_(\d{8})_(\d{6})\.json$", SUMP.name)
assert mend
END_TIME = f"{mend.group(1)[0:4]}-{mend.group(1)[4:6]}-{mend.group(1)[6:8]} {mend.group(2)[0:2]}:{mend.group(2)[2:4]}:{mend.group(2)[4:6]}"
PID = (FULL / "run.pid").read_text().strip()
assert PID.isdigit()

PLOG = (FULL / "run_pilot_idx0.log").read_text(encoding="utf-8").splitlines()
pends = [l for l in PLOG if l.startswith("ROUND35 FULL RUN END ")]
assert len(pends) == 1
PILOT = json.loads(pends[0].split("ROUND35 FULL RUN END ", 1)[1])
assert PILOT["todo"] == 1 and PILOT["verified_this_run"] == 1 and PILOT["bad_attempts"] == 0 and PILOT["still_missing"] == []

# ledger rows for hardest-tuple metadata
rlines = (FULL / "results_sorted.tsv").read_text(encoding="utf-8").splitlines()
rhdr = rlines[0].split("\t")
assert len(rlines) - 1 == N
BY_IDX = {}
for l in rlines[1:]:
    d = dict(zip(rhdr, l.split("\t")))
    i = int(d["idx"])
    if i in (A["top_xz"][0][0], A["top_solve_s"][0][0], A["top_conflicts"][0][0], A["top_drat_time_s"][0][0], A["top_xz"][1][0], A["top_solve_s"][1][0]):
        BY_IDX[i] = d
assert len(BY_IDX) >= 2
TOPS = A["top_solve_s"]
XT = A["top_xz"]
HARD = TOPS[0][0]
XTOPIDX = XT[0][0]
HARD_M = int(BY_IDX[HARD]["c12_count"])
XTOP_M = int(BY_IDX[XTOPIDX]["c12_count"])
HARD_SOLVE, HARD_CONF, HARD_XZ = float(TOPS[0][1]), int(TOPS[0][2]), int(TOPS[0][3])
SAME_HARD = HARD == XTOPIDX
if SAME_HARD:
    assert XT[0][1] == HARD_XZ and XT[0][2] == HARD_CONF
HARD_DRAT = float(BY_IDX[HARD]["drat_time_s"])
HARD_TOTAL_SOLVE = float(A["solve_s"]["sum"])

# ------------------------------------------------------------------ provenance/hashes
VENDOR = ROOT / "research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c"
assert sha_file(VENDOR) == "78026871882de3f2fee66034e549e9c1a0a9a5291abd817d06f611f9ba0f355d"
assert PF["source_hashes"]["drat-trim.c"] == sha_file(VENDOR)
SCRIPTS = ["encode.py", "run_all.py", "summarize.py", "reverify_sample.py", "postaudit_round35.py",
           "preflight_round35.py", "control_audit.py", "audit_tuples.py", "render_reports_round35.py",
           "drat-trim.c", "verify_found.py", "common.py"]
SHAS = {name: sha_file(HERE / name) for name in SCRIPTS}
for name in ("encode.py", "run_all.py", "preflight_round35.py", "drat-trim.c"):
    assert SHAS[name] == PF["source_hashes"][name], name
DRAT_EXE_SHA = sha_file(HERE / "drat-trim.exe")
assert DRAT_EXE_SHA == PF["drat_trim_exe"]["sha256"]
assert (HERE / "drat-trim.exe").stat().st_size == PF["drat_trim_exe"]["bytes"] == 184530
assert "s VERIFIED" in (HERE / "drat_trim_round27_pilot.log").read_text(encoding="utf-8")
assert "VERIFIED {" in (HERE / "control_verify.log").read_text(encoding="utf-8")
OUT_HASHES = {
    "full/results_sorted.tsv": sha_file(FULL / "results_sorted.tsv"),
    "full/results.tsv": sha_file(FULL / "results.tsv"),
    "full/results_summary_all.json": sha_file(FULL / "results_summary_all.json"),
    "full/reverify_sample.json": sha_file(FULL / "reverify_sample.json"),
    "full/run_full.log": sha_file(FULL / "run_full.log"),
    "full/" + SUMP.name: sha_file(SUMP),
    "postaudit_round35.json": sha_file(HERE / "postaudit_round35.json"),
    "control_audit.json": sha_file(HERE / "control_audit.json"),
    "audit_tuples.json": sha_file(HERE / "audit_tuples.json"),
    "preflight_round35.json": sha_file(HERE / "preflight_round35.json"),
}
assert OUT_HASHES["full/results_sorted.tsv"] == S["results_sorted_sha256"] == POST["results_sha256"]
assert OUT_HASHES["full/results.tsv"] == POST["results_raw_sha256"]

mkeys = [str(m) for m in sorted(YMAP)]
mdist_json = json.dumps({k: int(A["c12_count_distribution"][k]) for k in mkeys})
nvdist_json = json.dumps(A["nv_distribution"])
m_list_text = ", ".join(str(m) for m in sorted(YMAP))
ymap_table = "\n".join("| %d | 4036..%d | %d | %d | %d | %d |" % (
    m, YMAP[m]["base_nv"], YMAP[m]["base_nv"], YMAP[m]["aux"], YMAP[m]["clauses"], YMAP[m]["top"]) for m in sorted(YMAP))
diag = CTL["tracked_round27_on_disk_cnf_fixtures_diagnostic"]
d23 = diag["a23_idx0_mtotalizer.cnf"]
d24 = diag["a24_idx7890_mtotalizer.cnf"]

# ------------------------------------------------------------------ metric table rows
METRICS = [
    ("solve seconds", "solve_s", False),
    ("drat-trim seconds", "drat_time_s", False),
    ("conflicts", "conflicts", True),
    ("decisions", "decisions", True),
    ("propagations", "propagations", True),
    ("restarts", "restarts", True),
    ("proof total lines", "proof_total_lines", True),
    ("proof addition lines", "proof_add_lines", True),
    ("proof deletion lines", "proof_del_lines", True),
    ("raw proof bytes", "proof_raw_bytes", True),
    ("xz proof bytes", "proof_xz_bytes", True),
    ("drat core clauses", "drat_core_clauses", True),
    ("drat core lemmas", "drat_core_lemmas", True),
    ("drat lemmas", "drat_lemmas", True),
    ("drat resolution steps", "drat_res_steps", True),
    ("drat RAT lemmas in core", "drat_rat_core", True),
    ("drat redundant literals", "drat_redundant_lits", True),
    ("worker wall seconds", "worker_wall_s", False),
]


def metric_row(label, key, isint):
    s = A[key]
    if isint:
        vals = [n(s["sum"]), f"{s['mean']:,.1f}", f"{s['median']:,.1f}", f"{s['min']:,.1f}", f"{s['max']:,.1f}"]
    else:
        vals = [f4(s["sum"]), f4(s["mean"]), f4(s["median"]), f4(s["min"]), f4(s["max"])]
    return "| %s | %s | %s | %s | %s | %s |" % (label, vals[0], vals[1], vals[2], vals[3], vals[4])


METRIC_TABLE = "\n".join(metric_row(*row) for row in METRICS)

hard_rows = []
for r in range(5):
    xi, xxz, xconf, xsolve = XT[r]
    si, ssolve, sconf, sixz = TOPS[r]
    hard_rows.append("| %d | idx%d: %s B, %s conflicts, %s s | idx%d: %s s, %s conflicts, %s B |" % (
        r + 1, xi, n(xxz), n(xconf), f4(xsolve), si, f4(ssolve), n(sconf), n(sixz)))
HARD_TABLE = "\n".join(hard_rows)

sample15_table = "\n".join("| %d | %d | %s | %s | %s | %s / %s | %s | %s | SAT | UNSAT |" % (
    r["m"], r["idx"], n(r["nv"]), n(r["nclauses"]), n(r["base_clauses"]), n(r["x_aux"]), n(r["x_clauses"]),
    n(r["y_aux"]), n(r["y_clauses"])) for r in SAMPLES15)
cross_table = "\n".join("| %d | %d | %s | %d | %s | %s | yes |" % (
    r["m"], r["idx"], str(r["crossers"]).replace(" ", ""), r["nv"], n(r["nclauses"]), n(r["base_clauses"])) for r in SAMPLES15)

RATIO = HARD_XZ / float(A["proof_xz_bytes"]["int_sum"]) * 100.0
NEXTSOLVE = TOPS[1] if len(TOPS) > 1 else None
NEXTXZ = XT[1] if len(XT) > 1 else None
if SAME_HARD:
    hard_para = ("The solve-hardest tuple idx%d (m=%d) is also the largest-xz tuple: it accounts for %.2f%% of stored xz bytes "
                 "and %s s of the %s s solve total. Excluding it, the next largest solve is %s s (idx%d) and the next largest xz is %s B (idx%d)." % (
                     HARD, HARD_M, RATIO, f4(HARD_SOLVE), f4(HARD_TOTAL_SOLVE), f4(NEXTSOLVE[1]), NEXTSOLVE[0], n(NEXTXZ[1]), NEXTXZ[0]))
else:
    hard_para = ("The solve-hardest tuple is idx%d (m=%d): %s s, %s conflicts, xz %s B (%.2f%% of stored xz). "
                 "The largest-xz tuple is idx%d (m=%d): %s B, %s conflicts, solve %s s. "
                 "Next largest solve is %s s (idx%d); next largest xz is %s B (idx%d)." % (
                     HARD, HARD_M, f4(HARD_SOLVE), n(HARD_CONF), n(HARD_XZ), RATIO,
                     XTOPIDX, XTOP_M, n(XT[0][1]), n(XT[0][2]), f4(XT[0][3]),
                     f4(NEXTSOLVE[1]), NEXTSOLVE[0], n(NEXTXZ[1]), NEXTXZ[0]))

RA23 = AUD["round23_a20_authoritative_progress_final"]
OTHER = AUD["other_tuple_maps"]
sources_json = json.dumps(RA23["source_counts"])
rdist_json = json.dumps(AUD["r_distribution"])

# ------------------------------------------------------------------ README
lines_out = []
w = lines_out.append
w("# Round35 a15 DRAT: all 16,807 normalized partial-spread a=15 tuples machine-checked UNSAT")
w("")
w("Scratch worker record for task-166 (root curates the tracked durable record and cleans proof bodies). "
  "All artifacts of this round live only under gitignored `scratch/drat-a15-round35`; no tracked file was edited by this worker and no commit was made.")
w("")
w("## Final result")
w("")
w("| quantity | value |")
w("|---|---:|")
w("| tuples / indices | 16,807 (`0..16806`) |")
w("| `UNSAT_VERIFIED` ledger rows | **16,807 / 16,807** |")
w("| independent drat-trim `VERIFIED`, exit 0 | **16,807 / 16,807** |")
w("| SAT / proof failure / missing / bad attempts | **0 / 0 / 0 / 0** |")
w("| proof mode | **16,807 / 16,807 deletion-free additions-only** |")
w("| RAT core positive rows | **0** (sum RAT lemmas in core %s) |" % n(A["drat_rat_core"]["int_sum"]))
w("| solve sum | %s s (mean %s s, median %s s, max %s s idx%d) |" % (
    f4(A["solve_s"]["sum"]), f4(A["solve_s"]["mean"]), f4(A["solve_s"]["median"]), f4(A["solve_s"]["max"]), HARD))
w("| conflicts sum | %s (mean %s, max %s idx%d) |" % (
    n(A["conflicts"]["sum"]), f"{A['conflicts']['mean']:,.1f}", n(A["conflicts"]["max"]), A["top_conflicts"][0][0]))
w("| additions-only raw proof bytes | %s (%s) |" % (n(A["proof_raw_bytes"]["int_sum"]), mib(A["proof_raw_bytes"]["int_sum"])))
w("| xz-6 compressed proof bytes | %s (%s) |" % (n(A["proof_xz_bytes"]["int_sum"]), mib(A["proof_xz_bytes"]["int_sum"])))
w("| drat-trim time sum | %s s (mean %s s, median %s s, max %s s idx%d) |" % (
    f4(A["drat_time_s"]["sum"]), f4(A["drat_time_s"]["mean"]), f4(A["drat_time_s"]["median"]), f4(A["drat_time_s"]["max"]), A["top_drat_time_s"][0][0]))
w("| all-artifact integrity rehash | checked 16,807, bad **%d** |" % AI["bad_count"])
w("| deterministic fresh drat-trim sample | %d / %d VERIFIED, bad %d, %s s |" % (
    REV["reverified_ok"], REV["selected"], len(REV["bad"]), f"{float(REV['elapsed_s']):.2f}"))
w("| postaudit | 16,807/16,807 rows metadata-valid; %d/%d pre-run CNF snapshots equal worker CNFs |" % (
    POST["preflight_cnf_snapshot_rows"], len(PF["preflight_cnf_snapshot"]["rows"])))
w("")
w("Final aggregate/integrity: `full/results_summary_all.json`. Sorted ledger: `full/results_sorted.tsv` SHA256 `%s`. "
  "Completion-order ledger `full/results.tsv` has the same 16,807 rows (SHA256 `%s`)." % (
      S["results_sorted_sha256"], OUT_HASHES["full/results.tsv"]))
w("")
w("## Encoding")
w("")
w("Generalized the corrected tracked round34 target16 encoder (`w37-drat-a16-round34-20261227`) to target **a=15** (fixed tuple map and variable layout unchanged; target16 retained and byte-regressed; targets17-24 retained). Fixed tuple K=(1,13,19,a,b,c,d,e) is the same 16,807 crossers as rounds23-34. Let Skew0 be the 343 lines skew to line0 and C12 the m lines skew to line0 and every crosser (m=|C12| in {%s})." % m_list_text)
w("")
w("- `x_l` over the 343 lines of Skew0 encodes P\\{line0}: **exact cardinality 14 = a-1 = target-1** (fresh PySAT mtotalizer, bound 14, aux %s, %s clauses, top %s)." % (
    n(STRUCT["x_card_aux"]), n(STRUCT["x_card_clauses"]), n(STRUCT["x_top"])))
w("- `y_l` over the m lines of C12 encodes N_extra: **exact cardinality 7 = a-8 = target-8** (fresh mtotalizer bound 7 per m; aux %s..%s, clauses %s..%s)." % (
    n(Y_AUX_MIN), n(Y_AUX_MAX), n(Y_CL_MIN), n(Y_CL_MAX)))
w("- Variable layout: `1..343` x; `344..4035` x-cardinality auxiliaries; `4036..4035+m` y in sorted C12 order; then y-cardinality auxiliaries; `nv = 4035+m+y_aux(m) = 4985..5317`.")
w("- Constraints: **A** every point of Z0 (56 off-line0 points of the crossers) is on exactly one selected x-line; **B** exact x count 14; "
  "**C** at each of the 336 outside points AMO over its 7 x-lines, AMO over its y-lines, and mutual implications x_l -> OR y through p / y_m -> OR x through p "
  "(an outside point with no y candidate therefore yields unit not-x clauses); **D** not(x_l and y_l) for each l in C12; **E** exact y count 7, redundant by A-D and retained as propagation aid.")
w("- P={line0} union x and N=K union y then have **1+14=15** and **8+7=15** lines respectively. The general direct-selection correspondence (round22-33 reports; round34 a16 report; normalization WLOG for every partial-spread trade with a>=8, tracked round25 normalization audit) applies verbatim with target parameter 15. The equivalence is a mathematical argument plus this round's finite audits and SAT controls, not Lean-formalized.")
w("")
w("## Controls/audits (all OK)")
w("")
w("- `control_audit.log` / `control_audit.json`: **%d checks OK** (%s s). DIMACS-byte regressions, each on idx 0,1,100,7890,16806: "
  "target16 vs tracked round34 encoder; target17 vs tracked round33 encoder; target18 vs tracked round32 encoder; target19 vs tracked round31 encoder; target23 and target24 vs tracked round27 encoder; target22 vs tracked round28 encoder; target20 vs corrected tracked round29 encoder. "
  "For target15 at all ten m values (representative tuples 16,8,3,1,4,56,0,60,632,9219): actual x block equals fresh `CardEnc.equals(bound=14)` mtotalizer, y block equals fresh `CardEnc.equals(bound=7)`; "
  "**x count 14 SAT, counts 13 and 15 UNSAT** (three selections each); **y count 7 SAT, counts 6 and 8 UNSAT** (three selections each); joint cardinality blocks accept only (14,7) and reject (13,7),(15,7),(14,6),(14,8) in first/spread patterns. "
  "Fresh x blocks for target15 bound14, target16 bound15, target17 bound16 and target18 bound17 all have 3,692 auxiliaries and 20,705 clauses with top4035 but differ pairwise in content. "
  "As extra regressions, target16 semantic controls at all ten m pass with fresh bounds x=15 (15 SAT,14/16 UNSAT) and y=8 (8 SAT,7/9 UNSAT), joint (15,8) only; target17 semantic controls at all ten m pass with fresh bounds x=16 (16 SAT,15/17 UNSAT) and y=9 (9 SAT,8/10 UNSAT), joint (16,9) only; and target18 semantic controls at all ten m pass with fresh bounds x=17 (17 SAT,16/18 UNSAT) and y=10 (10 SAT,9/11 UNSAT), joint (17,10) only. "
  "Base clauses A,C,D are identical across targets15/16/17/18/19/20/22/23/24; for every m the target15 x and y blocks differ from each of the eight other targets, and likewise for the target16, target17 and target18 regression samples." % (CTL["checks"], f"{float(CTL['elapsed_s']):.2f}"))
w("- Only the two tracked round27 on-disk CNFs (`a23_idx0_mtotalizer.cnf`, `a24_idx7890_mtotalizer.cnf`) are earlier pilot-layout files and differ from final optimized encoder output "
  "(a23_idx0_mtotalizer.cnf: tracked %d bytes old pilot layout nclauses %d vs generated %d bytes nclauses %d; a24_idx7890_mtotalizer.cnf: tracked %d bytes old pilot layout nclauses %d vs generated %d bytes nclauses %d); "
  "the byte references for target23/24 regressions are the tracked round27 `encode.py` outputs, which match exactly." % (
      d23["tracked_bytes"], d23["tracked_pilot_layout_nclauses"], d23["generated_bytes"], d23["generated_nclauses"],
      d24["tracked_bytes"], d24["tracked_pilot_layout_nclauses"], d24["generated_bytes"], d24["generated_nclauses"]))
w("- `control_verify.log`: target24 idx7890 positive control SAT (%s s, %s conflicts) decoded P/N24 accepted by tracked round28 `verify_found.py` (partial spread, disjoint, equal incidence, pairwise skew). "
  "Decoded JSON `control_a24_idx7890_decoded.json` and verify input retained. Tracked round25 a24 FOUND witness also accepted under forced x/y projection and equals the tracked P,N sets. "
  "No target15 forced-projection positive witness is claimed: none is known (and all 16,807 target15 instances are the UNSAT claim); the positive satisfiability control is target24." % (
      f4(A24["wall_s"]), n(A24["stats"]["conflicts"])))
w("- `audit_tuples.log` / `audit_tuples.json`: geometry equals tracked round23/24/25 geom.txt; all 16,807 tuples checked (%s s). The tracked round23 ledger `progress_final.tsv` (SHA256 `%s`) is the same 16,807-tuple map used for a20: contiguous rows, found=0/capped=0/exactCalls=0 in every row, "
  "nodes sum %s, Dleaves sum %s, sources %s; encoder crossers mismatches **0** against round23 a20, round24 a21/a22 and round25 a23 ledgers. Tracked round25 `audit_report.json` regression_a20 matched 13/13 rows against round23." % (
      f"{float(AUD['elapsed_s']):.2f}", RA23["sha256"], n(RA23["nodes_sum"]), n(RA23["Dleaves_sum"]), sources_json))
w("- `preflight_round35.log` / `preflight_round35.json`: freshly computed target15 mtotalizer totals and recorded **76** deterministic pre-run CNF snapshots spanning the full index range and all ten m values (combined row-hash SHA256 `%s`)." % PF["preflight_cnf_snapshot"]["combined_sha256_of_ordered_row_hashes"])
w("- `postaudit_round35.log` / `postaudit_round35.json`: all 16,807 ledger rows have a15 additions-only proof paths, exact tuple crossers, the ten-value m distribution `%s`, expected nv distribution, `nv = 4035+m+y_aux(m)`, `nclauses = base_clauses+20,705+y_clauses(m)`, deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0, RAT core counts recorded; all 76 snapshot rows reproduce the worker's CNF SHA256/metadata exactly. Elapsed %s s." % (
      mdist_json, f"{float(POST['elapsed_s']):.2f}"))
w("- `summarize.log`: exhaustive distinct coverage, all statuses VERIFIED, every one of 16,807 stored `.xz` proofs re-read, xz SHA256 recomputed, decompressed raw SHA256/length recomputed, format ending in `0` with no deletion lines and exact addition-line count checked: **checked 16,807, bad 0**, no unexpected files.")
w("- `reverify_sample.log` / `full/reverify_sample.json`: deterministic %d-tuple sample (every 100th index plus preflight special/representative indices 0,1,2,3,4,8,16,56,60,100,632,7890,9219,16806 and top10 xz/solve/conflicts/drat-time indices) regenerated CNF from `encode.py`, required equality with worker `cnf_sha256`, verified xz/raw hashes, and ran a fresh drat-trim: **%d/%d VERIFIED, bad 0**, %s s." % (
      REV["selected"], REV["reverified_ok"], REV["selected"], f"{float(REV['elapsed_s']):.2f}"))
w("")
w("## Full-run provenance and timing")
w("")
w("One uninterrupted detached run: PID %s started **%s JST** and ended **%s JST** (summary `full/%s`), elapsed **%s s = %s min**, **%d workers**, fresh bounded `ProcessPoolExecutor` **%d**-tuple chunks (at most %d tasks per pool generation; %d generations for 16,807 tuples), throughput **%.2f rows/s**, stored xz %s / raw %s, **0 alerts, 0 incomplete-chunk/retry lines** (`full/run_full.log`, run summary file)." % (
    PID, START_TIME, END_TIME, SUMP.name, f"{ELAPSED:.2f}", f"{ELAPSED / 60.0:.2f}", WORKERS, CHUNK, CHUNK // WORKERS, NCHUNKS, THROUGHPUT, mib(AI["total_xz_bytes"]), mib(AI["total_raw_bytes"])))
w("")
w("Before the full run, `full/run_pilot_idx0.log` records a separate single-worker pilot on idx0 (raw %s B, xz %s B, UNSAT_VERIFIED). The full run then rewrote `full/results.tsv` and atomically replaced the idx0 proof; only the full run's 16,807 rows are summarized/counted. No proof was counted unless CaDiCaL returned UNSAT and drat-trim returned exit0 + `s VERIFIED`." % (
    n(PILOT["raw_bytes_this_run"]), n(PILOT["stored_xz_bytes_this_run"])))
w("")
w("**Hardest tuple by solve time.** idx%d (m=%d): solve %s s, conflicts %s, drat-trim %s s, xz %s B (%.2f%% of stored xz bytes; %s s of the %s s solve total). See REPORT for top lists." % (
    HARD, HARD_M, f4(HARD_SOLVE), n(HARD_CONF), f4(HARD_DRAT), n(HARD_XZ), RATIO, f4(HARD_SOLVE), f4(HARD_TOTAL_SOLVE)))
w("")
w("## Proof checker provenance")
w("")
w("`drat-trim.c` is a copy of the tracked round34 source (SHA256 `%s`), equal to the tracked round33 `drat-trim.c` and to tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c`. "
  "Compiled locally with GCC 15.2.0: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary SHA256 `%s` (%s B). "
  "Smoke-tested on the tracked round27 pilot CNF+additions-only proof: `s VERIFIED` (`drat_trim_round27_pilot.log`; observed exit0). All claims use this binary on every target15 proof plus the fresh sample." % (
      SHAS["drat-trim.c"], DRAT_EXE_SHA, n(184530)))
w("")
w("## Scope and residual trust")
w("")
w("This is machine-checked DRAT for all 16,807 exact target15 CNFs: each fixed-tuple encoding is UNSAT, and under the direct-selection correspondence no normalized partial-spread trade of size a=15 exists. "
  "It is conditional on the prior tracked round22-25 normalization/sound-mix computation (WLOG for partial-spread trades with a>=8) producing exactly these 16,807 tuples, the mathematical soundness/completeness of the direct encoding plus this round's finite audits and a24 controls, and trusting PySAT's mtotalizer, CaDiCaL 1.9.5, PySAT proof conversion, xz/lzma, drat-trim and OS hashing. "
  "It is not a Lean/Coq formalization and does not reprove round23's backtracking certificate nor the already tracked a16, a17, a18, a19, a20, a21, a22 and a23 DRAT results (rounds27-34, including round34's a16 run); it adds machine-checked DRAT coverage for a=15 and does not improve the conditional minimum trade size beyond the existing a24 example. Proof bodies are reproducible from the scripts but retained only in scratch pending root curation/cleanup.")
w("")
w("## Scratch file map")
w("")
w("- Encoder/runners: `encode.py`, `run_all.py`, `summarize.py`, `reverify_sample.py`, `preflight_round35.py`, `postaudit_round35.py`, `render_reports_round35.py`; controls/audits: `control_audit.py`, `audit_tuples.py`, `verify_found.py`, `common.py`; checker: `drat-trim.c`, `drat-trim.exe` (compiled in scratch from tracked source).")
w("- Results: `full/results.tsv` (completion order), `full/results_sorted.tsv` (idx order), `full/results_summary_all.json`, `full/reverify_sample.json`, `full/run_full.log`, `full/run_summary_*.json`, `full/proofs/a15_idx00000..16806.additions.drat.xz` (16,807 files).")
w("- Logs/reports: `control_audit.log/json`, `control_verify.log`, `control_a24_idx7890_decoded.json`, `control_a24_idx7890_verify_input.json`, `audit_tuples.log/json`, `preflight_round35.log/json`, `postaudit_round35.log/json`, `summarize.log`, `reverify_sample.log`, `drat_trim_round27_pilot.log`, `drat_compile.log`, `README.md`, `REPORT.md`.")
hashes_list = [
    ("encode.py", SHAS["encode.py"]), ("run_all.py", SHAS["run_all.py"]), ("summarize.py", SHAS["summarize.py"]),
    ("reverify_sample.py", SHAS["reverify_sample.py"]), ("postaudit_round35.py", SHAS["postaudit_round35.py"]),
    ("preflight_round35.py", SHAS["preflight_round35.py"]), ("control_audit.py", SHAS["control_audit.py"]),
    ("audit_tuples.py", SHAS["audit_tuples.py"]), ("render_reports_round35.py", SHAS["render_reports_round35.py"]),
    ("drat-trim.c", SHAS["drat-trim.c"]), ("verify_found.py", SHAS["verify_found.py"]), ("common.py", SHAS["common.py"]),
    ("drat-trim.exe", DRAT_EXE_SHA),
    ("full/results_sorted.tsv", OUT_HASHES["full/results_sorted.tsv"]), ("full/results.tsv", OUT_HASHES["full/results.tsv"]),
    ("full/results_summary_all.json", OUT_HASHES["full/results_summary_all.json"]),
    ("full/reverify_sample.json", OUT_HASHES["full/reverify_sample.json"]),
    ("full/run_full.log", OUT_HASHES["full/run_full.log"]), ("full/" + SUMP.name, OUT_HASHES["full/" + SUMP.name]),
    ("postaudit_round35.json", OUT_HASHES["postaudit_round35.json"]), ("control_audit.json", OUT_HASHES["control_audit.json"]),
    ("audit_tuples.json", OUT_HASHES["audit_tuples.json"]), ("preflight_round35.json", OUT_HASHES["preflight_round35.json"]),
]
w("- SHA256 at report render time: " + ", ".join("`%s` `%s`" % (name, h) for name, h in hashes_list) + ".")
w("")

# ------------------------------------------------------------------ REPORT
rl = []
r = rl.append
r("# Round35 report: machine-checked DRAT for all 16,807 target15 partial-spread tuple encodings")
r("")
r("## 1. Result")
r("")
r("For **all 16,807** normalized crosser tuples `idx=0..16806` (same tuple ordering as tracked rounds23-34), the fixed-tuple direct CNF for target **a=15** "
  "with exact x-cardinality bound **a-1=14** over the 343 lines skew to line0 and exact y-cardinality bound **a-8=7** over the tuple's m C12 lines was solved **UNSAT** by PySAT CaDiCaL 1.9.5 with proof logging. "
  "Each trace was reduced to its additions-only (deletion-free) DRAT trace, xz-compressed at preset 6 and retained under `full/proofs/`. "
  "A locally compiled drat-trim from tracked source checked every retained proof against the exact DIMACS CNF CaDiCaL saw: **16,807/16,807 `s VERIFIED`, exit 0, 0 RAT lemmas in any core, 0 failures, 0 missing, 0 SAT**.")
r("")
r("| metric | total | mean | median | min | max |")
r("|---|---:|---:|---:|---:|---:|")
r(METRIC_TABLE)
r("")
r("Proof line counts include CaDiCaL's deletion lines (recorded from the raw solver trace); the stored/checked proof is the deletion-free subsequence of addition lines. "
  "The certificates are the 16,807 xz files totalling **%s bytes (%s)** raw %s bytes (%s)." % (
      n(A["proof_xz_bytes"]["int_sum"]), mib(A["proof_xz_bytes"]["int_sum"]), n(A["proof_raw_bytes"]["int_sum"]), mib(A["proof_raw_bytes"]["int_sum"])))
r("")
r("### Hardest tuples")
r("")
r("| rank | top xz bytes (idx, xz, conflicts, solve_s) | top solve_s (idx, solve, conflicts, xz) |")
r("|---:|---|---|")
r(HARD_TABLE)
r("")
r(hard_para)
r("")
r("### Distributions")
r("")
r("- m=|C12| -> tuples: `%s`" % mdist_json)
r("- nv -> tuples: `%s`" % nvdist_json)
r("- proof_mode: `%s`; drat_status: `%s`; drat_exit: `%s`; status: `%s`" % (
    A["proof_mode_counts"], A["drat_status_counts"], A["drat_exit_counts"], S["status_counts"]))
r("- RAT core positive rows: %d; sum drat_rat_core = %s (every verified proof core is RUP-only)" % (
    A["rat_core_positive_rows"], n(A["drat_rat_core"]["int_sum"])))
r("")
r("## 2. Target15 encoding and why it corresponds to a=15 trades")
r("")
r("The geometry is W(3,7) with 400 points and 400 lines of 8 points, imported from tracked `w37-quotient-exact-20261207/quotient.py` exactly as in rounds23-34. "
  "A fixed tuple K=(1,13,19,a,b,c,d,e) selects the 8 N-lines crossing line0: lines1,13,19 cut line0 at points0,1,2; the remaining five independently pick one of seven lines through each of points3..7 (lines 22..28,29..35,36..42,43..49,50..56), giving 7^5=16,807 pairwise-skew crossers. Z0 is the 56 points on K off line0. Skew0 is the 343 lines skew to line0. C12 is the set of Skew0 lines skew to all eight crossers; its size m depends only on the tuple and takes the ten values in the distribution above.")
r("")
r("Boolean variables: `x_l` for l in Skew0 (line l belongs to P besides line0) and `y_l` for l in C12 (line l belongs to N extra). Auxiliary variables come only from PySAT's mtotalizer cardinality encodings and are ignored when decoding.")
r("")
r("Clauses of `encode.build_instance(15, idx)`:")
r("")
r("| id | constraint | role |")
r("|---|---|---|")
r("| A | for each p in Z0: at least one and at most one `x_l` among the 7 positive candidates through p | exact-one cover of Z0 |")
r("| B | fresh `CardEnc.equals(x_1..x_343, bound=14, top_id=343, mtotalizer)` | exact x count a-1=14 |")
r("| C | for each p outside line0 union Z0 (336 points): AMO over the 7 x-lines through p; AMO over the y-lines through p; `x_l -> OR_{y through p} y` for each x-line; `y -> OR_{x through p} x` for each y-line | equal incidence away from Z0; empty y-pencil gives unit not-x_l |")
r("| D | `not x_l or not y_l` for each l in C12 | P and N disjoint |")
r("| E | fresh `CardEnc.equals(y_l : l in C12, bound=7, top_id=4035+m, mtotalizer)` | exact y count a-8=7 (redundant consequence of A-D, kept as propagation aid) |")
r("")
r("With P={line0} union {l in Skew0 : x_l} and N=K union {l in C12 : y_l}, B and E give |P|=1+14=15 and |N|=8+7=15.")
r("")
r("**Forward (trade -> assignment).** In a normalized partial-spread trade (line0 in P, |P|=|N|=15, pairwise skew within each side, equal point incidence, N crossing line0 exactly in K), every other P line is skew to line0 and hence in Skew0. "
  "Put x_l=1 iff l is in P besides line0, and y_l=1 iff l is in N and l is not a crosser. Each point of Z0 lies on its unique crosser in N, so equal incidence gives exactly one selected x-line through it (A); |P|-1=14 gives B. "
  "Any other N line is skew to all K and to line0, hence lies in C12, and |N|-8=7 gives E. At an outside point each side is on at most one of its lines, and equal incidence forces the two 0/1 counts to coincide, giving all implications and AMOs of C. Disjointness of P,N gives D. This direction is the general direct-selection correspondence for normalized partial-spread trades with a>=8 from the prior round reports.")
r("")
r("**Backward (assignment -> trade).** Any assignment satisfying A-D with E defines P,N of size15 by B,E. Within P, x-lines are skew to line0; two x-lines cannot meet at Z0 by the AMO in A, nor at an outside point by the AMO in C, so P is a partial spread. "
  "Within N, K is pairwise skew; y-lines lie in C12 and are skew to line0 and all K; two y-lines cannot meet outside by the AMO in C and cannot meet at Z0 or line0 because C12 avoids both, so N is a partial spread. "
  "The only possible common line of P and N is a line of C12 selected in both x and y, excluded by D; line0 is not in N and K is not in P. Incidence counts agree on line0 (one line from each side), on Z0 (one from A versus the unique crosser), and outside (C AMOs plus mutual implications force both counts to be 0 or both 1). "
  "E is even redundant: summing outside-point incidences gives 8|y|=8*14-56=112-56=56=8*7, but bound7 is retained explicitly as a propagation aid.")
r("")
r("For a=15 the numbers are 1+14=15 and 8+7=15 lines; this is the general direct-selection correspondence proved in prior round reports with parameter a, specialized to one x-line and one y-line fewer than target16 (two fewer than target17). The equivalence is a paper argument plus finite audits/controls on the actual target15 CNF, not a proof-assistant formalization.")
r("")
r("The normalization P0=line0 and N containing lines1,13,19 crossing line0 at points0,1,2 is the tracked round22-25 WLOG reduction. Tracked `w37-audit-backtrack-round25-20261227/normalization_check_result.json` records `checked_expected_orders: true` and concludes WLOG for every partial-spread trade with a>=8; a=15 meets this precondition. That normalization and the tracked round23 tuple-map computation are inputs to, not consequences of, this round's DRAT certificates.")
r("")
r("## 3. Controls, semantic tests and independent audits")
r("")
r("### 3.1 Exact-byte encoder regressions (`control_audit.py`)")
r("")
r("On idx 0,1,100,7890,16806, scratch `encode.py` generated DIMACS bytes identical to the tracked references: target16 equals tracked round34 `encode.py` (the immediately prior round); target17 equals tracked round33 `encode.py`; target18 equals tracked round32 `encode.py`; target19 equals tracked round31 `encode.py`; target23 and target24 equal tracked round27 `encode.py`; target22 equals tracked round28; target20 equals corrected tracked round29. Each of the 40 target/sample regression comparisons records identical clauses, identical metadata and equal CNF SHA256. "
  "The round35 fenced bounds are `x_bound=target-1=14`, `y_bound=target-8=7`, while regression targets retain their prior values (16:15/8, 17:16/9, 18:17/10, 19:18/11, 20:19/12, 22:21/14, 23/24:22/15).")
r("")
r("Diagnostic on the only on-disk tracked reference CNFs: a23_idx0_mtotalizer.cnf is %d bytes (SHA256 `%s`, old pilot layout with nclauses %d) while the final encoder emits %d bytes (SHA256 `%s`, nclauses %d), first differing byte %s; this tracked round27 file predates the optimized layout and is not a byte reference. "
  "a24_idx7890_mtotalizer.cnf is %d bytes (SHA256 `%s`, old pilot layout with nclauses %d) while the final encoder emits %d bytes (SHA256 `%s`, nclauses %d), first differing byte %s. The target23/24 byte regressions against tracked round27 `encode.py` above are exact." % (
      d23["tracked_bytes"], d23["tracked_sha256"], d23["tracked_pilot_layout_nclauses"], d23["generated_bytes"], d23["generated_sha256"], d23["generated_nclauses"], d23["first_differing_byte"],
      d24["tracked_bytes"], d24["tracked_sha256"], d24["tracked_pilot_layout_nclauses"], d24["generated_bytes"], d24["generated_sha256"], d24["generated_nclauses"], d24["first_differing_byte"]))
r("")
r("### 3.2 Target15 cardinality blocks and semantics across all ten m values")
r("")
r("Representative tuples: %s. " % ", ".join("m%d idx%d" % (m, REP[m]) for m in M_VALUES))
r("For each m the target15 CNF was rebuilt, its x block compared literally with a fresh `CardEnc.equals(bound=14)` mtotalizer on literals 1..343 and its y block with a fresh `CardEnc.equals(bound=7)` mtotalizer on that tuple's m sorted C12 variables. "
  "Solving the extracted x block under complete x assignments: every one of 3 selections of size 14 is SAT with model x-count 14; every one of 3 selections of size 13 and 3 of size 15 is UNSAT. "
  "On the extracted y block: 3 selections of size 7 are SAT with model count 7; 3 of size 6 and 3 of size 8 are UNSAT. "
  "On the joint x+y blocks, (14,7) in two selection patterns is SAT with exact model counts (14,7); (13,7),(15,7),(14,6),(14,8) in two patterns are UNSAT. "
  "Base clauses A,C,D are identical across targets15,16,17,18,19,20,22,23,24 for each tuple while target15 x/y blocks differ from each of the eight other targets. "
  "Fresh x blocks for target15 bound14, target16 bound15, target17 bound16 and target18 bound17 all have 3,692 auxiliaries, 20,705 clauses and top4035 but differ pairwise in content (`target15_x_block_differs_from_target16=true`, `target15_x_block_differs_from_target17=true`, `target15_x_block_differs_from_target18=true`, `target16_x_block_differs_from_target17=true`, `target16_x_block_differs_from_target18=true`, `target17_x_block_differs_from_target18=true`).")
r("")
r("| m | idx | nv | clauses | base clauses | x aux (3,692) / x clauses (20,705) | y aux | y clauses | x14/y7 | x13,15 / y6,8 |")
r("|---:|---:|---:|---:|---:|---|---:|---:|---|---|")
r(sample15_table)
r("")
r("| m | idx | crossers | target15 nv | nclauses | base clauses | base identical targets15-20,22-24 |")
r("|---:|---:|---|---:|---:|---:|---|")
r(cross_table)
r("")
r("As additional regressions against the prior encoders, the **target16** CNF was rebuilt at all ten m values with fresh bounds x=15 and y=8: every x block equals fresh bound15, every y block equals fresh bound8, x15 is SAT while x14/x16 are UNSAT, y8 is SAT while y7/y9 are UNSAT, and joint (15,8) is accepted while (14,8),(16,8),(15,7),(15,9) are rejected (10 controls in `control_audit.json` under `target16_regression_samples`). "
    "Next, the **target17** CNF was independently rebuilt at all ten m values with fresh bounds x=16 and y=9: every x block equals fresh bound16, every y block equals fresh bound9, x16 is SAT while x15/x17 are UNSAT, y9 is SAT while y8/y10 are UNSAT, and joint (16,9) is accepted while (15,9),(17,9),(16,8),(16,10) are rejected (10 controls under `target17_regression_samples`). "
  "Finally, the **target18** CNF was rebuilt at all ten m values with fresh bounds x=17 and y=10: x17 SAT while x16/x18 UNSAT, y10 SAT while y9/y11 UNSAT, joint (17,10) accepted and (16,10),(18,10),(17,9),(17,11) rejected (10 controls under `target18_regression_samples`). "
  "Total **%d controls**, elapsed %s s." % (CTL["checks"], f"{float(CTL['elapsed_s']):.2f}"))
r("")
r("### 3.3 a24 positive control and forced projection")
r("")
r("Target24 idx7890 (m=101, nv5060, 36534 clauses) solved SAT with %s conflicts, %s decisions, %s propagations, %s restarts (%s s). Decoded P24 = `%s`; N24 = `%s`. "
  "The tracked round28 `verify_found.py` accepted the decoded certificate (partial spread, disjoint sides, equal point incidence histogram {0:208,1:192}, pairwise skew within both sides, normalization crossers). "
  "The tracked round25 FOUND witness JSON was also accepted by target24 under forced x/y assumptions and decoded to exactly the tracked P,N sets." % (
      n(A24["stats"]["conflicts"]), n(A24["stats"]["decisions"]), n(A24["stats"]["propagations"]), n(A24["stats"]["restarts"]), f4(A24["wall_s"]),
      ", ".join(map(str, A24["P"])), ", ".join(map(str, A24["N"]))))
r("")
r("No target15 forced-projection positive test was performed because no a15 SAT witness is known or expected: the full-run claim is that all 16,807 target15 instances are UNSAT. The satisfiability direction of the generalized encoder is exercised by target24 (both a fresh SAT model and a forced known witness). Explicitly recorded in `control_audit.json` as `target15_forced_projection.available = false`.")
r("")
r("### 3.4 Tuple/geometry audit (`audit_tuples.py`, all 16,807 tuples)")
r("")
r("- Geometry equals tracked round23/24/25 `geom.txt` in line order.")
r("- Tracked round23 tuple-map ledger `research/experiments/w37-partial-exhaustive-round23-20261227/progress_final.tsv` SHA256 `%s`: 16,807 idx-sorted contiguous rows; found=0, capped=0, exactCalls=0 every row; nodes sum %s and Dleaves sum %s equal its tracked results_summary; sources %s." % (
    RA23["sha256"], n(RA23["nodes_sum"]), n(RA23["Dleaves_sum"]), sources_json))
r("- `crossers_for_idx(idx)` mismatches **0** against round23 a20 progress_final, round24 a21 progress_final, round24 a22 progress_a22_final and round25 a23 progress_final. Tracked round25 audit_report regression_a20 (13 rows against round23) has ok and mismatches=[].")
r("- Per tuple: crossers pairwise skew; line0 intersection points exactly0..7 with1,13,19 at0,1,2; |Z0|=56; C12 equals Skew0 minus lines meeting Z0 and equals lines skew to all crossers; C12 avoids Z0/line0; every Z0 point has exactly7 positive x-candidates; every outside point has exactly7 x-candidates; total y incidences 8m. m distribution `%s`." % mdist_json)
r("- Positive-candidate r distribution `%s`; outside points with zero y candidates: %s point-tuple incidences in %s tuples (these yield the unit not-x clauses of C)." % (
    rdist_json, n(AUD["outside_points_with_zero_y_incidences"]), n(AUD["tuples_with_zero_y_point"])))
r("- Elapsed %s s; full JSON in `audit_tuples.json`." % f"{float(AUD['elapsed_s']):.2f}")
r("")
r("### 3.5 Preflight (`preflight_round35.py`)")
r("")
r("Fresh PySAT mtotalizer reference totals: x bound14 on 343 lits `top_id=343`: aux3692, clauses20,705, xtop4035. For each m, y bound7 on m lits `top_id=4035+m`:")
r("")
r("| m | y literals range | base_nv | y aux | y clauses | nv |")
r("|---:|---|---:|---:|---:|---:|")
r(ymap_table)
r("")
r("A deterministic **76-row** CNF snapshot (indices 0,263,526,...,16569 plus special1,2,3,4,8,16,56,60,100,632,7890,9219,16806) recorded exact DIMACS SHA256 and metadata before the run; combined ordered-row-hash SHA256 `%s`." % PF["preflight_cnf_snapshot"]["combined_sha256_of_ordered_row_hashes"])
r("")
r("## 4. Full-run execution and provenance")
r("")
r("Runner `run_all.py` (generalized from corrected tracked round34): each worker builds `encode.build_instance(15, idx)`, calls `Cadical195(bootstrap_with=clauses, with_proof=True)`, requires `False` (UNSAT), extracts deletion-free addition lines ending in `0`, writes DIMACS and proof to a per-process temp dir, runs `drat-trim.exe`, and only then xz-compresses and atomically stores the proof and emits a row. SAT writes `ALERT_SAT_idx*.json`, unknown `UNKNOWN_UNEXPECTED`, rejected proof `ALERT_PROOF_FAIL_idx*.json` + REJECTED artifacts, exception `ALERT_EXCEPTION_idx*.json`; none occurred.")
r("")
r("- Detached full run PID **%s**, launched %s JST; finished %s JST. One `ProcessPoolExecutor(max_workers=12)` is created fresh for each consecutive chunk of at most 300 tuples (average <=25 tasks per worker lifetime), so Windows process handle/temp accumulation cannot span chunks. Summary `full/%s`: `%s`." % (
    PID, START_TIME, END_TIME, SUMP.name, json.dumps({k: v for k, v in SRUN.items() if k != "bad_rows"})))
r("- Run log `full/run_full.log`: start line + %d progress lines + final END line; stderr `full/run_full.err.log` 0 bytes; no CHUNK/RETRY/ALERT/EXCEPTION lines; final ledger 16,807 contiguous distinct indices 0..16806 with all UNSAT_VERIFIED and drat VERIFIED exit0." % len(PROGRESS))
r("- Timing includes short single-core control/preflight/audit work overlapped early while the 12 proof workers ran; solve_s/drat_time_s/worker_wall_s are per-row wall durations recorded by workers. Total wall elapsed %s s, mean throughput %.2f rows/s, aggregate sum of solve_s %s s and drat trims %s s across parallel workers." % (
    f"{ELAPSED:.2f}", THROUGHPUT, f4(A["solve_s"]["sum"]), f4(A["drat_time_s"]["sum"])))
r("- The separate single-worker idx0 pilot (`full/run_pilot_idx0.log`, raw %s B, xz %s B, UNSAT_VERIFIED drat VERIFIED exit0) preceded and is superseded by the full run; `full/results.tsv` was reopened fresh and the idx0 proof replaced. No row/proof from a prior task was reused or counted." % (
    n(PILOT["raw_bytes_this_run"]), n(PILOT["stored_xz_bytes_this_run"])))
r("")
r("## 5. Post-run integrity")
r("")
r("1. **summarize.py**: validates 16,807 rows, statuses, drat statuses/exits, modes; sorts ledger; recomputes for every row xz file size and SHA256, lzma-decompresses, checks raw byte length and SHA256, ascii ending in `0`, no `d ` line, equal addition-line count, exact proof path; compares proof-file directory to expected set. "
  "Result: **checked 16,807, bad 0**, xz total %s B, raw total %s B, proof files %d, unexpected []. `results_sorted.tsv` SHA256 `%s`. Summary `full/results_summary_all.json` (integrity+aggregate elapsed %s s)." % (
      n(AI["total_xz_bytes"]), n(AI["total_raw_bytes"]), AI["proof_files_count"], S["results_sorted_sha256"], f"{float(S['artifact_integrity_elapsed_s']):.2f}"))
r("2. **reverify_sample.py**: selects %d indices = every 100th index over the full range plus preflight special/representative indices 0,1,2,3,4,8,16,56,60,100,632,7890,9219,16806 and top10 xz/solve/conflicts/drat-time indices. "
  "For each it regenerates the target15 CNF from `encode.py`, checks SHA256 equals worker `cnf_sha256`, checks stored xz SHA256, decompresses and checks raw SHA256 and terminating `0`, then runs a fresh drat-trim process on the regenerated CNF+proof. "
  "Result: **%d/%d VERIFIED, bad %d, %s s**; details `full/reverify_sample.json`." % (
      REV["selected"], REV["reverified_ok"], REV["selected"], len(REV["bad"]), f"{float(REV['elapsed_s']):.2f}"))
r("3. **postaudit_round35.py**: every row's crossers match tuple map; m distribution exact; nv/base_nv/card-clause contribution constant per m with fresh mtotalizer expectations; all proof paths `full/proofs/a15_idx%%05d.additions.drat.xz`, all deletion_free, UNSAT_VERIFIED, drat VERIFIED exit0, RAT core counts recorded nonnegative, raw>0, xz<=raw, add lines>0; "
  "all 76 preflight snapshot rows reproduce worker `cnf_sha256,nv,base_nv,nclauses,base_clauses,c12_count,crossers`; raw/sorted ledgers identical row-for-row; summary cross-checked. "
  "Result: **16807 rows OK, snapshot 76/76, errors 0, bad patterns 0**, %s s." % f"{float(POST['elapsed_s']):.2f}")
r("4. **RAT core**: sum of `drat_rat_core` = %s; positive rows %d. Every verified core is RUP-only." % (n(A["drat_rat_core"]["int_sum"]), A["rat_core_positive_rows"]))
r("")
r("## 6. drat-trim provenance and smoke")
r("")
r("- Source copied from tracked round34 `drat-trim.c`, SHA256 `%s`, identical to tracked round33 `drat-trim.c` and equal to tracked vendor `research/experiments/parabola-drat-trim-20261109/vendor/drat-trim.c` (upstream commit `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`)." % SHAS["drat-trim.c"])
r("- Compiled with `gcc (Rev8, Built by MSYS2 project) 15.2.0`: `gcc -std=c99 -O2 -Dgetc_unlocked=getc -o drat-trim.exe drat-trim.c`; scratch binary 184,530 B SHA256 `%s`. Its hash may differ from earlier scratch builds (same source hash and flags) because builds are path/toolchain-dependent; correctness is evidenced by the checker's `s VERIFIED` outputs on the tracked round27 pilot smoke and all 16,807 target15 proofs plus the fresh sample." % DRAT_EXE_SHA)
r("- Pilot smoke `drat_trim_round27_pilot.log`: tracked round27 `a23_idx0_mtotalizer.cnf` + `a23_idx0_additions_only.drat`, `s VERIFIED` (observed exit0). That tracked CNF is target23-shaped, not target15; it only smoke-tests the compiled checker. The target15 idx0 pilot is separately recorded in `full/run_pilot_idx0.log`.")
r("")
r("## 7. Trusted base and scope")
r("")
r("What is certified: for each of the 16,807 tuples, the exact target15 CNF listed by `encode.py` is UNSAT by a CaDiCaL proof checked independently by drat-trim. What bridges to mathematics: (i) tracked round22-25 WLOG normalization for partial-spread trades with a>=8 and the tracked round23 exhaustive tuple-map/sound-mix certificate; (ii) the direct-selection correspondence between target15 models and normalized partial-spread trades of size15; (iii) correctness of the tuple map/geometry (audited all 16,807); (iv) PySAT mtotalizer semantics (fresh-block checks and SAT/UNSAT boundary tests across all m, for target15 and the target16/target17/target18 regressions), CaDiCaL, proof conversion, xz integrity and drat-trim. "
  "Items (i),(ii),(iv) are trusted/paper-level, not machine-formalized. Consequently no normalized partial-spread trade with a=15 exists, conditional on this base. This round extends machine-checked DRAT coverage to a=15 (alongside the already tracked a16, a17, a18, a19, a20, a21, a22 and a23 DRAT results, including round34's a16 run); it does not change the existing conditional minimum trade size (a24 example), does not address nonpartial/asymmetric trades, and does not reprove fixed-Y0/new-2cover questions. "
  "Proof bodies are retained only in scratch until root curation/cleanup; compact ledgers/hashes/scripts/reports are the durable artifacts.")
r("")
r("## 8. Scratch artifacts and SHA256")
r("")
for name, h in hashes_list:
    r("- `%s`: `%s`" % (name, h))
r("")

(HERE / "README.md").write_text("\n".join(lines_out), encoding="utf-8", newline="\n")
(HERE / "REPORT.md").write_text("\n".join(rl), encoding="utf-8", newline="\n")
print("RENDERED README.md (%d bytes) REPORT.md (%d bytes)" % ((HERE / "README.md").stat().st_size, (HERE / "REPORT.md").stat().st_size))
print("README lines %d REPORT lines %d" % (len(lines_out), len(rl)))
