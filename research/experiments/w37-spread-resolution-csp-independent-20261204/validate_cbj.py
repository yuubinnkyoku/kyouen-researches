"""Validation of the CBJ solver against the plain DFS solver.

Two kinds of instances are used:

 1. The real geometry of W(3,3) (40 points / 40 lines, line size 4) with every
    m, and sub-sampled line sets (which are no longer geometric m-ovoids but are
    instances of exactly the same constraint shape).
 2. Random hypergraphs with the same shape: P points, B lines of size k, and
    "exactly m of these k points" as the constraint on every line.  These give
    plenty of both SAT and UNSAT cases and, crucially, plenty of cases where the
    backjumping actually fires (the real q=3/q=5 instances are solved with zero
    jumps, so they cannot test the jump logic at all).

For each instance both solvers must agree, and every SAT witness produced by
either solver is re-validated from the raw line lists.
"""

import random
import sys

import geom_from_scratch as G
from spread_csp import SpreadCSP
from spread_csp_cbj import SpreadCSP_CBJ


def check_instance(npoints, lines, m, limit=6.0, tag=""):
    a = SpreadCSP(npoints, lines, m)
    sa = a.solve(limit)
    b = SpreadCSP_CBJ(npoints, lines, m)
    sb = b.solve(limit)
    wa = wb = None
    if sa == "SAT":
        wa = all(sum(1 for p in L if p in set(a.selected())) == m for L in lines)
    if sb == "SAT":
        wb = all(sum(1 for p in L if p in set(b.selected())) == m for L in lines)
    ok = (sa == sb) and (wa is not False) and (wb is not False)
    return dict(tag=tag, npoints=npoints, nlines=len(lines), m=m,
                plain=sa, cbj=sb, plain_nodes=a.nodes, cbj_nodes=b.nodes,
                cbj_jumps=getattr(b, "jumps", 0), agree=ok,
                plain_witness_ok=wa, cbj_witness_ok=wb)


def real_q3_instances():
    pts, lines = G.build_isotropic_lines(3)
    inc = G.incidence(len(pts), lines)
    out = []
    for m in (1, 2, 3):
        out.append(check_instance(len(pts), lines, m, 30.0, "W(3,3) full m=%d" % m))
    # sub-sampled line sets: keep only every other line etc.
    for keep in (len(lines) // 4, len(lines) // 2, 3 * len(lines) // 4):
        sub = lines[:keep]
        for m in (1, 2):
            out.append(check_instance(len(pts), sub, m, 30.0,
                                      "W(3,3) first %d lines m=%d" % (keep, m)))
    return out


def random_instances(count, seed=12345):
    rng = random.Random(seed)
    out = []
    for i in range(count):
        npoints = rng.choice([12, 16, 20, 24])
        k = rng.choice([3, 4, 5])
        nlines = rng.choice([10, 20, 30])
        m = rng.choice([1, 2])
        lines = []
        seen = set()
        for _ in range(nlines):
            L = tuple(sorted(rng.sample(range(npoints), k)))
            if L in seen:
                continue
            seen.add(L)
            lines.append(L)
        out.append(check_instance(npoints, lines, m, 5.0,
                                  "random #%d P=%d L=%d k=%d m=%d"
                                  % (i, npoints, len(lines), k, m)))
    return out


def main():
    rows = real_q3_instances() + random_instances(120)
    bad = [r for r in rows if not r["agree"]]
    sats = sum(1 for r in rows if r["cbj"] == "SAT")
    unsats = sum(1 for r in rows if r["cbj"] == "UNSAT")
    timeouts = sum(1 for r in rows if r["cbj"] not in ("SAT", "UNSAT"))
    jumps = sum(r["cbj_jumps"] for r in rows)
    print("instances        : %d" % len(rows))
    print("  SAT / UNSAT / timeout : %d / %d / %d" % (sats, unsats, timeouts))
    print("  total CBJ jumps      : %d" % jumps)
    print("  disagreements        : %d" % len(bad))
    for r in rows:
        if r["nlines"] > 0 and ("W(3,3)" in r["tag"]):
            print("   %-34s plain %-5s %6d nd | cbj %-5s %6d nd jumps %d"
                  % (r["tag"], r["plain"], r["plain_nodes"],
                     r["cbj"], r["cbj_nodes"], r["cbj_jumps"]))
    if bad:
        print("FAILURES:")
        for r in bad:
            print("  ", r)
        return 1
    print("RESULT: all %d instances agree between plain DFS and CBJ" % len(rows))
    return 0


if __name__ == "__main__":
    sys.exit(main())
