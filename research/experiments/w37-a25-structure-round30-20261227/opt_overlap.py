#!/usr/bin/env python3
"""CP-SAT optimize overlap of a 2-cover with a25 side; start from literal known10080 cover with max overlap as hint."""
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

def run(name, tlimit=60.0, seed=1, workers=8, target=None):
    P = list(sides[name]); Pset = set(P); pm = mask_of(P)
    known_masks = [int(h, 16) for h in known["mask_hex"]]
    best_i = max(range(len(known_masks)), key=lambda i: (known_masks[i] & pm).bit_count())
    best_m = known_masks[best_i]; best_ov = (best_m & pm).bit_count()
    model = cp_model.CpModel()
    x = [model.NewBoolVar(f"x{l}") for l in range(400)]
    for p in range(400):
        model.Add(sum(x[l] for l in through[p]) == 2)
    ov = sum(x[l] for l in P)
    model.Add(ov >= best_ov)
    if target is not None:
        model.Add(ov >= target)
    model.Maximize(ov)
    # hint from best known cover
    for l in range(400):
        model.AddHint(x[l], (best_m >> l) & 1)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = tlimit
    solver.parameters.num_search_workers = workers
    solver.parameters.random_seed = seed
    t0 = time.time(); status = solver.Solve(model); dt = time.time() - t0
    sname = solver.StatusName(status)
    rec = {"side": name, "status": sname, "wall_s": round(dt, 3), "best_known_literal_overlap": best_ov,
           "known_literal_mask_hex": hex(best_m), "conflicts": solver.NumConflicts(), "branches": solver.NumBranches(),
           "objective": solver.ObjectiveValue() if status in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None,
           "best_bound": solver.BestObjectiveBound() if status in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None}
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        chosen = [l for l in range(400) if solver.Value(x[l])]
        ld = np.zeros(400, dtype=int)
        for l in chosen:
            for p in lines[l]: ld[p] += 1
        m = mask_of(chosen)
        rec.update({"chosen": chosen, "valid": bool(len(chosen) == 100 and (ld == 2).all()), "mask_hex": hex(m),
                    "overlap_with_side": len(set(chosen) & Pset), "literal_known10080_member": m in set(known_masks)})
    print(name, sname, round(dt, 2), "obj", rec["objective"], "bound", rec["best_bound"], "ov", rec.get("overlap_with_side"), flush=True)
    return rec

if __name__ == "__main__":
    name = sys.argv[1]; tl = float(sys.argv[2]) if len(sys.argv) > 2 else 60.0; seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1; target = int(sys.argv[4]) if len(sys.argv) > 4 else None
    rec = run(name, tl, seed, target=target)
    (OUT / f"opt_overlap_{name}_{seed}.json").write_text(json.dumps(rec, indent=1))
