"""Independent probe: W(3,7) k=53 blocking set, CNF per extra-triple orbit.

Feasibility probe with an off-the-shelf CDCL solver (pysat / CaDiCaL) so that the
custom C search (w37k53.c) has an independent oracle.  Not part of the deliverable
program; only a cross-check.

usage: python sat_probe.py <lo> <hi> [--wall S] [--solver cadical153]
"""
import os
import sys
import time
import json

sys.path.insert(0, os.path.join(os.environ["TEMP"], "pysatenv"))

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    with open(os.path.join(HERE, "w37_board.txt")) as f:
        hdr = f.readline().split()
        assert hdr == ["400", "400"], hdr
        lines = [[int(t) for t in ln.split()] for ln in f if ln.strip()]
    assert len(lines) == 400 and all(len(L) == 8 for L in lines)
    lop = [[] for _ in range(400)]
    for li, L in enumerate(lines):
        for p in L:
            lop[p].append(li)
    assert all(len(v) == 8 for v in lop)
    with open(os.path.join(HERE, "spread_w37.txt")) as f:
        spread = [int(t) for t in f.read().split()]
    assert len(spread) == 50
    cls = [None] * 400
    pos = [None] * 400
    for c, li in enumerate(spread):
        for j, p in enumerate(lines[li]):
            assert cls[p] is None
            cls[p] = c
            pos[p] = j
    assert all(x is not None for x in cls)
    spset = set(spread)
    reps = []
    with open(os.path.join(HERE, "reps_m3.txt")) as f:
        for ln in f:
            t = [int(x) for x in ln.split()]
            if len(t) >= 3:
                reps.append(tuple(t[:3]))
    return lines, lop, spread, spset, cls, pos, reps


def build_cnf(g, E):
    lines, lop, spread, spset, cls, pos, reps = g
    def var(c, j):
        return c * 8 + j + 1
    def varp(p):
        return var(cls[p], pos[p])
    clauses = []
    # exactly one point per class
    for c in range(50):
        clauses.append([var(c, j) for j in range(8)])
        for j in range(8):
            for k in range(j + 1, 8):
                clauses.append([-var(c, j), -var(c, k)])
    # extras are not transversal points
    for e in E:
        clauses.append([-varp(e)])
    req = 0
    for li, L in enumerate(lines):
        if li in spset:
            continue
        if any(p in E for p in L):
            continue
        req += 1
        clauses.append([varp(p) for p in L])
    return clauses, req


def verify(g, pts):
    lines = g[0]
    s = set(pts)
    if len(s) != len(pts):
        return False, "dup"
    bad = [li for li, L in enumerate(lines) if not any(p in s for p in L)]
    return (not bad), "uncovered=%d" % len(bad)


def main():
    lo = int(sys.argv[1])
    hi = int(sys.argv[2])
    wall = 60.0
    solver_name = "cadical153"
    args = sys.argv[3:]
    for i, a in enumerate(args):
        if a == "--wall":
            wall = float(args[i + 1])
        if a == "--solver":
            solver_name = args[i + 1]
    g = load()
    from pysat.formula import CNF
    from pysat.solvers import Solver
    for idx in range(lo, min(hi, len(g[6]))):
        E = g[6][idx]
        clauses, req = build_cnf(g, E)
        cnf = CNF(from_clauses=clauses)
        t0 = time.time()
        with Solver(name=solver_name, bootstrap_with=cnf, use_timer=True) as s:
            st = s.solve_limited(expect_interrupt=True)
            # pysat: solve_limited may return None on interrupt
            el = time.time() - t0
            model = s.get_model() if st else None
        print("ORBIT %2d E=%s req=%d status=%s wall=%.2fs" % (
            idx, E, req, "SAT" if st else ("UNKNOWN" if st is None else "UNSAT"), el))
        if st and model:
            pts = []
            for c in range(50):
                for j in range(8):
                    v = c * 8 + j + 1
                    if v in model or -v not in model:
                        if v in set(model):
                            pts.append(g[0][g[2][c]][j])
            ok, msg = verify(g, pts)
            print("   n=%d verify=%s %s" % (len(pts), ok, msg))
            print("   PTS " + " ".join(str(p) for p in pts))
        sys.stdout.flush()


if __name__ == "__main__":
    main()
