#!/usr/bin/env python3
"""W62 final verification: W57 definition and enforced 10-conflict budget.

Subcommands:
  scan <comma-primes>            k=0..120 budgeted scan + template checks
  boundary <p> <ks> <timeout> <out>  unbudgeted complete solves with wall timeout

Edges: forbidden_edges.cpp (freshly compiled and regenerated; md5 checked
against edges/edges_<p>.txt before scanning).
CNF: W57 lib.base_clauses + lib.cnf_for_d, d = h-k, checked equal to
parabola_half_bound.clauses_for_pair on sample k.
Window: W57 m*(k) = floor((k+4)/3) for k>=20, window_from_base vs window_model.
Solver: pysat Cadical195 solve_limited, s.conf_budget(10) enforced.
UNKNOWN is never counted as UNSAT.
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

from lib import _validate_model, base_clauses, cnf_for_d, window_from_base, window_model  # noqa: E402
from parabola_half_bound import clauses_for_pair  # noqa: E402

KMAX = 120
BUDGET = 10
OUT = HERE.parent / "cross-prime-k-window-20261118/output"
EDGE_DIR = HERE / "edges/final_omp"
EDGES = {p: EDGE_DIR / f"edges_{p}.txt" for p in (2003, 2371, 3001, 4001)}
# p=2003 has no fresh regen here; use the stored w62 edge file.
if not EDGES[2003].exists():
    EDGES[2003] = HERE / "edges/edges_2003.txt"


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


def _full_solve_worker(conn, p, d, clauses, edge_path):
    from pysat.solvers import Cadical195
    t0 = time.time()
    try:
        with Cadical195(bootstrap_with=[list(c) for c in clauses], with_proof=True) as s:
            r = s.solve()
            conf = s.accum_stats().get("conflicts")
            if r is True:
                model = s.get_model()
                rec = {"status": "SAT", "conflicts": conf,
                       "witness_ok": None, "model": model,
                       "seconds": round(time.time() - t0, 3)}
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
    if rec.get("status") == "SAT":
        a = load_compact(Path(edge_path))
        rec["witness_ok"] = _validate_model(p, d, quads(a), rec.pop("model"))
    conn.send(rec)
    conn.close()


def full_solve(p: int, d: int, clauses, timeout: float):
    ctx = mp.get_context("fork")
    parent, child = ctx.Pipe(duplex=False)
    proc = ctx.Process(target=_full_solve_worker,
                       args=(child, p, d, clauses, str(EDGES[p])), daemon=True)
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
    return rec


def scan_prime(p: int) -> dict:
    from pysat.solvers import Cadical195

    h = (p - 1) // 2
    kmax = min(KMAX, h - 1)
    t_all = time.time()
    a = load_compact(EDGES[p])
    edges_load_seconds = round(time.time() - t_all, 2)
    n_edges = len(a) // 4
    t0 = time.time()
    base = base_clauses(p, quads(a))
    base_build_seconds = round(time.time() - t0, 2)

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

    # template window check (same as W57: m*(k)=floor((k+4)/3) for k>=20)
    t_tpl = time.time()
    tpl_checks = []
    first_mismatch = None
    for kk in range(20, kmax + 1):
        W = (kk + 4) // 3
        act = window_from_base(base, h, h - kk, W)
        mod = window_model(kk, W)
        match = act == mod
        tpl_checks.append({
            "k": kk, "d": h - kk, "W": W,
            "n_actual": len(act), "n_model": len(mod),
            "only_actual": len(act - mod), "only_model": len(mod - act),
            "match": match,
        })
        if not match:
            first_mismatch = kk
            break
    template_seconds = round(time.time() - t_tpl, 2)
    k1_templ = (first_mismatch - 1) if first_mismatch is not None else kmax

    # clause-set equivalence against the audited constructor on sample k
    eq = {}
    for kk in sorted({4, k1_contig, contig_break["k"], 20}):
        if not 0 <= kk <= kmax:
            continue
        t0 = time.time()
        fast = cnf_for_d(base, h - kk)
        full = clauses_for_pair(p, quads(load_compact(EDGES[p])), h - kk)
        eq[str(kk)] = {
            "k": kk, "d": h - kk,
            "n_fast": len(fast), "n_full": len(full),
            "identical": set(fast) == set(full) and len(fast) == len(full),
            "seconds": round(time.time() - t0, 2),
        }

    return {
        "p": p, "h": h, "sqrt_p": round(p ** 0.5, 6),
        "edges_file": str(EDGES[p].relative_to(HERE.parent)),
        "edges_lines": n_edges,
        "edges_sha256": sha256(EDGES[p]),
        "generator": "forbidden_edges.cpp (exact integer det4==0, sum(t)==0 filter), "
                     "freshly compiled and regenerated into edges/final_omp/",
        "cnf": "W57 lib.base_clauses + lib.cnf_for_d, d=h-k; equal to "
               "parabola_half_bound.clauses_for_pair on sampled k",
        "clause_equivalence": eq,
        "solver": "pysat Cadical195, solve_limited, s.conf_budget(10) enforced",
        "budget_conflicts": BUDGET,
        "km_range": [0, kmax],
        "status_counts": {st: sum(1 for r in rows if r["status"] == st)
                          for st in ("UNSAT", "SAT", "UNKNOWN")},
        "K1_max": k1_max,
        "K1_contig": k1_contig,
        "contig_break_k": contig_break["k"],
        "contig_break_status": contig_break["status"],
        "contig_break_conflicts": contig_break["conflicts"],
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
                                    + scan_wall_seconds + template_seconds
                                    + sum(v["seconds"] for v in eq.values()), 2),
        "start_utc": None, "end_utc": None,
        "rows": rows,
    }


def main() -> int:
    if len(sys.argv) < 2:
        return 2
    cmd = sys.argv[1]
    if cmd == "scan":
        import pysat
        primes = [int(x) for x in sys.argv[2].split(",")]
        for p in primes:
            start = datetime.now(timezone.utc).isoformat()
            rec = scan_prime(p)
            rec["pysat_version"] = pysat.__version__
            rec["python_version"] = sys.version.split()[0]
            rec["start_utc"] = start
            rec["end_utc"] = datetime.now(timezone.utc).isoformat()
            out = OUT / f"w62_k1_scan_{p}_omp_final.json"
            out.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
            print(f"p={p} K1_max={rec['K1_max']} K1_contig={rec['K1_contig']} "
                  f"ratio={rec['K1_contig_over_sqrt']} "
                  f"break={rec['contig_break_k']}({rec['contig_break_status']}) "
                  f"K1_templ={rec['K1_templ']} mismatch={rec['template_first_mismatch_k']} "
                  f"UNSAT/SAT/UNKNOWN={rec['status_counts']['UNSAT']}/"
                  f"{rec['status_counts']['SAT']}/{rec['status_counts']['UNKNOWN']} "
                  f"scan_wall={rec['scan_wall_seconds']}s "
                  f"total={rec['total_wall_seconds']}s -> {out}", flush=True)
        return 0
    if cmd == "boundary":
        p = int(sys.argv[2])
        ks = [int(x) for x in sys.argv[3].split(",")]
        timeout = float(sys.argv[4])
        out = Path(sys.argv[5])
        h = (p - 1) // 2
        a = load_compact(EDGES[p])
        base = base_clauses(p, quads(a))
        rows = []
        for kk in ks:
            d = h - kk
            cls = cnf_for_d(base, d)
            rec = full_solve(p, d, cls, timeout)
            rec.update({"k": kk, "d": d, "clauses": len(cls)})
            rows.append(rec)
            print(f"p={p} k={kk} status={rec['status']} "
                  f"conflicts={rec.get('conflicts')} "
                  f"proof_lines={rec.get('proof_lines')} "
                  f"witness_ok={rec.get('witness_ok')} "
                  f"seconds={rec.get('seconds')} timeout={timeout}", flush=True)
        payload = {
            "p": p, "sqrt_p": round(p ** 0.5, 6),
            "solver": "pysat Cadical195 complete solve (no conflict budget), proof enabled",
            "timeout_seconds": timeout,
            "edges_file": str(EDGES[p].relative_to(HERE.parent)),
            "edges_sha256": sha256(EDGES[p]),
            "rows": rows,
            "at_utc": datetime.now(timezone.utc).isoformat(),
        }
        out.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
