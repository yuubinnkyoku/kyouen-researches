"""Parallel sweep over 'spread + 2 extras' pairs.

Each pair {e1,e2} gets a CNF: one point per spread class (>=1, capacity relaxed in
the extras' classes), units for e1,e2, and one clause per non-spread line.
With a conflict budget: UNSAT is definitive, None = UNKNOWN (budget exhausted).

usage: python -u sweep.py <conf_budget> <nworkers> <out.jsonl> [max_pairs] [wall_s]
"""
import json
import os
import sys
import time
from multiprocessing import Pool

from satcore import make_solver, model_to_set, NP
from gq import verify_blocking

BUDGET = int(sys.argv[1]) if len(sys.argv) > 1 else 6000
NW = int(sys.argv[2]) if len(sys.argv) > 2 else 8
OUT = sys.argv[3] if len(sys.argv) > 3 else "sweep.jsonl"
MAXP = int(sys.argv[4]) if len(sys.argv) > 4 else 10 ** 9
WALL = float(sys.argv[5]) if len(sys.argv) > 5 else 10 ** 9


def job(args):
    a, b = args
    t0 = time.time()
    s, nv = make_solver([a, b])
    try:
        s.conf_budget(BUDGET)
        r = s.solve_limited()
        st = s.accum_stats()
        rec = {"pair": [a, b], "status": "SAT" if r else ("UNSAT" if r is False else "UNKNOWN"),
               "conflicts": st.get("conflicts"), "sec": round(time.time() - t0, 3)}
        if r:
            C = model_to_set(s.get_model())
            ok, miss = verify_blocking(C)
            rec["witness"] = sorted(C)
            rec["witness_size"] = len(C)
            rec["witness_blocking"] = ok
            rec["witness_miss"] = miss
    finally:
        s.delete()
    return rec


if __name__ == "__main__":
    pairs = [(a, b) for a in range(NP) for b in range(a + 1, NP)][:MAXP]
    print(f"pairs={len(pairs)} budget={BUDGET} workers={NW} out={OUT}", flush=True)
    t_start = time.time()
    counts = {"SAT": 0, "UNSAT": 0, "UNKNOWN": 0}
    n = 0
    with open(OUT, "w", encoding="utf-8") as f, Pool(NW) as pool:
        for rec in pool.imap_unordered(job, pairs, chunksize=1):
            n += 1
            counts[rec["status"]] += 1
            f.write(json.dumps(rec) + "\n")
            if rec["status"] == "SAT":
                f.flush()
                print("SAT!", json.dumps(rec), flush=True)
            if n % 20 == 0:
                f.flush()
                el = time.time() - t_start
                print(f"{n}/{len(pairs)} {counts} {el:.1f}s "
                      f"({1000*el/n:.2f} ms/pair)", flush=True)
            if time.time() - t_start > WALL:
                print("WALL LIMIT reached", flush=True)
                break
    el = time.time() - t_start
    print("DONE", n, counts, f"{el:.1f}s", f"{1000*el/max(n,1):.2f} ms/pair", flush=True)
    with open(OUT.replace(".jsonl", "_meta.json"), "w", encoding="utf-8") as f:
        json.dump({"budget": BUDGET, "workers": NW, "pairs_total": len(pairs),
                   "processed": n, "counts": counts, "seconds": round(el, 1),
                   "ms_per_pair": round(1000 * el / max(n, 1), 3)}, f, indent=1)
