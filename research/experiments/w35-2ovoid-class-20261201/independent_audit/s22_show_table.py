import json

d = json.load(open("table_check.json", encoding="utf-8"))
t = d["table"]
print("rows", t["row_count"], "trivial", t["trivial_rows"],
      "nontrivial", t["nontrivial_rows"], "all rank+corank==v", t["all_rank_plus_corank_eq_v"])
for r in t["rows"]:
    print("  L%-4d %-24s v=%-4d b=%-4d k=%d design=%-3s rank=%-3d corank=%-3d sum=%-4d ok=%s"
          % (r["line"], r["name"], r["v"], r["b"], r["k"], r["design"], r["rank"],
             r["corank"], r["rank_plus_corank"], r["rank_plus_corank_eq_v"]))
print("prose list:", t["nontrivial_list_in_prose"], "len", t["nontrivial_list_length"])
print("nontrivial in table:", t["nontrivial_names_in_table"])
print("closed forms:", d["closed_forms"])
print("forms vs table:", json.dumps(d["closed_forms_vs_table"], ensure_ascii=False))
print("numeric lines:", d["numeric_lines"])
