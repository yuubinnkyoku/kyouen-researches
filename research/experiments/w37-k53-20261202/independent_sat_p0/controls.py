"""Controls for the p0 symmetry break.

(a) 55-point double-pencil witness must stay SAT with x_{p0} = 1 added.
    The recorded 55-set of ../../independent_sat/README.md is re-verified here directly
    against all 400 board lines, and it is checked whether it contains board point 0.
    (If it did not, we would have to transport it by a transvection; see SUMMARY.md.)
(b) the 0-extra (m = 0) instance, which is UNSAT, must stay UNSAT with x_{p0} = 1.
(c) for reference: the unforced versions of both.

Run: python controls.py   -> prints JSON lines, writes controls.json
"""
import json
import os
import sys
import time

sys.path.insert(0, os.path.join(os.environ["TEMP"], "pysatenv"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sat_common_p0 import Geom, build, verify_blocking  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))

# 55-point double pencil from ../../independent_sat/README.md
W55 = [int(t) for t in """0 2 3 4 5 6 7 15 36 50 60 61 62 64 67 68 69 71 74 75 76 78 81 82
83 85 88 89 90 92 95 96 97 99 102 103 104 113 134 148 162 169 190 225 232 239 267 274
281 316 337 344 358 372 393""".split()]
E55 = [71, 78, 85, 92, 99]          # the five extras: one spread class, board line 9
P0 = 0


def solve(clauses, nv, wall=600.0, conf_cap=0):
    from pysat.solvers import Cadical153
    s = Cadical153(bootstrap_with=clauses, use_timer=True)
    t0 = time.time()
    try:
        if conf_cap > 0:
            res = None
            conf = 0
            budget = 20000
            while True:
                s.conf_budget(budget)
                r = s.solve_limited(expect_interrupt=True)
                if r is not None:
                    res = r
                    conf += budget
                    break
                conf += budget
                if time.time() - t0 > wall or conf >= conf_cap:
                    break
                budget = min(budget * 2, conf_cap - conf, 100000)
                if budget <= 0:
                    break
            secs = time.time() - t0
            return res, conf, secs
        r = s.solve()
        return r, 0, time.time() - t0
    finally:
        s.delete()
        pass


def main():
    g = Geom()
    out = {}

    # ---- (a) direct re-verification of the recorded 55-set -------------------
    ok, bad = verify_blocking(g, W55)
    rec = {
        "size": len(W55),
        "blocking": ok,
        "n_uncovered": len(bad),
        "contains_point_0": P0 in W55,
        "extras_present": all(e in W55 for e in E55),
        "extras_all_in_one_spread_class": len({g.class_of_point[e] for e in E55}) == 1,
        "max_line_hit": max(g.hits(set(W55), li) for li in range(400)),
    }
    out["known_55_set_direct_check"] = rec
    print(json.dumps({"known_55_set": rec}), flush=True)

    # ---- (a') SAT instance of the 55-set, forced and unforced ----------------
    for tag, F in (("c55_unforced", []), ("c55_forced_p0", [P0])):
        clauses, nv, info = build(g, E55, cap=True, cap_k=6, exact=True,
                                  cover_card=True, force_points=F)
        res, conf, secs = solve(clauses, nv, wall=900.0)
        r = {"tag": tag, "nvars": nv, "nclauses": len(clauses), "force": F,
             "seconds": round(secs, 2), "conflicts": conf,
             "status": "SAT" if res else ("UNSAT" if res is False else "UNKNOWN")}
        if res:
            pass  # model check needs the solver; do it in solve_one_p0 for cleanliness
        out[tag] = r
        print(json.dumps({tag: r}), flush=True)

    # ---- (b) m = 0 (no extras; no ovoid for odd q) : UNSAT control ----------
    for tag, F in (("m0_unforced", []), ("m0_forced_p0", [P0])):
        clauses, nv, info = build(g, [], cap=True, cap_k=1, exact=False,
                                 cover_card=True, force_points=F)
        res, conf, secs = solve(clauses, nv, wall=900.0)
        r = {"tag": tag, "nvars": nv, "nclauses": len(clauses), "force": F,
             "seconds": round(secs, 2), "conflicts": conf,
             "status": "SAT" if res else ("UNSAT" if res is False else "UNKNOWN")}
        out[tag] = r
        print(json.dumps({tag: r}), flush=True)

    with open(os.path.join(HERE, "controls.json"), "w") as f:
        json.dump(out, f, indent=2)


if __name__ == "__main__":
    main()
