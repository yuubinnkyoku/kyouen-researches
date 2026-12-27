#!/usr/bin/env python3
"""Round42 preflight: independent target8 structural metadata and CNF snapshots.

Fresly computes the mtotalizer blocks with PySAT CardEnc (x: 343 literals, exact
bound 7, top_id 343; y: m tuple literals, exact bound 0 = m unit clauses, zero
auxiliaries) and records expected
nv/base_nv/aux/clause counts for every m value. Builds a deterministic snapshot
of target8 CNFs before the full proof run, recording nv/base_nv/nclauses/
base_clauses/m and the SHA256 of the exact DIMACS bytes, so postaudit_round42.py
can compare every snapshot row against the worker's recorded CNF hash/metadata.

Writes only preflight_round42.json in scratch/drat-a8-round42.
"""
from __future__ import annotations
import sys
sys.dont_write_bytecode = True
import hashlib
import json
import platform
import subprocess
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import encode  # noqa: E402
import pysat  # noqa: E402
from pysat.card import CardEnc, EncType  # noqa: E402

N = 16807
M_VALUES = [96, 98, 99, 100, 101, 102, 103, 104, 111, 126]
REP = {96: 16, 98: 8, 99: 3, 100: 1, 101: 4, 102: 56, 103: 0, 104: 60, 111: 632, 126: 9219}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def cnf_bytes(clauses, nv):
    return ("p cnf %d %d\n" % (nv, len(clauses)) +
            "".join(" ".join(map(str, c)) + " 0\n" for c in clauses)).encode("ascii")


