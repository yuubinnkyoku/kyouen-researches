#!/usr/bin/env python3
"""Full-CNF scan for one prime: k -> (d=h-k), status/conflicts/proof_lines.

Writes one JSON per prime, resumable at the record level.  SAT is validated by
reconstructing the equality witness and checking the forbidden-edge list.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import base_clauses, cnf_for_d, h_of, json_dump, load_edges, solve_cnf  # noqa: E402

EDGES = {
    17: "/home/hatch/workspace/kyouen-omp/bin/edges_17.txt",
    43: "/home/hatch/workspace/kyouen-omp/bin/edges_43.txt",
    101: "/home/hatch/workspace/kyouen-omp/bin/edges_101.txt",
    131: "/home/hatch/workspace/kyouen-omp/bin/edges_131.txt",
    211: "/home/hatch/workspace/kyouen-omp/bin/edges_211.txt",
    251: "/home/hatch/workspace/kyouen-omp/bin/edges_251.txt",
    431: "/home/hatch/workspace/kyouen-omp/bin/kyouen-parabola/edges_431.txt",
    503: "/home/hatch/workspace/kyouen-omp/bin/edges_503.txt",
    787: "/home/hatch/workspace/kyouen-omp/bin/edges_787.txt",
    1019: "/home/hatch/workspace/kyouen-omp/bin/edges_1019.txt",
    1103: "/home/hatch/workspace/kyouen-omp/full/research/experiments/w47-conjectures-omp-20261119/edges_1103.txt",
    1283: "/home/hatch/workspace/kyouen-omp/bin/edges_1283.txt",
    1511: "/home/hatch/workspace/kyouen-omp/bin/edges_1511.txt",
    2003: "/home/hatch/workspace/kyouen-omp/full/research/experiments/w47-conjectures-omp-20261119/edges_2003.txt",
    2011: "/home/hatch/workspace/kyouen-omp/bin/edges_2011.txt",
    2207: "/home/hatch/workspace/kyouen-omp/bin/p2207_drat/edges_2207.txt",
    2531: "/home/hatch/workspace/kyouen-omp/bin/kyouen-parabola/edges_2531.txt",
    2647: "/home/hatch/workspace/kyouen-omp/bin/edges_2647.txt",
    3251: "/home/hatch/workspace/kyouen-omp/bin/p3251_drat/edges_3251.txt",
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--primes", default="2531")
    ap.add_argument("--kmin", type=int, default=0)
    ap.add_argument("--kmax", type=int, default=60)
    ap.add_argument("--budget", type=int, default=100_000)
    ap.add_argument("--out", default="output/full_scan.json")
    args = ap.parse_args()

    all_recs = {}
    out = Path(args.out)
    for ps in args.primes.split(","):
        p = int(ps)
        h = h_of(p)
        edges = load_edges(EDGES[p])
        base = base_clauses(p, edges)
        kmax = min(args.kmax, h - 1)
        recs = []
        print(f"# p={p} h={h} edges={len(edges)} base_clauses={len(base)} "
              f"k={args.kmin}..{kmax}", flush=True)
        for k in range(args.kmin, kmax + 1):
            d = h - k
            cnf = cnf_for_d(base, d)
            rec = solve_cnf(p, d, k, cnf, budget=args.budget, edges=edges)
            recs.append(rec)
            print(f"p={p} k={k} d={d} n={len(cnf)} {rec['status']} "
                  f"conf={rec.get('conflicts')} pl={rec.get('proof_lines')} "
                  f"t={rec['seconds']}s satok={rec.get('witness_ok')}", flush=True)
        all_recs[str(p)] = recs
        json_dump(out, all_recs)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
