#!/usr/bin/env python3
"""Compact CP-SAT model for normalized a=19 nonpartial trades.

Scratch adaptation of tracked round18 pattern_model18.py to a=19.  Exact
normalisation (round16 H8-orbit certificate, reused unchanged):
  choose a double point p0, order its A-lines -> p0=0, A-pair={line0,line1};
  unordered R-pair lies in one of the five H-orbit reps REPS.
Exact degree patterns (derived in structure19.py from k_p<=2, the GQ
  no-triangle edge inequality r_u+r_v<=a-14=5 and class counting):
  Gamma degrees (r0,r1d,s1,s2) of (line0,line1,r1,r2) are in {1,2,3,4}^4 with
  r0+r1d<=5, s1+s2<=5 and 4<=S=r0+r1d+s1+s2<=7: 35 patterns.
For each (rep,pattern) the candidate universes and required selected counts
per class are derived and asserted.  The model encodes:
  * equal point incidence and k_p<=2 at all 400 points;
  * x_p <=> k_p=2 (double point indicator), including constant forcing;
  * required selected counts per class and total 17 other lines each side;
  * disjointness on lines that are candidates on both sides;
  * Gamma degree <=4 for every selected line, exact degrees of the four
    fixed lines, and edge inequality r_l+r_m<=5 for adjacent selected
    same-side lines sharing a double point;
  * optional exact n2 (sum x_p) and the necessary global bound n2<=11
    (tracked round9 pattern_bounds.json for a=19: n3=n4=0, max n2=11).
All constraints are necessary for a valid normalized trade in the pattern;
any model solution is a full trade (sizes 19, disjoint, equal incidence).
"""
from __future__ import annotations
import argparse, itertools, json, sys, time
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import verify
import structure19 as S
from ortools.sat.python import cp_model

OUT = HERE / "output"
A_SIZE = S.A_SIZE


