#!/usr/bin/env python3
"""W62 fast driver for p=3001, 4001 (same CNF, same budget, same k range).

The edge-clause reduction is computed once per prime (W57 lib.base_clauses);
the CNF for pair d=h-k is then W57 lib.cnf_for_d(base, d).  This is the same
clause set as parabola_half_bound.clauses_for_pair(p, edges, d); equivalence
is checked by w62_verify_fast_clauses.py.  Solver/pySAT/budget identical to
w62_compact_scan.py (Cadical195 solve_limited, conf_budget=10, proof recorded).
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "w57-c1-c2-attack-omp-20261206"))
sys.path.insert(0, str(HERE.parent / "structural-lemmas-2026-10-02/checks"))
from lib import base_clauses, cnf_for_d  # noqa: E402
from w62_compact_scan import EDGES, KMAX, BUDGET, load_edges_compact, summarize, sha256  # noqa: E402

OUT = HERE.parent / "cross-prime-k-window-20261118/output"


def work(p: int):
    from pysat.solvers import Cadical195
    h = (p - 1) // 2
    t0 = time.time()
    edges = load_edges_compact(EDGES[p])
    edge_seconds = round(time.time() - t0, 2)
    t0 = time.time()
    base = base_clauses(p, edges)
    base_seconds = round(time.time() - t0, 2)
    t_prime = time.time()
    rows = []
    for k in range(0, min(KMAX, h - 1) + 1):
        d = h - k
        t0 = time.time()
        cls = cnf_for_d(base, d)
        with Cadical195(bootstrap_with=cls, with_proof=True) as s:
            s.conf_budget = BUDGET
            r = s.solve_limited()
            conf = s.accum_stats().get("conflicts")
            pl = len(s.get_proof()) if r is False else None
        rows.append({"k": k, "d": d, "clauses": len(cls),
                     "status": "UNSAT" if r is False else ("SAT" if r else "UNKNOWN"),
                     "conflicts": conf, "proof_lines": pl,
                     "seconds": round(time.time() - t0, 3)})
    return p, rows, round(time.time() - t_prime, 2), edge_seconds, base_seconds, len(base), len(edges)


def main() -> int:
    import pysat
    primes = [int(x) for x in sys.argv[1].split(",")]
    for p in primes:
        start = datetime.now(timezone.utc).isoformat()
        _, rows, wall, edge_seconds, base_seconds, n_base, n_edges = work(p)
        s = summarize(rows)
        receipt = dict(
            s, p=p, h=(p - 1) // 2, sqrt_p=round(p ** 0.5, 6),
            edges_file=str(EDGES[p].relative_to(HERE.parent)),
            edges_lines=n_edges,
            edges_sha256=sha256(EDGES[p]),
            km_range=[0, min(KMAX, (p - 1) // 2 - 1)],
            budget_conflicts=BUDGET,
            status_counts={"UNSAT": s["cheap_n"], "SAT": s["SAT_n"],
                           "UNKNOWN": len(s["UNKNOWN_k"])},
            K1_max=s["K1_max"], K1_contig=s["K1_contig"],
            contig_break_k=s["contig_break_k"],
            contig_break_status_at_budget_10=s["contig_break_status"],
            K1_contig_over_sqrt=(round(s["K1_contig"] / p ** 0.5, 6)
                                 if s["K1_contig"] else None),
            base_clauses=n_base, scan_wall_seconds=wall,
            edges_load_seconds=edge_seconds, base_build_seconds=base_seconds,
            start_utc=start, end_utc=datetime.now(timezone.utc).isoformat(),
            solver=f"pysat {pysat.__version__} Cadical195, solve_limited, conf_budget={BUDGET}",
            driver="w62_fast_scan.py (W57 lib.base_clauses + cnf_for_d; same clauses_for_pair clause set)",
            rows=rows,
        )
        target = OUT / f"w62_k1_scan_{p}.json"
        target.write_text(json.dumps(receipt, indent=1) + "\n", encoding="utf-8")
        print(f"p={p} K1_max={s['K1_max']} K1_contig={s['K1_contig']} "
              f"ratio={s['K1_contig']/p**0.5:.4f} break_k={s['contig_break_k']} "
              f"({s['contig_break_status']}) UNKNOWN={len(s['UNKNOWN_k'])} "
              f"edges={n_edges} base={n_base} wall={wall}s -> {target}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
