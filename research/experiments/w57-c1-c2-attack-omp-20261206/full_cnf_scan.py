#!/usr/bin/env python3
"""Full equality CNF scan for k=4..40 across primes.

This is the direct C1 cost measurement: build F(p,h-k) with the repository
generator, solve with a 100k-conflict budget, and record proof lines when
UNSAT.  SAT is a genuine counterexample to C1's universal refutation claim
for that k; UNKNOWN is not.
"""
from __future__ import annotations

import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "structural-lemmas-2026-10-02/checks"))
from lib import h_of, load_edges  # noqa: E402
from parabola_half_bound import clauses_for_pair  # noqa: E402
from run_full_scan import EDGES  # noqa: E402

BUDGET = 100_000
TIMEOUT = 60.0


def work(p: int):
    from pysat.solvers import Cadical195

    h = h_of(p)
    edges = load_edges(EDGES[p])
    rows = []
    for k in range(4, min(40, h - 1) + 1):
        d = h - k
        clauses = clauses_for_pair(p, edges, d)
        t0 = time.time()
        with Cadical195(bootstrap_with=clauses, with_proof=True) as s:
            s.conf_budget = BUDGET
            r = s.solve_limited()
            conf = s.accum_stats().get("conflicts")
            pl = len(s.get_proof()) if r is False else None
        rows.append({"k": k, "d": d, "clauses": len(clauses),
                     "status": "UNSAT" if r is False else ("SAT" if r else "UNKNOWN"),
                     "conflicts": conf, "proof_lines": pl,
                     "seconds": round(time.time() - t0, 3)})
    return p, rows


def main() -> int:
    primes = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [
        101, 131, 211, 251, 503, 787, 1019, 1283, 1511, 2003, 2011, 2207, 2531, 2647, 3251,
    ]
    out = {}
    with mp.Pool(min(len(primes), 8)) as pool:
        for p, rows in pool.imap_unordered(work, primes):
            out[str(p)] = rows
            sat = [r["k"] for r in rows if r["status"] == "SAT"]
            unk = [r["k"] for r in rows if r["status"] == "UNKNOWN"]
            unsat = [r for r in rows if r["status"] == "UNSAT"]
            over = [r["k"] for r in unsat if (r["proof_lines"] or 0) > 100]
            print(f"p={p} SAT k={sat} UNKNOWN k={unk} UNSAT_n={len(unsat)} "
                  f"proof>100 k={over} max_pl={max((r['proof_lines'] or 0) for r in unsat) if unsat else None}",
                  flush=True)
    (HERE / "output/full_scan.json").write_text(json.dumps(out, indent=1) + "\n",
                                                encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
