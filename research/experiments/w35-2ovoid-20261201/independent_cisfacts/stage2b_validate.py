"""Stage 2b: validate the search machinery on W(3,2) and W(3,3), where the truth is known.

W(3,2) (doily, GQ(2,2)): 6 ovoids of size 5 (brute force over C(15,5) = 3003 subsets).
W(3,3) (GQ(3,3)): no ovoid of size 10 (exhaustive DFS), and the MILP is infeasible.

Writes validation.json.
"""
import itertools
import json
import time

import stage2_search as s2
from gq_generic import build_w3q, masks_from_gq
from milp_search import milp_m_ovoid

t_start = time.time()
out = {}

# ---- W(3,2): brute force the ovoid count, compare with the DFS of stage2_search
gq2 = build_w3q(2)
mk2 = masks_from_gq(gq2)
brute = 0
brute_sets = []
for S in itertools.combinations(range(mk2["v"]), 5):
    h = [0] * mk2["b"]
    for p in S:
        for li in mk2["lines_of"][p]:
            h[li] += 1
    if all(x == 1 for x in h):
        brute += 1
        brute_sets.append(frozenset(S))
dfs2 = s2.search_m1(mk2, size=5, time_cap=60.0)
dfs_sets = set(frozenset(T) for T in dfs2["sols"])
milp2 = milp_m_ovoid(mk2, 1, time_limit=30.0)
out["W(3,2)"] = {
    "board": gq2["checks"],
    "brute_force_ovoid_count_m1": brute,
    "dfs_m1_count": len(dfs_sets),
    "dfs_m1_nodes": dfs2["nodes"],
    "dfs_m1_matches_brute_force": dfs_sets == set(brute_sets),
    "milp_m1_feasible": milp2["x"] is not None,
}
assert dfs_sets == set(brute_sets) and brute == 6

# ---- W(3,3): exhaustive DFS (expect 0) and MILP infeasibility
gq3 = build_w3q(3)
mk3 = masks_from_gq(gq3)
dfs3 = s2.search_m1(mk3, size=10, time_cap=60.0)
milp3 = milp_m_ovoid(mk3, 1, time_limit=30.0)
out["W(3,3)"] = {
    "board": gq3["checks"],
    "dfs_m1_count": len(dfs3["sols"]),
    "dfs_m1_nodes": dfs3["nodes"],
    "dfs_exhaustive": dfs3["exhaustive"],
    "milp_m1_status": milp3["status"],
    "milp_m1_feasible": milp3["x"] is not None,
    "milp_m1_message": milp3["message"],
    "parent_reported_m1_count": 0,       # research/experiments/cis-constant-intersection-20261201/output/cis_ranks.json
    "parent_reported_rank_corank": [25, 15],
}
assert len(dfs3["sols"]) == 0 and dfs3["exhaustive"]
assert milp3["x"] is None and milp3["status"] == 2

# ---- W(3,3) m=2 must be feasible (parent reports 432 solutions) and our MILP finds one
milp3b = milp_m_ovoid(mk3, 2, time_limit=30.0)
S = None if milp3b["x"] is None else [int(i) for i in range(mk3["v"]) if milp3b["x"][i]]
ok = False
if S is not None:
    h = [0] * mk3["b"]
    for p in S:
        for li in mk3["lines_of"][p]:
            h[li] += 1
    ok = all(x == 2 for x in h) and len(S) == 20
out["W(3,3)"]["milp_m2_feasible_valid"] = ok
assert ok

out["seconds"] = round(time.time() - t_start, 3)
json.dump(out, open("validation.json", "w"), indent=1)
print(json.dumps(out, indent=1))

