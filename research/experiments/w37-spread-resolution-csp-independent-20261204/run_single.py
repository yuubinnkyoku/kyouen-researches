"""Run one (q, m) instance of the spread-resolution CSP and report exactly.

Usage:
    python run_single.py Q M SECONDS [--solver plain|cbj] [--json OUT.json]
                                      [--witness OUT.json]

Prints a one-line summary and, if SAT, re-validates the witness from scratch
against the raw line list (independent of the solver's own bookkeeping).
"""

import argparse
import json
import sys
import time

import geom_from_scratch as G
from spread_csp import SpreadCSP
from spread_csp_cbj import SpreadCSP_CBJ


def ordered_lines(q, verbose=False):
    """Geometry + one spread; lines reordered so the spread comes first."""
    t0 = time.time()
    pts, lines = G.build_isotropic_lines(q)
    inc = G.incidence(len(pts), lines)
    assert len(pts) == (q + 1) * (q * q + 1), "point count"
    assert len(lines) == (q + 1) * (q * q + 1), "line count"
    assert all(len(l) == q + 1 for l in lines), "line size"
    assert all(len(a) == q + 1 for a in inc), "lines through a point"
    spread, log = G.build_spread(len(pts), lines, inc, q)
    assert len(spread) == q * q + 1
    covered = set()
    for li in spread:
        covered.update(lines[li])
    assert len(covered) == len(pts), "spread must cover every point"
    assert sum(len(lines[li]) for li in spread) == len(pts), "spread disjoint"
    sp = set(spread)
    order = list(spread) + [li for li in range(len(lines)) if li not in sp]
    build_seconds = time.time() - t0
    return dict(points=pts, lines=lines, inc=inc, spread=spread,
                spread_log=log, order=order, build_seconds=build_seconds)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("q", type=int)
    ap.add_argument("m", type=int)
    ap.add_argument("seconds", type=float)
    ap.add_argument("--solver", default="plain", choices=["plain", "cbj"])
    ap.add_argument("--json", default=None)
    ap.add_argument("--witness", default=None)
    ap.add_argument("--order", default="spread-first",
                    choices=["spread-first", "natural"])
    args = ap.parse_args(argv)

    geo = ordered_lines(args.q)
    lines = geo["lines"]
    if args.order == "spread-first":
        L = [lines[li] for li in geo["order"]]
    else:
        L = list(lines)

    cls = SpreadCSP if args.solver == "plain" else SpreadCSP_CBJ
    solver = cls(len(geo["points"]), L, args.m, tag="q%d m%d" % (args.q, args.m))
    t0 = time.time()
    status = solver.solve(args.seconds)
    wall = time.time() - t0
    st = solver.stats()
    st["wall_seconds"] = round(wall, 3)
    st["build_seconds"] = round(geo["build_seconds"], 3)
    st["solver"] = args.solver

    out = {"stats": st, "validation": None, "witness": None}
    if status == "SAT":
        sel = solver.selected()
        val = G.validate_ovoid(sel, lines, args.m, args.q)
        out["validation"] = val
        out["witness"] = sel
        assert val["is_m_ovoid"], "SAT returned but witness failed validation!"
    print(json.dumps({k: st[k] for k in
                      ("tag", "status", "nodes", "seconds", "wall_seconds",
                       "max_depth", "timed_out")}, ensure_ascii=False)
          + (" jumps=%d" % st["jumps"] if "jumps" in st else "")
          + (" witness_ok=%s" % out["validation"]["is_m_ovoid"]
             if out["validation"] else ""), flush=True)

    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=1)
    if args.witness and out["witness"] is not None:
        with open(args.witness, "w", encoding="utf-8") as f:
            json.dump(out["witness"], f)
    return 0


if __name__ == "__main__":
    sys.exit(main())
