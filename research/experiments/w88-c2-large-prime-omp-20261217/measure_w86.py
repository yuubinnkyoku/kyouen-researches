#!/usr/bin/env python3
"""W86: K1_contig measurement on W86-generated edge files.

Pipeline identical to W57/W62/W81:
  edges   : forbidden_edges_fast.cpp (same output as W62 generator; verified
            byte-identical for p=3011, sha256 91280d...)
  CNF     : w57 lib.base_clauses + lib.cnf_for_d, d = h - k
  solver  : pysat Cadical195, solve_limited, s.conf_budget(10) method call
  window  : contiguous UNSAT from k=4 upward; first non-UNSAT stops K1_contig.

Edges are streamed into base_clauses logic to avoid a large in-memory edge
array; this produces exactly w57 lib.base_clauses(p, load_edges(path)).
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / "research/experiments/w57-c1-c2-attack-omp-20261206"))
sys.path.insert(0, str(REPO / "research/experiments/w84-c2-mod4-mechanism-omp-20261217"))
from lib import cnf_for_d, window_model  # noqa: E402
from local_window import compare, pred_kstar  # noqa: E402

sys.path.insert(0, str(HERE))
BUDGET = 10
OUT = REPO / "research/experiments/cross-prime-k-window-20261118/output"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def base_from_file(p: int, path: Path) -> tuple[set[tuple[int, ...]], int]:
    out: set[tuple[int, ...]] = set()
    n_edges = 0
    half = p // 2
    with open(path, encoding="ascii") as f:
        for line in f:
            if not line.strip():
                continue
            i, j, k, l = (int(x) for x in line.split())
            n_edges += 1
            req: dict[int, bool] = {}
            impossible = False
            for t in (i, j, k, l):
                if t == 0:
                    continue
                v = min(t, p - t)
                sign = t > half
                if v in req and req[v] != sign:
                    impossible = True
                    break
                req[v] = sign
            if not impossible:
                out.add(tuple(-v if sign else v for v, sign in req.items()))
    return out, n_edges


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def measure(p: int) -> dict:
    from pysat.solvers import Cadical195

    h = (p - 1) // 2
    edge_path = HERE / f"edges/edges_{p}.txt"
    t0 = time.time()
    base, n_edges = base_from_file(p, edge_path)
    base_seconds = round(time.time() - t0, 2)

    ks_pred = pred_kstar(p)
    t_scan = time.time()
    rows = []
    k1_contig = 3
    first_break = None
    k = 4
    while k <= min(120, h - 1):
        d = h - k
        t0 = time.time()
        cls = cnf_for_d(base, d)
        with Cadical195(bootstrap_with=cls, with_proof=True) as s:
            s.conf_budget(BUDGET)
            r = s.solve_limited()
            conf = s.accum_stats().get("conflicts")
            pl = len(s.get_proof()) if r is False else None
        status = "UNSAT" if r is False else ("SAT" if r else "UNKNOWN")
        rows.append({"k": k, "d": d, "clauses": len(cls),
                     "status": status, "conflicts": conf,
                     "proof_lines": pl,
                     "seconds": round(time.time() - t0, 3)})
        if status == "UNSAT":
            k1_contig = k
            k += 1
        else:
            first_break = rows[-1]
            break
    scan_seconds = round(time.time() - t_scan, 2)

    # template boundary cross-check at predicted k* (W84 local window, cheap)
    ks = ks_pred
    W = (ks + 4) // 3
    tpl = {
        "predicted_kstar": ks,
        "kstar_minus_1": compare(p, ks - 1, (ks - 1 + 4) // 3),
        "kstar": compare(p, ks, W),
    }
    return {
        "p": p,
        "p_is_prime": is_prime(p),
        "p_mod_4": p % 4,
        "p_mod_8": p % 8,
        "h": h,
        "sqrt_p": round(p ** 0.5, 6),
        "edges_file": str(edge_path.relative_to(REPO)),
        "edges_lines": n_edges,
        "edges_sha256": sha256(edge_path),
        "generator": "w86-c2-prediction-test-omp-20261217/forbidden_edges_fast.cpp "
                     "(logically identical to W62/W81 generator; exact det4==0, sum(t)==0)",
        "cnf": "w57 lib.base_clauses logic + lib.cnf_for_d, d=h-k",
        "solver": "pysat Cadical195, solve_limited, s.conf_budget(10) method call",
        "budget_conflicts": BUDGET,
        "scan_rule": "k=4 upward until first non-UNSAT (stops at break)",
        "n_base_clauses": len(base),
        "K1_contig": k1_contig,
        "K1_contig_over_sqrt": round(k1_contig / p ** 0.5, 6),
        "first_break": first_break,
        "first_SAT_k": next((r["k"] for r in rows if r["status"] == "SAT"), None),
        "rows": rows,
        "template_check": tpl,
        "base_build_seconds": base_seconds,
        "scan_wall_seconds": scan_seconds,
        "total_wall_seconds": round(base_seconds + scan_seconds, 2),
        "start_utc": None,
        "end_utc": None,
    }


def main() -> int:
    import pysat
    primes = [int(x) for x in sys.argv[1].split(",") if x.strip()]
    for p in primes:
        start = datetime.now(timezone.utc).isoformat()
        rec = measure(p)
        rec["pysat_version"] = pysat.__version__
        rec["python_version"] = sys.version.split()[0]
        rec["start_utc"] = start
        rec["end_utc"] = datetime.now(timezone.utc).isoformat()
        out = OUT / f"w86_k1_scan_{p}_w57.json"
        out.write_text(json.dumps(rec, indent=1) + "\n", encoding="utf-8")
        br = rec["first_break"] or {}
        print(f"p={p} mod4={rec['p_mod_4']} mod8={rec['p_mod_8']} "
              f"K1_contig={rec['K1_contig']} ratio={rec['K1_contig_over_sqrt']:.6f} "
              f"break={br.get('k')}({br.get('status')},conf={br.get('conflicts')}) "
              f"tpl_match_prev={rec['template_check']['kstar_minus_1']['match']} "
              f"tpl_match_at={rec['template_check']['kstar']['match']} "
              f"base={rec['base_build_seconds']}s scan={rec['scan_wall_seconds']}s",
              flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
