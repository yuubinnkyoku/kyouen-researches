#!/usr/bin/env python3
"""Independent HiGHS MILP cross-check: no 2-cover contains any of the eight tracked a25 sides."""
import sys, json, time
from pathlib import Path
from collections import Counter
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from core import *
qpts, lines, through, meet = load_geom()
hint, ver, known = load_inputs()
sides = {"hint_P": hint["P"], "hint_N": hint["N"]}
for tr in ver:
    sides[f"T{tr['trade']}_P"] = tr["P_lines"]; sides[f"T{tr['trade']}_N"] = tr["N_lines"]
out = {}
for name, P in sides.items():
    Pset = set(P)
    load = np.zeros(400, dtype=int)
    for l in P:
        for p in lines[l]: load[p] += 1
    req = 2 - load
    vars_ = [l for l in range(400) if l not in Pset]
    idx = {l: i for i, l in enumerate(vars_)}
    # rows: 400 point rows + 1 cardinality; cols free lines
    A = lil_matrix((401, len(vars_)), dtype=float)
    for p in range(400):
        for l in through[p]:
            if l in idx: A[p, idx[l]] = 1.0
    A[400, :] = 1.0
    b = np.concatenate([req.astype(float), [75.0]])
    t0 = time.time()
    r = milp(c=np.zeros(len(vars_)), integrality=np.ones(len(vars_)), bounds=Bounds(0, 1),
             constraints=LinearConstraint(A.tocsr(), b, b),
             options={"time_limit": 30.0, "presolve": True, "disp": False})
    dt = time.time() - t0
    out[name] = {"status": int(r.status), "message": str(r.message), "wall_s": round(dt, 3)}
    if r.x is not None:
        chosen = sorted(P + [vars_[i] for i, v in enumerate(r.x) if v > 0.5])
        ld = np.zeros(400, dtype=int)
        for l in chosen:
            for p in lines[l]: ld[p] += 1
        out[name].update({"chosen": chosen, "valid": bool(len(chosen) == 100 and (ld == 2).all()), "load_hist": dict(Counter(ld.tolist()))})
        print(name, "FOUND", len(chosen), out[name]["valid"], out[name]["load_hist"], flush=True)
    else:
        print(name, "status", int(r.status), r.message, round(dt, 2), flush=True)
(HERE / "results/milp_crosscheck.json").write_text(json.dumps(out, indent=1))
