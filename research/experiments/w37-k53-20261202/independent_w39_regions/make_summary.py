import json, glob, os

out = {"build": json.load(open("build_checks.json")), "ilp": [], "line_free_search": []}
for f in sorted(glob.glob("out_*.json")):
    d = json.load(open(f))
    d.pop("S", None)
    d["file"] = f
    if f.startswith("out_lf"):
        out["line_free_search"].append(d)
    else:
        out["ilp"].append(d)
json.dump(out, open("summary.json", "w"), indent=1)
for d in out["ilp"]:
    print(d.get("spec"), d.get("form"), "|R|=", d.get("region"), "status", d.get("status"),
          "obj", d.get("S_size", d.get("C_size")), "dual", d.get("dual", d.get("dual_C")),
          "forced", d.get("forced"))
for d in out["line_free_search"]:
    print("LF k=", d.get("k"), "best", d.get("best_violations"), "iters", d.get("iters"),
          "secs", d.get("seconds"))
