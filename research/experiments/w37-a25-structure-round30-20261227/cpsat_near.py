#!/usr/bin/env python3
"""Near-containment probe: 2-cover containing 24 of 25 lines of a given side (omit one line).
By Stab=D25 transitivity on P lines, all 25 omissions equivalent for hint sides; choose P[0]."""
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

def run(name, omit_i=0, tlimit=30.0, seed=1, obj=False, maxsol=1):
    P = list(sides[name]); omit = set(omit_i if isinstance(omit_i, (list, tuple, set)) else [omit_i]); fixed = [l for i, l in enumerate(P) if i not in omit]
    Fset = set(fixed)
    loads0 = np.zeros(400, dtype=int)
    for l in fixed:
        for p in lines[l]: loads0[p] += 1
    req = 2 - loads0
    assert (req >= 0).all()
    vars_lines = [l for l in range(400) if l not in Fset]
    model = cp_model.CpModel()
    x = {l: model.NewBoolVar(f"x{l}") for l in vars_lines}
    for p in range(400):
        cand = [l for l in through[p] if l not in Fset]
        model.Add(sum(x[l] for l in cand) == int(req[p]))
    model.Add(sum(x.values()) == 100 - len(fixed))
    if obj:
        import random
        rr = random.Random(seed)
        model.Minimize(sum(rr.randint(1, 1000) * x[l] for l in vars_lines))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = tlimit
    solver.parameters.num_search_workers = 8
    solver.parameters.random_seed = seed
    t0 = time.time(); status = solver.Solve(model); dt = time.time()-t0
    sname = solver.StatusName(status)
    rec = {"side": name, "omit_lines": [P[i] for i in sorted(omit)], "fixed_count": len(fixed), "status": sname, "wall_s": round(dt, 3),
           "conflicts": solver.NumConflicts(), "branches": solver.NumBranches(), "tlimit": tlimit, "seed": seed, "random_obj": obj}
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        chosen = sorted(fixed + [l for l in vars_lines if solver.Value(x[l])])
        ld = np.zeros(400, dtype=int)
        for l in chosen:
            for p in lines[l]: ld[p] += 1
        rec.update({"chosen": chosen, "size": len(chosen), "valid": bool(len(set(chosen)) == len(chosen) == 100 and (ld == 2).all()),
                    "load_hist": dict(sorted(Counter(ld.tolist()).items())), "mask_hex": hex(mask_of(chosen)),
                    "overlap_with_full_side": len(set(chosen) & set(P))})
        rec["literal_known10080_member"] = rec["mask_hex"] in {"0x" + format(int(h, 16), "x") for h in known["mask_hex"]}
        m = mask_of(chosen); rec["literal_known10080_member_int"] = m in {int(h, 16) for h in known["mask_hex"]}
    print(name, "omit", rec["omit_lines"], sname, round(dt, 2), "conf", solver.NumConflicts(), "ov", rec.get("overlap_with_full_side"), flush=True)
    return rec

if __name__ == "__main__":
    mode = sys.argv[1]
    recs = []
    tl = 30.0
    if mode == "near24":
        tl = float(sys.argv[2]) if len(sys.argv) > 2 else 30.0
        names = sys.argv[3:] or ["hint_P", "hint_N"]
        for name in names:
            recs.append(run(name, omit_i=0, tlimit=tl))
        (OUT / "cpsat_near24.json").write_text(json.dumps(recs, indent=1))
    elif mode == "neark":
        name = sys.argv[2]; k = int(sys.argv[3]); tl = float(sys.argv[4]) if len(sys.argv) > 4 else 20.0; seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1
        # omit last (25-k) lines in the P ordering
        recs.append(run(name, omit_i=list(range(k, 25)), tlimit=tl, seed=seed))
        (OUT / f"cpsat_near{k}_{name}.json").write_text(json.dumps(recs, indent=1))
