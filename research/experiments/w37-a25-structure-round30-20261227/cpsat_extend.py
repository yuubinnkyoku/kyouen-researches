#!/usr/bin/env python3
"""Bounded CP-SAT: does a 2-cover (100 lines, point load 2) contain a given a25 partial-spread side?
Also: m4 cover containing side? (optional mode)"""
import sys, json, time
from pathlib import Path
from collections import Counter
import numpy as np
from ortools.sat.python import cp_model
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from core import *
OUT = HERE / "results"; OUT.mkdir(exist_ok=True)
qpts, lines, through, meet = load_geom()
hint, ver, known = load_inputs()
sides = {"hint_P": hint["P"], "hint_N": hint["N"]}
for tr in ver:
    sides[f"T{tr['trade']}_P"] = tr["P_lines"]; sides[f"T{tr['trade']}_N"] = tr["N_lines"]

def extend(name, target_load=2, extra_lines=75, tlimit=60.0, seed=1, random_obj=False):
    P = list(sides[name]); Pset = set(P)
    loads0 = np.zeros(400, dtype=int)
    for l in P:
        for p in lines[l]: loads0[p] += 1
    req = target_load - loads0
    assert (req >= 0).all(), ("negative residual", name)
    vars_lines = [l for l in range(400) if l not in Pset]
    model = cp_model.CpModel()
    x = {l: model.NewBoolVar(f"x{l}") for l in vars_lines}
    for p in range(400):
        cand = [l for l in through[p] if l not in Pset]
        model.Add(sum(x[l] for l in cand) == int(req[p]))
    model.Add(sum(x.values()) == extra_lines)
    if random_obj:
        import random
        rr = random.Random(seed)
        # random linear objective over free lines
        model.Minimize(sum(rr.randint(1, 1000) * x[l] for l in vars_lines))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = tlimit
    solver.parameters.num_search_workers = 8
    solver.parameters.random_seed = seed
    # do not stop at first if objective given
    t0 = time.time()
    status = solver.Solve(model)
    dt = time.time() - t0
    sname = solver.StatusName(status)
    out = {"side": name, "target_load": target_load, "extra_lines": extra_lines,
           "tlimit": tlimit, "seed": seed, "random_obj": random_obj, "status": sname,
           "wall_s": round(dt, 3), "conflicts": solver.NumConflicts(), "branches": solver.NumBranches(),
           "objective": (solver.ObjectiveValue() if random_obj and status in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None)}
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        chosen = P + [l for l in vars_lines if solver.Value(x[l])]
        chosen = sorted(chosen)
        loads = np.zeros(400, dtype=int)
        for l in chosen:
            for p in lines[l]: loads[p] += 1
        out["chosen"] = chosen
        out["chosen_size"] = len(chosen)
        out["valid_target_load_all_points"] = bool((loads == target_load).all() and len(set(chosen)) == len(chosen))
        out["point_load_hist"] = dict(sorted(Counter(loads.tolist()).items()))
        out["mask_hex"] = hex(mask_of(chosen))
        if target_load == 2 and len(chosen) == 100:
            m = mask_of(chosen)
            out["literal_known10080_member"] = m in {int(h, 16) for h in known["mask_hex"]}
        out["extra_lines_chosen"] = [l for l in chosen if l not in Pset]
        out["intersect_with_N_side_same_trade"] = None
    print(name, target_load, sname, round(dt, 2), "conf", solver.NumConflicts(), "feas" if "chosen" in out else "", flush=True)
    return out

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "quick"
    results = []
    if mode == "quick":
        # one bounded feasibility probe per side
        for name in ["hint_P", "hint_N"]:
            results.append(extend(name, 2, 75, tlimit=float(sys.argv[2]) if len(sys.argv) > 2 else 45.0, seed=1))
    elif mode == "one":
        name = sys.argv[2]; target = int(sys.argv[3]); extra = int(sys.argv[4]); tl = float(sys.argv[5]); seed = int(sys.argv[6]) if len(sys.argv) > 6 else 1; ro = len(sys.argv) > 7 and sys.argv[7] == "random"
        results.append(extend(name, target, extra, tlimit=tl, seed=seed, random_obj=ro))
    (OUT / f"cpsat_{mode}.json").write_text(json.dumps(results, indent=1))
