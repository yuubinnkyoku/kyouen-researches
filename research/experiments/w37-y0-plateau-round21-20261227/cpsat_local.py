#!/usr/bin/env python3
"""Exact local-neighborhood energy optimization via OR-Tools CP-SAT.

Two neighbourhood models around a seed mask S (100 free lines, local ids):

1. exchange (full k-swap ball):
     y_i in {0,1} for i in S      (line i removed)
     z_j in {0,1} for j not in S  (line j added)
     sum(y) = sum(z) = t <= k
   load_p = load_S[p] - sum_{i in inc[p]&S} y_i + sum_{j in inc[p]\\S} z_j
   This is exactly the set of 100-line masks S' with |S\\S'|=|S'\\S| <= k.

2. fixedF (fixed free subset F, |F|=k):
     fixed = S\\F, candidates C = all 300 lines not in fixed (= F union (free\\S))
     x_i in {0,1} for i in C, sum(x) = k
     load_p = fixload[p] + sum_{i in C, p in L_i} x_i
   This is the set of 100-line masks S' with S\\S' subset of F
   (lines of F may be re-added, so actual difference can be < k).

Energy: E = sum_p (load_p - 2)^2.  Loads are integer in 0..6.
ep = (load_p-2)^2 is modelled exactly by ep in [0,16] integer plus the
7 tangent inequalities ep >= 2(a-2)*load_p - (a-2)(a+2), a=0..6.
At integer load the maximum tangent equals (load-2)^2, so:
  * minimize sum ep finds the exact minimum E;
  * satisfaction with sum ep <= T is exactly E <= T.
Every returned mask is re-evaluated with geom.Geom.eval_mask (independent
load recomputation) before it is reported.
"""
import argparse
import json
import sys
import time
from pathlib import Path

from ortools.sat.python import cp_model

from geom import Geom, HERE, NP, NFREE

g = Geom()
ALL = list(range(NFREE))


def parse_hex(h):
    rec = g.eval_hex(h)
    return rec


def build_model(seed_rec, model_kind, k, bound=None, optimize=False, F=None,
                hint=True, workers=8, time_limit=60.0, log=False, seed=1,
                relax_gap=None):
    S = seed_rec["key"]
    Sset = set(S)
    loadS = seed_rec["load"]
    model = cp_model.CpModel()
    # variables per free line
    if model_kind == "exchange":
        y = {i: model.NewBoolVar(f"y_{i}") for i in S}
        z = {i: model.NewBoolVar(f"z_{i}") for i in ALL if i not in Sset}
        t = model.NewIntVar(0, k, "t")
        model.Add(sum(y.values()) == t)
        model.Add(sum(z.values()) == t)
        if hint:
            for v in y.values():
                model.AddHint(v, 0)
            for v in z.values():
                model.AddHint(v, 0)
            model.AddHint(t, 0)
        removed_expr = lambda p: sum(y[i] for i in g.inc[p] if i in Sset)
        added_expr = lambda p: sum(z[i] for i in g.inc[p] if i not in Sset)
        load_expr = lambda p: loadS[p] - removed_expr(p) + added_expr(p)
        line_var = {i: (y[i] if i in Sset else z[i]) for i in ALL}
        fixed = None
        C = None
    elif model_kind == "fixedF":
        F = sorted(F)
        assert len(F) == k and set(F) <= Sset
        fixed = sorted(Sset - set(F))
        C = sorted(i for i in ALL if i not in set(fixed))
        fixload = [0] * NP
        for i in fixed:
            for p in g.lines[i]:
                fixload[p] += 1
        x = {i: model.NewBoolVar(f"x_{i}") for i in C}
        model.Add(sum(x.values()) == k)
        if hint:
            for i in C:
                model.AddHint(x[i], 1 if i in set(F) else 0)
        load_expr = lambda p: fixload[p] + sum(x[i] for i in g.inc[p] if i in x)
        line_var = x
    else:
        raise ValueError(model_kind)
    # loads + squared deviations (tangent envelope, exact at integers)
    ep = []
    for p in range(NP):
        Lp = model.NewIntVar(0, 6, f"L_{p}")
        model.Add(Lp == load_expr(p))
        e = model.NewIntVar(0, 16, f"e_{p}")
        for a in range(0, 7):
            # ep >= 2(a-2)L - (a-2)(a+2)
            coef = 2 * (a - 2)
            const = -(a - 2) * (a + 2)
            model.Add(e >= coef * Lp + const)
        ep.append(e)
    Eexpr = sum(ep)
    if bound is not None:
        model.Add(Eexpr <= bound)
    if optimize:
        model.Minimize(Eexpr)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit
    solver.parameters.num_search_workers = workers
    solver.parameters.random_seed = seed
    if log:
        solver.parameters.log_search_progress = True
    return model, solver, Eexpr, line_var, (fixed, C)


