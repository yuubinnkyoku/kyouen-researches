"""One chunk of the m=3 within-class sweep, with hard node/time budgets.

Usage: python sweep_chunk.py <spread_tag S0|S1> <chunk> <nchunks> <node_cap> <deadline_s> <out.json>
Writes per-case status: SAT / UNSAT_DONE (search space exhausted) / BUDGET.
"""
import json
import os
import sys
import time
import itertools

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as K
import transversal_dfs as D
import run_census as R


def main():
    tag, chunk, nchunks, node_cap, deadline, outp = sys.argv[1:7]
    chunk, nchunks, node_cap, deadline = int(chunk), int(nchunks), int(node_cap), float(deadline)
    v, lines = K.load_board()
    if tag == "S0":
        sp = K.Spread(v, lines, K.find_spread(v, lines))
    else:
        W29 = [1, 7, 14, 19, 20, 24, 35, 39, 44, 47, 49, 57, 62, 67, 69, 72, 73, 85,
               90, 95, 99, 103, 108, 112, 113, 123, 125, 131, 141]
        four = [L for L in lines if len(set(W29) & set(L)) == 4][0]
        sp = K.Spread(v, lines, R.spread_containing(v, lines, four))

    cases = []
    for ci, L in enumerate(sp.spread):
        for E in itertools.combinations(sorted(L), 3):
            cases.append((ci, E))
    mine = cases[chunk::nchunks]

    t0 = time.time()
    res = []
    sets = {}
    for ci, E in mine:
        if time.time() - t0 > deadline:
            res.append({"class": ci, "E": list(E), "status": "SKIPPED_BUDGET"})
            continue
        sols, nodes, aborted = D.find_solutions(sp, E, limit_nodes=node_cap, limit_sols=200)
        status = ("BUDGET" if aborted else
                  ("SAT" if sols else "UNSAT_DONE"))
        for T in sols:
            C = frozenset(T) | frozenset(E)
            sets.setdefault(tuple(sorted(C)), []).append({"class": ci, "E": list(E), "T": list(T)})
        res.append({"class": ci, "E": list(E), "status": status,
                    "nodes": nodes, "n_sols": len(sols)})
    out = {"spread": tag, "chunk": chunk, "nchunks": nchunks, "node_cap": node_cap,
           "cases": res, "sets": sorted(sets.keys()),
           "provenance": {str(k): v2 for k, v2 in sets.items()},
           "elapsed": round(time.time() - t0, 1)}
    with open(outp, "w", encoding="utf-8") as f:
        json.dump(out, f)
    n_sat = sum(1 for r in res if r["status"] == "SAT")
    n_unsat = sum(1 for r in res if r["status"] == "UNSAT_DONE")
    n_bud = sum(1 for r in res if r["status"] == "BUDGET")
    n_skip = sum(1 for r in res if r["status"] == "SKIPPED_BUDGET")
    print(f"chunk {chunk}/{nchunks} {tag}: cases={len(res)} SAT={n_sat} "
          f"UNSAT_DONE={n_unsat} BUDGET={n_bud} SKIPPED={n_skip} "
          f"distinct_sets={len(sets)} t={out['elapsed']}s", flush=True)


if __name__ == "__main__":
    main()
