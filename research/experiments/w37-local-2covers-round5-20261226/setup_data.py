"""Build compact W(3,7) line-intersection data and collect known 2-cover seeds.

Writes only under scratch/local-2covers-round5.
"""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "research", "experiments",
                               "w37-3ovoid-plane-20261205"))
import wplane

t0 = time.time()
geo = wplane.build(7)
pts = geo["pts"]
lines = [tuple(L) for L in geo["iso_lines"]]
nl = len(lines)
assert nl == 400
lsets = [set(L) for L in lines]
adj = [[j for j in range(nl) if j != i and (lsets[i] & lsets[j])] for i in range(nl)]
assert all(len(a) == 56 for a in adj)
through = geo["lines_through"]

def verify(S):
    S = sorted(set(S))
    assert len(S) == 100
    loads = [sum(1 for li in through[p] if li in set(S)) for p in range(400)]
    assert all(x == 2 for x in loads), {x: loads.count(x) for x in set(loads)}
    return S

Y0 = verify(json.load(open(os.path.join(
    ROOT, "research", "experiments", "w37-3ovoid-satcl-20261205",
    "output", "dual_q7_m2.json")))["solution"])

def read_sol(path):
    d = json.load(open(path))
    return verify(d["solution"])

seeds = {"Y0": Y0}
for name in ("q7_m2_seed1.json", "q7_m2_seed2.json"):
    path = os.path.join(ROOT, "research", "experiments",
                        "w37-3ovoid-satcl-20261205", "output", name)
    try:
        seeds[name.split(".")[0]] = read_sol(path)
    except Exception as e:
        print("seed skip", name, e)
pseudo_path = os.path.join(
    ROOT, "research", "experiments", "w37-disjoint-2cover-trivial-stabilizer-20261226",
    "output", "pseudo_involution_scan.json")
try:
    d = json.load(open(pseudo_path))
    seeds["pseudo_min9"] = verify(d["min_witness_lines"])
except Exception as e:
    print("pseudo skip", e)

with open(os.path.join(HERE, "instance.txt"), "w") as f:
    f.write("400 400\n")
    for i in range(400):
        f.write(" ".join(map(str, lines[i])) + "\n")
    for i in range(400):
        f.write(" ".join(map(str, adj[i])) + "\n")
    for p in range(400):
        f.write(" ".join(map(str, through[p])) + "\n")
with open(os.path.join(HERE, "seeds.json"), "w") as f:
    json.dump({"Y0": Y0, **{k: v for k, v in seeds.items() if k != "Y0"}}, f, indent=1)
print("built", nl, "lines; adjacency degrees", set(len(a) for a in adj),
      "seeds", list(seeds), "elapsed", round(time.time() - t0, 2))
for name, S in seeds.items():
    so = set(S)
    print(name, "overlapY0", len(so & set(Y0)),
          "intersecting_pairs", sum(len(lsets[a] & lsets[b]) > 0
                                    for ii, a in enumerate(S) for b in S[ii + 1:]))
