#!/usr/bin/env python3
"""W62: K1_contig measurement for p=2371, 3001, 4001 (and reproduction p=2003).

Same generator, same CNF construction and same budget as W57's k1_scan.py:
  edges                 = forbidden_edges.cpp (exact integer det4 == 0)
  CNF                   = parabola_half_bound.clauses_for_pair(p, edges, d)
  d                     = h - k, h = (p-1)//2
  k range               = 0..min(120, h-1)
  solver                = Cadical195, conf_budget = 10, proof recorded

Definitions (W57 section 4.1):
  cheap k      : status UNSAT within the 10-conflict budget
  K1_max       : max cheap k
  K1_contig    : max K such that k=4..K are all UNSAT (first non-UNSAT ends)
  first_sat    : smallest k >= 4 with status SAT, if any

UNKNOWN is never treated as UNSAT.
"""
from __future__ import annotations

import json
import multiprocessing as mp
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "structural-lemmas-2026-10-02/checks"))
from parabola_half_bound import clauses_for_pair  # noqa: E402

KMAX = 120
BUDGET = 10

EDGES = {
    2003: HERE.parent / "w47-conjectures-omp-20261119/edges_2003.txt",
    2371: HERE / "edges/edges_2371.txt",
    3001: HERE / "edges/edges_3001.txt",
    4001: HERE / "edges/edges_4001.txt",
}


def load_edges(path: Path):
    with open(path, encoding="ascii") as f:
        return [tuple(int(x) for x in line.split()) for line in f if line.strip()]


def work(p: int):
    from pysat.solvers import Cadical195

    h = (p - 1) // 2
    edges = load_edges(EDGES[p])
    t_prime = time.time()
    rows = []
    for k in range(0, min(KMAX, h - 1) + 1):
        d = h - k
        t0 = time.time()
        clauses = clauses_for_pair(p, edges, d)
        with Cadical195(bootstrap_with=clauses, with_proof=True) as s:
            s.conf_budget = BUDGET
            r = s.solve_limited()
            conf = s.accum_stats().get("conflicts")
            pl = len(s.get_proof()) if r is False else None
        rows.append({"k": k, "d": d, "clauses": len(clauses),
                     "status": "UNSAT" if r is False else ("SAT" if r else "UNKNOWN"),
                     "conflicts": conf, "proof_lines": pl,
                     "seconds": round(time.time() - t0, 3)})
    return p, rows, round(time.time() - t_prime, 2)


def summarize(rows):
    cheap = [r["k"] for r in rows if r["status"] == "UNSAT"]
    sat = [r["k"] for r in rows if r["status"] == "SAT"]
    unk = [r["k"] for r in rows if r["status"] == "UNKNOWN"]
    by_k = {r["k"]: r for r in rows}
    kcontig = 3  # last k before the contiguous run starting at k=4
    k = 4
    while k in by_k and by_k[k]["status"] == "UNSAT":
        kcontig = k
        k += 1
    return {"K1_max": max(cheap) if cheap else None,
            "K1_contig": kcontig,
            "contig_break_k": k,
            "contig_break_status": by_k.get(k, {}).get("status"),
            "SAT_first": sat[0] if sat else None,
            "UNKNOWN_k": unk,
            "cheap_n": len(cheap),
            "SAT_n": len(sat)}


def main() -> int:
    primes = ([int(x) for x in sys.argv[1].split(",")]
              if len(sys.argv) > 1 else [2003, 2371, 3001, 4001])
    out = {}
    t_all = time.time()
    with mp.Pool(min(len(primes), 4)) as pool:
        for p, rows, wall in pool.imap_unordered(work, primes):
            s = summarize(rows)
            out[str(p)] = dict(s, p=p, sqrt_p=round(p ** 0.5, 4),
                               K1_contig_over_sqrt=(round(s["K1_contig"] / p ** 0.5, 4)
                                                    if s["K1_contig"] else None),
                               scan_wall_seconds=wall, budget=BUDGET,
                               kmax=KMAX, rows=rows)
            print(f"p={p} K1_max={s['K1_max']} K1_contig={s['K1_contig']} "
                  f"ratio={s['K1_contig'] / p ** 0.5:.4f} "
                  f"break_k={s['contig_break_k']} ({s['contig_break_status']}) "
                  f"UNKNOWN={len(s['UNKNOWN_k'])} wall={wall}s", flush=True)
    out["_meta"] = {"budget_conflicts": BUDGET, "kmax": KMAX,
                    "total_wall_seconds": round(time.time() - t_all, 2),
                    "generator": "forbidden_edges.cpp (exact integer det4==0)",
                    "cnf": "clauses_for_pair(p, edges, d), d=h-k",
                    "solver": "Cadical195 solve_limited, conf_budget=10"}
    target = HERE.parent / "cross-prime-k-window-20261118/output/w62_k1_scan.json"
    target.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {target}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
