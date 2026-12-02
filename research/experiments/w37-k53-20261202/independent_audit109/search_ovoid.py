"""Search for m-ovoids of W(3,q) (every line meets S in exactly m points).

Usage: python search_ovoid.py Q M SEED [STEPS]
Writes ovoid_q{Q}_m{M}.json with the point indices.

Min-conflicts + annealing on F = sum_L |load_L - m|.  |S| = m(q^2+1) is preserved
by swapping one selected and one unselected point.
"""
import json
import sys
import numpy as np
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from geom import build  # noqa: E402


def find(g, m, seed, steps=400000):
    A = g["A"]
    n, nL = g["n"], g["nL"]
    lines = g["lines"]
    q = g["q"]
    K = m * (q * q + 1)
    rng = np.random.default_rng(seed)
    S = np.zeros(n, dtype=bool)
    S[rng.choice(n, K, replace=False)] = True
    loads = A @ S.astype(np.int64)
    # padded point -> lines
    lop = np.full((n, q + 1), -1, dtype=np.int64)
    cnt = np.zeros(n, dtype=np.int64)
    for li, L in enumerate(lines):
        for p in L:
            lop[p, cnt[p]] = li
            cnt[p] += 1
    F = int(np.abs(loads - m).sum())
    best = F
    T0, T1 = 1.2, 0.03
    for step in range(steps):
        if F == 0:
            break
        T = T0 * (T1 / T0) ** (step / steps)
        bad = np.flatnonzero(loads != m)
        li = bad[rng.integers(len(bad))]
        L = np.array(lines[li])
        over = loads[li] > m          # over: drop p in S, add r not in S
        if over:
            cand = L[S[L]]
        else:                         # under: add p not in S, drop r in S
            cand = L[~S[L]]
        p = int(cand[rng.integers(len(cand))])
        sgn = -1 if over else 1       # loads += sgn * (A[:,p] - A[:,r])
        part = np.flatnonzero(~S) if over else np.flatnonzero(S)
        part = part[part != p]
        if len(part) == 0:
            continue
        aff = np.unique(np.concatenate([lop[p][lop[p] >= 0], lop[part].ravel()]))
        aff = aff[aff >= 0]
        base = loads[aff]
        # new loads for every candidate partner at once
        newl = base[:, None] + sgn * (A[aff, p][:, None] - A[np.ix_(aff, part)])
        delta = (np.abs(newl - m) - np.abs(base - m)[:, None]).sum(axis=0)
        j = int(rng.integers(len(part)))
        if not (delta[j] <= 0 or rng.random() < np.exp(-min(delta[j], 50.0) / max(T, 1e-9))):
            # min-conflict choice anyway (random-restart-free): take the best candidate
            j = int(np.argmin(delta))
        r = int(part[j])
        S[p] = not over
        S[r] = over
        loads = loads + sgn * (A[:, p] - A[:, r])
        F = int(np.abs(loads - m).sum())
        best = min(best, F)
    return S, F, best


if __name__ == "__main__":
    q, m, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    steps = int(sys.argv[4]) if len(sys.argv) > 4 else 400000
    g = build(q)
    S, F, best = find(g, m, seed, steps)
    out = {"q": q, "m": m, "seed": seed, "steps": steps, "final_F": F, "best_F": best,
           "size": int(S.sum()), "expected_size": m * (q * q + 1),
           "points": [int(i) for i in np.flatnonzero(S)]}
    p = HERE / f"ovoid_q{q}_m{m}.json"
    p.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(f"q={q} m={m} seed={seed} F={F} (best {best}) size={out['size']} -> {p.name}")
