#!/usr/bin/env python3
# gen_x_records.py — X1/X7/X8 の機械可読JSON記録を生成する。
import json, hashlib, os, importlib.util, sys
from datetime import datetime, timezone

def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def load(name):
    spec = importlib.util.spec_from_file_location(name, name + ".py")
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m

# X1: manifest pin re-verification (recursive walk)
x1 = {"check": "X1_transport_pins", "ts": now(), "files": {}}
base = "/home/user/kit1415z"
for root, dirs, files in os.walk(base):
    dirs.sort()
    for fn in sorted(files):
        p = os.path.join(root, fn)
        rel = os.path.relpath(p, base)
        x1["files"][rel] = hashlib.sha256(open(p, "rb").read()).hexdigest()
man = {}
for line in open(os.path.join(base, "MANIFEST-sha256")):
    if line.startswith("#"):
        continue
    parts = line.split()
    if len(parts) == 2:
        man[parts[1]] = parts[0]
x1["published_manifest"] = man
mismatches = {k: {"local": x1["files"].get(k), "published": v}
              for k, v in man.items() if x1["files"].get(k) != v}
x1["mismatches"] = mismatches
x1["result"] = "PASS" if not mismatches and set(man) == set(x1["files"]) - {"MANIFEST-sha256"} else "FAIL"
json.dump(x1, open("output/x1_manifest_pins.json", "w"), indent=1)
print("X1:", x1["result"], "| files checked:", len(x1["files"]) - 1, "| manifest entries:", len(man))

# X7: quad counts via independent implementation
iq = load("indep_quad_profile_check")
x7 = {"check": "X7_quad_counts_indep", "ts": now(), "boards": {}}
for (a, b), exp in [((8, 8), {"nCol": 1524, "nCirc": 13040}), ((8, 9), {"nCol": 2220, "nCirc": 18292})]:
    nCol, nCirc = iq.count_quads(a, b)
    x7["boards"]["%dx%d" % (a, b)] = {"nCol": nCol, "nCirc": nCirc, "published": exp,
                                      "match": nCol == exp["nCol"] and nCirc == exp["nCirc"]}
x7["result"] = "PASS" if all(v["match"] for v in x7["boards"].values()) else "FAIL"
json.dump(x7, open("output/x7_quad_counts.json", "w"), indent=1)
print("X7:", x7["result"])

# X8: lemma S admissible profiles (multiset-normalized)
profs, budget = iq.lemmaS_profiles(8, 8, 16)
distinct = sorted({tuple(sorted(p, reverse=True)) for p in profs}, reverse=True)
readme_profiles = [(3, 3, 3, 3, 1, 1, 1, 1), (3, 3, 3, 3, 2, 1, 1, 0), (3, 3, 3, 2, 2, 1, 1, 1),
                   (3, 3, 3, 2, 2, 2, 1, 0), (3, 3, 2, 2, 2, 2, 1, 1), (3, 3, 2, 2, 2, 2, 2, 0),
                   (3, 2, 2, 2, 2, 2, 2, 1), (2, 2, 2, 2, 2, 2, 2, 2)]
x8 = {"check": "X8_lemmaS_profiles_indep", "ts": now(),
      "params": {"columns": 8, "stones": 16, "kmax": 3, "budget_S": budget},
      "ordered_compositions": len(profs),
      "distinct_sorted_profiles": [list(p) for p in distinct],
      "readme_profiles": [list(p) for p in readme_profiles],
      "sumC2_each": {str(list(p)): sum(k * (k - 1) // 2 for k in p) for p in distinct},
      "result": "PASS" if distinct == sorted(readme_profiles, reverse=True) else "FAIL"}
json.dump(x8, open("output/x8_lemmaS_profiles.json", "w"), indent=1)
print("X8:", x8["result"])
