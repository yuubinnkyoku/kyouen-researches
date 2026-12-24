"""Construction route: 4-cover = Y0 + two disjoint spreads in the free lines.

A spread of W(3,7) is 50 pairwise disjoint lines covering all 400 points.
If the 300 free lines contain two disjoint spreads S1, S2, then
Y0 u S1 u S2 is a 4-cover (each point on 2 Y0 + 1 + 1 = 4 lines).
Find spreads with CP-SAT exact cover (each point covered exactly once).
"""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))
import wplane
from extend_cnf import plane_lines_cache
from ortools.sat.python import cp_model

fix = json.load(open(os.path.join(HERE, "output", "dual_q7_m2.json")))
fixed = set(fix["solution"]); q = fix["q"]
geo = wplane.build(q); nl = len(geo["iso_lines"])
free = [i for i in range(nl) if i not in fixed]
n = geo["n"]; pl = plane_lines_cache(geo)

rows = [[ri for ri, L in enumerate(free) if p in geo["iso_lines"][L]] for p in range(n)]

def find_spread(candidate_positions, time_s=30.0):
    model = cp_model.CpModel()
    x = {c: model.NewBoolVar(f"x{c}") for c in candidate_positions}
    pos_of = {ri: c for ri, c in enumerate(free)}  # not used; rows index into free
    for r in rows:
        vars_ = [x[c] for c in r if c in x]
        if not vars_:
            return None
        model.Add(sum(vars_) == 1)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_s
    solver.parameters.num_search_workers = 8
    st = solver.Solve(model)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return [free[c] for c in candidate_positions if solver.Value(x[c]) == 1]
    return []

# check spread in all 400 lines and in Y0 (structure context)
def spread_in_indices(line_ids, time_s=20.0):
    model = cp_model.CpModel()
    xs = {L: model.NewBoolVar(f"y{L}") for L in line_ids}
    for p in range(n):
        vs = [xs[L] for L in line_ids if p in geo["iso_lines"][L]]
        model.Add(sum(vs) == 1)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = time_s
    s.parameters.num_search_workers = 8
    st = s.Solve(model)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return [L for L in line_ids if s.Value(xs[L]) == 1]
    return []
all_spread = spread_in_indices(list(range(nl)))
y0_spread = spread_in_indices(sorted(fixed))
print("spread in all 400 lines:", bool(all_spread), "in Y0:", bool(y0_spread), flush=True)

rec = {"spread_in_all400": bool(all_spread), "spread_in_Y0": bool(y0_spread)}
t0 = time.time()
S1 = find_spread(list(range(len(free))), 30.0)
print("spread1:", "found" if S1 else ("none" if S1 == [] else "timeout"),
      len(S1) if S1 else 0, "wall", round(time.time()-t0,2), flush=True)
rec["spread1_found"] = bool(S1)
rec["spread1_size"] = len(S1) if S1 else 0
if S1:
    used_idx = set(i for i, L in enumerate(free) if L in set(S1))
    cand2 = [i for i in range(len(free)) if i not in used_idx]
    t1 = time.time()
    S2 = find_spread(cand2, 30.0)
    print("spread2:", "found" if S2 else ("none" if S2 == [] else "timeout"),
          len(S2) if S2 else 0, "wall", round(time.time()-t1,2), flush=True)
    rec["spread2_found"] = bool(S2)
    if S2:
        full = sorted(list(fixed | set(S1) | set(S2)))
        pt = [0]*n; plc=[0]*n
        for L in full:
            for p in geo["iso_lines"][L]:
                pt[p]+=1
            for pi in range(n):
                if L in pl[pi]:
                    plc[pi]+=1
        ok_pt = all(v==4 for v in pt); ok_pl = all(v==4 for v in plc)
        rec.update({"found": True, "solution": full,
                    "free_selected": sorted(list(set(S1)|set(S2))),
                    "spread1": S1, "spread2": S2,
                    "point_ok": ok_pt, "plane_ok": ok_pl, "valid_4cover": bool(ok_pt and ok_pl)})
        if ok_pt and ok_pl:
            json.dump({"q": q, "m": 4, "method": "Y0 + two disjoint spreads",
                       "fix": "output/dual_q7_m2.json", "solution": full,
                       "free_selected": rec["free_selected"], "spread1": S1, "spread2": S2,
                       "validated_4cover": True},
                      open(os.path.join(HERE, "output", "final_m4_cover.json"), "w"), indent=1)
        print("VALID 4-cover:", ok_pt and ok_pl, flush=True)
json.dump(rec, open(os.path.join(HERE, "output", "spread_m4.json"), "w"), indent=1)
print("done", flush=True)
