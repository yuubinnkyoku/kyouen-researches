#!/usr/bin/env python3
"""W62 supplementary: resolve the status at the contiguity break k = K1+1.

The main scan (w62_k1_scan.py) uses the W57 budget of 10 conflicts.  Where
that returns UNKNOWN, the window top is not determined: UNKNOWN is not
evidence of UNSAT.  This script re-solves only the break k with a large
budget so that the log can state, per prime, whether the first non-cheap k is
SAT (window closed) or UNSAT-but-expensive (contiguity still holds beyond
K1_contig and the cheap budget was the limit).

Usage: w62_confirm_break.py <json from w62_k1_scan.py>
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "structural-lemmas-2026-10-02/checks"))
from parabola_half_bound import clauses_for_pair  # noqa: E402

sys.path.insert(0, str(HERE))
from w62_k1_scan import EDGES, load_edges  # noqa: E402

BIG = 5_000_000


def main() -> int:
    src, out_path = Path(sys.argv[1]), Path(sys.argv[2])
    scan = json.loads(src.read_text(encoding="utf-8"))
    result = {}
    for key, val in scan.items():
        if key.startswith("_"):
            continue
        p, h = val["p"], (val["p"] - 1) // 2
        edges = load_edges(EDGES[p])
        lo, hi = val["K1_contig"] + 1, val["K1_contig"] + 3
        rows = []
        for k in range(lo, hi + 1):
            from pysat.solvers import Cadical195

            t0 = time.time()
            clauses = clauses_for_pair(p, edges, h - k)
            with Cadical195(bootstrap_with=clauses, with_proof=True) as s:
                s.conf_budget = BIG
                r = s.solve_limited()
                conf = s.accum_stats().get("conflicts")
                pl = len(s.get_proof()) if r is False else None
            rows.append({"k": k, "status": "UNSAT" if r is False else ("SAT" if r else "UNKNOWN"),
                         "conflicts": conf, "proof_lines": pl,
                         "budget": BIG, "seconds": round(time.time() - t0, 3)})
            print(f"p={p} k={k} {rows[-1]['status']} conf={conf} pl={pl}", flush=True)
        result[str(p)] = {"K1_contig": val["K1_contig"],
                          "break_status_at_budget_10": val["contig_break_status"],
                          "rows": rows}
    out_path.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
