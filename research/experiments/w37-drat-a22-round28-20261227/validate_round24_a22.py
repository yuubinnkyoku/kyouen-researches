#!/usr/bin/env python3
"""Validate the round28 target22 encoder against tracked round24 TARGET=22 NN=14.

Reads only tracked inputs and scratch/drat-a22-round28. No tracked writes.
Checks:
  1. tracked round24 a22 summary: target_a=22, NN=14, 16,807 complete, 0 found/capped;
  2. round24 progress_a22_final.tsv: hash, all 16,807 rows, crossers equal
     encode.crossers_for_idx(idx), found=0 and capped=0 for every row;
  3. our target22 cardinality bounds are exactly x=21 and y=14, matching
     round24 TARGET-1 and NN; x/y blocks equal fresh mtotalizer clauses;
  4. base clauses (A,C,D) are target-independent, identical between target22,
     target23 and target24 for representative tuples spanning all m=|C12|;
  5. if full/results_summary_all.json exists (post-run), the round28 ledger has
     all 16,807 UNSAT_VERIFIED rows and agrees with round24 row-by-row.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import collections, hashlib, json, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import encode
from pysat.card import CardEnc, EncType

D24 = ROOT / "research/experiments/w37-partial-general-round24-20261227"
D27 = ROOT / "research/experiments/w37-lrat-a23-round27-20261227"
OUT = {}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    t0 = time.time()
    checks = {}
    s24 = json.loads((D24 / "results_summary_a22.json").read_text())
    assert s24["target_a"] == 22 and s24["NN"] == 14
    assert s24["tuples_completed"] == 16807 and s24["tuples_expected"] == 16807
    assert s24["missing_count"] == 0 and s24["found_count"] == 0 and s24["tuples_capped"] == 0
    assert s24["all_rows_invariants_ok"] and s24["run_complete"]
    assert s24["exactCalls"] == 0 and s24["exactNodes"] == 0
    raw24 = (D24 / "progress_a22_final.tsv").read_bytes()
    assert sha(raw24) == s24["final_progress_sha256"], "round24 progress hash mismatch"
    lines = raw24.decode("ascii").splitlines()
    hdr = lines[0].split("\t")
    assert hdr == ["idx", "crossers", "nodes", "capped", "leavesByK", "completionsTried",
                   "Dleaves", "exactCalls", "exactNodes", "found", "source"], hdr
    rows = lines[1:]
    assert len(rows) == 16807, len(rows)
    mismatch, found_nonzero, capped_nonzero = [], [], []
    crossers24 = {}
    for row in rows:
        f = row.split("\t")
        assert len(f) == 11, len(f)
        idx = int(f[0])
        cr = [int(x) for x in f[1].rstrip(",").split(",")]
        crossers24[idx] = cr
        if encode.crossers_for_idx(idx) != cr:
            mismatch.append(idx)
        if int(f[9]) != 0:
            found_nonzero.append(idx)
        if int(f[3]) != 0:
            capped_nonzero.append(idx)
        assert "TARGET=22 NN=14" in f[10], (idx, f[10])
    assert sorted(crossers24) == list(range(16807))
    assert not mismatch and not found_nonzero and not capped_nonzero
    checks["round24"] = {
        "summary_target_a": s24["target_a"], "summary_NN": s24["NN"],
        "tuples_completed": s24["tuples_completed"], "found_count": s24["found_count"],
        "tuples_capped": s24["tuples_capped"], "exactCalls": s24["exactCalls"],
        "exactNodes": s24["exactNodes"], "progress_sha256": sha(raw24),
        "rows_checked": len(rows), "crossers_tuple_mapping_mismatches": len(mismatch),
        "rows_with_found_nonzero": len(found_nonzero), "rows_with_capped_nonzero": len(capped_nonzero),
        "all_rows_source_TARGET22_NN14": True,
    }

    # Bound arithmetic and exact cardinality blocks for target22.
    bx, by = 22 - 1, 22 - 8
    assert bx == 21 and by == 14 and by == s24["NN"]
    xclauses, xtop = encode._card_templates(22)
    fresh_x = CardEnc.equals(lits=list(range(1, 344)), bound=bx, top_id=343, encoding=EncType.mtotalizer)
    assert xclauses == [list(c) for c in fresh_x.clauses] and xtop == fresh_x.nv
    checks["bounds"] = {"target": 22, "x_bound": bx, "y_bound": by,
                        "x_top": xtop, "x_aux": xtop - 343, "x_clauses": len(xclauses),
                        "round24_NN": s24["NN"], "x_block_matches_fresh_mtotalizer_bound21": True}

    # One representative index per m=|C12| from the tracked round27 final ledger.
    ledger27 = (D27 / "full/results_sorted.tsv").read_text().splitlines()
    h27 = ledger27[0].split("\t")
    rep = {}
    for ln in ledger27[1:]:
        d = dict(zip(h27, ln.split("\t")))
        m = int(d["c12_count"])
        rep.setdefault(m, int(d["idx"]))
    assert len(rep) == 10 and sorted(rep) == [96, 98, 99, 100, 101, 102, 103, 104, 111, 126], sorted(rep)
    samples = []
    for m in sorted(rep):
        idx = rep[m]
        cl22, meta22 = encode.build_instance(22, idx, "mtotalizer")
        assert meta22["target"] == 22 and meta22["c12_count"] == m
        bc = meta22["base_clauses"]
        xa, xc = meta22["card_x"]
        ya, yc = meta22["card_y"]
        inst_x = cl22[bc:bc + xc]
        inst_y = cl22[bc + xc:bc + xc + yc]
        assert len(inst_x) == xc and xa == xtop - 343 and inst_x == xclauses
        yv = [meta22["yvar"][str(l)] for l in meta22["C12"]]
        fresh_y = CardEnc.equals(lits=yv, bound=by, top_id=meta22["base_nv"], encoding=EncType.mtotalizer)
        assert inst_y == [list(c) for c in fresh_y.clauses], (idx, m)
        assert ya == fresh_y.nv - meta22["base_nv"] and meta22["nv"] == fresh_y.nv, (
            "m", m, "idx", idx, "by", by, "ya", ya, "meta nv", meta22["nv"],
            "fresh nv", fresh_y.nv, "base", meta22["base_nv"], "fresh clauses", len(fresh_y.clauses))
        # Target independence of base clauses and target-specific difference of card blocks.
        cl23, meta23 = encode.build_instance(23, idx, "mtotalizer")
        cl24, meta24 = encode.build_instance(24, idx, "mtotalizer")
        assert meta22["base_clauses"] == meta23["base_clauses"] == meta24["base_clauses"]
        assert cl22[:bc] == cl23[:bc] == cl24[:bc]
        xblock23 = cl23[bc:bc + meta23["card_x"][1]]
        yblock23 = cl23[bc + meta23["card_x"][1]:bc + meta23["card_x"][1] + meta23["card_y"][1]]
        assert inst_x != xblock23 and inst_y != yblock23
        # Base clauses (A,C,D) depend only on tuple, not target; C12 count identical.
        assert meta22["c12_count"] == meta23["c12_count"] == meta24["c12_count"]
        samples.append({"m": m, "idx": idx, "base_clauses": bc, "nv": meta22["nv"],
                        "nclauses": len(cl22), "x_aux": xa, "x_clauses": xc,
                        "y_aux": ya, "y_clauses": yc,
                        "x_block_matches_bound21": True, "y_block_matches_bound14": True,
                        "base_identical_target22_23_24": True,
                        "x_block_differs_from_target23": True, "y_block_differs_from_target23": True})
        print("m", m, "idx", idx, "target22 nv", meta22["nv"], "clauses", len(cl22),
              "x", (xa, xc), "y", (ya, yc), "base", bc, "OK")
    checks["m_samples"] = samples

    # Optional post-run consistency with our round28 ledger.
    our_sum = HERE / "full/results_summary_all.json"
    if our_sum.exists():
        s28 = json.loads(our_sum.read_text())
        assert s28["target_a"] == 22 and s28["nn"] == 14 and s28["tuples_verified"] == 16807
        assert s28["all_unsat_verified"] and s28["failed_rows"] == 0
        sl = (HERE / "full/results_sorted.tsv").read_text().splitlines()
        h28 = sl[0].split("\t")
        assert len(sl) - 1 == 16807
        bad = []
        for ln in sl[1:]:
            d = dict(zip(h28, ln.split("\t")))
            idx = int(d["idx"])
            cr = [int(x) for x in d["crossers"].split(",")]
            if cr != crossers24[idx] or d["status"] != "UNSAT_VERIFIED" or d["drat_status"] != "VERIFIED" or d["drat_exit"] != "0":
                bad.append(idx)
        assert not bad, bad[:20]
        checks["round28_ledger_vs_round24"] = {
            "ledger_rows": 16807, "all_status_UNSAT_VERIFIED": True,
            "all_drat_VERIFIED_exit0": True, "crossers_mismatch_rows_vs_round24": len(bad),
            "agrees_with_round24_TARGET22_NN14_negative": True,
            "results_sorted_sha256": s28["results_sorted_sha256"],
        }
        print("ROUND28 LEDGER agrees with round24 on all 16,807 rows")
    else:
        checks["round28_ledger_vs_round24"] = {"checked": False, "reason": "full/results_summary_all.json not present yet"}
        print("round28 ledger not present yet; encoder/cardinality validation only")
    checks["elapsed_s"] = round(time.time() - t0, 2)
    checks["ok"] = True
    OUT.update(checks)
    (HERE / "validation_round24_a22.json").write_text(json.dumps(OUT, indent=1) + "\n")
    print("VALIDATION ROUND24 TARGET22 OK elapsed", checks["elapsed_s"], "s")


if __name__ == "__main__":
    main()
