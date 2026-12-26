#!/usr/bin/env python3
"""Round23 / task-105: FULL residual optimization for fixed Y0 via OR-Tools CP-SAT.

Ground set: the 300 free lines (all W(3,7) lines outside Y0); each point lies on
exactly 6 free lines.  Choose exactly 100 free lines x_l in {0,1}.  With Y0 fixed
(each point already covered twice by Y0), the free-line load is
    L_p = sum_{l through p} x_l   in {0..6}
and the residual energy is
    E = sum_p (L_p - 2)^2.
The problem is globally solved (no lines fixed, no neighborhood restriction).

Exact integer reformulation used for the objective:
    I_p = C(L_p, 2) = L_p (L_p - 1)/2   in {0,0,1,3,6,10,15}
    I   = sum_p I_p                    = # intersecting selected free-line pairs
    Q   = I - 400                      = E / 2   (integer; E is even)
Valid integer convex-hull ("chord") inequalities:
    I_p >= a L_p - a(a+1)/2    for a = 1..5
are tight at every integer L_p in {0..6}; minimizing sum I_p therefore finds
the exact minimum I, and E_min = 2 (I_min - 400).
Optional `--element` additionally enforces I_p == table[L_p] (0,0,1,3,6,10,15).

Alternative models:
  pair     : x_l Bool + y_e Bool for each of the 6000 intersecting free-line
             pairs, y_e = AND(x_i,x_j); minimize sum y_e (Q = sum y_e - 400).
  combined : compact chord model + pair AND variables linked by I_p = sum_{e at p} y_e.
All are exact for integer solutions.  Every returned mask is re-evaluated
independently from the 400-bit original-line hex with geom.Geom.eval_hex.
"""
import argparse
import json
import sys
import time
from pathlib import Path

from ortools.sat.python import cp_model

from geom import Geom, NP, NFREE, HERE

g = Geom()
ALL = list(range(NFREE))
PAIRS = []
for p in range(NP):
    a = g.inc[p]
    for u in range(6):
        for v in range(u + 1, 6):
            PAIRS.append((a[u], a[v], p))
COST = [0, 0, 1, 3, 6, 10, 15]


def hints_hex(h):
    rec = g.eval_hex(h)
    return rec


def status_name(st):
    return {cp_model.OPTIMAL: "OPTIMAL", cp_model.FEASIBLE: "FEASIBLE",
            cp_model.INFEASIBLE: "INFEASIBLE", cp_model.UNKNOWN: "UNKNOWN",
            cp_model.MODEL_INVALID: "MODEL_INVALID"}.get(st, str(st))


