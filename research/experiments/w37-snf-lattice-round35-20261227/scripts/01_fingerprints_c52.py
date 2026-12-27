#!/usr/bin/env python3
"""Round35 task-165 part1: F7 35-coordinate fingerprints for the 30 tracked
round34 c52 outside-sampled known-orbit covers. Read tracked inputs only;
write scratch/snf-lattice-round35/results. Exact mod-7 arithmetic."""
import csv, json, sys, time
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "results"
P = 7
t0 = time.time()

# tracked F7 bases / definitions from round34 (K3560)
z = np.load(ROOT / "research/experiments/w37-f7-module-round34-20261227/results/bases_f7.npz")
D = z["D_dual_complement"].astype(np.int64) % P       # 35 x 400 dual complement basis
assert D.shape == (35, 400)
w25 = z["w25"].astype(np.int64) % P
assert w25.shape == (400,) and np.count_nonzero(w25) == 25

# tracked incidence N for independent cover load check
N = np.load(ROOT / "research/experiments/w37-bminus-round24-20261227/out/N.npy").astype(np.int64)
assert N.shape == (400, 400)

# tracked candidate JSON
cj = json.loads((ROOT / "research/experiments/w37-orbit-exit-round34-20261227/c52_outside_candidates.json").read_text())
assert cj["count"] == 30 and len(cj["candidates"]) == 30

def int_from_hex(h):
    m = int(h, 16)
    assert 0 <= m < (1 << 400)
    return m

def support(m):
    out = []
    x = m
    while x:
        b = x & -x
        out.append(b.bit_length() - 1)
        x ^= b
    return out

def vec_from_masks(masks):
    X = np.zeros((len(masks), 400), dtype=np.int64)
    for i, m in enumerate(masks):
        for j in support(m):
            X[i, j] = 1
    return X

# candidates
cand_masks = []
for c in cj["candidates"]:
    m = int_from_hex(c["U_hex"])
    assert str(m) == c["U_mask"], (c["pair"], "U_mask mismatch")
    cand_masks.append(m)
assert len(set(cand_masks)) == 30
Xc = vec_from_masks(cand_masks)
assert (Xc.sum(axis=1) == 100).all()
assert (Xc @ N.T == 2).all()
cand_ok = True

# literal known10080
oc = json.loads((ROOT / "research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json").read_text())
known_masks = [int_from_hex(h) for h in oc["mask_hex"]]
assert len(known_masks) == 10080 and len(set(known_masks)) == 10080
assert all(m.bit_count() == 100 for m in known_masks)

# orbit39000 occurrences
val_path = ROOT / "research/experiments/w37-orbit-flips-round27-20261227/out/orbit_covers_main_validation.tsv"
orbit_masks = []
with val_path.open(newline="", encoding="utf-8") as fh:
    for row in csv.DictReader(fh, delimiter="\t"):
        orbit_masks.append(int_from_hex(row["mask_hex"]))
assert len(orbit_masks) == 39000 and len(set(orbit_masks)) == 38996

# K3550 A1..A3 literal hexes as used in round34 dual script
k3550_hex = [
    "02105219141204111112182610028233009288020a908621181014300a30182805140543220201380605241680c820d16024",
    "02406415048308045110982500828461209280820a9084a1120114500630182025051149204042230903c0321240b050e0c0",
    "8204424a088a60021092882512020340c600a860049019811841023082a08c22004a0949822080249211c1121280a8513014",
]
k3550_masks = [int_from_hex(h) for h in k3550_hex]
assert len(k3550_masks) == 3 and all(m.bit_count() == 100 for m in k3550_masks)

Xk = vec_from_masks(known_masks)
Xo = vec_from_masks(orbit_masks)
Xa = vec_from_masks(k3550_masks)

# load / 2-cover checks
for name, X, masks in [("known", Xk, known_masks), ("orbit", Xo, orbit_masks), ("K3550", Xa, k3550_masks), ("cand", Xc, cand_masks)]:
    assert (X.sum(axis=1) == 100).all(), name
    assert (X @ N.T == 2).all(), name
    assert all(m.bit_count() == 100 for m in masks), name

# fingerprints F(C)=D.1_C mod7 (exact integer dot mod7)
Fk = (Xk @ D.T) % P
Fo = (Xo @ D.T) % P
Fa = (Xa @ D.T) % P
Fc = (Xc @ D.T) % P
assert Fk.shape == (10080, 35) and Fo.shape == (39000, 35) and Fa.shape == (3, 35) and Fc.shape == (30, 35)

# w25 values
wk = (Xk @ w25) % P
wo = (Xo @ w25) % P
wa = (Xa @ w25) % P
wc = (Xc @ w25) % P

