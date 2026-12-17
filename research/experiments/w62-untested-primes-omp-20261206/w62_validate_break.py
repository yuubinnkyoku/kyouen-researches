#!/usr/bin/env python3
"""W62 supplementary: determine and validate the k = K1_contig + 1..K1+2 status.

The main scan uses solve_limited(conf_budget=10); a status it reports is
definitive (SAT model or UNSAT proof), but a hard instance can overshoot the
budget before the terminate callback fires, and an interrupted solve is
UNKNOWN.  Here each boundary k is re-solved without a conflict budget, and

  * if SAT: the model is reconstructed into an equality witness and checked
    against the forbidden-edge list (no forbidden quadruple fully selected),
  * if UNSAT: the DRAT proof length is recorded,
  * if the complete solve does not finish it is UNKNOWN, never UNSAT.

Usage: w62_validate_break.py <scan.json> <out.json>
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "structural-lemmas-2026-10-02/checks"))
sys.path.insert(0, str(HERE.parent / "w57-c1-c2-attack-omp-20261206"))
from parabola_half_bound import clauses_for_pair  # noqa: E402
from lib import _validate_model  # noqa: E402
from w62_k1_scan import EDGES, load_edges  # noqa: E402


def solve_full(p: int, edges, d: int) -> dict:
    from pysat.solvers import Cadical195

    clauses = clauses_for_pair(p, edges, d)
    t0 = time.time()
    with Cadical195(bootstrap_with=clauses, with_proof=True) as s:
        r = s.solve()                      # complete solve, no budget
        conf = s.accum_stats().get("conflicts")
        model = s.get_model() if r else None
        pl = len(s.get_proof()) if r is False else None
    status = "UNSAT" if r is False else ("SAT" if r else "UNKNOWN")
    return {"d": d, "clauses": len(clauses), "status": status,
            "conflicts": conf, "proof_lines": pl,
            "witness_ok": _validate_model(p, d, edges, model) if status == "SAT" else None,
            "seconds": round(time.time() - t0, 3)}


def main() -> int:
    scan = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = {}
    for key, val in scan.items():
        if key.startswith("_"):
            continue
        p, h, k1 = val["p"], (val["p"] - 1) // 2, val["K1_contig"]
        edges = load_edges(EDGES[p])
        rows = []
        for k in (k1, k1 + 1, k1 + 2):
            if not 0 <= k <= h - 1:
                continue
            row = {"k": k, **solve_full(p, edges, h - k)}
            rows.append(row)
            print(f"p={p} k={k} {row['status']} conf={row['conflicts']} "
                  f"pl={row['proof_lines']} witness_ok={row['witness_ok']} "
                  f"wall={row['seconds']}s", flush=True)
        out[str(p)] = {"K1_contig_from_scan": k1, "rows": rows,
                       "window_top_confirmed": (
                           rows[0]["status"] == "UNSAT"
                           and rows[1]["status"] != "UNSAT")}
    Path(sys.argv[2]).write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
