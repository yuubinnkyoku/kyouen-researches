import json, os
d = json.load(open("integrality.json", encoding="utf-8"))
for k, v in d["A_equitable"].items():
    print(k, "a=", round(v["a_num"], 8), "a_ex=", v["a_exact"],
          "b=%.2e" % v["b_num"], "c=", round(v["c_num"], 8), "c_ex=", v["c_exact"],
          "w=", v["walkcounts"], "quo=", v["quotient"])
print()
for k, v in d["B_cycles"].items():
    print(k, "c4", v["c4_direct"], "nj", v["nj"])
print()
for k, v in d.get("E_block_graph", {}).items():
    print(k, {kk: v[kk] for kk in ("n_blocks", "degrees", "p2", "triangles", "concurrent_triples", "p3")})
print()
print(json.dumps(d["C_ilp"]["certificate"]["multiset"]))
print("rest moments", d["C_ilp"]["certificate"]["moments_rest"])
print("c4", d["C_ilp"]["certificate"]["c4"], "K4", d["C_ilp"]["certificate"]["K4_from_s4"])
print("ghost", {kk: d["D_ghost"][kk] for kk in ("K4_min", "K4_max", "c4_min", "c4_max", "sum4_min", "sum4_max", "n_K4_values")})
print("matching ghost", d["C_ilp"]["matching_ghost"])
print("distinct K4 count", len(d["C_ilp"]["distinct_K4"]))
