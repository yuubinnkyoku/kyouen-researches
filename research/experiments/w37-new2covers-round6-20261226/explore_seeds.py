"""Analyze seed energies from catalog halves and known covers; write seed lists."""
import json, os, sys, random, time
import numpy as np
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SCR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "research", "experiments", "w37-3ovoid-plane-20261205"))
import wplane

geo = wplane.build(7)
lines = [tuple(L) for L in geo["iso_lines"]]
through = geo["lines_through"]
cat = json.load(open(os.path.join(SCR, "catalog.json")))
Y0 = cat["Y0"]


def energy(S):
    loads = [0] * 400
    for li in S:
        for p in lines[li]:
            loads[p] += 1
    I = sum(l * (l - 1) // 2 for l in loads)
    E = sum((l - 2) ** 2 for l in loads)
    return I, E, {k: loads.count(k) for k in sorted(set(loads))}


print("Y0:", energy(Y0))
for name in ("p5", "p3_00", "p3_01", "B_pseudo", "C_outer"):
    A = cat[name]
    ov = [len(set(S) & set(Y0)) for S in A[:200]]
    print(name, len(A), "overlapY0 first200 min/max", min(ov), max(ov))
    # check decompositions of first few m4 covers by scanning?
print("round5:")
for name, S in cat["round5"].items():
    I, E, prof = energy(S)
    print(name, "I", I, "E", E, prof, "ovY0", len(set(S) & set(Y0)))

rng = random.Random(20261226)
# random halves of p5 / others
for name in ("p5", "p3_00", "p3_01", "B_pseudo", "C_outer"):
    A = cat[name]
    Ivals = []
    for i in range(50):
        S = rng.sample(A[rng.randrange(len(A))], 100)
        I, E, _ = energy(S)
        Ivals.append(I)
    print(name, "random-half I: min", min(Ivals), "mean", round(sum(Ivals) / len(Ivals), 1), "max", max(Ivals), "sorted lowest", sorted(Ivals)[:5])

# write a batch of seed halves: 64 from p5, 16 each from others, with best-of-K halves
os.makedirs(os.path.join(SCR, "seeds"), exist_ok=True)
meta = []
idx = 0
for name, n in (("p5", 96), ("p3_00", 16), ("p3_01", 16), ("B_pseudo", 8), ("C_outer", 8)):
    A = cat[name]
    for j in range(n):
        C = A[rng.randrange(len(A))]
        # try 8 random halves, keep lowest I
        best = None
        for t in range(8):
            S = rng.sample(C, 100)
            I, E, _ = energy(S)
            if best is None or I < best[0]:
                best = (I, sorted(S))
        I = best[0]
        S = best[1]
        # complementary half also seed
        T = sorted(set(C) - set(S))
        for tag, SS in (("a", S), ("b", T)):
            fn = os.path.join(SCR, "seeds", f"half_{idx:04d}_{name}_{tag}.txt")
            with open(fn, "w") as f:
                f.write("# source=%s I=%d overlapY0=%d\n" % (name, I, len(set(SS) & set(Y0))))
                f.write("\n".join(map(str, SS)) + "\n")
            meta.append({"idx": idx, "source": name, "tag": tag, "I": I, "ovY0": len(set(SS) & set(Y0)), "file": os.path.relpath(fn, SCR), "lines": SS})
            idx += 1
json.dump(meta, open(os.path.join(SCR, "seed_halves_meta.json"), "w"))
print("wrote", len(meta), "half seeds; best I by source:")
from collections import defaultdict
by = defaultdict(list)
for m in meta:
    if m["tag"] == "a": by[m["source"]].append(m["I"])
for k, v in by.items():
    print(" ", k, min(v), round(sum(v) / len(v), 1), max(v))

# write raw known lists
for name in ("Y0",):
    with open(os.path.join(SCR, "seed_%s.txt" % name), "w") as f:
        f.write("\n".join(map(str, sorted(Y0))) + "\n")
for name, S in cat["round5"].items():
    with open(os.path.join(SCR, "seeds", name + ".txt"), "w") as f:
        f.write("\n".join(map(str, sorted(S))) + "\n")
# near-disjoint I408 residual
nd = json.load(open(os.path.join(ROOT, "research/experiments/w37-local-2covers-round5-20261226/near_disjoint_I408.json")))
print("near_disjoint I408 lines", len(nd["lines"]), "I", energy(nd["lines"])[0])
with open(os.path.join(SCR, "seed_near408.txt"), "w") as f:
    f.write("# near-disjoint residual I=408 from round5\n" + "\n".join(map(str, nd["lines"])) + "\n")
