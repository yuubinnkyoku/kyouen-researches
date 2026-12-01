"""Step 2b: stronger lower bound by ARW-style iterated local search (Andrade,
Resende, Werneck) for the maximum independent set of H, seeded with the greedy
witness.  Each iteration removes one or two elements of the current independent
set S and then greedily adds every vertex with no neighbour in S.

All results are verified on the 400-point board: {p0} + S must have no two
collinear points.
"""
from __future__ import annotations

import json
import random
import time

import w37 as W

OUT = __file__.rsplit("\\", 1)[0]
Q = 7
BUDGET = 240.0

pts, idx, LINES, adj, info = W.build(Q)
W.check_srg(info, Q)
p0 = idx[(1, 0, 0, 0)]
non, perp, hadj, edges = W.local_graph(adj, 400, p0)
nv = len(non)
nbrs = [[u for u in range(nv) if hadj[u] >> v & 1] for v in range(nv)]

prev = json.load(open(OUT + "\\witness.json", encoding="utf-8"))
seed = [non.index(v) for v in prev["witness_point_indices"] if v != p0]
assert len(seed) == prev["witness_size"] - 1
print(f"[arw] seed size {len(seed)}", flush=True)

rng = random.Random(20261202)


class State:
    def __init__(self, S):
        self.S = set(S)
        self.cnt = [0] * nv  # neighbours inside S
        for v in self.S:
            for u in nbrs[v]:
                self.cnt[u] += 1

    def add(self, v):
        self.S.add(v)
        for u in nbrs[v]:
            self.cnt[u] += 1

    def remove(self, v):
        self.S.discard(v)
        for u in nbrs[v]:
            self.cnt[u] -= 1

    def fill(self):
        added = 0
        free = [v for v in range(nv) if self.cnt[v] == 0 and v not in self.S]
        rng.shuffle(free)
        for v in free:
            if self.cnt[v] == 0 and v not in self.S:
                self.add(v)
                added += 1
        return added


best = list(seed)
st = State(best)
st.fill()
if len(st.S) > len(best):
    best = sorted(st.S)
print(f"[arw] after filling: {len(best)}", flush=True)

t0 = time.time()
iters = 0
while time.time() - t0 < BUDGET:
    iters += 1
    S = list(st.S)
    # perturbation: remove 1 or 2 elements
    k = 2 if rng.random() < 0.35 else 1
    if len(S) <= k:
        continue
    removed = rng.sample(S, k)
    for v in removed:
        st.remove(v)
    st.fill()
    if len(st.S) > len(best):
        best = sorted(st.S)
        print(f"[arw] {len(best)} at iter {iters} ({time.time()-t0:.0f}s)", flush=True)

witness = [p0] + [non[v] for v in best]
ok, bad = True, None
for i in range(len(witness)):
    for j in range(i + 1, len(witness)):
        if adj[witness[i]] >> witness[j] & 1:
            ok, bad = False, (witness[i], witness[j])
assert ok, bad
print(f"[arw] best independent set in H = {len(best)}; verified on board -> "
      f"K(1) >= {1+len(best)}", flush=True)

res = {
    "H_independent_size": len(best),
    "K1_lower_bound": 1 + len(best),
    "iterations": iters,
    "seconds": round(time.time() - t0, 1),
    "witness_point_indices": sorted(witness),
    "witness_coordinates": [list(pts[i]) for i in sorted(witness)],
    "verified_on_full_board": True,
}
with open(OUT + "\\witness_arw.json", "w", encoding="utf-8") as f:
    json.dump(res, f, indent=1, sort_keys=True)
print("[done]", json.dumps({k: res[k] for k in ("H_independent_size", "K1_lower_bound", "iterations")}), flush=True)
