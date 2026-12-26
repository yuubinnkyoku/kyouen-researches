#!/usr/bin/env python3
"""Compact exact CP-SAT reduction for a=16 nonpartial trades (round16).

A,R are 16-line sets with equal W(3,7) point incidence k_p in {0,1,2}.
For a=16, n2=n in {1,2,3}, and Gamma_A,Gamma_R are matchings.

Normalise one double point p0 and its four incident selected lines by the
verified symplectic symmetry reduction (symmetry_reps.py):
    p0=0, A-pair={line0,line1}, R-pair={r1,r2} in one of five reps.
Then:
  * every one of the 14 other A-lines must meet exactly one of r1,r2
    outside p0 and must be skew to both line0,line1;
  * every one of the 14 other R-lines must meet exactly one of line0,line1
    outside p0 and must be skew to both r1,r2.
This leaves exactly 98 candidate P lines (Pc) and 98 candidate N lines (Nc).
Geometry of these candidates (checked below):
  * 14 r-points (on r1/r2 outside p0): each on 7 Pc lines, 0 Nc;
    equality forces exactly one selected Pc through each r-point.
  * 14 a-points (on line0/line1 outside p0): each on 7 Nc lines, 0 Pc;
    equality forces exactly one selected Nc through each a-point.
  * 343 nonfixed points: each lies on exactly 2 Pc and exactly 2 Nc lines;
    let their booleans be (p1,p2), (n1,n2).  Equality is
        p1+p2 == n1+n2 in {0,1,2}.
    x_q=1 (p1*p2) marks a double point; then equality gives n1=n2=1.
  * 28 nonfixed points lie on no candidate and have k=0.
The sum of exactly-one constraints at r-points gives sum Pc =14 (each Pc
meets exactly one r-point), and at a-points sum Nc=14.  Matching Gamma_A,
Gamma_R says each selected candidate line contains at most one x_q=1 point:
since x_q implies both Pc lines through q are selected (and equality both Nc),
the cap can be written unconditionally as sum_{q in line} x_q <= 1.
Finally sum_q x_q = n2-1 (the normalised p0 accounts for the remaining one).
These constraints are necessary and sufficient for a valid trade in the
normalised case; any solution is expanded to original line indices and checked
by the independent geometry verifier common.verify.
"""
from __future__ import annotations
import argparse
import json
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import get_geom, verify  # noqa: E402
from ortools.sat.python import cp_model  # noqa: E402

OUT = HERE / "output"
REPS = [(2, 3), (2, 4), (2, 6), (2, 7), (4, 6)]
AP = (0, 1)