def build(model_kind, hint_rec=None, workers=16, seed=1, linearization=None,
          element=False, hints_all=False, extra=None):
    model = cp_model.CpModel()
    x = [model.NewBoolVar(f"x_{i}") for i in ALL]
    model.Add(sum(x[i] for i in ALL) == 100)
    use_compact = model_kind in ("compact", "combined")
    use_pairs = model_kind in ("pair", "combined")
    info = {"model": model_kind, "element": bool(element), "vars": {}}

    if use_compact:
        L = [model.NewIntVar(0, 6, f"L_{p}") for p in range(NP)]
        for p in range(NP):
            model.Add(L[p] == sum(x[i] for i in g.inc[p]))
        Ip = [model.NewIntVar(0, 15, f"I_{p}") for p in range(NP)]
        for p in range(NP):
            for a in range(1, 6):
                # I_p >= a * L_p - a(a+1)/2
                model.Add(Ip[p] >= a * L[p] - a * (a + 1) // 2)
            if element:
                model.AddElement(L[p], COST, Ip[p])
        # Valid Cauchy-Schwarz/incidence cut: sum I_p = I >= 400.
        model.Add(sum(Ip) >= 400)
        obj = sum(Ip)
        if hint_rec is not None:
            for i in ALL:
                model.AddHint(x[i], 1 if i in set(hint_rec["key"]) else 0)
            for p in range(NP):
                model.AddHint(L[p], hint_rec["load"][p])
                model.AddHint(Ip[p], COST[hint_rec["load"][p]])
        info["vars"]["I"] = Ip
        info["vars"]["L"] = L

    if use_pairs:
        pairs_at = [[] for _ in range(NP)]
        for eix, (i, j, p) in enumerate(PAIRS):
            pairs_at[p].append(eix)
        y = {}
        Yp = []
        for p in range(NP):
            yl = []
            for eix in pairs_at[p]:
                i, j, _ = PAIRS[eix]
                v = model.NewBoolVar(f"y_{eix}")
                y[(i, j)] = v
                model.Add(v <= x[i])
                model.Add(v <= x[j])
                model.Add(v >= x[i] + x[j] - 1)
                yl.append(v)
            Yp.append(sum(yl))
        if model_kind == "pair":
            obj = sum(Yp)
            model.Add(obj >= 400)  # Q >= 0 valid cut
            if hint_rec is not None:
                S = set(hint_rec["key"])
                for i in ALL:
                    model.AddHint(x[i], 1 if i in S else 0)
                for eix, (i, j, p) in enumerate(PAIRS):
                    model.AddHint(y[(i, j)], 1 if (i in S and j in S) else 0)
        else:
            for p in range(NP):
                model.Add(Ip[p] == Yp[p])
            if hint_rec is not None:
                S = set(hint_rec["key"])
                for eix, (i, j, p) in enumerate(PAIRS):
                    model.AddHint(y[(i, j)], 1 if (i in S and j in S) else 0)
        info["vars"]["y"] = y

    model.Minimize(obj)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = extra["time"]
    solver.parameters.num_search_workers = workers
    solver.parameters.random_seed = seed
    solver.parameters.log_search_progress = True
    solver.parameters.log_to_stdout = True
    if linearization is not None:
        solver.parameters.linearization_level = linearization
    if extra.get("relative_gap_limit") is not None:
        solver.parameters.relative_gap_limit = extra["relative_gap_limit"]
    if extra.get("absolute_gap_limit") is not None:
        solver.parameters.absolute_gap_limit = extra["absolute_gap_limit"]
    if extra.get("search_branching") is not None:
        solver.parameters.search_branching = extra["search_branching"]
    if extra.get("cp_model_presolve") is not None:
        solver.parameters.cp_model_presolve = extra["cp_model_presolve"]
    if extra.get("max_presolve_iterations") is not None:
        solver.parameters.max_presolve_iterations = extra["max_presolve_iterations"]
    return model, solver, obj, x, info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", choices=["compact", "pair", "combined"], default="compact")
    ap.add_argument("--time", type=float, default=60.0)
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--hint", default="e16:0")
    ap.add_argument("--element", action="store_true")
    ap.add_argument("--linearization", type=int, default=None)
    ap.add_argument("--tag", default="")
    ap.add_argument("--out", default=None)
    ap.add_argument("--extra-json", default=None)
    a = ap.parse_args()

    hint_rec = None
    hint_src = None
    if a.hint and a.hint != "none":
        kind, idx = a.hint.split(":")
        s = json.loads((HERE / "tracked_hints.json").read_text())
        hexes = s[kind]
        h = hexes[int(idx)]
        hint_rec = hints_hex(h)
        hint_src = {"kind": kind, "idx": int(idx), "hex": h, "E": hint_rec["E"]}
        print(f"HINT {kind}:{idx} E={hint_rec['E']} hist={hint_rec['hist']} hex={h}", flush=True)

    extra = {"time": a.time}
    if a.extra_json:
        extra.update(json.loads(a.extra_json))

    print(f"BUILD model={a.model} element={a.element} lin={a.linearization} workers={a.workers} "
          f"seed={a.seed} time={a.time} tag={a.tag}", flush=True)
    t0 = time.time()
    model, solver, obj, x, info = build(a.model, hint_rec=hint_rec, workers=a.workers,
                                         seed=a.seed, linearization=a.linearization,
                                         element=a.element, extra=extra)
    build_s = time.time() - t0
    print(f"BUILD_DONE seconds={build_s:.3f}", flush=True)
    t1 = time.time()
    st = solver.Solve(model)
    wall = time.time() - t1
    sname = status_name(st)
    raw_obj_val = solver.ObjectiveValue() if sname in ("OPTIMAL", "FEASIBLE") else None
    raw_bound = solver.BestObjectiveBound()
    out = {
        "task": "task-105", "round": 23, "tag": a.tag, "model": a.model,
        "element": a.element, "linearization_level": a.linearization,
        "workers": a.workers, "seed": a.seed, "time_limit": a.time,
        "hint": hint_src, "status": sname, "wall_s": round(wall, 3),
        "build_s": round(build_s, 3), "solver_wall_s": round(solver.WallTime(), 3),
        "num_branches": solver.NumBranches(), "num_conflicts": solver.NumConflicts(),
        "num_integer_propagations": solver.NumIntegerPropagations() if hasattr(solver, "NumIntegerPropagations") else None,
        "raw_objective": raw_obj_val, "raw_best_bound": raw_bound,
    }
    if a.model == "pair":
        # objective = sum y_e = I ; Q = I-400 ; E = 2Q
        pass
    # objective variable is I=sum I_p for compact/combined and sum y for pair.
    # In all models objective = I.
    if raw_obj_val is not None:
        I_val = int(round(raw_obj_val))
        assert abs(raw_obj_val - I_val) < 1e-6
        E_val = 2 * (I_val - 400)
        out["I"] = I_val
        out["Q"] = I_val - 400
        out["E"] = E_val
        chosen = [i for i in ALL if solver.Value(x[i]) == 1]
        assert len(chosen) == 100
        rec = g.eval_mask(chosen)
        hexmask = g.mask_hex(chosen)
        rec2 = g.eval_hex(hexmask)  # independent hex decode
        assert rec["E"] == rec2["E"] == E_val, (rec["E"], rec2["E"], E_val)
        assert rec["I"] == I_val, (rec["I"], I_val)
        chosen_orig = sorted(g.free_to_orig[i] for i in chosen)
        out.update({
            "hex": hexmask, "chosen_local": chosen,
            "chosen_orig": chosen_orig,
            "hist": {str(k): v for k, v in rec["hist"].items()},
            "low": rec["low"], "high": rec["high"], "other": rec["other"],
            "I_recomputed": rec["I"], "E_recomputed": rec["E"],
            "independent_hex_roundtrip_ok": True,
            "y0_overlap": len(set(chosen_orig) & set(g.y0)),
        })
        # report bound mappings
        # raw_bound is a valid lower bound on objective I; integer objective -> ceil.
        import math
        I_lb = int(math.ceil(raw_bound - 1e-6))
        out["I_lower_bound_int"] = I_lb
        out["Q_lower_bound_int"] = I_lb - 400
        out["E_lower_bound_even"] = 2 * (I_lb - 400)
    else:
        import math
        I_lb = int(math.ceil(raw_bound - 1e-6))
        out["I_lower_bound_int"] = I_lb
        out["Q_lower_bound_int"] = I_lb - 400
        out["E_lower_bound_even"] = 2 * (I_lb - 400)
    print("RESULT " + json.dumps(out), flush=True)
    if a.out:
        Path(a.out).write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
