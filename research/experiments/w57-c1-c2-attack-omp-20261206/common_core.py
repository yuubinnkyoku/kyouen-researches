#!/usr/bin/env python3
"""Largest p-independent window subset: intersection of actual windows.

For each k, take the actual window at W=m*(k) for every tested prime and
intersect the clause sets (after relabelling to top-relative heights).  The
intersection is a candidate for C1's stronger claim: a single clause subset
that is UNSAT for all tested primes.  If it is SAT, no such subset exists
within these windows.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from lib import base_clauses, h_of, load_edges, mus, window_from_base  # noqa: E402
from run_full_scan import EDGES  # noqa: E402

PRIMES = [503, 787, 1019, 1283, 1511, 2003, 2011, 2207, 2531, 2647, 3251]


def is_unsat(clauses):
    from pysat.solvers import Cadical195
    with Cadical195(bootstrap_with=[list(c) for c in clauses]) as s:
        s.conf_budget = 100_000
        r = s.solve_limited()
    return False if r is False else (None if r is None else True)


def main() -> int:
    ms = {r["k"]: r["W"] for r in json.loads((HERE / "output/mstar.json").read_text())}
    bases = {}
    for p in PRIMES:
        bases[p] = base_clauses(p, load_edges(EDGES[p]))
        print(f"built base p={p}", flush=True)
    out = []
    for k in range(4, 41):
        W = ms[k]
        sets = []
        for p in PRIMES:
            sets.append(window_from_base(bases[p], h_of(p), h_of(p) - k, W))
        common = set.intersection(*sets)
        r = is_unsat(common)
        rec = {"k": k, "W": W, "common": len(common), "status":
               "UNSAT" if r is False else ("UNKNOWN" if r is None else "SAT")}
        if r is False:
            rec["mus_clauses"] = len(mus(common))
        out.append(rec)
        print(f"k={k} W={W} common={len(common)} {rec['status']} "
              f"mus={rec.get('mus_clauses')}", flush=True)
    (HERE / "output/common_core.json").write_text(json.dumps(out, indent=1) + "\n",
                                                  encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
