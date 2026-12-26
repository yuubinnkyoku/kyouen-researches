#!/usr/bin/env python3
"""Independent verification of candidate covers and ternary reduced solutions; diagnose PySAT encoding."""
import json, sys, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
N = np.load(OUT/"N.npy").astype(np.int64)
H = np.load(OUT/"H.npy").astype(np.int64)
g = json.load(open(OUT/"geom.json"))
pairs = [tuple(x) for x in g["pairs"]]
fixed = g["fixed_lines"]
lp = np.load(OUT/"line_perm_B.npy")
M0 = np.load(OUT/"M0.npy").astype(np.int64)
K = np.load(OUT/"K.npy").astype(np.int64)
known = np.load(OUT/"S_known.npy").astype(np.int8)

def verify_cover(lines, name=""):
    s = np.zeros(400, dtype=np.int64)
    for l in lines:
        assert s[l] == 0, "duplicate line"
        s[l] = 1
    loads = N @ s
    w = 4*s - 1
    e = s - s[lp]
    k = int((e != 0).sum()) // 2
    ok = {
        "name": name, "size": int(s.sum()),
        "all_load2": bool((loads == 2).all()),
        "load_min": int(loads.min()), "load_max": int(loads.max()),
        "Hw=-8w": bool((H @ w == -8*w).all()),
        "Nw=0": bool((N @ w == 0).all()),
        "Nw_plus=0": bool((N @ ((w + w[lp])//2) == 0).all()),
        "Ne=0": bool((N @ e == 0).all()),
        "k_mixed_pairs": k,
        "e_entries": sorted(set(np.unique(e).tolist())),
        "B_fixed": bool((s[lp] == s).all()),
        "norm_w": int(w @ w),
    }
    assert ok["size"] == 100 and ok["all_load2"] and ok["Hw=-8w"] and ok["Nw=0"] and ok["Ne=0"] and ok["Nw_plus=0"]
    # membership check in known 10080 (should be no)
    mask = tuple(int(v) for v in s)
    knownset = set(tuple(int(v) for v in row) for row in known)
    ok["in_known10080"] = mask in knownset
    ok["overlap_Y0_first"] = int(s @ known[0])
    return ok

res = {}
# verify ternary solutions from JSON if present
tj = json.load(open(OUT/"ternary_min_s1.json"))
x = np.array(tj["best_x"], dtype=np.int64)
res["ternary"] = {"k_abs_sum": int(np.abs(x).sum()), "support": int((x != 0).sum()),
                  "M0x_zero": bool((M0 @ x == 0).all()), "max_abs_M0x": int(np.abs(M0 @ x).max()),
                  "entries": sorted(set(x.tolist())),
                  "mod2_M0x": int(((M0 @ x) % 2).sum())}
print("ternary best x:", res["ternary"], flush=True)
# Parse all SOL lines from ternary log too and verify each
sol_xs = []
for line in open(OUT/"log_ternary_min_s1.txt"):
    if line.startswith("SOL "):
        xs = line.split("x=")[1].strip()
        sol_xs.append(np.array([1 if c == "+" else -1 if c == "-" else 0 for c in xs], dtype=np.int64))
res["ternary_all_solutions"] = []
for i, xv in enumerate(sol_xs):
    rec = {"k": int(np.abs(xv).sum()), "M0x_zero": bool((M0 @ xv == 0).all()), "layers": [int(v) for v in xv]}
    res["ternary_all_solutions"].append({k: v for k, v in rec.items() if k != "layers"})
    assert rec["M0x_zero"]
print("ternary solutions verified:", res["ternary_all_solutions"], flush=True)

# verify candidate cover files if any
cands = sorted(OUT.glob("CANDIDATE_*.json")) + sorted(OUT.glob("direct_*.json"))
res["candidates"] = []
for f in sorted(OUT.glob("CANDIDATE_*.json")):
    d = json.load(open(f))
    v = verify_cover(d["lines"], name=f.name)
    v["source_file"] = f.name
    res["candidates"].append(v)
    print("CANDIDATE", v, flush=True)

# Construct known mask as s and check candidate certificates
s0 = known[0].astype(np.int64)
w0 = 4*s0 - 1
print("known Y0: B-fixed", bool((s0[lp] == s0).all()), "k", int(((s0 - s0[lp]) != 0).sum()) // 2,
      "Nw0", bool((N @ w0 == 0).all()), flush=True)
res["known_Y0_check"] = {"B_fixed": bool((s0[lp] == s0).all()), "k": int(((s0-s0[lp]) != 0).sum())//2}
json.dump(res, open(OUT/"verify.json", "w"), indent=1)
print("verify.json written")
