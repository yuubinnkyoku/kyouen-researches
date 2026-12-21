"""Solve one W(3,7) k=53 instance (COPY of ../../independent_sat/solve_one.py)
plus `--force-points`: unit clauses x_p = 1 for the listed point ids.

usage: python solve_one_p0.py --tag ID --extras "a b c" [--force-points "0"]
                              [--cap] [--cap-k 4] [--exact] [--cover-card]
                              [--conf-cap N] [--wall S] [--solver cadical153]

Prints one JSON object on stdout.  status: SAT | UNSAT | UNKNOWN.
For SAT the model is extracted as a point set and verified against all 400 lines.
"""
import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.join(os.environ["TEMP"], "pysatenv"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sat_common_p0 import Geom, build, verify_blocking  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--extras", default="")
    ap.add_argument("--force-points", default="")
    ap.add_argument("--cap", action="store_true")
    ap.add_argument("--cap-k", type=int, default=4)
    ap.add_argument("--exact", action="store_true")
    ap.add_argument("--cover-card", action="store_true")
    ap.add_argument("--overlap", type=int, default=-1)
    ap.add_argument("--conf-cap", type=int, default=0)
    ap.add_argument("--wall", type=float, default=120.0)
    ap.add_argument("--chunk", type=int, default=20000)
    ap.add_argument("--max-chunk", type=int, default=100000)
    ap.add_argument("--solver", default="cadical153")
    ap.add_argument("--dump-cnf", default="")
    a = ap.parse_args()

    g = Geom()
    E = [int(t) for t in a.extras.split()] if a.extras.strip() else []
    F = [int(t) for t in a.force_points.split()] if a.force_points.strip() else []
    t0 = time.time()
    clauses, nv, info = build(g, E, cap=a.cap, cap_k=a.cap_k, exact=a.exact,
                              cover_card=a.cover_card,
                              overlap=(a.overlap if a.overlap >= 0 else None),
                              force_points=F)
    t_build = time.time() - t0
    if a.dump_cnf:
        with open(a.dump_cnf, "w") as f:
            f.write("p cnf %d %d\n" % (nv, len(clauses)))
            for cl in clauses:
                f.write(" ".join(map(str, cl)) + " 0\n")

    from pysat.solvers import Cadical153, Glucose4
    cls = {"cadical153": Cadical153, "glucose4": Glucose4}[a.solver]
    t0 = time.time()
    s = cls(bootstrap_with=clauses, use_timer=True)
    res = None
    conf = 0
    try:
        if a.conf_cap > 0:
            budget = min(a.chunk, a.conf_cap)
            while True:
                s.conf_budget(budget)
                r = s.solve_limited(expect_interrupt=True)
                if r is not None:
                    res = r
                    conf += budget
                    break
                conf += budget
                if time.time() - t0 > a.wall or conf >= a.conf_cap:
                    break
                budget = min(budget * 2, a.conf_cap - conf, a.max_chunk)
                if budget <= 0:
                    break
        else:
            r = s.solve()
            if r is not None:
                res = r
        secs = time.time() - t0
        out = {
            "tag": a.tag, "extras": E, "force_points": F,
            "cap": a.cap, "cap_k": a.cap_k, "overlap": a.overlap, "exact": a.exact,
            "cover_card": a.cover_card,
            "solver": a.solver, "nvars": nv, "nclauses": len(clauses),
            "t_build": round(t_build, 3), "seconds": round(secs, 3),
            "conf_budget_used": conf, "conf_cap": a.conf_cap, "wall": a.wall,
            "conf_per_s": round(conf / secs, 1) if secs > 0 else None,
        }
        if res is None:
            out["status"] = "UNKNOWN"
        elif res:
            model = s.get_model()
            C = sorted(g.point_of_var(v) for v in model if 0 < v <= 400)
            ok, bad = verify_blocking(g, C)
            out.update({
                "status": "SAT", "size": len(C), "blocking": ok,
                "n_uncovered": len(bad),
                "extras_subset": all(e in C for e in E),
                "forced_subset": all(q in C for q in F),
                "max_hit": max(g.hits(set(C), li) for li in range(400)),
                "set": C,
            })
        else:
            out["status"] = "UNSAT"
    finally:
        s.delete()
    print(json.dumps(out))


if __name__ == "__main__":
    main()
