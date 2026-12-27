#!/usr/bin/env python3
"""Aggregate + stored-artifact integrity audit for the round33 full a17 run.

Reads full/results.tsv (completion order), validates exhaustive distinct coverage
of indices 0..16806 and all VERIFIED statuses, writes full/results_sorted.tsv,
recomputes SHA256 of every stored compressed proof and of its decompressed
deletion-free DRAT bytes, and writes full/results_summary_all.json.

Round33: target a=17 (exact x count 16, exact y count 9); proof paths/ledger a17.
Artifact integrity is distributed over a bounded process pool; the per-proof checks,
totals and summary schema are identical to the single-threaded round31 checker.
"""
from __future__ import annotations
import collections
import concurrent.futures as cf
import hashlib
import json
import lzma
import os
import statistics
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
FULL = HERE / "full"
N = 16807
COLUMNS = None


def sha(b):
    return hashlib.sha256(b).hexdigest()


def stats(vals):
    vals = [float(x) for x in vals]
    return {"sum": round(sum(vals), 4), "mean": round(statistics.mean(vals), 4),
            "median": round(statistics.median(vals), 4), "min": round(min(vals), 4),
            "max": round(max(vals), 4)}


def _integrity_one(task):
    """Process-pool worker: rehash and lzma-check one stored additions-only proof."""
    i, proof_file, xz_bytes, xz_sha, raw_bytes, raw_sha, add_lines = task
    try:
        p = HERE / proof_file
        b = p.read_bytes()
        if len(b) != int(xz_bytes):
            return (i, "xz_size", 0, 0)
        if sha(b) != xz_sha:
            return (i, "xz_sha", 0, 0)
        raw = lzma.decompress(b)
        if len(raw) != int(raw_bytes):
            return (i, "raw_size", 0, 0)
        if sha(raw) != raw_sha:
            return (i, "raw_sha", 0, 0)
        txt = raw.decode("ascii")
        ls = txt.splitlines()
        if not ls or ls[-1] != "0" or any(x.startswith("d ") for x in ls):
            return (i, "format", 0, 0)
        if len(ls) != int(add_lines):
            return (i, "line_count", 0, 0)
        return (i, None, len(b), len(raw))
    except Exception as e:  # noqa: BLE001
        return (i, repr(e), 0, 0)


