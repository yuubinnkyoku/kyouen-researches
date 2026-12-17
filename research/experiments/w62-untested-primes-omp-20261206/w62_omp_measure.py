#!/usr/bin/env python3
"""W62 (omp): K1_contig for p=2371, 3001, 4001 with the W57 measurement.

Pipeline (same generator, CNF and k-window as W57 k1_scan.py):
  edges   : forbidden_edges.cpp (exact integer det4 == 0, sum(t)==0 filter)
  base    : w57 lib.base_clauses  (d-independent clauses)
  CNF(d)  : w57 lib.cnf_for_d(base, d),  d = h-k, h = (p-1)//2
  window  : k = 0..min(120, h-1)
  solver  : Cadical195, solve_limited, conf_budget = 10 (applied with the
            method call ``s.conf_budget(10)``, which is what actually sets the
            limit; assigning ``s.conf_budget = 10`` silently creates an
            instance attribute and leaves the solver unbudgeted).

Definitions:
  K1_max       : largest k with status UNSAT under the 10-conflict budget
  K1_budget    : largest K with k=4..K all UNSAT under that budget
  K1_contig    : largest K with k=4..K all UNSAT after resolving every budget
                 UNKNOWN at/above K1_budget by an unbudgeted solve.  This is
                 the W57 "upper end of the contiguous UNSAT window" value.
                 UNKNOWN is never promoted to UNSAT; if a boundary solve times
                 out the value stays at the last confirmed UNSAT k and the
                 receipt says so.
"""
from __future__ import annotations

import hashlib
import json
import multiprocessing as mp
import sys
import time
from array import array
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "w57-c1-c2-attack-omp-20261206"))
sys.path.insert(0, str(HERE.parent / "structural-lemmas-2026-10-02/checks"))

from lib import _validate_model, base_clauses, cnf_for_d  # noqa: E402
from parabola_half_bound import clauses_for_pair  # noqa: E402

KMAX = 120
BUDGET = 10
BOUNDARY_TIMEOUT = 180.0
OUT = HERE.parent / "cross-prime-k-window-20261118/output"

EDGES = {
    2003: HERE / "edges/edges_2003.txt",
    2371: HERE / "edges/edges_2371.txt",
    3001: HERE / "edges/edges_3001.txt",
    4001: HERE / "edges/edges_4001.txt",
}


def load_compact(path: Path) -> array:
    a = array("H")
    ext = a.extend
    with open(path, encoding="ascii") as f:
        for line in f:
            i, j, k, l = line.split()
            ext((int(i), int(j), int(k), int(l)))
    return a


def quads(a: array):
    for i in range(0, len(a), 4):
        yield (a[i], a[i + 1], a[i + 2], a[i + 3])


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _full_solve_worker(conn, p, d, k, clauses):
    from pysat.solvers import Cadical195
    t0 = time.time()
    try:
        with Cadical195(bootstrap_with=[list(c) for c in clauses],
                        with_proof=True) as s:
            r = s.solve()
            conf = s.accum_stats().get("conflicts")
            if r is True:
                rec = {"status": "SAT", "conflicts": conf,
                       "witness_ok": _validate_model(p, d, None, s.get_model())
                       if False else None, "seconds": round(time.time() - t0, 3)}
                rec["model"] = s.get_model()
            elif r is False:
                rec = {"status": "UNSAT", "conflicts": conf,
                       "proof_lines": len(s.get_proof()),
                       "seconds": round(time.time() - t0, 3)}
            else:
                rec = {"status": "UNKNOWN", "conflicts": conf,
                       "seconds": round(time.time() - t0, 3)}
    except Exception as e:  # noqa: BLE001
        rec = {"status": "UNKNOWN", "error": repr(e),
               "seconds": round(time.time() - t0, 3)}
    conn.send(rec)
    conn.close()


def full_solve(p, d, k, clauses, edges, timeout=BOUNDARY_TIMEOUT):
    """Unbudgeted solve in a child process so a hard timeout is possible."""
    ctx = mp.get_context("fork")
    parent, child = ctx.Pipe(duplex=False)
    proc = ctx.Process(target=_full_solve_worker,
                       args=(child, p, d, k, clauses), daemon=True)
    proc.start()
    child.close()
    rec = None
    if parent.poll(timeout):
        try:
            rec = parent.recv()
        except EOFError:
            rec = None
    if proc.is_alive():
        proc.terminate()
        proc.join(5)
    else:
        proc.join()
    parent.close()
    if rec is None:
        return {"status": "UNKNOWN", "reason": "wall timeout / child crash",
                "timeout_seconds": timeout}
    if rec.get("status") == "SAT":
        rec["witness_ok"] = _validate_model(p, d, edges, rec.pop("model"))
    return rec