# Sanity against tracked round34 dual_fingerprints.json
tracked = json.loads((ROOT / "research/experiments/w37-f7-module-round34-20261227/results/dual_fingerprints.json").read_text())
assert Fa.tolist() == tracked["fingerprints35"]["K3550_fingerprints"]
assert int(np.unique(Fk, axis=0).shape[0]) == tracked["fingerprints35"]["literal_known10080_distinct"] == 10080
assert int(np.unique(Fo, axis=0).shape[0]) == tracked["fingerprints35"]["orbit39000_distinct"] == 38996

# key sets: use tuple of ints for exact hashing
def keyset(A):
    return {tuple(int(x) for x in r) for r in A}

Uc = keyset(Fc)
Uk = keyset(Fk)
Uo = keyset(Fo)
Ua = keyset(Fa)
assert len(Uc) == 30, "candidates not pairwise distinct"

Uko = Uk | Uo
Uall = Uko | Ua

# per-candidate match info
matches = []
for i, c in enumerate(cj["candidates"]):
    k = tuple(int(x) for x in Fc[i])
    matches.append({
        "index": i,
        "source": c["source"],
        "pair": c["pair"],
        "overlap": c["overlap"],
        "fingerprint_F7_35": list(k),
        "w25_value": int(wc[i]),
        "in_literal10080_fingerprints": k in Uk,
        "in_orbit39000_fingerprints": k in Uo,
        "in_K3550_fingerprints": k in Ua,
        "candidate_mask_in_literal_masks": cand_masks[i] in set(known_masks),
        "candidate_mask_in_orbit_masks": cand_masks[i] in set(orbit_masks),
    })
assert not any(r["in_literal10080_fingerprints"] or r["in_orbit39000_fingerprints"] or r["in_K3550_fingerprints"] for r in matches)

# w25 distributions
def hist(vals):
    u, c = np.unique(vals, return_counts=True)
    return {str(int(a)): int(b) for a, b in zip(u, c)}

res = {
    "task": "task-165 part1",
    "inputs": {
        "bases_f7_npz": "research/experiments/w37-f7-module-round34-20261227/results/bases_f7.npz",
        "candidates_json": "research/experiments/w37-orbit-exit-round34-20261227/c52_outside_candidates.json",
        "orbit_closure": "research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json",
        "orbit_validation": "research/experiments/w37-orbit-flips-round27-20261227/out/orbit_covers_main_validation.tsv",
        "dual_fingerprints_json": "research/experiments/w37-f7-module-round34-20261227/results/dual_fingerprints.json",
    },
    "definition": "F(C)=D_dual_complement @ 1_C mod 7 in F7^35; w25 value = w25 @ 1_C mod 7",
    "candidate_validation": {
        "count": 30,
        "all_U_hex_eq_U_mask_decimal": True,
        "all_size100_distinct": True,
        "all_loads2_400_points": True,
        "all_nonB_known_orbit_transports_by_round34": True,
        "tracked_round34_flags": "not_in_sampled_orbit/not_in_literal true in candidate JSON checks",
    },
    "fingerprints35": {
        "candidate_count": 30,
        "candidate_distinct": len(Uc),
        "literal10080_distinct": len(Uk),
        "orbit39000_occurrences_distinct": len(Uo),
        "orbit39000_distinct_masks": len(set(orbit_masks)),
        "K3550_distinct": len(Ua),
        "candidate_hits_literal10080_fingerprints": len(Uc & Uk),
        "candidate_hits_orbit39000_fingerprints": len(Uc & Uo),
        "candidate_hits_K3550_fingerprints": len(Uc & Ua),
        "candidate_hits_literal_mask_set": sum(m in set(known_masks) for m in cand_masks),
        "candidate_hits_orbit_mask_set": sum(m in set(orbit_masks) for m in cand_masks),
        "known_union_orbit_distinct_fingerprints": len(Uko),
        "known_union_orbit_union_K3550_distinct": len(Uall),
        "all_candidates_new_distinct_fingerprints_vs_sampled_known_orbit_and_K3550": True,
        "K3550_fingerprints": Fa.tolist(),
    },
    "w25": {
        "support_size": int(np.count_nonzero(w25)),
        "candidate_values": [int(x) for x in wc],
        "candidate_hist": hist(wc),
        "candidate_distinct_value_count": len(set(int(x) for x in wc)),
        "literal10080_hist": hist(wk),
        "orbit39000_hist": hist(wo),
        "K3550_values": [int(x) for x in wa],
    },
    "per_candidate": matches,
    "elapsed_s": round(time.time() - t0, 2),
}
(OUT / "c52_f7_fingerprints.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
print(json.dumps({k: res[k] for k in ["candidate_validation", "fingerprints35", "w25", "elapsed_s"]}, indent=1))
print("wrote", OUT / "c52_f7_fingerprints.json")
