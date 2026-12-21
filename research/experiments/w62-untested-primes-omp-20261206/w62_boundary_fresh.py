#!/usr/bin/env python3
"""Fresh unbudgeted boundary solves for W62 (p=3001 k=27, p=4001 k=32).

Loads the stored edge list, builds the W57 base clause set, and solves
F(p, h-k) with an unbudgeted SAT solver in a child process so a hard wall
timeout cannot be confused with UNSAT.  SAT models are validated against the
full forbidden-edge list.  UNKNOWN/timeout is recorded as UNKNOWN, never UNSAT.

Usage: w62_boundary_fresh.py <p> <k> <solver_class> <timeout_seconds> <out_json>
"""
from __future__ import annotations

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

from lib import base_clauses, cnf_for_d  # noqa: E402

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


def validate_model(p: int, d: int, edges, model) -> bool:
    h = (p - 1) // 2
    pos = {l for l in model if l > 0}
    ts = sorted([0, d, p - d] + [p - v if v in pos else v
                                 for v in range(1, h + 1) if v != d])
    if len(ts) != h + 2 or len(set(ts)) != len(ts):
        return False
    selected = set(ts)
    for e in edges:
        if e[0] in selected and e[1] in selected and e[2] in selected and e[3] in selected:
            return False
    return True


def _worker(conn, p, d, clauses, solver_name):
    import pysat.solvers as S

    t0 = time.time()
    try:
        cls = getattr(S, solver_name)
        with cls(bootstrap_with=[list(c) for c in clauses], with_proof=(solver_name == "Cadical195")) as s:
            r = s.solve()
            try:
                stats = s.accum_stats() if hasattr(s, "accum_stats") else {}
            except Exception:  # noqa: BLE001
                stats = {}
            if r is True:
                rec = {"status": "SAT", "conflicts": stats.get("conflicts"),
                       "model": s.get_model()}
            elif r is False:
                rec = {"status": "UNSAT", "conflicts": stats.get("conflicts")}
                if solver_name == "Cadical195":
                    rec["proof_lines"] = len(s.get_proof())
            else:
                rec = {"status": "UNKNOWN", "conflicts": stats.get("conflicts")}
    except Exception as e:  # noqa: BLE001
        rec = {"status": "UNKNOWN", "error": repr(e)}
    rec["seconds"] = round(time.time() - t0, 3)
    conn.send(rec)
    conn.close()


def main() -> int:
    p, k, solver_name, timeout, out_path = (
        int(sys.argv[1]), int(sys.argv[2]), sys.argv[3],
        float(sys.argv[4]), Path(sys.argv[5]))
    h = (p - 1) // 2
    d = h - k
    t_start = datetime.now(timezone.utc).isoformat()
    t0 = time.time()
    a = load_compact(EDGES[p])
    edges = list(quads(a))
    base = base_clauses(p, edges)
    clauses = cnf_for_d(base, d)
    build_seconds = round(time.time() - t0, 2)

    ctx = mp.get_context("fork")
    parent, child = ctx.Pipe(duplex=False)
    proc = ctx.Process(target=_worker, args=(child, p, d, clauses, solver_name), daemon=True)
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
        rec = {"status": "UNKNOWN", "reason": "wall timeout",
               "timeout_seconds": timeout}
    if rec.get("status") == "SAT":
        rec["witness_ok"] = validate_model(p, d, edges, rec.pop("model"))
    t_end = datetime.now(timezone.utc).isoformat()
    out = {
        "p": p, "k": k, "d": d, "h": h, "sqrt_p": round(p ** 0.5, 6),
        "status": rec.get("status"), "conflicts": rec.get("conflicts"),
        "proof_lines": rec.get("proof_lines"),
        "witness_ok": rec.get("witness_ok"),
        "solver": f"pysat {solver_name}, unbudgeted solve()",
        "timeout_seconds": timeout,
        "solve_seconds": rec.get("seconds"),
        "build_seconds": build_seconds,
        "total_wall_seconds": round(time.time() - t0, 2),
        "clauses": len(clauses),
        "edges_file": str(EDGES[p].relative_to(HERE.parent)),
        "edges_lines": len(edges),
        "start_utc": t_start, "end_utc": t_end,
        "note": "wall timeout / UNKNOWN is not UNSAT evidence",
    }
    if "reason" in rec:
        out["reason"] = rec["reason"]
    if "error" in rec:
        out["error"] = rec["error"]
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(out), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
