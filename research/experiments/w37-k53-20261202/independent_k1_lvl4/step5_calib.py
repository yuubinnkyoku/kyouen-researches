"""Step 5 (calibration): the same level-cover machinery for the q = 3 and q = 5 analogues.

For each q we compute
  f(A) for every proper set A of levels (exact alpha by 0/1 ILP),
  f(all levels) = alpha(H'(q))  (exact, the analogue of the target),
  the level-cover LP over the proper subsets, and
  the ratio alpha(full) / LP-bound.
This calibrates how much the level-cover bound can possibly lose.
"""
import sys
import json
import time
import itertools
from lvl4lib import HGraph, alpha_levels

q = int(sys.argv[1])
H = HGraph(q)
cap = q + 1
print(f"q={q}: n={H.n}, levels={H.levels}, degrees={sorted(set(H.deg))}", flush=True)

res = {"q": q, "n": H.n, "levels": H.levels, "cap_per_level": cap, "f": {}}
t0 = time.time()
for k in range(1, q):
    for A in itertools.combinations(H.levels, k):
        (val, chosen, status), keep = alpha_levels(H, A, time_limit=900.0)
        res["f"][",".join(map(str, A))] = val
        print(f"  f({A}) = {val}  (cap {cap*k})  {time.time()-t0:.1f}s", flush=True)

# alpha of the whole H'(q)
(val, chosen, status), keep = alpha_levels(H, H.levels, time_limit=1800.0)
res["alpha_full"] = val
res["alpha_full_status"] = status
print(f"  alpha(H'({q})) = {val}   ({time.time()-t0:.1f}s)", flush=True)

# level-cover LP over the *proper* subsets only
import lp_exact
fvals = {tuple(int(x) for x in key.split(",")): v
         for key, v in res["f"].items() if len(key.split(",")) < len(H.levels)}
out = lp_exact.level_cover_lp(fvals, H.levels)
res["lp_bound_proper"] = str(out[0]) if out else None
res["lp_bound_proper_float"] = float(out[0]) if out else None
# also: LP using only singletons (trivial)
res["lp_singletons"] = cap * len(H.levels)
res["ratio_alpha_over_lp"] = (val / float(out[0])) if out else None
res["seconds"] = round(time.time() - t0, 2)
print(json.dumps(res, indent=1), flush=True)
with open(f"calib_q{q}.json", "w") as fh:
    json.dump(res, fh, indent=1)
