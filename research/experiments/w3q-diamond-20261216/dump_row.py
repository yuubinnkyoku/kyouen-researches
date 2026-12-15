import json, diamond as D
group = D.C82.board_group("H(3,4)")
elements, n = group["elements"], group["n"]
levels, m_levels = D.M65.board_complexes("H(3,4)")
gens = D.C82.generators_for(elements, n)
rec = D.B.blocks(m_levels, gens)
top = len(rec["per"]) - 1
out = {"live": rec["live_counts"], "dead": rec["dead_counts"],
       "all": rec["all_counts"],
       "q_orders": [[len(elements)//s for s in rec["per"][k]["sizes"]] for k in range(top+1)],
       "A": {str(k): rec["A"][k] for k in rec["A"]},
       "B": {str(k): rec["B"][k] for k in rec["B"]},
       "C": {str(k): rec["C"][k] for k in rec["C"]},
       "E": {str(k): rec["E"][k] for k in rec["E"]},
       "dH": {str(k): D.invariant_columns(rec["per"], k) for k in range(1, top+1)},
       "sizes": [rec["per"][k]["sizes"] for k in range(top+1)],
       }
json.dump(out, open("row_h34_m_g.json","w"), indent=1)
for k in range(top+1):
    print("deg", k, "live", rec["live_counts"][k], "dead", rec["dead_counts"][k],
          "orbits", rec["all_counts"][k], "q", out["q_orders"][k])
for name in ("A","B","C","E"):
    print(name, {k: v for k, v in out[name].items() if any(x for x in v)})
print("dH", {k: v for k, v in out["dH"].items() if any(x for x in v)})