def extract_solution(solver, line_var, model_kind, seed_rec, k, F=None):
    if model_kind == "exchange":
        chosen = []
        removed = []
        added = []
        for i in ALL:
            v = solver.Value(line_var[i])
            if i in set(seed_rec["key"]):
                # y_i = 1 means selected line i is removed; y_i = 0 keeps it
                if v == 1:
                    removed.append(i)
                else:
                    chosen.append(i)
            else:
                # z_i = 1 means unselected line i is added
                if v == 1:
                    added.append(i)
                    chosen.append(i)
        return sorted(chosen), {"removed": removed, "added": added, "t": len(removed)}
    else:
        fixed, C = F
        chosen = list(fixed) + [i for i in C if solver.Value(line_var[i]) == 1]
        return sorted(chosen), {"fixed_size": len(fixed), "chosen_from_C": sum(1 for i in C if solver.Value(line_var[i]) == 1)}


def status_name(st):
    return {cp_model.OPTIMAL: "OPTIMAL", cp_model.FEASIBLE: "FEASIBLE",
            cp_model.INFEASIBLE: "INFEASIBLE", cp_model.UNKNOWN: "UNKNOWN",
            cp_model.MODEL_INVALID: "MODEL_INVALID"}.get(st, str(st))


def run(seed_rec, model_kind, k, bound=None, optimize=False, F=None,
        hint=True, workers=8, time_limit=60.0, log=False, seed=1, tag="", quiet=False):
    t0 = time.time()
    model, solver, Eexpr, line_var, extra = build_model(
        seed_rec, model_kind, k, bound=bound, optimize=optimize, F=F,
        hint=hint, workers=workers, time_limit=time_limit, log=log, seed=seed)
    st = solver.Solve(model)
    wall = time.time() - t0
    sname = status_name(st)
    out = {
        "tag": tag, "model": model_kind, "k": k, "bound": bound, "optimize": optimize,
        "seed_E": seed_rec["E"], "seed_hex": g.mask_hex(seed_rec["key"]),
        "F": (sorted(F) if model_kind == "fixedF" else None),
        "status": sname, "wall_s": round(wall, 3),
        "solver_wall_s": round(solver.WallTime(), 3),
        "num_branches": solver.NumBranches(), "num_conflicts": solver.NumConflicts(),
        "workers": workers, "time_limit": time_limit,
    }
    if sname in ("OPTIMAL", "FEASIBLE"):
        objective = int(round(solver.ObjectiveValue())) if optimize else None
        bestbound = int(round(solver.BestObjectiveBound())) if optimize else None
        chosen, moveinfo = extract_solution(solver, line_var, model_kind, seed_rec, k, F=extra)
        rec = g.eval_mask(chosen)
        assert len(chosen) == 100 and len(set(chosen)) == 100
        assert rec["E"] == (objective if optimize else rec["E"])
        if bound is not None:
            assert rec["E"] <= bound, (rec["E"], bound)
        out.update({"objective": objective if optimize else rec["E"],
                    "best_bound": bestbound, "E": rec["E"],
                    "low": rec["low"], "high": rec["high"], "hist": rec["hist"],
                    "hex": g.mask_hex(chosen), "chosen": chosen, "move": moveinfo,
                    "seed_removed": sorted(set(seed_rec["key"]) - set(chosen)),
                    "seed_added": sorted(set(chosen) - set(seed_rec["key"])),
                    "is_seed": sorted(chosen) == list(seed_rec["key"])})
        if optimize:
            out["bound_after"] = int(round(solver.BestObjectiveBound()))
    if not quiet:
        print(json.dumps(out), flush=True)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hex", required=True)
    ap.add_argument("--kind", choices=["exchange", "fixedF"], default="exchange")
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--F", default="touch", help="touch | touch+extras:N | ids:..")
    ap.add_argument("--bound", type=int, default=None)
    ap.add_argument("--optimize", action="store_true")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--time", type=float, default=60.0)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--log", action="store_true")
    ap.add_argument("--tag", default="")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    rec = parse_hex(a.hex)
    F = None
    if a.kind == "fixedF":
        touch = sorted({i for p in rec["low"] + rec["high"] for i in g.inc[p]} & set(rec["key"]))
        if a.F == "touch":
            F = touch
        elif a.F.startswith("touch+extras:"):
            n = int(a.F.split(":")[1])
            extra_pool = sorted(set(rec["key"]) - set(touch) - set())
            # deterministic pseudo-random extras (LCG independent of numpy)
            import random
            rng = random.Random(a.seed * 7919 + 17)
            extras = rng.sample(extra_pool, n)
            F = sorted(set(touch) | set(extras))
        elif a.F.startswith("ids:"):
            F = [int(x) for x in a.F[4:].split(",") if x]
        else:
            raise ValueError(a.F)
        if len(F) != a.k:
            print(f"F size {len(F)} != k {a.k}", file=sys.stderr)
            sys.exit(2)
    out = run(rec, a.kind, a.k, bound=a.bound, optimize=a.optimize, F=F,
              workers=a.workers, time_limit=a.time, log=a.log, seed=a.seed, tag=a.tag)
    if a.out:
        with open(a.out, "a", encoding="utf-8") as f:
            f.write(json.dumps(out) + "\n")


if __name__ == "__main__":
    main()
