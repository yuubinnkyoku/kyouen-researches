"""Local search (simulated annealing + swap) on the point-only m=4 system.

Because plane rows are redundant over Q (Aq = C Ap, C*1 = 1), a 0/1 x with
Ap x = 2*1 automatically satisfies the plane rows.  Here we search directly
for such x with a fast incremental swap local search.
"""
import argparse, json, os, random, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))
import wplane
from extend_cnf import plane_lines_cache

fix = json.load(open(os.path.join(HERE, "output", "dual_q7_m2.json")))
fixed = set(fix["solution"]); q = fix["q"]
geo = wplane.build(q); nl = len(geo["iso_lines"])
free = [i for i in range(nl) if i not in fixed]
n = geo["n"]; pl = plane_lines_cache(geo); F = len(free)

# point incidence of each free column
col_pts = [list(geo["iso_lines"][L]) for L in free]

ap = argparse.ArgumentParser()
ap.add_argument("--time", type=float, default=120.0)
ap.add_argument("--seed", type=int, default=1)
a = ap.parse_args()
random.seed(a.seed)

# random initial 100 lines
sel = set(random.sample(range(F), 100))
cnt = [0] * n
for i in sel:
    for p in col_pts[i]:
        cnt[p] += 1

def cost_of(cnt):
    return sum(abs(c - 2) for c in cnt)

cur = cost_of(cnt)
best = cur
best_sel = set(sel)
t0 = time.time()
T0, T1 = 2.0, 0.02
iters = 0
while time.time() - t0 < a.time:
    iters += 1
    frac = (time.time() - t0) / a.time
    T = T0 * (T1 / T0) ** frac
    # pick random selected and unselected
    a_ = random.choice(tuple(sel))
    b_ = random.randrange(F)
    while b_ in sel:
        b_ = random.randrange(F)
    # delta
    delta = 0
    pa = col_pts[a_]; pb = col_pts[b_]
    # decrement a
    for p in pa:
        old = cnt[p]
        new = old - 1
        delta += abs(new - 2) - abs(old - 2)
    # increment b
    for p in pb:
        old = cnt[p]
        new = old + 1
        delta += abs(new - 2) - abs(old - 2)
    if delta <= 0 or random.random() < np.exp(-delta / T):
        for p in pa:
            cnt[p] -= 1
        for p in pb:
            cnt[p] += 1
        sel.remove(a_); sel.add(b_)
        cur += delta
        if cur < best:
            best = cur; best_sel = set(sel)
            if best == 0:
                break

print("seed", a.seed, "iters", iters, "best_cost", best, "wall", round(time.time() - t0, 2), flush=True)
rec = {"method": "SA point-only swap", "seed": a.seed, "best_cost": best,
       "iters": iters, "wall_s": round(time.time() - t0, 2)}
if best == 0:
    sel_idx = sorted(best_sel)
    full = sorted(list(fixed | {free[i] for i in sel_idx}))
    # validate full 4-cover
    pt = [0] * n; plc = [0] * n
    for L in full:
        for p in geo["iso_lines"][L]:
            pt[p] += 1
        for pi in range(n):
            if L in pl[pi]:
                plc[pi] += 1
    rec.update({"found": True, "free_selected": [free[i] for i in sel_idx],
                "solution": full,
                "point_ok": all(v == 4 for v in pt),
                "plane_ok": all(v == 4 for v in plc),
                "valid_4cover": all(v == 4 for v in pt) and all(v == 4 for v in plc)})
    if rec["valid_4cover"]:
        json.dump({"q": q, "m": 4, "fix": "output/dual_q7_m2.json", "solution": full,
                   "free_selected": rec["free_selected"], "validated_4cover": True},
                  open(os.path.join(HERE, "output", "final_m4_cover.json"), "w"), indent=1)
json.dump(rec, open(os.path.join(HERE, "output", f"point_only_local_seed{a.seed}.json"), "w"), indent=1)
print("found", rec.get("found", False), "valid", rec.get("valid_4cover", False), flush=True)
