#!/usr/bin/env python3
"""W62 final: K1_contig for the untested primes p=2371, 3001, 4001.

Pipeline identical to W57 (log 2026-12-06-c1-c2-window-conjectures-omp.md):
  edges  : forbidden_edges.cpp (exact integer det4 == 0, sum(t)==0 filter)
  base   : w57 lib.base_clauses (d-independent clause set)
  CNF(d) : w57 lib.cnf_for_d(base, d), d = h-k, h = (p-1)//2
  window : k = 0..min(120, h-1)
  solver : pysat Cadical195, solve_limited, s.conf_budget(10) (method call)
  defs   : K1_max / K1_contig / K1_templ exactly as W57 section 4
           (K1_contig = last k of the contiguous UNSAT run starting at k=4;
            UNKNOWN is never counted as UNSAT)

Additional measurements (same run, no extra budget ambiguity):
  * clause-set equivalence against the audited constructor
    parabola_half_bound.clauses_for_pair at a few k
  * actual top-window CNF (window_from_base) solved unbudgeted for
    k=20.. until the first SAT, to locate the top window's real status
    (cheap cores only; the full CNF beyond the window is a superset)
  * unbudgeted boundary solves at the contig break (child process, wall limit);
    a timeout is recorded as UNKNOWN, never as UNSAT.

Receipts: ../../cross-prime-k-window-20261118/output/w62_k1_scan_{p}_final.json
          ../../cross-prime-k-window-20261118/output/w62_c2_final_tables.json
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

from lib import (_validate_model, base_clauses, cnf_for_d,  # noqa: E402
                 window_from_base, window_model)
from parabola_half_bound import clauses_for_pair  # noqa: E402
from w62_omp_measure import load_compact, quads  # noqa: E402

KMAX = 120
BUDGET = 10
import os
BOUNDARY_TIMEOUT = float(os.environ.get("W62_BOUNDARY_TIMEOUT", "420"))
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
    return (k + 4) // 3


def _full_worker(conn, p, d, clauses):
    from pysat.solvers import Cadical195

    t0 = time.time()
    try:
        with Cadical195(bootstrap_with=[list(c) for c in clauses],
                        with_proof=True) as s:
            r = s.solve()
            conf = s.accum_stats().get("conflicts")
            if r is True:
                rec = {"status": "SAT", "conflicts": conf, "model": s.get_model()}
            elif r is False:
                rec = {"status": "UNSAT", "conflicts": conf,
                       "proof_lines": len(s.get_proof())}
            else:
                rec = {"status": "UNKNOWN", "conflicts": conf}
    except Exception as e:  # noqa: BLE001
        rec = {"status": "UNKNOWN", "error": repr(e)}
    rec["seconds"] = round(time.time() - t0, 3)
    conn.send(rec)
    conn.close()


def full_solve(p, d, k, clauses, edges, timeout=BOUNDARY_TIMEOUT):
    ctx = mp.get_context("fork")
    parent, child = ctx.Pipe(duplex=False)
    proc = ctx.Process(target=_full_worker, args=(child, p, d, clauses), daemon=True)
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
        return {"status": "UNKNOWN", "reason": "wall timeout",
                "timeout_seconds": timeout}
    if rec.get("status") == "SAT":
        rec["witness_ok"] = _validate_model(p, d, edges, rec.pop("model"))
    return rec


def measure(p: int) -> dict:
    from pysat.solvers import Cadical195

    start = datetime.now(timezone.utc).isoformat()
    h = (p - 1) // 2
    kmax = min(KMAX, h - 1)
    t0 = time.time()
    a = load_compact(EDGES[p])
    edges_load_seconds = round(time.time() - t0, 2)
    n_edges = len(a) // 4

    t0 = time.time()
    base = base_clauses(p, quads(a))
    base_build_seconds = round(time.time() - t0, 2)

    # clause-set equivalence with the audited constructor
    eq = {}
    for k in sorted({4, 20, kmax // 2, 100}):
        d = h - k
        t0 = time.time()
        fast = cnf_for_d(base, d)
        full = clauses_for_pair(p, quads(a), d)
        eq[str(k)] = {"n_fast": len(fast), "n_full": len(full),
                      "identical": set(fast) == set(full),
                      "seconds": round(time.time() - t0, 2)}

    t_scan = time.time()
    rows = []
    for k in range(0, kmax + 1):
        d = h - k
        cls = cnf_for_d(base, d)
        t0 = time.time()
        with Cadical195(bootstrap_with=cls, with_proof=True) as s:
            s.conf_budget(BUDGET)
            r = s.solve_limited()
            conf = s.accum_stats().get("conflicts")
            pl = len(s.get_proof()) if r is False else None
        rows.append({"k": k, "d": d, "clauses": len(cls),
                     "status": "UNSAT" if r is False else ("SAT" if r else "UNKNOWN"),
                     "conflicts": conf, "proof_lines": pl,
                     "seconds": round(time.time() - t0, 3)})
    scan_wall_seconds = round(time.time() - t_scan, 2)

    by_k = {r["k"]: r for r in rows}
    cheap = [r["k"] for r in rows if r["status"] == "UNSAT"]
    k1_max = max(cheap) if cheap else None
    k1_contig = 3
    k = 4
    while by_k.get(k, {}).get("status") == "UNSAT":
        k1_contig = k
        k += 1
    contig_break = {"k": k, "status": by_k.get(k, {}).get("status"),
                    "conflicts": by_k.get(k, {}).get("conflicts")}
    first_sat = next((r["k"] for r in rows if r["status"] == "SAT" and r["k"] >= 4), None)

    # W57 template window check + real status of the top-window CNF (subset of
    # the full CNF, so an UNSAT window proves the full CNF UNSAT).
    t_tpl = time.time()
    tpl = []
    first_mismatch = None
    window_first_sat = None
    for k in range(20, kmax + 1):
        W = mstar(k)
        d = h - k
        act = window_from_base(base, h, d, W)
        mod = window_model(k, W)
        match = act == mod
        with Cadical195(bootstrap_with=[list(c) for c in act]) as s:
            w = s.solve()
        wstatus = "UNSAT" if w is False else ("SAT" if w else "UNKNOWN")
        if wstatus == "SAT" and window_first_sat is None:
            window_first_sat = k
        tpl.append({"k": k, "d": d, "W": W, "n_actual": len(act),
                    "n_model": len(mod), "only_actual": len(act - mod),
                    "only_model": len(mod - act), "match": match,
                    "window_status": wstatus})
        if not match and first_mismatch is None:
            first_mismatch = k
        # stop once the window has been SAT for a few k past the mismatch
        if first_mismatch is not None and window_first_sat is not None \
                and k >= window_first_sat + 3:
            break
    template_seconds = round(time.time() - t_tpl, 2)
    k1_templ = (first_mismatch - 1) if first_mismatch is not None else kmax

    # Unbudgeted boundary solves: the contig break k and the next ones, until a
    # confirmed SAT (gives the top of the contiguous window without budget).
    boundary = []
    k1_full = None
    for k in range(contig_break["k"], min(contig_break["k"] + 3, kmax) + 1):
        d = h - k
        rec = full_solve(p, d, k, cnf_for_d(base, d), quads(a))
        rec["k"] = k
        rec["d"] = d
        boundary.append(rec)
        if rec["status"] == "UNSAT":
            k1_full = k
        elif rec["status"] == "SAT":
            break
        else:
            break

    end = datetime.now(timezone.utc).isoformat()
    return {
        "p": p, "h": h, "sqrt_p": round(p ** 0.5, 6),
        "edges_file": str(EDGES[p].relative_to(HERE.parent)),
        "edges_lines": n_edges,
        "edges_sha256": sha256(EDGES[p]),
        "generator": "w62-untested-primes-omp-20261206/forbidden_edges.cpp "
                     "(exact integer det4==0, sum(t)==0 filter)",
        "cnf": "w57 lib.base_clauses + lib.cnf_for_d (d=h-k); clause-set "
               "equivalence to parabola_half_bound.clauses_for_pair checked below",
        "clause_equivalence": eq,
        "solver": "pysat Cadical195, solve_limited, s.conf_budget(10) method call",
        "budget_conflicts": BUDGET,
        "km_range": [0, kmax],
        "status_counts": {st: sum(1 for r in rows if r["status"] == st)
                          for st in ("UNSAT", "SAT", "UNKNOWN")},
        "K1_max": k1_max,
        "K1_contig": k1_contig,
        "contig_break_k": contig_break["k"],
        "contig_break_status": contig_break["status"],
        "contig_break_conflicts": contig_break["conflicts"],
        "first_SAT_k_under_budget": first_sat,
        "K1_contig_over_sqrt": round(k1_contig / p ** 0.5, 6),
        "template_mstar": "floor((k+4)/3) (W57 section 1)",
        "template_first_mismatch_k": first_mismatch,
        "K1_templ": k1_templ,
        "window_first_SAT_k": window_first_sat,
        "template_checks": tpl,
        "boundary_full_solves": boundary,
        "K1_contig_unbudgeted": k1_full,
        "edges_load_seconds": edges_load_seconds,
        "base_build_seconds": base_build_seconds,
        "scan_wall_seconds": scan_wall_seconds,
        "template_seconds": template_seconds,
        "wall_seconds": round(edges_load_seconds + base_build_seconds
                              + scan_wall_seconds + template_seconds, 2),
        "start_utc": start,
        "end_utc": end,
        "rows": rows,
    }


def main() -> int:
    import pysat

    primes = [int(x) for x in sys.argv[1].split(",")]
    summary = {}
    for p in primes:
        rec = measure(p)
        rec["pysat_version"] = pysat.__version__
        rec["python_version"] = sys.version.split()[0]
        out = OUT / f"w62_k1_scan_{p}_final.json"
        out.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
        summary[str(p)] = {key: rec[key] for key in (
            "p", "h", "sqrt_p", "edges_lines", "edges_sha256", "K1_max",
            "K1_contig", "K1_contig_over_sqrt", "contig_break_k",
            "contig_break_status", "template_first_mismatch_k", "K1_templ",
            "window_first_SAT_k", "K1_contig_unbudgeted", "status_counts",
            "scan_wall_seconds", "wall_seconds", "start_utc", "end_utc")}
        print(f"p={p} K1_max={rec['K1_max']} K1_contig={rec['K1_contig']} "
              f"ratio={rec['K1_contig_over_sqrt']:.4f} "
              f"break={rec['contig_break_k']}({rec['contig_break_status']}) "
              f"K1_templ={rec['K1_templ']} window_SAT={rec['window_first_SAT_k']} "
              f"unbudgeted_top={rec['K1_contig_unbudgeted']} "
              f"U/S/U={rec['status_counts']['UNSAT']}/{rec['status_counts']['SAT']}/"
              f"{rec['status_counts']['UNKNOWN']} scan_wall={rec['scan_wall_seconds']}s"
              f" wall={rec['wall_seconds']}s -> {out.name}", flush=True)
    path = OUT / "w62_c2_final_tables.json"
    path.write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    print(f"summary -> {path}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