def build_structure(rep, lines, through):
    r1, r2 = rep
    line_pts = [set(L) for L in lines]
    meetpoint = {}
    for l in range(400):
        for m in range(l + 1, 400):
            inter = line_pts[l] & line_pts[m]
            assert len(inter) <= 1
            if inter:
                q = next(iter(inter))
                meetpoint[(l, m)] = q
                meetpoint[(m, l)] = q
    # Candidate other P lines: meet r1 or r2 outside p0 and skew to line0,line1.
    Pc = []
    rgroup = defaultdict(list)
    for l in range(2, 400):
        q1 = meetpoint.get((l, r1))
        q2 = meetpoint.get((l, r2))
        if (q1 is not None and q1 != 0) or (q2 is not None and q2 != 0):
            assert not ((q1 not in (None, 0)) and (q2 not in (None, 0)))
            if (l, 0) not in meetpoint and (l, 1) not in meetpoint:
                Pc.append(l)
                rp = q1 if q1 not in (None, 0) else q2
                rgroup[rp].append(l)
    Nc = []
    agroup = defaultdict(list)
    for l in range(2, 400):
        if l in rep:
            continue
        q1 = meetpoint.get((l, 0))
        q2 = meetpoint.get((l, 1))
        if (q1 is not None and q1 != 0) or (q2 is not None and q2 != 0):
            assert not ((q1 not in (None, 0)) and (q2 not in (None, 0)))
            if (l, r1) not in meetpoint and (l, r2) not in meetpoint:
                Nc.append(l)
                ap = q1 if q1 not in (None, 0) else q2
                agroup[ap].append(l)
    assert len(Pc) == 98 and len(Nc) == 98
    assert sorted(rgroup) == sorted(set(lines[r1]) - {0} | set(lines[r2]) - {0})
    assert sorted(agroup) == sorted(set(lines[0]) - {0} | set(lines[1]) - {0})
    assert all(len(v) == 7 for v in rgroup.values()) and len(rgroup) == 14
    assert all(len(v) == 7 for v in agroup.values()) and len(agroup) == 14
    # point -> candidate incidence
    p_at = defaultdict(list)
    n_at = defaultdict(list)
    for i, l in enumerate(Pc):
        for q in lines[l]:
            p_at[q].append(i)
    for j, l in enumerate(Nc):
        for q in lines[l]:
            n_at[q].append(j)
    fixed_pts = set()
    for l in (0, 1, r1, r2):
        fixed_pts |= line_pts[l]
    # r-points and a-points are fixed; p0=0 fixed.
    for q in sorted(fixed_pts):
        if q in rgroup:
            assert len(p_at[q]) == 7 and len(n_at[q]) == 0
        elif q in agroup:
            assert len(p_at[q]) == 0 and len(n_at[q]) == 7
        else:
            assert q == 0 and len(p_at[q]) == 0 and len(n_at[q]) == 0
    nonfixed = []
    uncovered = []
    for q in range(400):
        if q in fixed_pts:
            continue
        if len(p_at[q]) == 0 and len(n_at[q]) == 0:
            uncovered.append(q)
        else:
            assert len(p_at[q]) == 2 and len(n_at[q]) == 2
            nonfixed.append(q)
    assert len(nonfixed) == 343 and len(uncovered) == 28
    # Per-candidate nonfixed point lists (7 each) for matching cap.
    p_nonfixed = [[q for q in lines[l] if q in set(nonfixed)] for l in Pc]
    n_nonfixed = [[q for q in lines[l] if q in set(nonfixed)] for l in Nc]
    assert all(len(x) == 7 for x in p_nonfixed) and all(len(x) == 7 for x in n_nonfixed)
    return dict(
        rep=rep, r1=r1, r2=r2, Pc=Pc, Nc=Nc, rgroup=dict(rgroup), agroup=dict(agroup),
        nonfixed=nonfixed, uncovered=uncovered, p_at=dict(p_at), n_at=dict(n_at),
        p_nonfixed=p_nonfixed, n_nonfixed=n_nonfixed, fixed_pts=fixed_pts,
    )


def build_model(st, n2, extra_clauses=True):
    m = cp_model.CpModel()
    Pc, Nc = st["Pc"], st["Nc"]
    pv = [m.NewBoolVar(f"p{i}") for i in range(98)]
    nv = [m.NewBoolVar(f"n{j}") for j in range(98)]
    idxP = {l: i for i, l in enumerate(Pc)}
    idxN = {l: j for j, l in enumerate(Nc)}
    # Exactly one candidate through each r-point / a-point.
    for rp, ls in st["rgroup"].items():
        m.Add(sum(pv[idxP[l]] for l in ls) == 1)
    for ap, ls in st["agroup"].items():
        m.Add(sum(nv[idxN[l]] for l in ls) == 1)
    # Redundant totals implied by the two group families.
    m.Add(sum(pv) == 14)
    m.Add(sum(nv) == 14)
    x = {}
    p_pairs = {}
    n_pairs = {}
    for q in st["nonfixed"]:
        i1, i2 = st["p_at"][q]
        j1, j2 = st["n_at"][q]
        p_pairs[q] = (i1, i2)
        n_pairs[q] = (j1, j2)
        psum = pv[i1] + pv[i2]
        nsum = nv[j1] + nv[j2]
        m.Add(psum == nsum)
        if n2 >= 2:
            xq = m.NewBoolVar(f"x{q}")
            m.Add(xq <= pv[i1])
            m.Add(xq <= pv[i2])
            m.Add(xq >= pv[i1] + pv[i2] - 1)
            x[q] = xq
        # For n2=1, x_q is identically zero (enforced by count below via none).
    if n2 >= 2:
        m.Add(sum(x.values()) == n2 - 1)
        # Matching: a selected candidate line has at most one double point.
        # x_q=1 implies both Pc lines through q are selected and (by equality)
        # both Nc lines, so these caps may be unconditional.
        for i in range(98):
            qs = [q for q in st["p_nonfixed"][i] if q in x]
            # Points q not in x have x_q=0, so sum over x-listed ones suffices.
            if qs:
                m.Add(sum(x[q] for q in qs) <= 1)
        for j in range(98):
            qs = [q for q in st["n_nonfixed"][j] if q in x]
            if qs:
                m.Add(sum(x[q] for q in qs) <= 1)
    # For n2=1, pairing constraints imply p1+p2<=1 and n1+n2<=1? Not directly:
    # equality only says sums equal; sum x (absent) doesn't forbid both=2. Add
    # explicit caps for n2=1: a double point besides p0 is forbidden.
    if n2 == 1:
        for q in st["nonfixed"]:
            i1, i2 = p_pairs[q]
            j1, j2 = n_pairs[q]
            m.Add(pv[i1] + pv[i2] <= 1)
            m.Add(nv[j1] + nv[j2] <= 1)
        # Matching caps vacuous when no double points exist.
    return m, pv, nv, x, p_pairs, n_pairs


