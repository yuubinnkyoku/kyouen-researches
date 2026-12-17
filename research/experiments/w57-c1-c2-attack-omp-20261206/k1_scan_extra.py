#!/usr/bin/env python3
"""K1(p): largest k with a cheap refutation of F(p,h-k).

Cheap = UNSAT within 10 conflicts (recording proof lines as well).  SAT is
reported separately and is not a refutation.  UNKNOWN is not counted.
"""
from __future__ import annotations

import json
import multiprocessing as mp
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "structural-lemmas-2026-10-02/checks"))
from lib import h_of, load_edges  # noqa: E402
from parabola_half_bound import clauses_for_pair  # noqa: E402
from run_full_scan import EDGES  # noqa: E402

KMAX = 120
BUDGET = 10


def work(p: int):
    from pysat.solvers import Cadical195

    h = h_of(p)
    edges = load_edges(EDGES[p])
    rows = []
    for k in range(0, min(KMAX, h - 1) + 1):
        d = h - k
        clauses = clauses_for_pair(p, edges, d)
        with Cadical195(bootstrap_with=clauses, with_proof=True) as s:
            s.conf_budget = BUDGET
            r = s.solve_limited()
            conf = s.accum_stats().get("conflicts")
            pl = len(s.get_proof()) if r is False else None
        rows.append({"k": k, "status": "UNSAT" if r is False else ("SAT" if r else "UNKNOWN"),
                     "conflicts": conf, "proof_lines": pl})
    return p, rows


def main() -> int:
    primes = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [
        503, 787, 1019, 1283, 1511, 2003, 2011, 2207, 2531, 2647, 3251,
    ]
    out = {}
    with mp.Pool(min(len(primes), 4)) as pool:
        for p, rows in pool.imap_unordered(work, primes):
            cheap = [r["k"] for r in rows if r["status"] == "UNSAT"]
            sat = [r["k"] for r in rows if r["status"] == "SAT"]
            K1 = max(cheap) if cheap else None
            out[str(p)] = {"K1": K1, "rows": rows}
            ratio = f"{K1 / p ** 0.5:.3f}" if K1 is not None else "NA"
            print(f"p={p} K1={K1} sqrt={p ** 0.5:.3f} ratio={ratio} "
                  f"SAT_first={sat[:5]} cheap_n={len(cheap)}", flush=True)
    (HERE / "output/k1_scan_extra.json").write_text(json.dumps(out, indent=1) + "\n",
                                               encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
