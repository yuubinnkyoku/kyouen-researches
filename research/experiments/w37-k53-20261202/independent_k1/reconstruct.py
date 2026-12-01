"""Reconstruct milp_h.json from milp_h.log if the run is stopped after the main
MILP (the per-k feasibility checks are optional when the MILP hits its time
limit).  Parses the JSON dictionaries printed by milp_h.py."""
from __future__ import annotations

import json
import re

OUT = __file__.rsplit("\\", 1)[0]
log = open(OUT + "\\milp_h.log", encoding="utf-8").read().split("\n")

milp = None
witness = None
per_k = []
lp = {}
for ln in log:
    if ln.startswith("[MILP-H] {"):
        milp = json.loads(ln[len("[MILP-H] "):])
    elif ln.startswith("[witness] "):
        m = re.search(r"\[witness\] (\d+) pairwise", ln)
        if m:
            witness = int(m.group(1))
    elif ln.startswith("[per-k] "):
        m = re.match(r"\[per-k\] k=(\d+): status=(-?\d+) feasible=(\w+) \(([\d.]+)s\)", ln)
        if m:
            per_k.append({"k": int(m.group(1)), "status": int(m.group(2)),
                          "feasible": m.group(3) == "True", "seconds": float(m.group(4))})
    elif ln.startswith("[LP-H] edge relaxation optimum"):
        lp["edge"] = float(ln.split("= ")[1].split(" ")[0])
    elif ln.startswith("[LP-H] edge+line-clique relaxation optimum"):
        lp["edge_clique"] = float(ln.split("= ")[1].split(" ")[0])

assert milp is not None, "no [MILP-H] line found"
sel = milp.pop("selected", None)
alpha_best = milp.get("value")
bound = milp.get("upper_bound_on_value")
summary = {
    "lp_edge_optimum": lp.get("edge"),
    "lp_edge_clique_optimum": lp.get("edge_clique"),
    "milp": milp,
    "alpha_H_best": alpha_best,
    "alpha_H": alpha_best if milp["status"] == 0 else None,
    "K1_lower_bound": 1 + alpha_best,
    "K1_upper_bound": 1 + int(bound) if bound is not None else 43,
    "K1_exact": (1 + alpha_best) if milp["status"] == 0 and bound is not None
                and alpha_best == int(bound) else None,
    "witness_size": witness,
    "per_k": per_k,
    "reconstructed_from_log": True,
}
with open(OUT + "\\milp_h.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=1, sort_keys=True)
print(json.dumps(summary, indent=1, sort_keys=True))
