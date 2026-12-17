#!/usr/bin/env python3
"""W62 final measurement (W57 definition + enforced 10-conflict budget).

Same generator and CNF as W57:
  edges : forbidden_edges.cpp (exact integer det4 == 0)
  CNF   : W57 lib.base_clauses + lib.cnf_for_d, d = h - k
  window: k = 0..min(120, h-1)
  solver: pysat Cadical195, solve_limited, s.conf_budget(10) (method call)

W57 definitions (log 2026-12-06-c1-c2-window-conjectures-omp.md section 4):
  K1_max    : max k with UNSAT under the 10-conflict budget
  K1_contig : last k of the contiguous UNSAT run starting at k=4
              (the first non-UNSAT status ends the run; UNKNOWN is not UNSAT)
  template  : actual top window vs F(k, floor((k+4)/3)) (W57 m*(k), k>=20)
  K1_templ  : last k before the first template mismatch (>=20)

Receipts are written to
  research/experiments/cross-prime-k-window-20261118/output/
as w62_k1_scan_{p}_w57.json.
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

from lib import base_clauses, cnf_for_d, window_from_base, window_model  # noqa: E402
from w62_omp_measure import load_compact, quads  # noqa: E402

KMAX = 120
BUDGET = 10
OUT = HERE.parent / "cross-prime-k-window-20261118/output"
EDGES = {
    2003: HERE / "edges/edges_2003.txt",
    2371: HERE / "edges/edges_2371.txt",
    3001: HERE / "edges/edges_3001.txt",
    4001: HERE / "edges/edges_4001.txt",
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def mstar(k: int) -> int:
    # W57 section 1: m*(k) = floor((k+4)/3) for k=20..40; used near window top.
    return (k + 4) // 3


def measure(p: int) -> dict:
    from pysat.solvers import Cadical195

    h = (p - 1) // 2
    kmax = min(KMAX, h - 1)
    t0 = time.time()
    a = load_compact(EDGES[p])
    edges = quads(a)
    n_edges = len(a) // 4
    edges_load_seconds = round(time.time() - t0, 2)

    t0 = time.time()
    base = base_clauses(p, edges)
    base_build_seconds = round(time.time() - t0, 2)

    t_scan = time.time()
    rows = []
    for k in range(0, kmax + 1):
        d = h - k
        t0 = time.time()
        cls = cnf_for_d(base, d)
        with Cadical195(bootstrap_with=cls, with_proof=True) as s:
            s.conf_budget(BUDGET)
            r = s.solve_limited()
            conf = s.accum_stats().get("conflicts")
            pl = len(s.get_proof()) if r is False else None
        rows.append({
            "k": k, "d": d, "clauses": len(cls),
            "status": "UNSAT" if r is False else ("SAT" if r else "UNKNOWN"),
            "conflicts": conf, "proof_lines": pl,
            "seconds": round(time.time() - t0, 3),
        })
    scan_wall_seconds = round(time.time() - t_scan, 2)

    by_k = {r["k"]: r for r in rows}
    cheap = [r["k"] for r in rows if r["status"] == "UNSAT"]
    k1_max = max(cheap) if cheap else None
    k1_contig = 3
    k = 4
    while by_k.get(k, {}).get("status") == "UNSAT":
        k1_contig = k
        k += 1
    contig_break = {
        "k": k,
        "status": by_k.get(k, {}).get("status"),
        "conflicts": by_k.get(k, {}).get("conflicts"),
    }
    sat_first = next((r["k"] for r in rows if r["status"] == "SAT" and r["k"] >= 4), None)

    # W57 template window check: k = 20.. until first mismatch with F(k, m*(k)).
    t_tpl = time.time()
    tpl_checks = []
    first_mismatch = None
    for k in range(20, kmax + 1):
        W = mstar(k)
        d = h - k
        act = window_from_base(base, h, d, W)
        mod = window_model(k, W)
        match = act == mod
        tpl_checks.append({
            "k": k, "d": d, "W": W,
            "n_actual": len(act), "n_model": len(mod),
            "only_actual": len(act - mod), "only_model": len(mod - act),
            "match": match,
        })
        if not match:
            first_mismatch = k
            break
    template_seconds = round(time.time() - t_tpl, 2)
    k1_templ = (first_mismatch - 1) if first_mismatch is not None else kmax

    return {
        "p": p, "h": h, "sqrt_p": round(p ** 0.5, 6),
        "edges_file": str(EDGES[p].relative_to(HERE.parent)),
        "edges_lines": n_edges,
        "edges_sha256": sha256(EDGES[p]),
        "generator": "w62-untested-primes-omp-20261206/forbidden_edges.cpp "
                     "(exact integer det4==0, sum(t)==0 filter)",
        "cnf": "w57 lib.base_clauses + lib.cnf_for_d, d=h-k "
               "(same clause set as parabola_half_bound.clauses_for_pair; "
               "equivalence receipts: w62_clause_equivalence.json)",
        "solver": "pysat Cadical195, solve_limited, s.conf_budget(10) method call (enforced)",
        "budget_conflicts": BUDGET,
        "km_range": [0, kmax],
        "status_counts": {st: sum(1 for r in rows if r["status"] == st)
                          for st in ("UNSAT", "SAT", "UNKNOWN")},
        "K1_max": k1_max,
        "K1_contig": k1_contig,
        "contig_break_k": contig_break["k"],
        "contig_break_status": contig_break["status"],
        "contig_break_conflicts": contig_break["conflicts"],
        "first_SAT_k": sat_first,
        "K1_contig_over_sqrt": round(k1_contig / p ** 0.5, 6),
        "template_mstar": "floor((k+4)/3) for k>=20 (W57 section 1)",
        "template_first_mismatch_k": first_mismatch,
        "K1_templ": k1_templ,
        "template_checks": tpl_checks,
        "template_seconds": template_seconds,
        "edges_load_seconds": edges_load_seconds,
        "base_build_seconds": base_build_seconds,
        "scan_wall_seconds": scan_wall_seconds,
        "total_wall_seconds": round(edges_load_seconds + base_build_seconds
                                    + scan_wall_seconds + template_seconds, 2),
        "start_utc": None,
        "end_utc": None,
        "rows": rows,
    }


def main() -> int:
    import pysat
    primes = [int(x) for x in sys.argv[1].split(",")]
    for p in primes:
        start = datetime.now(timezone.utc).isoformat()
        rec = measure(p)
        rec["pysat_version"] = pysat.__version__
        rec["python_version"] = sys.version.split()[0]
        rec["start_utc"] = start
        rec["end_utc"] = datetime.now(timezone.utc).isoformat()
        out = OUT / f"w62_k1_scan_{p}_w57.json"
        out.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
        print(f"p={p} K1_max={rec['K1_max']} K1_contig={rec['K1_contig']} "
              f"ratio={rec['K1_contig_over_sqrt']:.4f} "
              f"break={rec['contig_break_k']}({rec['contig_break_status']}) "
              f"K1_templ={rec['K1_templ']} mismatch={rec['template_first_mismatch_k']} "
              f"UNSAT/SAT/UNKNOWN={rec['status_counts']['UNSAT']}/"
              f"{rec['status_counts']['SAT']}/{rec['status_counts']['UNKNOWN']} "
              f"scan_wall={rec['scan_wall_seconds']}s total={rec['total_wall_seconds']}s"
              f" -> {out}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
