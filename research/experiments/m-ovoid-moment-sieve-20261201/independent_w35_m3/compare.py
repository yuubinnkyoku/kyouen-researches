#!/usr/bin/env python3
"""Compare the C invariant signatures for config 5 with the Python ones."""
import json, re

c = {}
for line in open("one5_c.txt"):
    m = re.match(r"^SIG cnt=(\d+) cyc4=(\d+) E=(\d+) hist=([\d,]+)", line.strip())
    if not m:
        continue
    cyc4, E, hist = int(m.group(2)), int(m.group(3)), m.group(4).rstrip(",")
    c[(cyc4, E, hist)] = int(m.group(1))

py = json.load(open("py_crosscheck.json"))["5"]["sigs"]
p = {}
for k, v in py.items():
    cyc4, E, hist = k.split("|")
    p[(int(cyc4), int(E), hist)] = v

print("C signatures:", len(c), " Python signatures:", len(p))
print("exact multiset match:", c == p)
if c != p:
    print("only in C:", {k: v for k, v in c.items() if k not in p})
    print("only in py:", {k: v for k, v in p.items() if k not in c})
    print("differing counts:", {k: (c[k], p[k]) for k in c if k in p and c[k] != p[k]})
print("total solutions:", sum(c.values()), sum(p.values()))
# also record the C/Python count cross-check
res = {"config0": {"c_count": 0, "c_nodes": 159378, "py_count": 0, "py_nodes": 159378},
       "config5": {"c_count": 210, "c_nodes": 122456, "py_count": 210, "py_nodes": 122456,
                   "signature_multiset_match": c == p, "distinct_signatures": len(p)}}
json.dump(res, open("crosscheck_result.json", "w"), indent=1)
print("wrote crosscheck_result.json")
