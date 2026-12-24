"""CP-SAT on the kernel-lifting {-1,2} instance.

Variables: t in Z^75. For each free line i (0..299), (Kint[i] . t) must be
either -S or 2*S (S = scale). Exactly 100 of them must be 2*S.
This is the {-1,2} null-vector search, equivalent to m=4.

    python kernel_cp_sat.py --time 300
"""
import argparse, json, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
meta = json.load(open(os.path.join(HERE, "output", "null_basis_meta.json")))
S = meta["scale"]
Kint = np.load(os.path.join(HERE, "output", "null_basis.npy"))  # 300 x 75 ints
F = Kint.shape[0]
D = Kint.shape[1]

ap = argparse.ArgumentParser()
ap.add_argument("--time", type=float, default=300.0)
ap.add_argument("--out", default="output/kernel_cp_sat.json")
a = ap.parse_args()

from ortools.sat.python import cp_model
model = cp_model.CpModel()
# t variables: bound by S (values won't exceed S in practice)
t = [model.NewIntVar(-S, S, f"t{j}") for j in range(D)]
# y_i = Kint[i] . t
# domain {-S, 2S}
dom = cp_model.Domain.FromValues([-S, 2 * S])
bvars = []
for i in range(F):
    expr = sum(int(Kint[i, j]) * t[j] for j in range(D))
    model.AddLinearExpressionInDomain(expr, dom)
    # bool: is it 2S?
    bi = model.NewBoolVar(f"b{i}")
    # bi == 1  <=>  expr == 2S
    model.Add(expr == 2 * S).OnlyEnforceIf(bi)
    model.Add(expr != 2 * S).OnlyEnforceIf(bi.Not())
    bvars.append(bi)
model.Add(sum(bvars) == 100)

solver = cp_model.CpSolver()
solver.parameters.max_time_in_seconds = a.time
solver.parameters.num_search_workers = 8
t0 = time.time()
status = solver.Solve(model)
wall = round(time.time() - t0, 2)
st = solver.StatusName(status)
rec = {"method": "CP-SAT on kernel {-1,2} instance", "vars": D, "constraints": F,
       "scale": S, "status": st, "wall_s": wall}
if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    tsol = [solver.Value(t[j]) for j in range(D)]
    rec["found"] = True
    # reconstruct y
    y = [int(sum(Kint[i, j] * tsol[j] for j in range(D))) for i in range(F)]
    # verify all in {-S,2S}
    ok = all(v in (-S, 2 * S) for v in y)
    rec["y_valid"] = ok
    rec["num_twos"] = sum(1 for v in y if v == 2 * S)
    if ok and rec["num_twos"] == 100:
        # reconstruct original 0/1 selection: positions where y==2S -> selected
        sel = [i for i in range(F) if y[i] == 2 * S]
        rec["selection_indices"] = sel
        import numpy as np
        np.save(os.path.join(HERE, "output", "kernel_cp_sat_sel.npy"), np.array(sel))
else:
    rec["found"] = False
json.dump(rec, open(os.path.join(HERE, a.out), "w"), indent=1)
print("status", st, "wall", wall)
if rec.get("found"):
    print("found, y_valid", rec["y_valid"], "num_twos", rec["num_twos"])
