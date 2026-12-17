#!/usr/bin/env python3
"""W62 compact-memory driver for p=3001, 4001.

Identical measurement to w62_k1_scan.py:

  edges          = edges_<p>.txt (forbidden_edges.cpp, exact integer det4 == 0)
  CNF            = parabola_half_bound.clauses_for_pair(p, edges, d), d = h-k
  k range        = 0..min(120, h-1)
  solver         = Cadical195, solve_limited, conf_budget = 10, proof recorded

The only difference is the container: the edge quadruples are held in a flat
``array('H')`` (2 bytes per coordinate) instead of a Python list of 4-tuples,
which is required on this 8 GB host (edges_4001.txt has 2,043,430 lines).
The exact same ``clauses_for_pair`` function is called: the wrapper below only
materialises 4-tuples while iterating.

Equivalence is checked separately by hashing the resulting clause set against
the full-list loader for sample k values (w62_compare_clauses.py).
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
OUT = HERE.parent / "cross-prime-k-window-20261118/output"


class Quadruples:
    """Read-only iterable of 4-tuples over a flat array('H')."""

    __slots__ = ("a",)

    def __init__(self, a: array):
        self.a = a

    def __len__(self) -> int:
        return len(self.a) // 4

    def __iter__(self):
        a = self.a
        for i in range(0, len(a), 4):
            yield (a[i], a[i + 1], a[i + 2], a[i + 3])


def load_edges_compact(path: Path) -> Quadruples:
    a = array("H")
    ext = a.extend
    with open(path, encoding="ascii") as f:
        for line in f:
            i, j, k, l = line.split()
            ext((int(i), int(j), int(k), int(l)))
    return Quadruples(a)


def clauses(p, edges, d):
    return clauses_for_pair(p, edges, d)


def work(p: int):
    from pysat.solvers import Cadical195

    h = (p - 1) // 2
    t_edge = time.time()
    edges = load_edges_compact(EDGES[p])
    edge_seconds = round(time.time() - t_edge, 2)
    t_prime = time.time()
    rows = []
    for k in range(0, min(KMAX, h - 1) + 1):
        d = h - k
        t0 = time.time()
        cls = clauses(p, edges, d)
        with Cadical195(bootstrap_with=cls, with_proof=True) as s:
            s.conf_budget = BUDGET
            r = s.solve_limited()
            conf = s.accum_stats().get("conflicts")
            pl = len(s.get_proof()) if r is False else None
        rows.append({"k": k, "d": d, "clauses": len(cls),
                     "status": "UNSAT" if r is False else ("SAT" if r else "UNKNOWN"),
                     "conflicts": conf, "proof_lines": pl,
                     "seconds": round(time.time() - t0, 3)})
    return p, rows, round(time.time() - t_prime, 2), edge_seconds, len(edges)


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


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    primes = [int(x) for x in sys.argv[1].split(",")]
    import pysat
    from pysat.solvers import Cadical195  # noqa: F401  (version receipt)

    for p in primes:
        start = datetime.now(timezone.utc).isoformat()
        _, rows, wall, edge_seconds, n_edges = work(p)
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
            scan_wall_seconds=wall, edges_load_seconds=edge_seconds,
            start_utc=start, end_utc=datetime.now(timezone.utc).isoformat(),
            solver=f"pysat {pysat.__version__} Cadical195, solve_limited, "
                   f"conf_budget={BUDGET}",
            driver="w62_compact_scan.py (array('H') edge container; "
                   "same clauses_for_pair)",
            rows=rows,
        )
        target = OUT / f"w62_k1_scan_{p}.json"
        target.write_text(json.dumps(receipt, indent=1) + "\n", encoding="utf-8")
        print(f"p={p} K1_max={s['K1_max']} K1_contig={s['K1_contig']} "
              f"ratio={s['K1_contig'] / p ** 0.5:.4f} "
              f"break_k={s['contig_break_k']} ({s['contig_break_status']}) "
              f"UNKNOWN={len(s['UNKNOWN_k'])} edges={n_edges} "
              f"wall={wall}s -> {target}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