def scan_prime(p: int):
    from pysat.solvers import Cadical195

    h = (p - 1) // 2
    kmax = min(KMAX, h - 1)
    t0 = time.time()
    a = load_compact(EDGES[p])
    edges = quads(a)
    edges_load_seconds = round(time.time() - t0, 2)
    n_edges = len(a) // 4
    t0 = time.time()
    base = base_clauses(p, edges)
    base_seconds = round(time.time() - t0, 2)

    # Clause-set equivalence check against the audited constructor.
    eq = {}
    for k in sorted({4, kmax // 2, 100} |
                    {p_probe for p_probe in (int(0.85 * p ** 0.5) - 1,
                                             int(0.85 * p ** 0.5),
                                             int(0.85 * p ** 0.5) + 1)
                     if 4 <= p_probe <= kmax}):
        d = h - k
        t0 = time.time()
        fast = cnf_for_d(base, d)
        full = clauses_for_pair(p, quads(load_compact(EDGES[p])), d)
        eq[k] = {"n_fast": len(fast), "n_full": len(full),
                 "identical": set(fast) == set(full),
                 "seconds": round(time.time() - t0, 2)}

    t_scan = time.time()
    rows = []
    for k in range(0, kmax + 1):
        d = h - k
        cls = cnf_for_d(base, d)
        t0 = time.time()
        with Cadical195(bootstrap_with=cls, with_proof=True) as s:
            s.conf_budget(BUDGET)          # real limit (method call)
            r = s.solve_limited()
            conf = s.accum_stats().get("conflicts")
            pl = len(s.get_proof()) if r is False else None
        rows.append({"k": k, "d": d, "clauses": len(cls),
                     "status": "UNSAT" if r is False else ("SAT" if r else "UNKNOWN"),
                     "conflicts": conf, "proof_lines": pl,
                     "seconds": round(time.time() - t0, 3)})
        if k % 10 == 0:
            print(f"p={p} k={k} {rows[-1]['status']} conf={conf} "
                  f"wall={time.time() - t_scan:.1f}s", flush=True)
    scan_wall = round(time.time() - t_scan, 2)

    by_k = {r["k"]: r for r in rows}
    cheap = [r["k"] for r in rows if r["status"] == "UNSAT"]
    k1_max = max(cheap) if cheap else None
    kb = 3
    k = 4
    while by_k.get(k, {}).get("status") == "UNSAT":
        kb = k
        k += 1
    first_after_budget = {"k": k, "status": by_k.get(k, {}).get("status"),
                          "conflicts": by_k.get(k, {}).get("conflicts")}

    # Resolve the boundary by unbudgeted solves, one k at a time, until the
    # first confirmed SAT (or the k range ends / a hard timeout leaves UNKNOWN).
    boundary = []
    k1_contig = kb
    k1_contig_status = "budget_cutoff"
    boundary_unknown = None
    if kb < kmax:
        for k in range(kb + 1, min(kb + 8, kmax) + 1):
            d = h - k
            rec = full_solve(p, d, k, cnf_for_d(base, d), quads(a))
            rec["k"] = k
            rec["d"] = d
            boundary.append(rec)
            if rec["status"] == "UNSAT":
                k1_contig = k
                k1_contig_status = "confirmed_unsat"
            elif rec["status"] == "SAT":
                k1_contig_status = "first_sat"
                break
            else:
                k1_contig_status = "unknown_at_boundary"
                boundary_unknown = k
                break

    return {
        "p": p, "h": h, "sqrt_p": round(p ** 0.5, 6),
        "edges_file": str(EDGES[p].relative_to(HERE.parent)),
        "edges_lines": n_edges, "edges_sha256": sha256(EDGES[p]),
        "generator": "w62-untested-primes-omp-20261206/forbidden_edges.cpp "
                     "(exact integer det4==0)",
        "cnf": "w57 lib.base_clauses + cnf_for_d; equals "
               "parabola_half_bound.clauses_for_pair (checked per prime)",
        "clause_equivalence": eq,
        "solver": "pysat Cadical195, solve_limited, conf_budget(10) enforced",
        "budget_conflicts": BUDGET,
        "km_range": [0, kmax],
        "status_counts": {st: sum(1 for r in rows if r["status"] == st)
                          for st in ("UNSAT", "SAT", "UNKNOWN")},
        "K1_max": k1_max, "K1_contig_budget10": kb,
        "first_non_unsat_after_budget": first_after_budget,
        "boundary_full_solves": boundary,
        "boundary_unknown_k": boundary_unknown,
        "K1_contig": k1_contig, "K1_contig_status": k1_contig_status,
        "K1_contig_over_sqrt": round(k1_contig / p ** 0.5, 6),
        "scan_wall_seconds": scan_wall,
        "edges_load_seconds": edges_load_seconds,
        "base_build_seconds": base_seconds,
        "start_utc": datetime.now(timezone.utc).isoformat(),
        "rows": rows,
    }


def main() -> int:
    import pysat
    primes = [int(x) for x in sys.argv[1].split(",")]
    for p in primes:
        rec = scan_prime(p)
        rec["pysat_version"] = pysat.__version__
        rec["end_utc"] = datetime.now(timezone.utc).isoformat()
        out = OUT / f"w62_k1_scan_{p}_omp.json"
        out.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
        print(f"p={p} K1_max={rec['K1_max']} K1_budget={rec['K1_contig_budget10']} "
              f"K1_contig={rec['K1_contig']} ({rec['K1_contig_status']}) "
              f"ratio={rec['K1_contig_over_sqrt']} "
              f"UNSAT/SAT/UNKNOWN={rec['status_counts']['UNSAT']}/"
              f"{rec['status_counts']['SAT']}/{rec['status_counts']['UNKNOWN']} "
              f"scan_wall={rec['scan_wall_seconds']}s -> {out}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
