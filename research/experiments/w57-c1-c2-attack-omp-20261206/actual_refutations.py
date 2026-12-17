#!/usr/bin/env python3
"""Actual (prime-specific) window refutation cost for k=4..40.

The p-free model F(k,m*) is a superset of the actual window for all tested
primes, but for small p a few model 3-clauses are not actual edges (exact
concyclicity is stronger than the integer sign-sum condition).  We therefore
measure the real minimal window width and one deletion-MUS size per (p,k).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from lib import (base_clauses, h_of, is_unsat, load_edges, mus,  # noqa: E402
                 window_from_base)
from run_full_scan import EDGES  # noqa: E402


def main() -> int:
    primes = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [
        2207, 3251, 2531, 2003, 2011, 1511, 1283, 1019, 787, 503, 251, 211, 131, 101,
    ]
    mstars = {r["k"]: r["W"] for r in json.loads((HERE / "output/mstar.json").read_text())}
    out = {}
    for p in primes:
        h = h_of(p)
        base = base_clauses(p, load_edges(EDGES[p]))
        rows = []
        print(f"# p={p} h={h}", flush=True)
        for k in range(4, min(40, h - 1) + 1):
            d = h - k
            W0 = mstars[k]
            W = W0
            while True:
                A = window_from_base(base, h, d, W)
                r = is_unsat(A)
                if r is False:
                    break
                if r is None or W >= W0 + 8:
                    break
                W += 1
            rec = {"k": k, "W_model": W0, "W_actual": W,
                   "status": "UNSAT" if r is False else ("UNKNOWN" if r is None else "SAT"),
                   "clauses": len(A)}
            if r is False:
                mu = mus(A)
                rec["mus_clauses"] = len(mu)
                rec["mus_widths"] = sorted(len(c) for c in mu)
            rows.append(rec)
            print(f"  k={k} W_model={W0} W_actual={W} {rec['status']} "
                  f"cl={len(A)} mus={rec.get('mus_clauses')}", flush=True)
        out[str(p)] = rows
    (HERE / "output/actual_refutations.json").write_text(
        json.dumps(out, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