def main():
    t0 = time.time()
    # Fresh x-cardinality block, target8 bound a-1=7.
    cx = CardEnc.equals(lits=list(range(1, 344)), bound=7, top_id=343, encoding=EncType.mtotalizer)
    xcl = len(cx.clauses)
    xtop = cx.nv
    xaux = xtop - 343
    print("preflight target8 fresh x bound7: x_aux=%d x_clauses=%d xtop=%d" % (xaux, xcl, xtop), flush=True)

    ymap = {}
    for m in M_VALUES:
        base_nv = xtop + m
        ystart = xtop + 1
        ylits = list(range(ystart, base_nv + 1))
        assert len(ylits) == m
        cy = CardEnc.equals(lits=ylits, bound=0, top_id=base_nv, encoding=EncType.mtotalizer)
        ymap[m] = {"m": m, "bound": 0, "ystart": ystart, "base_nv": base_nv,
                   "aux": cy.nv - base_nv, "clauses": len(cy.clauses), "top": cy.nv}
        assert cy.nv == base_nv and len(cy.clauses) == m and all(len(c) == 1 and c[0] < 0 for c in cy.clauses)
        print("preflight m=%3d fresh y bound0: base_nv=%d y_aux=%d y_clauses=%d nv=%d (all unit not-y)" % (
            m, base_nv, cy.nv - base_nv, len(cy.clauses), cy.nv), flush=True)

    # Deterministic pre-run CNF snapshot spanning the full index range.
    snap_idx = sorted(set(list(range(0, N, 263)) + [0, 1, 2, 3, 4, 8, 16, 56, 60, 100, 632, 7890, 9219, 16806]))
    assert all(0 <= i < N for i in snap_idx)
    rows = []
    for n, idx in enumerate(snap_idx):
        cl, meta = encode.build_instance(8, idx, "mtotalizer")
        m = meta["c12_count"]
        assert meta["target"] == 8 and meta["idx"] == idx and m in ymap
        assert meta["crossers"] == encode.crossers_for_idx(idx)
        b = cnf_bytes(cl, meta["nv"])
        ys = ymap[m]
        xa, xc = meta["card_x"]
        ya, yc = meta["card_y"]
        assert xa == xaux and xc == xcl and meta["xtop"] == xtop
        assert meta["ystart"] == ys["ystart"] and meta["base_nv"] == ys["base_nv"]
        assert ya == ys["aux"] and yc == ys["clauses"] and meta["nv"] == ys["top"]
        assert meta["nv"] == meta["base_nv"] + ya
        assert len(cl) == meta["nclauses"] == meta["base_clauses"] + xc + yc
        rows.append({"idx": idx, "m": m, "crossers": meta["crossers"],
                     "nv": meta["nv"], "base_nv": meta["base_nv"],
                     "nclauses": len(cl), "base_clauses": meta["base_clauses"],
                     "x_aux": xa, "x_clauses": xc, "y_aux": ya, "y_clauses": yc,
                     "cnf_bytes": len(b), "cnf_sha256": sha(b)})
        if (n + 1) % 10 == 0 or n + 1 == len(snap_idx):
            print("preflight CNF snapshot %d/%d idx=%d m=%d nv=%d clauses=%d elapsed=%.1fs" % (
                n + 1, len(snap_idx), idx, m, meta["nv"], len(cl), time.time() - t0), flush=True)
    assert len({r["idx"] for r in rows}) == len(rows) == len(snap_idx)
    assert sorted({r["m"] for r in rows}) == M_VALUES
    combined = sha("\n".join(r["cnf_sha256"] for r in rows).encode("ascii"))

    try:
        gcc_version = subprocess.run(["gcc", "--version"], capture_output=True, text=True).stdout.splitlines()[0]
    except Exception as e:  # noqa: BLE001
        gcc_version = "unavailable: " + repr(e)
    drat = HERE / "drat-trim.exe"
    res = {
        "round": 42, "task": "task-200", "target": 8,
        "bounds": {"x_sum_exact": 7, "y_sum_exact": 0},
        "environment": {"python": platform.python_version(), "platform": platform.platform(),
                        "pysat": getattr(pysat, "__version__", "unknown"), "gcc": gcc_version},
        "source_hashes": {name: sha_file(HERE / name) for name in
                          ("encode.py", "run_all.py", "preflight_round42.py", "drat-trim.c")},
        "source_hashes_note": "Hashes of the components fixed before the full run (encoder, runner, preflight, checker source). Post-run audit/report scripts are hashed at report render time.",
        "drat_trim_exe": {"sha256": sha_file(drat) if drat.exists() else None,
                          "bytes": drat.stat().st_size if drat.exists() else None},
        "target8_structural": {
            "x_bound": 7, "x_lits": 343, "x_top_id": 343, "x_top": xtop,
            "x_card_aux": xaux, "x_card_clauses": xcl,
            "y_bound": 0, "ymap": {str(m): ymap[m] for m in M_VALUES},
            "representative_idx_by_m": {str(m): REP[m] for m in M_VALUES},
            "expected_nv_by_m": {str(m): ymap[m]["top"] for m in M_VALUES},
            "expected_base_nv_by_m": {str(m): ymap[m]["base_nv"] for m in M_VALUES},
            "formulas": {"base_nv": "x_top + m = %d + m" % xtop,
                         "nv": "base_nv + y_aux(m)",
                         "nclauses": "base_clauses + x_card_clauses(%d) + y_card_clauses(m)" % xcl},
        },
        "preflight_cnf_snapshot": {
            "count": len(rows), "step": 263,
            "selection": "indices 0,263,526,...,16569 plus special 1,2,3,4,8,16,56,60,100,632,7890,9219,16806 (0 already in grid)",
            "combined_sha256_of_ordered_row_hashes": combined,
            "rows": rows,
        },
        "elapsed_s": round(time.time() - t0, 2),
    }
    (HERE / "preflight_round42.json").write_text(json.dumps(res, indent=1) + "\n")
    print("PREFLIGHT OK snapshot=%d rows combined_sha256=%s elapsed=%.2fs" % (
        len(rows), combined, res["elapsed_s"]), flush=True)


if __name__ == "__main__":
    main()
