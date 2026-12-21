"""m=1 control (K=27): try to refute each single extra with Cadical, under a
per-case wall-clock limit enforced by a watchdog thread (pysat interrupt).

Usage: python control_m1.py <chunk> <nchunks> <per_case_s> <deadline_s> <out.json>
Status per case: UNSAT_PROVEN / SAT (would be a 27-set witness!) / TIMEOUT.
"""
import json
import os
import sys
import time
import threading

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as K
import run_census as R


def solve_case(sp, extra, limit_s, v):
    """True=UNSAT proven, False=SAT (model found), None=timeout."""
    from pysat.solvers import Cadical153
    import itertools
    clauses = []
    for L in sp.spread:
        clauses.append([p + 1 for p in L])
        for a, b in itertools.combinations(L, 2):
            clauses.append([-(a + 1), -(b + 1)])
    clauses.append([-(extra + 1)])
    E = {extra}
    for L in sp.nonspread:
        if E & set(L):
            continue
        clauses.append([p + 1 for p in L])
    s = Cadical153(bootstrap_with=clauses)
    done = {"v": None}

    def run():
        done["v"] = s.solve()

    th = threading.Thread(target=run, daemon=True)
    th.start()
    th.join(limit_s)
    if th.is_alive():
        try:
            s.interrupt()
        except Exception:
            pass
        th.join(5)
        s.delete()
        return None
    s.delete()
    return not done["v"]


def main():
    chunk, nchunks, limit_s, deadline, outp = sys.argv[1:6]
    chunk, nchunks, limit_s, deadline = int(chunk), int(nchunks), float(limit_s), float(deadline)
    v, lines = K.load_board()
    W29 = [1, 7, 14, 19, 20, 24, 35, 39, 44, 47, 49, 57, 62, 67, 69, 72, 73, 85,
           90, 95, 99, 103, 108, 112, 113, 123, 125, 131, 141]
    four = [L for L in lines if len(set(W29) & set(L)) == 4][0]
    sp = K.Spread(v, lines, R.spread_containing(v, lines, four))   # S1
    mine = list(range(v))[chunk::nchunks]
    t0 = time.time()
    res = []
    for p in mine:
        if time.time() - t0 > deadline:
            res.append({"extra": p, "status": "SKIPPED_DEADLINE"})
            continue
        r = solve_case(sp, p, limit_s, v)
        res.append({"extra": p,
                    "status": "UNSAT_PROVEN" if r is True else ("SAT_27SET" if r is False else "TIMEOUT"),
                    "secs": round(time.time() - t0, 1)})
    with open(outp, "w", encoding="utf-8") as f:
        json.dump({"chunk": chunk, "nchunks": nchunks, "per_case_s": limit_s,
                   "spread": "S1", "cases": res}, f)
    from collections import Counter
    print(f"chunk {chunk}: " + str(dict(Counter(r["status"] for r in res))), flush=True)


if __name__ == "__main__":
    main()
