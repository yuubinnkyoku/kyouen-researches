"""Lower bound: a 31-element independent set in G1 (=> K(1) >= 33), built from the
sibling experiment's 32-point partial ovoid by a right translation.

A translation is an automorphism of H, so translating any independent set J of H by
y^{-1} (y in J) gives an independent set of the same size containing the identity
v0 = (0,0).  No point of the translated set other than v0 can lie in N[v0], hence
the other |J| - 1 >= 31 points all lie in G1 = {t != 0}.
"""
from __future__ import annotations

import json

import k1vt as K

Q = 7
L = K.Local(Q)

sib = json.load(open("../independent_k1/witness.json"))
vecs = [tuple(v) for v in sib["witness_point_coordinates"]]
OUT = {"sibling_size": len(vecs)}

# independent verification of the sibling witness from coordinates only
OUT["sibling_ok"] = all(K.bf(a, b, Q) != 0 for i, a in enumerate(vecs)
                        for b in vecs[i + 1:])
OUT["sibling_vector_checks"] = {
    "nonzero": all(any(v) for v in vecs),
    "isotropic": all(K.bf(v, v, Q) == 0 for v in vecs),
    "pairs": len(vecs) * (len(vecs) - 1) // 2}
assert OUT["sibling_ok"]

# keep the points of H (p1 != 0); p0 = (1,0,0,0) is the one point with p1 == 0
Hset = {L.pts[p]: p for p in L.Hv}
J = [L.loc[p] for p in (Hset.get(v) for v in vecs) if p is not None]
OUT["points_of_H"] = len(J)
OUT["dropped_not_in_H"] = len(vecs) - len(J)

# translate by y^{-1} for the first y in J (in chart coordinates)
charts = [L.chart[j] for j in J]
y = K.to_g(charts[0])
shifted = [K.from_g(K.gmul(K.to_g(c), K.ginv(y, Q), Q)) for c in charts]
assert (0, 0, 0) in shifted, "translation did not move y to the identity"
moved = [L.chart2loc[c] for c in shifted]

# closed neighbourhood of v0 in H
v0 = L.chart2loc[(0, 0, 0)]
nv0 = {v0} | {i for i in range(L.m) if L.adj[v0] >> i & 1}
G1 = [i for i in range(L.m) if L.chart[i][0] != 0]
G1set = set(G1)
sel = [v for v in moved if v != v0]
OUT["translated_size"] = len(moved)
OUT["translated_contains_v0"] = v0 in moved
OUT["all_others_in_G1"] = all(v in G1set for v in sel)
OUT["sel_size"] = len(sel)

inst = L.induce(G1)
OUT["independent_in_G1"] = K.check_independent(inst, sel)
OUT["witness_board_points"] = sorted(L.Hv[v] for v in sel)
OUT["witness_chart"] = [L.chart[v] for v in sel]
OUT["alpha_G1_ge"] = len(sel)
OUT["K1_ge"] = 1 + 1 + len(sel)
with open("witness_g1.json", "w") as f:
    json.dump(OUT, f, indent=1)
print(json.dumps({k: v for k, v in OUT.items()
                  if k not in ("witness_board_points", "witness_chart")}, indent=1))