def extract(st, solver, pv, nv, x, n2):
    Pc, Nc = st["Pc"], st["Nc"]
    A = [0, 1] + [Pc[i] for i in range(98) if solver.Value(pv[i])]
    R = list(st["rep"]) + [Nc[j] for j in range(98) if solver.Value(nv[j])]
    extra = {}
    if n2 >= 2:
        extra["model_double_points"] = sorted(q for q in x if solver.Value(x[q]))
        extra["model_x_count"] = len(extra["model_double_points"])
    return A, R, extra


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n2", type=int, required=True, choices=[1, 2, 3])
    ap.add_argument("--rep", type=str, default="2,3")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--seconds", type=float, default=120.0)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", required=True)
    ap.add_argument("--log", action="store_true")
    args = ap.parse_args()
    rep = tuple(int(x) for x in args.rep.split(","))
    assert rep in REPS
    pts, lines, through, _ = get_geom()
    st = build_structure(rep, lines, through)
    t0 = time.time()
    m, pv, nv, x, p_pairs, n_pairs = build_model(st, args.n2)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = args.seconds
    solver.parameters.num_search_workers = args.workers
    solver.parameters.random_seed = args.seed
    logf = None
    if args.log:
        logf = open(args.out + ".log", "w")
        solver.parameters.log_search_progress = True
        solver.log_callback = lambda s: (logf.write(s + "\n"), logf.flush())
    status = solver.Solve(m)
    wall = time.time() - t0
    name = solver.StatusName(status)
    rec = dict(
        model="compact_v1", a=16, n2=args.n2, rep=list(rep), workers=args.workers,
        internal_limit_s=args.seconds, seed=args.seed, status=name,
        wall_s=round(wall, 3), solve_s=round(solver.WallTime(), 3),
        conflicts=solver.NumConflicts(), branches=solver.NumBranches(),
        deterministic_time=round(solver.deterministic_time, 3),
        timestamp=time.strftime("%Y-%m-%d %H:%M:%S"),
        structural_stats=dict(
            Pc=len(st["Pc"]), Nc=len(st["Nc"]), rpoints=len(st["rgroup"]),
            apoints=len(st["agroup"]), nonfixed=len(st["nonfixed"]),
            uncovered=len(st["uncovered"]),
        ),
    )
    if status in (cp_model.FEASIBLE, cp_model.OPTIMAL):
        A, R, extra = extract(st, solver, pv, nv, x, args.n2)
        v = verify(A, R, lines, through)
        rec["verification"] = v
        rec.update(extra)
        rec["FOUND"] = bool(v["ok"] and v["a"] == 16 and v["n2"] == args.n2)
        if not rec["FOUND"]:
            raise AssertionError("solver solution failed independent verification")
    Path(args.out).write_text(json.dumps(rec, indent=1) + "\n")
    if logf:
        logf.close()
    print(json.dumps({k: val for k, val in rec.items() if k != "verification"}, ensure_ascii=False), flush=True)
    if "verification" in rec:
        print("VERIFY", json.dumps({k: val for k, val in rec["verification"].items() if k not in ("A", "R")}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
