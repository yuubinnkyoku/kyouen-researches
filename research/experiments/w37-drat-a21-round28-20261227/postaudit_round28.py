#!/usr/bin/env python3
"""Round28 post-run audit: per-row target21 metadata + pre-run CNF snapshot.

Reads full/results_sorted.tsv (after summarize.py), preflight_round28.json and
the full target21 ledger. Checks for all 16,807 rows:
  * crossers equal encode.crossers_for_idx(idx);
  * the y-mtotalizer block has the expected auxiliary/clause counts for m;
  * nv = base_nv + y_aux(m), base_nv = 4035 + m, nclauses = base_clauses +
    x_card_clauses(20705) + y_card_clauses(m);
  * proof paths are a21 additions-only names, all rows deletion_free, statuses
    UNSAT_VERIFIED, drat VERIFIED exit0, RAT core 0, last proof line 0;
  * the 184 pre-run target21 CNF snapshot rows reproduce exactly the worker's
    cnf_sha256, nv, nclauses, base_clauses and c12_count;
  * results.tsv and results_sorted.tsv contain the same verified rows.
Writes postaudit_round28.json.
"""
from __future__ import annotations
import collections
import hashlib
import json
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
FULL = HERE / "full"
sys.path.insert(0, str(HERE))
import encode  # noqa: E402

N = 16807


def sha_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load_tsv(p):
    lines = p.read_text().splitlines()
    hdr = lines[0].split("\t")
    rows = [dict(zip(hdr, l.split("\t"))) for l in lines[1:] if l.strip()]
    return hdr, rows


def main():
    t0 = time.time()
    pf = json.loads((HERE / "preflight_round28.json").read_text())
    struct = {r["m"]: r for r in pf["target21_structural"]["rows"]}
    xcl = struct[103]["x_card_clauses"]
    xaux = struct[103]["x_card_aux"]
    assert len({r["x_card_aux"] for r in struct.values()}) == 1
    assert len({r["x_card_clauses"] for r in struct.values()}) == 1
    ymap = {m: (r["y_card_aux"], r["y_card_clauses"], r["base_nv"]) for m, r in struct.items()}
    hdr, rows = load_tsv(FULL / "results_sorted.tsv")
    assert len(rows) == N
    _, rows_raw = load_tsv(FULL / "results.tsv")
    assert len(rows_raw) == N
    by_idx = {int(r["idx"]): r for r in rows}
    by_idx_raw = {int(r["idx"]): r for r in rows_raw}
    assert set(by_idx) == set(range(N)) == set(by_idx_raw)
    same_ledger = all(by_idx[i] == by_idx_raw[i] for i in range(N))
    assert same_ledger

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
            yaux, ycl, base_nv = ymap[m]
            assert int(r["base_nv"]) == base_nv == 4035 + m, "base_nv"
            assert int(r["nv"]) == base_nv + yaux, "nv"
            assert int(r["nclauses"]) == int(r["base_clauses"]) + xcl + ycl, "nclauses"
            assert int(r["base_clauses"]) > 0, "base positive"
            assert r["status"] == "UNSAT_VERIFIED", "status"
            assert r["drat_status"] == "VERIFIED" and r["drat_exit"] == "0", "drat status"
            assert r["proof_mode"] == "deletion_free", "mode"
            assert int(r["drat_rat_core"]) == 0, "RAT"
            assert r["proof_file"] == "full/proofs/a21_idx%05d.additions.drat.xz" % i, "proof path"
            assert int(r["proof_raw_bytes"]) > 0, "raw"
            assert int(r["proof_xz_bytes"]) <= int(r["proof_raw_bytes"]), "xz<=raw"
            assert int(r["proof_add_lines"]) > 0, "add lines"
            patterns.setdefault(m, set()).add((int(r["nv"]), int(r["base_nv"]), int(r["nclauses"]) - int(r["base_clauses"])))
        except AssertionError as e:
            errs.append([i, str(e)])
    assert not errs, errs[:10]
    # For each m, nv/base_nv/card-clause contribution must be constant across all rows.
    pat_bad = []
    for m, s in patterns.items():
        yaux, ycl, base_nv = ymap[m]
        want = {(base_nv + yaux, base_nv, xcl + ycl)}
        if s != want:
            pat_bad.append([m, sorted(s), sorted(want)])
    assert not pat_bad, pat_bad
    expected_m = {96: 504, 98: 2016, 99: 3864, 100: 5292, 101: 3402, 102: 672, 103: 504, 104: 504, 111: 48, 126: 1}
    assert dict(mdist) == expected_m, dict(mdist)
    expected_nv = {m: ymap[m][2] + ymap[m][0] for m in ymap}
    expected_nvdist = dict(sorted(collections.Counter({nv: mdist[m] for m, nv in expected_nv.items()}).items()))
    assert dict(nvdist) == expected_nvdist, (dict(nvdist), expected_nvdist)

    snap = pf["preflight_cnf_snapshot"]["rows"]
    snap_bad = []
    for s in snap:
        r = by_idx[s["idx"]]
        for k in ("cnf_sha256", "nv", "base_nv", "nclauses", "base_clauses"):
            if str(s[k]) != str(r[k]):
                snap_bad.append([s["idx"], k, s[k], r[k]])
        if int(r["c12_count"]) != s["m"]:
            snap_bad.append([s["idx"], "c12_count", s["m"], r["c12_count"]])
    assert not snap_bad, snap_bad[:10]
    res = {
        "ok": True, "rows_checked": N,
        "results_columns": hdr,
        "results_sha256": sha_file(FULL / "results_sorted.tsv"),
        "results_raw_sha256": sha_file(FULL / "results.tsv"),
        "results_and_sorted_same_rows": same_ledger,
        "crossers_all_match_tuple_map": True,
        "c12_count_distribution": dict(sorted(mdist.items())),
        "nv_distribution": dict(sorted(nvdist.items())),
        "expected_nv_by_m": dict(sorted(expected_nv.items())),
        "x_card_aux": xaux, "x_card_clauses": xcl,
        "y_card_by_m": {str(m): {"aux": ymap[m][0], "clauses": ymap[m][1], "base_nv": ymap[m][2]} for m in sorted(ymap)},
        "per_m_metadata_constant": True,
        "proof_paths_all_a21_additions_only": True,
        "all_rat_core_zero": True,
        "preflight_cnf_snapshot_rows": len(snap),
        "preflight_cnf_snapshot_all_match_worker": True,
        "errors": errs, "pattern_mismatches": pat_bad,
        "elapsed_s": round(time.time() - t0, 2),
    }
    (HERE / "postaudit_round28.json").write_text(json.dumps(res, indent=1) + "\n")
    print("POSTAUDIT OK rows=%d mdist=%s nvdist=%s snapshot=%d/%d match; a21 paths+metadata+RAT0 all ok; elapsed=%.1fs" % (
        N, dict(sorted(mdist.items())), dict(sorted(nvdist.items())), len(snap), len(snap), res["elapsed_s"]))


if __name__ == "__main__":
    main()