def main():
    global COLUMNS
    t0 = time.time()
    rp = FULL / "results.tsv"
    with open(rp, "r", newline="") as f:
        lines = f.read().splitlines()
    COLUMNS = lines[0].split("\t")
    rows = [dict(zip(COLUMNS, l.split("\t"))) for l in lines[1:] if l.strip()]
    assert len(rows) == N, len(rows)
    idxs = [int(r["idx"]) for r in rows]
    assert sorted(idxs) == list(range(N)), "index coverage failure"
    st = collections.Counter(r["status"] for r in rows)
    modes = collections.Counter(r["proof_mode"] for r in rows)
    dst = collections.Counter(r["drat_status"] for r in rows)
    exits = collections.Counter(r["drat_exit"] for r in rows)
    assert st == {"UNSAT_VERIFIED": N}, st
    assert dst == {"VERIFIED": N}, dst
    assert exits == {"0": N}, exits
    assert modes == {"deletion_free": N}, modes
    assert all(r["proof_file"] == "full/proofs/a17_idx%05d.additions.drat.xz" % int(r["idx"]) for r in rows)
    rows.sort(key=lambda r: int(r["idx"]))
    sp = FULL / "results_sorted.tsv"
    with open(sp, "w", newline="\n") as f:
        f.write("\t".join(COLUMNS) + "\n")
        for r in rows:
            f.write("\t".join(r[c] for c in COLUMNS) + "\n")

    intcols = ["c12_count", "nv", "base_nv", "nclauses", "base_clauses",
               "conflicts", "decisions", "propagations", "restarts",
               "proof_total_lines", "proof_add_lines", "proof_del_lines",
               "proof_raw_bytes", "proof_xz_bytes", "drat_core_clauses", "drat_clauses",
               "drat_core_lemmas", "drat_lemmas", "drat_res_steps", "drat_rat_core",
               "drat_redundant_lits"]
    floatcols = ["solve_s", "drat_time_s", "worker_wall_s"]
    agg = {}
    for c in intcols + floatcols:
        vals = [float(r[c]) for r in rows]
        s = stats(vals)
        s["int_sum"] = int(sum(vals)) if c in intcols else None
        agg[c] = s
    assert all(int(r["drat_rat_core"]) >= 0 for r in rows)
    agg["c12_count_distribution"] = dict(sorted(collections.Counter(int(r["c12_count"]) for r in rows).items()))
    agg["nv_distribution"] = dict(sorted(collections.Counter(int(r["nv"]) for r in rows).items()))
    agg["proof_mode_counts"] = dict(modes)
    agg["drat_status_counts"] = dict(dst)
    agg["drat_exit_counts"] = dict(exits)
    agg["rat_core_positive_rows"] = sum(1 for r in rows if int(r["drat_rat_core"]) > 0)
    agg["top_xz"] = [(int(r["idx"]), int(r["proof_xz_bytes"]), int(r["conflicts"]), float(r["solve_s"])) for r in sorted(rows, key=lambda r: int(r["proof_xz_bytes"]), reverse=True)[:10]]
    agg["top_solve_s"] = [(int(r["idx"]), float(r["solve_s"]), int(r["conflicts"]), int(r["proof_xz_bytes"])) for r in sorted(rows, key=lambda r: float(r["solve_s"]), reverse=True)[:10]]
    agg["top_conflicts"] = [(int(r["idx"]), int(r["conflicts"]), float(r["solve_s"]), int(r["proof_xz_bytes"])) for r in sorted(rows, key=lambda r: int(r["conflicts"]), reverse=True)[:10]]
    agg["top_drat_time_s"] = [(int(r["idx"]), float(r["drat_time_s"]), int(r["proof_xz_bytes"])) for r in sorted(rows, key=lambda r: float(r["drat_time_s"]), reverse=True)[:10]]

    # Stored-artifact integrity: every compressed proof exists, size/hash match,
    # decompressed raw bytes length/hash match and form a deletion-free DRAT trace ending in 0.
    bad = []
    total_xz = 0
    total_raw = 0
    checked = 0
    # Round33 scratch optimization (unchanged from round32): the per-proof read/lzma-decompress/hash checks
    # are independent, so distribute them over a bounded process pool. The checks,
    # totals, bad list ordering and summary schema are unchanged from the
    # single-threaded round31 summarize.py.
    tasks = [(int(r["idx"]), r["proof_file"], r["proof_xz_bytes"], r["proof_xz_sha256"],
              r["proof_raw_bytes"], r["proof_raw_sha256"], r["proof_add_lines"]) for r in rows]
    workers = min(12, os.cpu_count() or 1)
    print("summarize integrity pool workers=%d proofs=%d" % (workers, len(tasks)), flush=True)
    with cf.ProcessPoolExecutor(max_workers=workers) as ex:
        for processed, (i, why, nbx, nbr) in enumerate(ex.map(_integrity_one, tasks, chunksize=64), 1):
            if why is not None:
                bad.append([i, why])
            else:
                checked += 1
                total_xz += nbx
                total_raw += nbr
            if processed % 2000 == 0 or processed == len(tasks):
                print("summarize integrity processed=%d good=%d bad=%d elapsed=%.1fs" % (
                    processed, checked, len(bad), time.time() - t0), flush=True)
    pf = [p.name for p in (FULL / "proofs").iterdir() if p.is_file()]
    expected = {Path(r["proof_file"]).name for r in rows}
    unexpected = sorted(set(pf) - expected)
    agg["artifact_integrity"] = {"checked": checked, "bad_count": len(bad), "bad_first": bad[:20],
                                 "all_xz_and_raw_sha_match": len(bad) == 0 and checked == N,
                                 "total_xz_bytes": total_xz, "total_raw_bytes": total_raw,
                                 "proof_files_count": len(pf), "expected_files": N,
                                 "unexpected_files": unexpected[:50]}
    summary = {
        "round": 33, "task": "task-158", "target_a": 17, "nn": 10,
        "bounds": {"x_sum_exact": 16, "y_sum_exact": 9},
        "tuples_expected": N, "tuples_verified": N,
        "indices_min": 0, "indices_max": N - 1, "distinct_indices": len(set(idxs)),
        "all_unsat_verified": True, "failed_rows": 0,
        "status_counts": dict(st),
        "results_columns": COLUMNS,
        "results_sorted_sha256": sha(sp.read_bytes()),
        "aggregate": agg,
        "artifact_integrity_elapsed_s": round(time.time() - t0, 2),
    }
    (FULL / "results_summary_all.json").write_text(json.dumps(summary, indent=1) + "\n")
    print("SUMMARY OK tuples", N, "all UNSAT_VERIFIED; artifacts checked", checked, "bad", len(bad))
    print(json.dumps({k: agg[k] for k in ["conflicts", "solve_s", "proof_raw_bytes", "proof_xz_bytes", "drat_time_s", "drat_core_lemmas", "drat_lemmas", "drat_res_steps", "drat_rat_core"]}, indent=1))
    print("artifact_integrity", json.dumps(agg["artifact_integrity"]))
    print("c12 dist", agg["c12_count_distribution"])
    print("top_xz", agg["top_xz"][:5])
    print("top_solve_s", agg["top_solve_s"][:5])
    print("top_conflicts", agg["top_conflicts"][:5])


if __name__ == "__main__":
    main()
