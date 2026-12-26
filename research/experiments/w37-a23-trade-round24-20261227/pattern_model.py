#!/usr/bin/env python3
"""Generalized compact CP-SAT model for normalized nonpartial a=20/a=21 trades.

Parameterized version of tracked round19 ``pattern_model19.py``.  For a given
``--a`` (20 or 21; 18/19 also work as regression) and each (H8 R-pair rep,
Gamma-degree pattern) from ``structure.py`` the candidate universes and
required selected counts per class are derived and asserted, then the model
encodes only necessary conditions:

  * equal point incidence k_p at all 400 points and k_p <= 2 (tracked round9
    bound valid for a<=23);
  * x_p iff k_p=2 (double-point indicator), including constant forcing;
  * selected counts in every active class and total OTHER=a-2 per side;
  * disjointness on lines that are candidates on both sides;
  * Gamma degree <= MAX_DEG=a-15 for every selected line; exact prescribed
    degrees of the four fixed lines through p0=0;
  * edge inequality r_l+r_m <= EDGE_SUM=a-14 for adjacent selected same-side
    lines sharing a double point;
  * n2 = sum_p x_p <= tracked round9 bound (a=20: 14, a=21: 18), and optional
    exact n2.  n2 is otherwise NOT fixed.

Any actual normalized trade in the pattern satisfies all constraints, so an
INFEASIBLE answer excludes the pattern.  Conversely every model solution
extracted as A,R is independently checked by common.verify; FOUND is set only
if it is a genuine trade of size a with exact model n2 in 1..n2_upper.
"""
from __future__ import annotations
import argparse
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
from common import verify  # noqa: E402
import structure as ST  # noqa: E402
from ortools.sat.python import cp_model  # noqa: E402

DEFAULT_N2_UPPER = {18: 8, 19: 11, 20: 14, 21: 18, 22: 22, 23: 26}


def build_model(st, rep, pname, geom=None, add_edge=True, fixed_n2=None, n2_upper=None,
                add_class_degree_lb=True):
    if geom is None:
        geom = ST.load_geometry()
    pts, lines, lsets, through, meet = geom
    s = ST.stats(st, rep, pname, lines, lsets, through, meet)
    p = s["p"]
    cls, Puniv, Nuniv = s["cls"], s["Puniv"], s["Nuniv"]
    Pc, Nc = s["Pc"], s["Nc"]
    m = cp_model.CpModel()
    pv = [m.NewBoolVar(f"P{i}") for i in range(len(Puniv))]
    nv = [m.NewBoolVar(f"N{j}") for j in range(len(Nuniv))]
    pidx = {l: i for i, l in enumerate(Puniv)}
    nidx = {l: j for j, l in enumerate(Nuniv)}
    # class cardinalities over the full geometric classes
    for c in ST.CLASSES:
        pi = [i for i, l in enumerate(Puniv) if cls[l] == c]
        ni = [j for j, l in enumerate(Nuniv) if cls[l] == c]
        assert len(pi) == ST.CAPS[c] or Pc[c] == 0
        assert len(ni) == ST.CAPS[c] or Nc[c] == 0
        if Pc[c] > 0:
            assert len(pi) == ST.CAPS[c]
            assert len(pi) >= Pc[c]
            m.Add(sum(pv[i] for i in pi) == Pc[c])
        else:
            assert not pi and Pc[c] == 0
        if Nc[c] > 0:
            assert len(ni) == ST.CAPS[c]
            assert len(ni) >= Nc[c]
            m.Add(sum(nv[j] for j in ni) == Nc[c])
        else:
            assert not ni and Nc[c] == 0
    m.Add(sum(pv) == st.OTHER)
    m.Add(sum(nv) == st.OTHER)
    # disjointness on shared candidate universes
    for l in sorted(set(Puniv) & set(Nuniv)):
        m.Add(pv[pidx[l]] + nv[nidx[l]] <= 1)
    # point incidence and exact double-point indicators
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
        a = s["fixedA"].get(q, 0)
        r = s["fixedR"].get(q, 0)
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
            assert a == 2 and q == 0, (q, a)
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
    # Gamma degree constraints: rdeg(l)=sum_{q on l} x_q = number of doubles on l
    def rdeg(l):
        xs = [x[q] for q in lines[l]]
        return sum(xs) if xs else 0
    r0, r1d, s1, s2 = p["r0"], p["r1d"], p["s1"], p["s2"]
    m.Add(rdeg(0) == r0)
    m.Add(rdeg(1) == r1d)
    m.Add(rdeg(rep[0]) == s1)
    m.Add(rdeg(rep[1]) == s2)
    for l, i in pidx.items():
        m.Add(rdeg(l) <= st.MAX_DEG).OnlyEnforceIf(pv[i])
        if add_class_degree_lb and cls[l] in ("a0", "a1"):
            m.Add(rdeg(l) >= 1).OnlyEnforceIf(pv[i])
    for l, j in nidx.items():
        m.Add(rdeg(l) <= st.MAX_DEG).OnlyEnforceIf(nv[j])
        if add_class_degree_lb and cls[l] in ("r1", "r2"):
            m.Add(rdeg(l) >= 1).OnlyEnforceIf(nv[j])
    # edge inequality for adjacent selected same-side lines meeting at a double
    # point q != 0; at q=0 the fixed-pair sums are already pattern constraints.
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
                        m.Add(rdeg(l) + rdeg(mm) <= st.EDGE_SUM).OnlyEnforceIf(lits)
                    else:
                        m.Add(rdeg(l) + rdeg(mm) <= st.EDGE_SUM)
    meta = dict(a=st.a, p=p, Pc=Pc, Nc=Nc,
                nP=len(Puniv), nN=len(Nuniv), shared=len(set(Puniv) & set(Nuniv)),
                nmodel_vars=len(m.Proto().variables),
                nmodel_constraints=len(m.Proto().constraints),
                OTHER=st.OTHER, MAX_DEG=st.MAX_DEG, EDGE_SUM=st.EDGE_SUM, MAX_S=st.MAX_S,
                fixed_n2=fixed_n2, n2_upper=n2_upper, add_edge=bool(add_edge),
                add_class_degree_lb=bool(add_class_degree_lb))
    return m, dict(pv=pv, nv=nv, x=x, kexpr=kexpr, s=s, Puniv=Puniv, Nuniv=Nuniv,
                   meta=meta, rdeg=rdeg, pidx=pidx, nidx=nidx)


