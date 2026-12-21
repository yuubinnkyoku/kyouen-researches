"""The same tabu kernel on the dual quadrangle.

`search.py` from w37-3ovoid-localsearch-20261204 is imported unchanged and its
`run_tabu` kernel is used verbatim; only the geometry object is substituted.
The dual geometry is duck-typed on the fields the kernel reads
(`n`, `nlines`, `line_points`, `pt_lines`, `col`):

    points of Q(4,q) = lines of W(3,q)
    lines  of Q(4,q) = stars at points of W(3,q)
    adjacency        = two lines of W meet

so the objective is still sum over lines of (load - 3)^2, the size is still
150, and the tabu parameters are identical.  This matters because Q(4,7) is
known to have a 3-ovoid (BLT 2009 Example 5), so a success here is a positive
control on the *code* at exactly the parameters where the W(3,7) instance
stalls.  Multiprocessing is deliberately avoided: a Windows spawn would
re-import `search` and silently drop the geometry patch.
"""

import argparse
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__),
                                                "..", "w37-3ovoid-localsearch-20261204")))
import geom  # noqa: E402
import search  # noqa: E402


class _Dual:
    """Line-intersection geometry of W(3,q): the point graph of Q(4,q)."""


def make_dual(q=7):
    g = geom.build(q)
    n, nlines = g["n"], g["nlines"]
    pt_lines = [[] for _ in range(n)]
    for li, L in enumerate(g["line_points"]):
        for p in L:
            pt_lines[p].append(li)

    d = _Dual()
    d.q = q
    d.n = nlines
    d.nlines = n
    d.col = g["dual"]
    d.line_points = np.array([sorted(pt_lines[p]) for p in range(n)], dtype=np.int64)
    d.pt_lines = np.array([sorted(g["line_points"][li]) for li in range(nlines)],
                          dtype=np.int64)
    d.points_w = g["points"]
    d.line_points_w = g["line_points"]
    return g, d


def make_w(q=7):
    g = geom.build(q)
    n, nlines = g["n"], g["nlines"]
    pt_lines = [[] for _ in range(n)]
    for li, L in enumerate(g["line_points"]):
        for p in L:
            pt_lines[p].append(li)

    w = _Dual()
    w.q = q
    w.n = n
    w.nlines = nlines
    w.col = g["col"]
    w.line_points = np.array([sorted(L) for L in g["line_points"]], dtype=np.int64)
    w.pt_lines = np.array([sorted(pt_lines[p]) for p in range(n)], dtype=np.int64)
    w.points_w = g["points"]
    w.line_points_w = g["line_points"]
    return g, w


def run(which, m=3, restarts=8, iters=40000, stall=12000, topk=48, seed0=0,
        q=7):
    g = geom.build(q)
    if which == "dual":
        geo = make_dual(q)[1]
    else:
        geo = make_w(q)[1]
    search.get_W = lambda qq: geo
    prob = search.Problem(q, m)

    # the substitution must not change the shape of the instance
    n = (q * q + 1) * (q + 1)
    assert prob.n == n and prob.nlines == n
    assert prob.size == m * (q * q + 1)   # ovoid size, not m * #points
    assert prob.line_points.shape == (n, q + 1) and prob.pt_lines.shape == (n, q + 1)

    out = []
    for r in range(restarts):
        t0 = time.time()
        res = search.run_tabu(prob, seed0 + r, iters=iters, stall=stall, topk=topk)
        chk = prob.verify(res["best_set"])
        assert chk["size_ok"]
        assert chk["defect"] == res["best_defect"], (chk["defect"], res["best_defect"])
        out.append({
            "seed": seed0 + r,
            "best_defect": res["best_defect"],
            "verified_defect": chk["defect"],
            "it_histogram": chk["load_histogram"],
            "seconds": round(time.time() - t0, 2),
            "size": chk["size"],
        })
        print(f"  {which} seed {seed0 + r}: defect {res['best_defect']} "
              f"hist {chk['load_histogram']} ({out[-1]['seconds']}s)")
        if chk["defect"] == 0:
            break
    return prob, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--which", default="both", choices=["w", "dual", "both"])
    ap.add_argument("--restarts", type=int, default=8)
    ap.add_argument("--iters", type=int, default=40000)
    ap.add_argument("--stall", type=int, default=12000)
    ap.add_argument("--out", default="output/search_compare.json")
    args = ap.parse_args()

    report = {"task": "same tabu kernel on W(3,7) and on its dual Q(4,7)",
              "m": 3, "size": 150, "iters": args.iters, "stall": args.stall,
              "restarts": args.restarts}
    witnesses = {}
    for which in (["w"] if args.which == "w" else ["dual"] if args.which == "dual"
                  else ["w", "dual"]):
        prob, out = run(which, restarts=args.restarts, iters=args.iters,
                        stall=args.stall)
        report[which] = out
        best = min(out, key=lambda r: r["best_defect"])
        report[which + "_best_defect"] = best["best_defect"]
        if best["best_defect"] == 0:
            rb = [r for r in out if r["best_defect"] == 0][0]
            witnesses[which] = rb

    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=1, sort_keys=True)
    print("wrote", args.out)


if __name__ == "__main__":
    main()
