"""Search R-invariant 2-covers, R=diag(1,-1,1,-1) split involution."""
from __future__ import annotations
import json, sys, time
from collections import Counter
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from symlib import Geo, apply_matrix, orbit_partition, solve_orbits_cpsat, lines_to_mask

geo = Geo()
R = np.diag([1, -1, 1, -1]) % 7
perm, pmap = apply_matrix(geo, R)
orbs = orbit_partition(perm)
sizes = Counter(len(o) for o in orbs)
print("R orbits:", len(orbs), dict(sizes), "fixed lines", sum(1 for o in orbs if len(o) == 1), flush=True)
print("point action fixed points", sum(1 for p, q in enumerate(pmap) if p == q), flush=True)

results = {}
t0 = time.time()
# exact feasibility, 8 workers 45s
for secs, seed, tag in [(45, 20261226, "feas45s"), (120, 20261227, "feas120s")]:
    t = time.time()
    res = solve_orbits_cpsat(geo, orbs, time_limit=secs, workers=8, seed=seed, mode="feasible")
    print(tag, "status", res["status"], "elapsed", round(time.time() - t, 2), "sols", res["n_solutions_returned"],
          "conflicts", res["conflict_count"], "branches", res["branches"], flush=True)
    results[tag] = res
    for S in res["solutions"]:
        ok, ld = geo.validate_2cover(S)
        lab, pr = geo.profile_label(S)
        print("  VALID" if ok else "  INVALID", "size", len(S), "loads", ld, "profile", lab, pr, flush=True)
        if ok:
            out = HERE / "R_valid_witness.json"
            out.write_text(json.dumps(dict(matrix=R.tolist(), lines=S, mask_hex=format(lines_to_mask(S), "0100x"),
                                           profile_label=lab, profile=pr, loads=ld), indent=1) + "\n")
            print("  WROTE", out, flush=True)
    if res["status"] == "OPTIMAL":
        break
(HERE / "R_feasibility.json").write_text(json.dumps(results, indent=1) + "\n")
print("total elapsed", round(time.time() - t0, 2), flush=True)
