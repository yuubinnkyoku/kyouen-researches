#!/usr/bin/env python3
"""Round32 post-run audit: per-row target18 metadata + pre-run CNF snapshot.

Reads full/results_sorted.tsv (after summarize.py), full/results.tsv,
preflight_round32.json and full/results_summary_all.json. Checks for all 16,807
rows:
  * crossers equal encode.crossers_for_idx(idx);
  * c12_count m is one of the ten audited values with the audited distribution;
  * base_nv = x_top + m, nv = base_nv + y_aux(m), nclauses = base_clauses +
    x_card_clauses + y_card_clauses(m), using fresh PySAT mtotalizer counts from
    preflight (x exact bound17: aux3692/clauses20705; y exact bound10 per m);
  * proof paths are a18 additions-only names, all rows deletion_free,
    UNSAT_VERIFIED, drat VERIFIED exit0, RAT-core count recorded, positive raw/add lines,
    xz<=raw;
  * nv/base_nv/card-clause contribution constant for each m;
  * all 76 pre-run target18 CNF snapshot rows reproduce exactly the worker's
    cnf_sha256,nv,base_nv,nclauses,base_clauses,c12_count,crossers;
  * results.tsv and results_sorted.tsv contain the same verified rows and the
    summary reports 16,807 artifacts checked with bad_count 0.
Writes postaudit_round32.json.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import collections
import hashlib
import json
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
FULL = HERE / "full"
sys.path.insert(0, str(HERE))
import encode  # noqa: E402

N = 16807
EXPECTED_M = {96: 504, 98: 2016, 99: 3864, 100: 5292, 101: 3402, 102: 672,
              103: 504, 104: 504, 111: 48, 126: 1}


def sha_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load_tsv(p):
    lines = p.read_text().splitlines()
    hdr = lines[0].split("\t")
    rows = [dict(zip(hdr, l.split("\t"))) for l in lines[1:] if l.strip()]
    return hdr, rows


def main():
    t0 = time.time()
    pf = json.loads((HERE / "preflight_round32.json").read_text())
    struct = pf["target18_structural"]
    assert struct["x_bound"] == 17 and struct["y_bound"] == 10 and struct["x_lits"] == 343
    xcl = struct["x_card_clauses"]
    xaux = struct["x_card_aux"]
    xtop = struct["x_top"]
    assert xcl == 20705 and xaux == 3692 and xtop == 4035
    ymap = {int(k): v for k, v in struct["ymap"].items()}
    assert sorted(ymap) == sorted(EXPECTED_M)
    for m, ys in ymap.items():
        assert ys["bound"] == 10 and ys["base_nv"] == xtop + m and ys["ystart"] == xtop + 1
        assert ys["top"] == ys["base_nv"] + ys["aux"]

    hdr, rows = load_tsv(FULL / "results_sorted.tsv")
    assert len(rows) == N, len(rows)
    _, rows_raw = load_tsv(FULL / "results.tsv")
    assert len(rows_raw) == N, len(rows_raw)
    by_idx = {int(r["idx"]): r for r in rows}
    by_idx_raw = {int(r["idx"]): r for r in rows_raw}
    assert set(by_idx) == set(range(N)) == set(by_idx_raw), "ledger index coverage"
    same_ledger = all(by_idx[i] == by_idx_raw[i] for i in range(N))
    assert same_ledger, "results.tsv differs from results_sorted.tsv"

    errs = []
    mdist = collections.Counter()
    nvdist = collections.Counter()
    patterns = {}
    for i in range(N):
        r = by_idx[i]
        m = int(r["c12_count"])
        mdist[m] += 1
        nvdist[int(r["nv"])] += 1
        try:
            assert r["crossers"] == ",".join(map(str, encode.crossers_for_idx(i))), "crossers"
            assert m in ymap, "m unknown"
            ys = ymap[m]
            yaux, ycl, base_nv = ys["aux"], ys["clauses"], ys["base_nv"]
            assert int(r["base_nv"]) == base_nv == xtop + m, "base_nv"
            assert int(r["nv"]) == base_nv + yaux == ys["top"], "nv"
            assert int(r["nclauses"]) == int(r["base_clauses"]) + xcl + ycl, "nclauses"
            assert int(r["base_clauses"]) > 0, "base positive"
            assert r["status"] == "UNSAT_VERIFIED", "status"
            assert r["drat_status"] == "VERIFIED" and r["drat_exit"] == "0", "drat status"
            assert r["proof_mode"] == "deletion_free", "mode"
            assert int(r["drat_rat_core"]) >= 0, "RAT count"
            assert r["proof_file"] == "full/proofs/a18_idx%05d.additions.drat.xz" % i, "proof path"
            assert int(r["proof_raw_bytes"]) > 0, "raw"
            assert int(r["proof_xz_bytes"]) <= int(r["proof_raw_bytes"]), "xz<=raw"
            assert int(r["proof_add_lines"]) > 0, "add lines"
            assert int(r["proof_raw_bytes"]) > 0 and int(r["proof_xz_bytes"]) > 0
            patterns.setdefault(m, set()).add(
                (int(r["nv"]), int(r["base_nv"]), int(r["nclauses"]) - int(r["base_clauses"])))
        except AssertionError as e:
            errs.append([i, str(e)])
    assert not errs, errs[:10]

    # For each m, nv/base_nv/card-clause contribution must be constant across all rows.
    pat_bad = []
    for m, s in patterns.items():
        ys = ymap[m]
        want = {(ys["top"], ys["base_nv"], xcl + ys["clauses"])}
        if s != want:
            pat_bad.append([m, sorted(s), sorted(want)])
    assert not pat_bad, pat_bad
    assert dict(mdist) == EXPECTED_M, dict(mdist)
    expected_nv = {m: ymap[m]["top"] for m in ymap}
    expected_nvdist = dict(sorted(collections.Counter({nv: mdist[m] for m, nv in expected_nv.items()}).items()))
    assert dict(nvdist) == expected_nvdist, (dict(nvdist), expected_nvdist)
    assert sum(mdist.values()) == N

    # Pre-run CNF snapshots must exactly reproduce the worker's recorded CNF hashes/metadata.
    snap = pf["preflight_cnf_snapshot"]["rows"]
    assert len(snap) == pf["preflight_cnf_snapshot"]["count"] == 76
    snap_bad = []
    for s in snap:
        r = by_idx[s["idx"]]
        for k in ("cnf_sha256", "nv", "base_nv", "nclauses", "base_clauses"):
            if str(s[k]) != str(r[k]):
                snap_bad.append([s["idx"], k, s[k], r[k]])
        if int(r["c12_count"]) != s["m"]:
            snap_bad.append([s["idx"], "c12_count", s["m"], r["c12_count"]])
        if r["crossers"] != ",".join(map(str, s["crossers"])):
            snap_bad.append([s["idx"], "crossers", s["crossers"], r["crossers"]])
    assert not snap_bad, snap_bad[:10]

    # Cross-check summary report if present.
    ss_path = FULL / "results_summary_all.json"
    summary_check = {"checked": False}
    if ss_path.exists():
        ss = json.loads(ss_path.read_text())
        assert ss["target_a"] == 18 and ss["nn"] == 10 and ss["tuples_verified"] == N
        assert ss["all_unsat_verified"] and ss["failed_rows"] == 0
        ai = ss["aggregate"]["artifact_integrity"]
        assert ai["checked"] == N and ai["bad_count"] == 0 and ai["all_xz_and_raw_sha_match"]
        assert ai["total_xz_bytes"] == ss["aggregate"]["proof_xz_bytes"]["int_sum"]
        assert ai["total_raw_bytes"] == ss["aggregate"]["proof_raw_bytes"]["int_sum"]
        assert ai["proof_files_count"] == N and ai["unexpected_files"] == []
        summary_check = {"checked": True, "target_a": ss["target_a"], "nn": ss["nn"],
                         "tuples_verified": ss["tuples_verified"],
                         "artifact_integrity_checked": ai["checked"],
                         "artifact_integrity_bad": ai["bad_count"],
                         "total_xz_bytes": ai["total_xz_bytes"],
                         "total_raw_bytes": ai["total_raw_bytes"],
                         "results_sorted_sha256": ss["results_sorted_sha256"]}

    res = {
        "ok": True, "round": 32, "task": "task-153", "target_a": 18, "nn": 10,
        "bounds": {"x_sum_exact": 17, "y_sum_exact": 10},
        "rows_checked": N,
        "results_columns": hdr,
        "results_sha256": sha_file(FULL / "results_sorted.tsv"),
        "results_raw_sha256": sha_file(FULL / "results.tsv"),
        "results_and_sorted_same_rows": same_ledger,
        "crossers_all_match_tuple_map": True,
        "c12_count_distribution": dict(sorted(mdist.items())),
        "nv_distribution": dict(sorted(nvdist.items())),
        "expected_nv_by_m": {str(m): expected_nv[m] for m in sorted(expected_nv)},
        "expected_base_nv_by_m": {str(m): ymap[m]["base_nv"] for m in sorted(ymap)},
        "expected_y_clauses_by_m": {str(m): ymap[m]["clauses"] for m in sorted(ymap)},
        "expected_y_aux_by_m": {str(m): ymap[m]["aux"] for m in sorted(ymap)},
        "x_card_aux": xaux, "x_card_clauses": xcl, "x_top": xtop,
        "y_card_bound": 10,
        "per_m_metadata_constant": True,
        "proof_paths_all_a18_additions_only": True,
        "all_deletion_free": True,
        "rat_core_positive_rows": sum(1 for r in rows if int(r["drat_rat_core"]) > 0),
        "all_rat_core_zero": all(int(r["drat_rat_core"]) == 0 for r in rows),
        "preflight_cnf_snapshot_rows": len(snap),
        "preflight_cnf_snapshot_all_match_worker": True,
        "summary_check": summary_check,
        "errors": errs, "pattern_mismatches": pat_bad, "snapshot_mismatches": snap_bad,
        "elapsed_s": round(time.time() - t0, 2),
    }
    (HERE / "postaudit_round32.json").write_text(json.dumps(res, indent=1) + "\n")
    print("POSTAUDIT OK rows=%d mdist=%s nvdist=%s snapshot=%d/%d match; a18 paths+metadata all ok; RAT-positive rows=%d; elapsed=%.1fs" % (
        N, dict(sorted(mdist.items())), dict(sorted(nvdist.items())), len(snap), len(snap), res["rat_core_positive_rows"], res["elapsed_s"]))


if __name__ == "__main__":
    main()
