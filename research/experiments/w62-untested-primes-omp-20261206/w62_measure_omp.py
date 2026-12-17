#!/usr/bin/env python3
"""W62 sequential measurement driver (fresh runs, no skip).

Same work()/summarize() as w62_k1_scan.py: forbidden_edges.cpp edges,
parabola_half_bound.clauses_for_pair, Cadical195 conf_budget=10, k=0..120.
Writes one partial receipt per prime plus the merged w62_k1_scan.json.

Usage: w62_measure_omp.py <comma-prime-list>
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
from w62_k1_scan import BUDGET, EDGES, KMAX, summarize, work  # noqa: E402

OUT = HERE.parent / "cross-prime-k-window-20261118/output"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    primes = [int(x) for x in sys.argv[1].split(",")]
    merged = json.loads((OUT / "w62_k1_scan.json").read_text(encoding="utf-8"))
    receipt = json.loads((OUT / "w62_k1_receipt.json").read_text(encoding="utf-8")) \
        if (OUT / "w62_k1_receipt.json").exists() else {}
    import pysat
    from pysat.solvers import Cadical195

    receipt.setdefault("_meta", {
        "date": "2026-12-14",
        "generator": "forbidden_edges.cpp (exact integer det4==0)",
        "cnf": "parabola_half_bound.clauses_for_pair(p, edges, d), d=h-k",
        "solver": f"pysat {pysat.__version__} Cadical195, solve_limited, conf_budget=10",
        "budget_conflicts": BUDGET,
        "kmax": KMAX,
        "driver": "w62_measure_omp.py",
        "python": sys.version.split()[0],
    })
    for p in primes:
        t0 = time.time()
        _, rows, wall = work(p)
        s = summarize(rows)
        edge = EDGES[p]
        merged[str(p)] = dict(s, p=p, sqrt_p=round(p ** 0.5, 4),
                              K1_contig_over_sqrt=(round(s["K1_contig"] / p ** 0.5, 4)
                                                   if s["K1_contig"] else None),
                              scan_wall_seconds=wall, budget=BUDGET,
                              kmax=KMAX, rows=rows)
        receipt[str(p)] = {
            "p": p, "h": (p - 1) // 2, "sqrt_p": round(p ** 0.5, 6),
            "edges_file": str(edge.relative_to(HERE.parent)),
            "edges_lines": sum(1 for line in open(edge, encoding="ascii") if line.strip()),
            "edges_sha256": sha256(edge),
            "km_range": [0, min(KMAX, (p - 1) // 2 - 1)],
            "budget_conflicts": BUDGET,
            "status_counts": {st: sum(1 for r in rows if r["status"] == st)
                              for st in ("UNSAT", "SAT", "UNKNOWN")},
            "K1_max": s["K1_max"], "K1_contig": s["K1_contig"],
            "contig_break_k": s["contig_break_k"],
            "contig_break_status_at_budget_10": s["contig_break_status"],
            "K1_contig_over_sqrt": merged[str(p)]["K1_contig_over_sqrt"],
            "scan_wall_seconds": wall,
            "start_utc": datetime.fromtimestamp(t0, timezone.utc).isoformat(),
            "end_utc": datetime.now(timezone.utc).isoformat(),
        }
        (OUT / f"w62_k1_scan_{p}.json").write_text(
            json.dumps(merged[str(p)], indent=1) + "\n", encoding="utf-8")
        (OUT / "w62_k1_scan.json").write_text(
            json.dumps(merged, indent=1) + "\n", encoding="utf-8")
        (OUT / "w62_k1_receipt.json").write_text(
            json.dumps(receipt, indent=1) + "\n", encoding="utf-8")
        print(f"p={p} K1_contig={s['K1_contig']} ratio={merged[str(p)]['K1_contig_over_sqrt']} "
              f"break={s['contig_break_k']}({s['contig_break_status']}) "
              f"UNSAT/SAT/UNKNOWN="
              f"{receipt[str(p)]['status_counts']['UNSAT']}/"
              f"{receipt[str(p)]['status_counts']['SAT']}/"
              f"{receipt[str(p)]['status_counts']['UNKNOWN']} wall={wall}s",
              flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
