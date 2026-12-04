"""Run every control and the q = 7 attempts, and write one consolidated JSON.

    python run_controls.py [--quick]

Budgets: the q = 3 and q = 5 controls are given 120 s each (they all finish in
well under a second).  The q = 7 instances get the budgets required by the
brief: 120 s for m = 1 (which suffices) and a hard 240 s wall clock for m = 2
and m = 3.  With --quick every instance gets 20 s instead (smoke test).

Each SAT result is re-validated from the raw line lists; an UNSAT result is a
complete search of the whole tree (no node cap was hit), which is recorded
explicitly as "closed": true.
"""

import argparse
import json
import time

import geom_from_scratch as G
from spread_csp import SpreadCSP
from spread_csp_cbj import SpreadCSP_CBJ


def instance(q, m, seconds, solver="plain", geo_cache={}):
    if q not in geo_cache:
        t0 = time.time()
        pts, lines = G.build_isotropic_lines(q)
        inc = G.incidence(len(pts), lines)
        spread, log = G.build_spread(len(pts), lines, inc, q)
        assert len(pts) == (q + 1) * (q * q + 1) == len(lines)
        assert len(spread) == q * q + 1
        assert all(len(l) == q + 1 for l in lines)
        sp = set(spread)
        order = list(spread) + [li for li in range(len(lines)) if li not in sp]
        geo_cache[q] = dict(points=pts, lines=lines, spread=spread, log=log,
                            order=order, build=time.time() - t0)
    g = geo_cache[q]
    L = [g["lines"][li] for li in g["order"]]
    cls = SpreadCSP if solver == "plain" else SpreadCSP_CBJ
    s = cls(len(g["points"]), L, m, tag="q%d m%d %s" % (q, m, solver))
    t0 = time.time()
    status = s.solve(seconds)
    wall = time.time() - t0
    rec = dict(s.stats())
    rec["wall_seconds"] = round(wall, 3)
    rec["solver"] = solver
    rec["closed"] = (status in ("SAT", "UNSAT"))
    rec["build_seconds"] = round(g["build"], 3)
    if status == "SAT":
        val = G.validate_ovoid(s.selected(), g["lines"], m, q)
        assert val["is_m_ovoid"] or m > len(g["lines"][0]), "invalid witness!"
        rec["witness_check"] = {
            "size": val["size"], "expected_size": val["expected_size"],
            "size_ok": val["size_ok"], "no_duplicates": val["no_duplicates"],
            "line_count_histogram": val["line_count_histogram"],
            "num_lines_wrong": val["num_lines_wrong"],
            "is_m_ovoid": val["is_m_ovoid"],
        }
        rec["witness"] = s.selected()
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    args = ap.parse_args()
    cap = 20.0 if args.quick else None

    plan = []
    # (q, m, budget_seconds, expectation)
    for q, m, exp in [(3, 1, "UNSAT (q odd has no ovoid, Thas)"),
                      (3, 2, "SAT"), (3, 3, "UNSAT (m=3 of 4 points per line)"),
                      (5, 1, "UNSAT (Thas)"), (5, 2, "SAT"), (5, 3, "SAT"),
                      (5, 4, "SAT"), (5, 5, "UNSAT (m=q+1 forces all points)")]:
        plan.append((q, m, min(120.0, cap) if cap else 120.0, exp))
    plan.append((7, 1, min(120.0, cap) if cap else 180.0, "UNSAT (Thas)"))
    plan.append((7, 2, cap or 240.0, "SAT expected"))
    plan.append((7, 3, cap or 240.0, "OPEN, no expectation"))

    geo_cache = {}
    rows = []
    for q, m, secs, exp in plan:
        rec = instance(q, m, secs, geo_cache=geo_cache)
        rec["expectation"] = exp
        rows.append(rec)
        print("%-28s %-7s nodes %8d  %7.2fs  closed=%s%s"
              % ("q=%d m=%d" % (q, m), rec["status"], rec["nodes"],
                 rec["seconds"], rec["closed"],
                 ("  witness_ok=%s" % rec["witness_check"]["is_m_ovoid"])
                 if "witness_check" in rec else ""), flush=True)

    out = {"plan": [{"q": q, "m": m, "seconds": s, "expectation": e}
                    for q, m, s, e in plan],
           "results": rows}
    name = "runs/controls_quick.json" if args.quick else "runs/controls.json"
    with open(name, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print("written", name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