def extract(st, ctx, solver):
    s = ctx["s"]
    Puniv, Nuniv = ctx["Puniv"], ctx["Nuniv"]
    A = [0, 1] + [l for i, l in enumerate(Puniv) if solver.Value(ctx["pv"][i])]
    R = list(s["rep"]) + [l for j, l in enumerate(Nuniv) if solver.Value(ctx["nv"][j])]
    x = ctx["x"]
    xmodel = sorted(q for q in range(400)
                    if (x[q] == 1 if isinstance(x[q], int) else solver.Value(x[q])))
    return A, R, xmodel


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", type=int, required=True, choices=[18, 19, 20, 21, 22, 23])
    ap.add_argument("--pattern", required=True)
    ap.add_argument("--rep", required=True)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--seconds", type=float, default=60.0)
    ap.add_argument("--seed", type=int, default=2026122620)
    ap.add_argument("--n2", type=int, default=None)
    ap.add_argument("--n2-upper", type=int, default=None)
    ap.add_argument("--no-edge", action="store_true")
    ap.add_argument("--no-class-degree-lb", action="store_true")
    ap.add_argument("--log", action="store_true")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    st = ST.Structure(args.a)
    assert args.pattern in st.patterns, args.pattern
    rep = tuple(int(x) for x in args.rep.split(","))
    assert rep in ST.REPS
    n2_upper = args.n2_upper if args.n2_upper is not None else DEFAULT_N2_UPPER[args.a]
    geom = ST.load_geometry()
    pts, lines, lsets, through, meet = geom
    t0 = time.time()
    m, ctx = build_model(st, rep, args.pattern, geom=geom, add_edge=not args.no_edge,
                         fixed_n2=args.n2, n2_upper=n2_upper,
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
        solver.log_callback = lambda msg: (logf.write(msg + "\n"), logf.flush())
    status = solver.Solve(m)
    wall = time.time() - t0
    rec = dict(model="compact_pattern_general_v1", rep=list(rep), pattern=args.pattern,
               status=solver.StatusName(status), workers=args.workers,
               internal_limit_s=args.seconds, seed=args.seed,
               build_s=round(t_build, 3), wall_s=round(wall, 3),
               solve_s=round(solver.WallTime(), 3), conflicts=solver.NumConflicts(),
               branches=solver.NumBranches(),
               timestamp=time.strftime("%Y-%m-%d %H:%M:%S"), **ctx["meta"])
    if status in (cp_model.FEASIBLE, cp_model.OPTIMAL):
        A, R, xmodel = extract(st, ctx, solver)
        v = verify(A, R, lines, through)
        rec["verification"] = v
        rec["model_x_points"] = xmodel
        rec["model_x_count"] = len(xmodel)
        rec["FOUND"] = bool(v["ok"] and v["a"] == st.a and v["sizes"] == [st.a, st.a]
                            and v["n2"] == len(xmodel)
                            and 1 <= v["n2"] <= n2_upper)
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
        if not rec["FOUND"]:
            # A solver solution is still a full trade by construction; never
            # hide it: write the record first, then fail loudly for review.
            Path(args.out).parent.mkdir(parents=True, exist_ok=True)
            Path(args.out).write_text(json.dumps(rec, indent=1) + "\n")
            if logf:
                logf.close()
            raise SystemExit("solver FEASIBLE solution failed strict FOUND checks; saved " + args.out)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(rec, indent=1) + "\n")
    if logf:
        logf.close()
    print(json.dumps({k: val for k, val in rec.items()
                      if k not in ("verification", "gamma_degrees_all_selected")}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
