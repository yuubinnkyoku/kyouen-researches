"""SAT encoding of the point-only m=4 system (new: plane rows proved redundant).

Variables: 300 free lines x_i.  Each of the 400 point rows has exactly 6 free
lines and must sum to 2.  Direct CNF encoding (no aux variables):
  at most 2 true : for each 3-subset, (-a v -b v -c)
  at least 2 true: for each 5-subset, (a v b v c v d v e)
Total 400*(C(6,3)+C(6,5)) = 400*26 = 10400 clauses, 300 vars.

Solve with proof-logging CaDiCaL (pysat).  If SAT -> dump model and verify
against all 400 point rows AND all 400 plane rows independently.
If UNSAT -> dump DRAT proof for drat-trim verification.
"""
import argparse, json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))
import wplane
from extend_cnf import plane_lines_cache
from itertools import combinations

fix = json.load(open(os.path.join(HERE, "output", "dual_q7_m2.json")))
fixed = set(fix["solution"]); q = fix["q"]
geo = wplane.build(q); nl = len(geo["iso_lines"])
free = [i for i in range(nl) if i not in fixed]
n = geo["n"]; pl = plane_lines_cache(geo); F = len(free)

rows_pt = [[ri for ri, L in enumerate(free) if p in geo["iso_lines"][L]] for p in range(n)]
rows_pl = [[ri for ri, L in enumerate(free) if free[ri] in pl[pi]] for pi in range(n)]
assert all(len(r) == 6 for r in rows_pt)
assert all(len(r) == 6 for r in rows_pl)

clauses = []
for r in rows_pt:
    for triple in combinations(r, 3):
        clauses.append([-(c + 1) for c in triple])
    for five in combinations(r, 5):
        clauses.append([c + 1 for c in five])
print("vars", F, "clauses", len(clauses), "maxlen", max(len(c) for c in clauses), flush=True)

ap = argparse.ArgumentParser()
ap.add_argument("--solver", default="Cadical153")
ap.add_argument("--time", type=float, default=300.0)
ap.add_argument("--proof", default="output/point_m4.drat")
ap.add_argument("--out", default="output/point_sat.json")
ap.add_argument("--cnf", default="output/point_m4.cnf")
a = ap.parse_args()

import pysat.solvers as solvers
cls = getattr(solvers, a.solver)
# write CNF
cnfpath = os.path.join(HERE, a.cnf)
with open(cnfpath, "w") as f:
    f.write(f"p cnf {F} {len(clauses)}\n")
    for cl in clauses:
        f.write(" ".join(map(str, cl)) + " 0\n")

t0 = time.time()
with cls(bootstrap_with=clauses, with_proof=True) as g:
    res = g.solve()
    wall = round(time.time() - t0, 2)
    rec = {"solver": a.solver, "vars": F, "clauses": len(clauses), "wall_s": wall,
           "result": "SAT" if res else "UNSAT"}
    print("result", rec["result"], "wall", wall, flush=True)
    if res:
        model = g.get_model()
        sel_pos = [i for i in range(F) if model[i] > 0]
        sel = sorted(free[i] for i in sel_pos)
        full = sorted(list(fixed | set(sel)))
        # independent verification against all point and plane rows
        pt = [0] * n; plc = [0] * n
        for L in full:
            for p in geo["iso_lines"][L]:
                pt[p] += 1
        for pi in range(n):
            for L in full:
                if L in pl[pi]:
                    plc[pi] += 1
        ok_pt = all(v == 4 for v in pt)
        ok_pl = all(v == 4 for v in plc)
        rec.update({"found": True, "selected_free": sel, "total_lines": len(full),
                    "count_only_4cover": len(full) == 200,
                    "point_ok": ok_pt, "plane_ok": ok_pl,
                    "validated_4cover": bool(ok_pt and ok_pl and len(full) == 200)})
        if rec["validated_4cover"]:
            json.dump({"q": q, "m": 4, "method": "SAT point-only direct CNF",
                       "fix": "output/dual_q7_m2.json", "solution": full,
                       "free_selected": sel, "validated_4cover": True},
                      open(os.path.join(HERE, "output", "final_m4_cover.json"), "w"), indent=1)
        print("validated_4cover", rec["validated_4cover"], flush=True)
    else:
        proof = g.get_proof()
        with open(os.path.join(HERE, a.proof), "w") as f:
            for line in proof:
                f.write(line + "\n")
        rec["proof_lines"] = len(proof)
        rec["proof_file"] = a.proof
        print("proof lines", len(proof), flush=True)
json.dump(rec, open(os.path.join(HERE, a.out), "w"), indent=1)
print("saved", flush=True)
