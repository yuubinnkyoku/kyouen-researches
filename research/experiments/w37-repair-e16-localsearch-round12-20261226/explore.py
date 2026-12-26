"""Exploratory landscape stats and greedy descent (numpy) from E16 near-halves."""
from __future__ import annotations
import json, sys
from collections import Counter
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
lines = [list(map(int, L.split())) for L in (HERE / "geom.txt").read_text().splitlines() if L.strip()]
A = np.zeros((400, 400), dtype=np.int8)  # A[p,l]=1 if p in l
for l, L in enumerate(lines):
    A[L, l] = 1
# adjacency between lines (share a point)
Adj = (A.T @ A > 0).astype(np.int8)
np.fill_diagonal(Adj, 0)
assert Adj.sum(1).min() == Adj.sum(1).max() == 56

cands = json.loads((HERE / "candidates_E16.json").read_text())

def state(H):
    S = np.zeros(400, dtype=bool); S[H] = True
    return S

def energy(loads):
    return int(((loads - 2) ** 2).sum())

def deltas(loads, S):
    r = 40 - 2 * (loads @ A[:, S])      # remove contribution for a in S
    c = 2 * (loads @ A[:, ~S]) - 24     # add contribution for b not in S
    I = Adj[np.ix_(S, ~S)]
    return r[:, None] + c[None, :] - 2 * I

def greedy(H, rng=None):
    S = np.zeros(400, dtype=bool); S[H] = True
    loads = A[:, S].sum(1).astype(np.int32)
    E = energy(loads)
    path = [E]
    while True:
        D = deltas(loads, S)
        m = D.min()
        if m >= 0:
            break
        if m < -2:  # unique/strongly improving: steepest
            idx = np.argwhere(D == m)
            ia, ib = idx[rng.randrange(len(idx))] if rng is not None else idx[0]
        else:
            # among improving moves (delta<=-2), take steepest; D even always
            idx = np.argwhere(D == m)
            ia, ib = idx[0]
        a = np.flatnonzero(S)[ia]; b = np.flatnonzero(~S)[ib]
        loads -= A[:, a]; loads += A[:, b]
        S[a] = False; S[b] = True
        E = energy(loads)
        path.append(E)
    return E, path, np.flatnonzero(S)

print("candidate landscape overview (greedy steepest descent):")
for rec in cands[:]:
    E, path, Sbest = greedy(rec["H"])
    D = deltas(loads := A[:, state(rec["H"])].sum(1).astype(np.int32), state(rec["H"]))
    # histogram of move deltas at H0
    vals, cnt = np.unique(D, return_counts=True)
    rec["greedy_E"] = E
    rec["greedy_steps"] = len(path) - 1
    rec["greedy_path"] = path
    rec["dP0"] = {int(v): int(c) for v, c in zip(vals, cnt)}
    rec["best_dP0"] = int(vals[0]); rec["best_dP0_n"] = int(cnt[0])
for which in ("r9", "gen2"):
    sub = [r for r in cands if r["which"] == which]
    print(which, "n", len(sub), "greedy final E:", dict(sorted(Counter(r["greedy_E"] for r in sub).items())))
    print("  steps hist (top):", dict(sorted(Counter(r["greedy_steps"] for r in sub).items())))
    print("  best dP0 values:", dict(sorted(Counter(r["best_dP0"] for r in sub).items())))
for r in cands:
    if r["which"] == "gen2" and r["status"].startswith("NEW_ONLY"):
        print(f"  {r['cid']:12s} cls{r['class_id']:>4} P0best={r['best_dP0']:>3}(n={r['best_dP0_n']:>2}) greedy E={r['greedy_E']:>3} steps={r['greedy_steps']:>3} path tail={r['greedy_path'][-5:]}")
(HERE / "landscape_explore.json").write_text(json.dumps(cands, indent=0) + "\n")