def build_model(rep, pname, geom=None, add_edge=True, fixed_n2=None, n2_upper=11,
                add_class_degree_lb=True):
    if geom is None:
        geom = S.load_geometry()
    pts, lines, lsets, through, meet = geom
    st = S.stats(rep, pname, lines, lsets, through, meet)
    p = st["p"]
    cls, Puniv, Nuniv = st["cls"], st["Puniv"], st["Nuniv"]
    Pc, Nc = st["Pc"], st["Nc"]
    m = cp_model.CpModel()
    pv = [m.NewBoolVar(f"P{i}") for i in range(len(Puniv))]
    nv = [m.NewBoolVar(f"N{j}") for j in range(len(Nuniv))]
    pidx = {l: i for i, l in enumerate(Puniv)}
    nidx = {l: j for j, l in enumerate(Nuniv)}
    # class cardinalities
    for c in S.CLASSES:
        pi = [i for i, l in enumerate(Puniv) if cls[l] == c]
        ni = [j for j, l in enumerate(Nuniv) if cls[l] == c]
        assert len(pi) == (49 if c != "none" else 196) or Pc[c] == 0
        assert len(ni) == (49 if c != "none" else 196) or Nc[c] == 0
        if Pc[c] > 0:
            m.Add(sum(pv[i] for i in pi) == Pc[c])
        if Nc[c] > 0:
            m.Add(sum(nv[j] for j in ni) == Nc[c])
    m.Add(sum(pv) == S.OTHER)
    m.Add(sum(nv) == S.OTHER)
    # disjointness on shared candidate universes
    for l in sorted(set(Puniv) & set(Nuniv)):
        m.Add(pv[pidx[l]] + nv[nidx[l]] <= 1)
    # point incidence and double-point indicators
    x = {}
    kexpr = {}
    p_at = defaultdict(list)
    n_at = defaultdict(list)
    for i, l in enumerate(Puniv):
        for q in lines[l]:
            p_at[q].append(i)
    for j, l in enumerate(Nuniv):
        for q in lines[l]:
            n_at[q].append(j)
    for q in range(400):
        a = st["fixedA"].get(q, 0)
        r = st["fixedR"].get(q, 0)
        pe = [pv[i] for i in p_at[q]]
        ne = [nv[j] for j in n_at[q]]
        Aexpr = a + sum(pe) if pe else a
        Rexpr = r + sum(ne) if ne else r
        m.Add(Aexpr == Rexpr)
        m.Add(Aexpr <= 2)
        kexpr[q] = Aexpr
        maxA = a + len(pe)
        if maxA < 2:
            x[q] = 0
        elif a >= 2:
            assert a == 2, (q, a)
            x[q] = 1
        else:
            xq = m.NewBoolVar(f"x{q}")
            m.Add(Aexpr >= 2 * xq)
            m.Add(Aexpr <= 1 + xq)
            x[q] = xq
    n2expr = sum(x[q] for q in range(400))
    if fixed_n2 is not None:
        m.Add(n2expr == fixed_n2)
    if n2_upper is not None:
        m.Add(n2expr <= n2_upper)
    # Gamma degree constraints
    def rdeg(l):
        xs = [x[q] for q in lines[l]]
        return sum(xs) if xs else 0
    r0, r1d, s1, s2 = p["r0"], p["r1d"], p["s1"], p["s2"]
    m.Add(rdeg(0) == r0)
    m.Add(rdeg(1) == r1d)
    m.Add(rdeg(rep[0]) == s1)
    m.Add(rdeg(rep[1]) == s2)
    for l, i in pidx.items():
        m.Add(rdeg(l) <= S.MAX_DEG).OnlyEnforceIf(pv[i])
        if add_class_degree_lb and cls[l] in ("a0", "a1"):
            m.Add(rdeg(l) >= 1).OnlyEnforceIf(pv[i])
    for l, j in nidx.items():
        m.Add(rdeg(l) <= S.MAX_DEG).OnlyEnforceIf(nv[j])
        if add_class_degree_lb and cls[l] in ("r1", "r2"):
            m.Add(rdeg(l) >= 1).OnlyEnforceIf(nv[j])
    # edge inequality: adjacent selected same-side lines sharing a double point
    # have degree sum <= a-14 = 5.
    if add_edge:
        Aset = [0, 1] + Puniv
        Nset = list(rep) + Nuniv
        for side, varset, idx, fixed_side, isP in (
                ("P", Aset, pidx, (0, 1), True), ("N", Nset, nidx, tuple(rep), False)):
            for ai in range(len(varset)):
                l = varset[ai]
                for bi in range(ai + 1, len(varset)):
                    mm = varset[bi]
                    q = meet.get((l, mm))
                    if q is None or q == 0:
                        continue
                    xq = x[q]
                    if isinstance(xq, int):
                        if xq == 0:
                            continue
                        lits = []
                    else:
                        lits = [xq]
                    if l not in fixed_side:
                        lits.append(pv[idx[l]] if isP else nv[idx[l]])
                    if mm not in fixed_side:
                        lits.append(pv[idx[mm]] if isP else nv[idx[mm]])
                    if lits:
                        m.Add(rdeg(l) + rdeg(mm) <= S.EDGE_SUM).OnlyEnforceIf(lits)
                    else:
                        m.Add(rdeg(l) + rdeg(mm) <= S.EDGE_SUM)
    meta = dict(p=p, Pc=Pc, Nc=Nc,
                nP=len(Puniv), nN=len(Nuniv), shared=len(set(Puniv) & set(Nuniv)),
                nmodel_vars=len(m.Proto().variables),
                nmodel_constraints=len(m.Proto().constraints),
                fixed_n2=fixed_n2, n2_upper=n2_upper, add_edge=bool(add_edge),
                add_class_degree_lb=bool(add_class_degree_lb))
    return m, dict(pv=pv, nv=nv, x=x, kexpr=kexpr, st=st, Puniv=Puniv, Nuniv=Nuniv,
                   meta=meta, rdeg=rdeg, pidx=pidx, nidx=nidx)


