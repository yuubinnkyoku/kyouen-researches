"""Seeded local search around the known verified 55-set (sibling witness).

(1) Structural datum: for the known blocking set C55, count the private lines of
    each point (lines whose only C-point it is).  Removing x leaves exactly
    priv(x) uncovered lines, so a 54-set "one point away" exists iff min priv = 0.
(2) Randomised hill-climb with 1-swaps from C55 minus its least private point,
    minimising the number of uncovered lines (fast, exact move values).
"""
import json
import os
import time

import numpy as np

import board as B

HERE = os.path.dirname(os.path.abspath(__file__))
SIB = os.path.join(HERE, "..", "..", "w37-small-blocking-20261202")


def main(seconds=90.0, seed=5):
    rng = np.random.default_rng(seed)
    pts, lines = B.load(os.path.join(HERE, "board_w37.json"))
    n, m = len(pts), len(lines)
    Inc = np.zeros((m, n), dtype=np.float32)
    for i, L in enumerate(lines):
        for p in L:
            Inc[i, p] = 1.0

    sib = json.load(open(os.path.join(SIB, "w37.json")))
    pidx = {p: i for i, p in enumerate(pts)}
    smap = [pidx[B.canon(p)] for p in [tuple(q) for q in sib["points"]]]
    wit = json.load(open(os.path.join(SIB, "witness_k55_ilp_twopencil.json")))
    C55 = [smap[i] for i in wit["points"]]
    cnt = Inc[:, C55].sum(axis=1)
    out = {"known_set_size": len(C55), "covers_all": bool((cnt == 0).sum() == 0)}
    priv = {p: int(((cnt == 1) & (Inc[:, p] > 0)).sum()) for p in C55}
    out["private_lines"] = {"min": min(priv.values()), "max": max(priv.values()),
                            "histogram": {str(v): sum(1 for q in priv.values() if q == v)
                                          for v in sorted(set(priv.values()))}}
    out["min_priv_point"] = int(min(priv, key=priv.get))

    # (2) hill climb on k = 54 seeded at C55 minus the least private point
    k = 54
    best_seen = None
    t0 = time.time()
    trials = 0
    while time.time() - t0 < seconds:
        trials += 1
        drop = int(min(priv, key=priv.get)) if trials == 1 else int(rng.choice(C55))
        C = [p for p in C55 if p != drop][:k]
        cnt = Inc[:, C].sum(axis=1)
        cur = int((cnt == 0).sum())
        stall = 0
        while time.time() - t0 < seconds and cur > 0 and stall < 400:
            stall += 1
            g = Inc @ (cnt == 0).astype(np.float32)
            l = Inc @ (cnt == 1).astype(np.float32)
            Carr = np.array(C)
            mask = np.ones(n, dtype=bool)
            mask[Carr] = False
            cand = np.nonzero(mask)[0]
            delta = g[cand][None, :] - l[Carr][:, None]
            # collinear pairs whose line is covered exactly once: keep it covered
            for li in np.nonzero(cnt == 1)[0]:
                mem = [p for p in lines[li] if not mask[p]]
                y = mem[0]
                iy = int(np.nonzero(Carr == y)[0][0])
                for x in lines[li]:
                    if not mask[x] and x != y:
                        continue
                    if mask[x]:
                        jx = int(np.searchsorted(cand, x))
                        if jx < len(cand) and cand[jx] == x:
                            delta[iy, jx] += 1.0
            flat = int(np.argmax(delta))
            if delta.flat[flat] <= 0 and rng.random() < 0.5:
                flat = int(rng.integers(delta.size))
            iy, jx = divmod(flat, len(cand))
            C[iy] = int(cand[jx])
            cnt = Inc[:, C].sum(axis=1)
            cur = int((cnt == 0).sum())
        if best_seen is None or cur < best_seen[0]:
            best_seen = (cur, sorted(C))
            if cur == 0:
                break
    out["k"] = k
    out["trials"] = trials
    out["seconds"] = seconds
    out["best_uncovered"] = best_seen[0]
    out["found_k54"] = best_seen[0] == 0
    out["best_set"] = best_seen[1]
    if best_seen[0] == 0:
        S = set(best_seen[1])
        out["verified_blocks"] = all(len(S & set(L)) >= 1 for L in lines)
        out["max_line_free"] = n - len(S)
    with open(os.path.join(HERE, "seeded_ls.json"), "w") as f:
        json.dump({kk: vv for kk, vv in out.items() if kk != "best_set"}, f, indent=1)
    print(json.dumps({kk: vv for kk, vv in out.items() if kk != "best_set"}))


if __name__ == "__main__":
    main(seconds=float(os.environ.get("SECS", "90")))
