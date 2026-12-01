"""Controls: the identical pipeline at q = 3 and q = 5 must return K(1) = 7 and 18."""
from __future__ import annotations

import json
import time

import k1vt as K

OUT = {}
for q in (3, 5):
    t0 = time.time()
    L = K.Local(q)
    chk = L.check_chart()
    G1 = [i for i in range(L.m) if L.chart[i][0] != 0]
    inst = L.induce(G1)
    res = K.solve_milp(inst, time_limit=180.0)
    alpha_H = 1 + res["objective"]
    out = {"q": q, "H": L.info, "checks": chk, "G1_n": inst["n"],
           "G1_edges": len(inst["edges"]), "G1_cliques": len(inst["cliques"]),
           "milp": {k: res[k] for k in ("status", "nodes", "seconds", "objective",
                                        "dual", "gap")},
           "alpha_H": alpha_H, "K1": 1 + alpha_H,
           "lp_edges_cliques": K.lp_bound(inst, use_cliques=True),
           "lp_edges_only": K.lp_bound(inst, use_cliques=False),
           "seconds": round(time.time() - t0, 2)}
    if "set" in res:
        out["check"] = K.check_independent(inst, [inst["keep"][i] for i in res["set"]])
        out["witness_board_points"] = [inst["verts"][i] for i in res["set"]]
    OUT[f"q{q}"] = out
    print(q, "K(1) =", 1 + alpha_H, "alpha(H) =", alpha_H, "G1", inst["n"],
          "nodes", res["nodes"], out["seconds"], "s", flush=True)

with open("controls.json", "w") as f:
    json.dump(OUT, f, indent=1)
print(json.dumps({k: {"q": v["q"], "alpha_H": v["alpha_H"], "K1": v["K1"],
                      "G1_n": v["G1_n"], "nodes": v["milp"]["nodes"],
                      "seconds": v["seconds"]} for k, v in OUT.items()}, indent=1))