def extract(ctx, solver, lines):
    st = ctx["st"]
    Puniv, Nuniv = ctx["Puniv"], ctx["Nuniv"]
    A = [0, 1] + [l for i, l in enumerate(Puniv) if solver.Value(ctx["pv"][i])]
    R = list(st["rep"]) + [l for j, l in enumerate(Nuniv) if solver.Value(ctx["nv"][j])]
    x = ctx["x"]
    xmodel = sorted(q for q in range(400) if (x[q] == 1 if isinstance(x[q], int) else solver.Value(x[q])))
    return A, R, xmodel


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pattern", required=True, choices=list(S.PATTERNS))
    ap.add_argument("--rep", required=True)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--seconds", type=float, default=60.0)
    ap.add_argument("--seed", type=int, default=2026122619)
    ap.add_argument("--n2", type=int, default=None)
    ap.add_argument("--n2-upper", type=int, default=11)
    ap.add_argument("--no-edge", action="store_true")
    ap.add_argument("--no-class-degree-lb", action="store_true")
    ap.add_argument("--log", action="store_true")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    rep = tuple(int(x) for x in args.rep.split(","))
    assert rep in S.REPS
    geom = S.load_geometry()
    pts, lines, lsets, through, meet = geom
    t0 = time.time()
    m, ctx = build_model(rep, args.pattern, geom=geom, add_edge=not args.no_edge,
                         fixed_n2=args.n2, n2_upper=args.n2_upper,
                         add_class_degree_lb=not args.no_class_degree_lb)
    t_build = time.time() - t0
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = args.seconds
    solver.parameters.num_search_workers = args.workers
    solver.parameters.random_seed = args.seed
    logf = None
    if args.log:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        logf = open(args.out + ".log", "w")
        solver.parameters.log_search_progress = True
        solver.log_callback = lambda s: (logf.write(s + "\n"), logf.flush())
    status = solver.Solve(m)
    wall = time.time() - t0
    rec = dict(model="compact_pattern_a19_v1", a=A_SIZE, rep=list(rep), pattern=args.pattern,
               status=solver.StatusName(status), workers=args.workers,
               internal_limit_s=args.seconds, seed=args.seed,
               build_s=round(t_build, 3), wall_s=round(wall, 3),
               solve_s=round(solver.WallTime(), 3), conflicts=solver.NumConflicts(),
               branches=solver.NumBranches(),
               timestamp=time.strftime("%Y-%m-%d %H:%M:%S"), **ctx["meta"])
    if status in (cp_model.FEASIBLE, cp_model.OPTIMAL):
        A, R, xmodel = extract(ctx, solver, lines)
        v = verify(A, R, lines, through)
        rec["verification"] = v
        rec["model_x_points"] = xmodel
        rec["model_x_count"] = len(xmodel)
        rec["FOUND"] = bool(v["ok"] and v["a"] == A_SIZE and v["n2"] == len(xmodel) and v["n2"] in range(1, 12))
        if rec["FOUND"]:
            rec["hex_A"] = f"{sum(1 << l for l in A):0100x}"
            rec["hex_R"] = f"{sum(1 << l for l in R):0100x}"
        if args.n2 is not None:
            assert rec["model_x_count"] == args.n2
        gd = [ctx["p"]["r0"], ctx["p"]["r1d"], ctx["p"]["s1"], ctx["p"]["s2"]]
        for side, fixed, univ, varlist in (("P", (0, 1), ctx["Puniv"], ctx["pv"]),
                                           ("N", tuple(rep), ctx["Nuniv"], ctx["nv"])):
            for i, l in enumerate(univ):
                if solver.Value(varlist[i]):
                    gd.append(solver.Value(ctx["rdeg"](l)))
        rec["gamma_degrees_all_selected"] = sorted(gd)
        assert sum(gd) == 2 * len(xmodel), (sum(gd), len(xmodel))
        assert rec["FOUND"], "solver solution failed independent verification"
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(rec, indent=1) + "\n")
    if logf:
        logf.close()
    print(json.dumps({k: val for k, val in rec.items() if k not in ("verification", "gamma_degrees_all_selected")}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
