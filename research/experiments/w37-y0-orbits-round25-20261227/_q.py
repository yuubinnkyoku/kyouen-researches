import json
j=json.load(open(r"scratch/y0-orbits-round25/stab_results.json"))
G=j["group"]
print("orders per element:",[m["order"] for m in G["matrices"]])
print("c per element:",[m["c"] for m in G["matrices"]])
print("r strict:",G["abstract_structure_D16"])
for L in ["103","117","137","302","146","0","7","329"]:
 e=j["special_lines"][L]; print("special",L,e["in_Y0"],"orb",e["orbit_id_all_lines"],e["orbit_size"],"stab",e["stab_order"],e["stab_H_indices"],e["stab_element_orders"])
print("orbits Y0 line ids:")
for o in j["Y0_line_orbits"]["orbits"]: print(len(o),o)
print("free orbits:")
for o in j["free_line_orbits"]["orbits"]: print(len(o),o)
E=j["E16"]
seen=set()
for i,r in enumerate(E["seeds"]):
 key=frozenset(r["orbit_hexes"])
 if key in seen: continue
 seen.add(key)
 print("E16 orbit seed",i,"members:")
 for h in r["orbit_hexes"]:
  a=E["all_images"][h]
  print("  tracked",a["tracked_idx"],"lowline103",a["low_points_line103"],"hex",h)
print("all16 perms order:",[m["order"] for m in G["matrices"]])
# images per tracked seed
for i,r in enumerate(E["seeds"]): print("seed",i,"images",[E["all_images"][h]["tracked_idx"] for h in r["image_hex_per_H_element"]],"stab",r["stab_H_indices"])
