"""Quick CP-SAT feasibility then defect for all 9 nontrivial diagonal partitions."""
from __future__ import annotations
import json, sys, time
from collections import Counter
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from symlib import Geo, solve_orbits_cpsat, lines_to_mask

geo = Geo()
parts = json.loads((HERE / "diagonal_partitions.json").read_text())
results = []
witnesses = []
for rec in parts:
    pid = rec["id"]
    if pid == 0:
        continue
    summ = rec["summary"]
    orbs = rec["orbits"]
    t = time.time()
    res = solve_orbits_cpsat(geo, orbs, time_limit=10.0, workers=8, seed=20261226 + pid, mode="feasible")
    status = res["status"]
    print(f"id{pid} proj_ord{summ['proj_order']} orbits{summ['n_orbits']} {summ['orbit_sizes']} FEAS10s: {status} elapsed={time.time()-t:.2f} conflicts={res['conflict_count']} branches={res['branches']}", flush=True)
    entry = dict(id=pid, summary=summ, feasible=res)
    for S in res["solutions"]:
        ok, ld = geo.validate_2cover(S)
        lab, pr = geo.profile_label(S)
        print("   SOLUTION valid=", ok, "loads", ld, "profile", lab, pr, flush=True)
        if ok:
            w = dict(partition_id=pid, orbit_sizes=summ["orbit_sizes"], proj_order=summ["proj_order"],
                     matrix=summ["matrices"][0], params=summ["params"], lines=S,
                     mask_hex=format(lines_to_mask(S), "0100x"), profile_label=lab, profile=pr)
            witnesses.append(w)
            (HERE / f"diag_id{pid}_witness.json").write_text(json.dumps(w, indent=1) + "\n")
            print("   WROTE witness", pid, flush=True)
    if status != "OPTIMAL":
        res2 = solve_orbits_cpsat(geo, orbs, time_limit=10.0, workers=8, seed=20261227 + pid, mode="defect", objective="defect")
        print(f"   DEFECT10s: status={res2['status']} best={res2['objective']} bound={res2['objective_bound']} elapsed={res2['elapsed']}", flush=True)
        entry["defect"] = res2
    results.append(entry)
(HERE / "diagonal_results.json").write_text(json.dumps(results, indent=1) + "\n")
print("DONE witnesses", len(witnesses), flush=True)
