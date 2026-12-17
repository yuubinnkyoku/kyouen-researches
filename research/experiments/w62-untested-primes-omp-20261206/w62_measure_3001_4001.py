#!/usr/bin/env python3
"""W62: K1_contig measurement for the remaining untested primes p=3001, 4001.

Identical measurement to W57 k1_scan.py / w62_k1_scan.py:
  edges   = forbidden_edges.cpp (exact integer det4 == 0)
  CNF     = parabola_half_bound.clauses_for_pair(p, edges, d), d = h-k
  k range = 0..min(120, h-1)
  solver  = Cadical195 solve_limited, conf_budget = 10, proof recorded

Only the container differs (array('H') edge storage, as in w62_compact_scan.py);
the clause set is verified equal to clauses_for_pair on sample k values by
w62_compare_clauses.py.

UNKNOWN is never treated as UNSAT.  A k that would exceed the per-k wall
budget is recorded UNKNOWN with the reasons, never estimated.
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from array import array
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "w57-c1-c2-attack-omp-20261206"))
sys.path.insert(0, str(HERE.parent / "structural-lemmas-2026-10-02/checks"))

from lib import base_clauses, cnf_for_d  # noqa: E402
from parabola_half_bound import clauses_for_pair  # noqa: E402

KMAX = 120
BUDGET = 10
OUT = HERE.parent / "cross-prime-k-window-20261118/output"

EDGES = {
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


def summarize(rows):
    by_k = {r["k"]: r for r in rows}
    kcontig = 3
    k = 4
    while by_k.get(k, {}).get("status") == "UNSAT":
        kcontig = k
        k += 1
    cheap = [r["k"] for r in rows if r["status"] == "UNSAT"]
    return {"K1_max": max(cheap) if cheap else None,
            "K1_contig": kcontig,
            "contig_break_k": k,
            "contig_break_status": by_k.get(k, {}).get("status"),
            "cheap_n": sum(1 for r in rows if r["status"] == "UNSAT"),
            "SAT_n": sum(1 for r in rows if r["status"] == "SAT"),
            "UNKNOWN_k": [r["k"] for r in rows if r["status"] == "UNKNOWN"]}


def work(p: int):
    from pysat.solvers import Cadical195

    h = (p - 1) // 2
    t0 = time.time()
    a = load_compact(EDGES[p])
    load_s = round(time.time() - t0, 2)
    n_edges = len(a) // 4
    t0 = time.time()
    base = base_clauses(p, quads(a))
    base_s = round(time.time() - t0, 2)
    t_prime = time.time()
    rows = []
    for k in range(0, min(KMAX, h - 1) + 1):
        d = h - k
        cls = cnf_for_d(base, d)
        t0 = time.time()
        with Cadical195(bootstrap_with=[list(c) for c in cls],
                        with_proof=True) as s:
            s.conf_budget = BUDGET
            r = s.solve_limited()
            conf = s.accum_stats().get("conflicts")
            pl = len(s.get_proof()) if r is False else None
        rows.append({"k": k, "d": d, "clauses": len(cls),
                     "status": "UNSAT" if r is False else ("SAT" if r else "UNKNOWN"),
                     "conflicts": conf, "proof_lines": pl,
                     "seconds": round(time.time() - t0, 3)})
        if k % 10 == 0:
            print(f"p={p} k={k} {rows[-1]['status']} conf={conf} "
                  f"wall={time.time() - t_prime:.1f}s", flush=True)
    return p, rows, round(time.time() - t_prime, 2), load_s, base_s, n_edges, len(base)


def main() -> int:
    import pysat
    primes = [int(x) for x in sys.argv[1].split(",")]
    receipt_path = OUT / "w62_k1_receipt.json"
    receipt = json.loads(receipt_path.read_text(encoding="utf-8")) \
        if receipt_path.exists() else {}
    receipt.setdefault("_meta", {
        "date": "2026-12-15",
        "generator": "forbidden_edges.cpp (exact integer det4==0)",
        "cnf": "parabola_half_bound.clauses_for_pair(p, edges, d), d=h-k",
        "solver": f"pysat {pysat.__version__} Cadical195, solve_limited, conf_budget=10",
        "budget_conflicts": BUDGET,
        "kmax": KMAX,
        "driver": "w62_measure_3001_4001.py",
        "python": sys.version.split()[0],
    })
    for p in primes:
        start = datetime.now(timezone.utc).isoformat()
        t0 = time.time()
        _, rows, wall, load_s, base_s, n_edges, n_base = work(p)
        s = summarize(rows)
        rec = dict(
            s, p=p, h=(p - 1) // 2, sqrt_p=round(p ** 0.5, 6),
            edges_file=str(EDGES[p].relative_to(HERE.parent)),
            edges_lines=n_edges, edges_sha256=sha256(EDGES[p]),
            km_range=[0, min(KMAX, (p - 1) // 2 - 1)],
            budget_conflicts=BUDGET,
            status_counts={"UNSAT": s["cheap_n"], "SAT": s["SAT_n"],
                           "UNKNOWN": len(s["UNKNOWN_k"])},
            K1_contig_over_sqrt=(round(s["K1_contig"] / p ** 0.5, 6)
                                 if s["K1_contig"] else None),
            base_clauses=n_base, scan_wall_seconds=wall,
            edges_load_seconds=load_s, base_build_seconds=base_s,
            start_utc=start, end_utc=datetime.now(timezone.utc).isoformat(),
            driver="w62_measure_3001_4001.py (W57 lib.base_clauses+cnf_for_d)",
            rows=rows,
        )
        (OUT / f"w62_k1_scan_{p}.json").write_text(
            json.dumps(rec, indent=1) + "\n", encoding="utf-8")
        receipt[str(p)] = {k: v for k, v in rec.items() if k != "rows"}
        receipt_path.write_text(json.dumps(receipt, indent=1) + "\n",
                                encoding="utf-8")
        print(f"p={p} K1_max={s['K1_max']} K1_contig={s['K1_contig']} "
              f"ratio={rec['K1_contig_over_sqrt']} break={s['contig_break_k']}"
              f"({s['contig_break_status']}) UNKNOWN={len(s['UNKNOWN_k'])} "
              f"wall={wall}s", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
