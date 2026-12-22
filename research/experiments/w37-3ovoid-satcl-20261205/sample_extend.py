"""Scan several seed-independent 2-covers of the line side for extendability.

For each seed s:
  1. generate a 2-cover Y_s different from the stored one, by solving the m=2
     line-side CNF with two random lines forced to 1 and two to 0;
     verify (journal) that every point lies on exactly 2 lines of Y_s;
  2. test extendability to m = 3 and m = 4 by the fixed-2-cover CNF of
     extend_cnf.py (subprocess with a wall-clock limit);
  3. record status, wall time, conflicts and the solution size.

    python sample_extend.py --seeds 1 2 3 --time3 60 --time4 120
"""

import argparse
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))

import wplane  # noqa: E402
from pysat.card import IDPool, CardEnc, EncType  # noqa: E402
from pysat.formula import CNF  # noqa: E402
from pysat.solvers import Solver  # noqa: E402


def row_exactly(cnf, vpool, lits, need):
    for cl in CardEnc.atmost(lits=lits, bound=need, vpool=vpool,
                             encoding=EncType.totalizer).clauses:
        cnf.append(cl)
    for cl in CardEnc.atleast(lits=lits, bound=need, vpool=vpool,
                              encoding=EncType.totalizer).clauses:
        cnf.append(cl)


def gen_2cover(q, seed, f1=2, f0=2):
    import random
    geo = wplane.build(q)
    nl = len(geo["iso_lines"])
    rng = random.Random(seed)
    cnf = CNF()
    vpool = IDPool()

    def v(i):
        return vpool.id(("y", i))

    for p in range(geo["n"]):
        row_exactly(cnf, vpool, [v(li) for li in geo["lines_through"][p]], 2)
    picks = rng.sample(range(nl), f1 + f0)
    for i in picks[:f1]:
        cnf.append([v(i)])
    for i in picks[f1:]:
        cnf.append([-v(i)])
    t0 = time.time()
    with Solver(name="cadical195") as s:
        s.append_formula(cnf.clauses)
        res = s.solve()
        st = s.accum_stats()
        rec = {"seed": seed, "status": "sat" if res else "unsat",
               "gen_wall_s": round(time.time() - t0, 2),
               "gen_conflicts": int(st.get("conflicts", 0)),
               "forced_one": picks[:f1], "forced_zero": picks[f1:]}
        if not res:
            return rec, None
        model = s.get_model()
    tgt = {v(i): i for i in range(nl)}
    Y = sorted(tgt[lit] for lit in model if lit in tgt)
    prof = {}
    for p in range(geo["n"]):
        k = sum(1 for li in geo["lines_through"][p] if li in set(Y))
        prof[k] = prof.get(k, 0) + 1
    rec["size"] = len(Y)
    rec["profile"] = {str(k): c for k, c in sorted(prof.items())}
    rec["valid"] = prof == {2: geo["n"]}
    return rec, Y


def extend(fix_path, m, tlim, out_path, solver="cadical195"):
    cmd = ["python", os.path.join(HERE, "extend_cnf.py"), "--fix", fix_path,
           "--m", str(m), "--solver", solver, "--out", out_path]
    t0 = time.time()
    try:
        cp = subprocess.run(cmd, capture_output=True, text=True, timeout=tlim)
        wall = round(time.time() - t0, 2)
        if os.path.exists(out_path):
            r = json.load(open(out_path))
            return {"m": m, "status": r["status"], "wall_s": r["wall_s"],
                    "conflicts": r["stats"].get("conflicts"),
                    "size": r.get("size"), "profile": r.get("profile"),
                    "includes_fixed": r.get("includes_fixed")}
        return {"m": m, "status": "error", "wall_s": wall,
                "stderr": cp.stderr[-300:]}
    except subprocess.TimeoutExpired:
        return {"m": m, "status": "limit", "wall_s": round(time.time() - t0, 2)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=7)
    ap.add_argument("--seeds", type=int, nargs="+", default=[1, 2, 3])
    ap.add_argument("--time3", type=float, default=60.0)
    ap.add_argument("--time4", type=float, default=120.0)
    ap.add_argument("--out", default=os.path.join(HERE, "output", "scan_extend.json"))
    a = ap.parse_args()
    rows = []
    for s in a.seeds:
        gen, Y = gen_2cover(a.q, s)
        fixp = os.path.join(HERE, "output", f"q{a.q}_m2_seed{s}.json")
        if Y is None:
            rows.append({"seed": s, "gen": gen})
            continue
        json.dump({"q": a.q, "m": 2, "seed": s, "solution": Y,
                   "size": len(Y), "profile": gen["profile"]},
                  open(fixp, "w"), indent=1)
        row = {"seed": s, "gen": gen}
        row["ext_m3"] = extend(fixp, 3, a.time3,
                               os.path.join(HERE, "output", f"q{a.q}_m2_seed{s}_m3.json"))
        row["ext_m4"] = extend(fixp, 4, a.time4,
                               os.path.join(HERE, "output", f"q{a.q}_m2_seed{s}_m4.json"))
        rows.append(row)
        print(json.dumps(row, indent=1), flush=True)
    json.dump(rows, open(a.out, "w"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
