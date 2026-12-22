"""MaxSAT reformulation of the exact-cover (XCC) instance.

For each of the 800 columns (400 points + 400 planes) we introduce a soft
variable v_c that is true iff the column is satisfied (its selected count equals
demand m-2).  Hard clauses link v_c to cardinality constraints on the candidate
lines of that column; soft clauses (v_c, weight 1) ask MaxSAT to maximise the
number of satisfied columns.  An optimum of 800 is a solution; below 800 means
no extension for that fixed 2-cover.

    python maxsat_exact.py --fix output/dual_q7_m2.json --m 3 --time 120
    python maxsat_exact.py --fix output/dual_q7_m2.json --m 4 --time 120
"""

import argparse
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))

import wplane
from exact_cover_m4 import build_instance
from pysat.formula import WCNF, IDPool
from pysat.card import CardEnc, EncType
from pysat.examples.rc2 import RC2


def solve_worker(wcnf, q):
    try:
        from pysat.examples.rc2 import RC2
        with RC2(wcnf, solver="g4") as rc2:
            m = rc2.compute()
        q.put(("ok", m))
    except Exception as e:
        q.put(("err", str(e)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=7)
    ap.add_argument("--fix", default="")
    ap.add_argument("--m", type=int, default=4)
    ap.add_argument("--time", type=float, default=120.0)
    ap.add_argument("--out", default="")
    a = ap.parse_args()

    fixrec = json.load(open(a.fix))
    fixed = fixrec["solution"]
    if not a.q:
        a.q = fixrec["q"]
    free, demands, rows, col_rowmask, n, nl = build_instance(a.q, a.m, fixed)
    nrows = len(free)
    ncols = len(demands)
    demand = a.m - 2

    # candidate rows per column
    col_cands = [[] for _ in range(ncols)]
    for ri, cols in enumerate(rows):
        for c in cols:
            col_cands[c].append(ri)

    pool = IDPool()
    pool.occupy(1, nrows + 1)
    v_var = [pool.id(("v", c)) for c in range(ncols)]

    wcnf = WCNF()
    t0 = time.time()
    for c in range(ncols):
        lits = [ri + 1 for ri in col_cands[c]]
        vc = v_var[c]
        atmost = CardEnc.atmost(lits, bound=demand, encoding=EncType.seqcounter, vpool=pool)
        atleast = CardEnc.atleast(lits, bound=demand, encoding=EncType.seqcounter, vpool=pool)
        for cl in atmost.clauses:
            wcnf.append([-vc] + list(cl))
        for cl in atleast.clauses:
            wcnf.append([-vc] + list(cl))
        wcnf.append([vc], weight=1)

    build_s = round(time.time() - t0, 2)
    # solve in a child process so we can enforce the wall clock
    import multiprocessing
    q = multiprocessing.Queue()
    p = multiprocessing.Process(target=solve_worker, args=(wcnf, q))
    t1 = time.time()
    p.start()
    p.join(timeout=a.time)
    status = "timeout"
    optimum = None
    model = None
    if p.is_alive():
        p.terminate()
        p.join()
        status = "timeout"
    else:
        try:
            tag, payload = q.get_nowait()
        except Exception:
            tag, payload = "err", "no result"
        if tag == "err":
            status = "error"
        elif payload is None:
            status = "unsat_hard"
        else:
            model = payload
            status = "optimal"
            optimum = sum(1 for c in range(ncols) if model[v_var[c] - 1] > 0)
    solve_s = round(time.time() - t1, 2)

    rec = {"q": a.q, "m": a.m, "fix": a.fix, "fixed_size": len(fixed),
           "method": "MaxSAT (RC2) on exact-cover instance",
           "free_lines": nrows, "columns": ncols, "demand": demand,
           "build_s": build_s, "solve_s": solve_s,
           "wall_s": round(time.time() - t0, 2),
           "status": status, "optimum_satisfied_columns": optimum,
           "all_columns_satisfied": optimum == ncols}
    if model is not None:
        chosen = [free[ri] for ri in range(nrows) if model[ri] > 0]
        Y = set(fixed) | set(chosen)
        geo = wplane.build(a.q)
        prof = {}
        for p in range(geo["n"]):
            k = sum(1 for li in geo["lines_through"][p] if li in Y)
            prof[k] = prof.get(k, 0) + 1
        rec["chosen_free"] = len(chosen)
        rec["total_size"] = len(Y)
        rec["point_profile"] = {str(k): c for k, c in sorted(prof.items())}
    if a.out:
        os.makedirs(os.path.dirname(a.out), exist_ok=True)
        json.dump(rec, open(a.out, "w"), indent=1)
    print(json.dumps(rec, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
