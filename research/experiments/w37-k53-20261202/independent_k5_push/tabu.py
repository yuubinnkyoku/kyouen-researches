"""Fixed-size tabu search for 5-safe sets of W(3,7).

For a fixed size n,  E(S) = sum_L | c_L - 5 |  where c_L = |S cap L| (counted through the
point->lines table INC).  Since sum_L c_L = 8n is fixed,  E = deficit + excess
= (2000 - 8n) + 2*excess, so minimising E is EXACTLY minimising the excess sum
max(0, c_L - 5); E = 2000 - 8n  <=>  S is 5-safe.

Moves: swap p in S, q not in S.  Deltas are O(1) per pair and the whole neighbourhood is
one numpy expression.
"""
import json
import sys
import time
import numpy as np

import k5core as K

TAB = np.array([5, 4, 3, 2, 1, 0, 1, 2, 3], dtype=np.int32)      # w(c) = |c-5|
DADD = np.array([-1, -1, -1, -1, -1, 1, 1, 1, 0], dtype=np.int32)  # w(c+1)-w(c)
DREM = np.array([0, 1, 1, 1, 1, 1, -1, -1, -1], dtype=np.int32)    # w(c-1)-w(c)


def build_lineof(L):
    LO = np.full((401, 400), -1, dtype=np.int32)  # last row = pad for "no line"
    for lid in range(400):
        pts = L[lid]
        LO[np.ix_(pts, pts)] = lid
    np.fill_diagonal(LO[:400, :400], -1)
    return LO


def energy(c):
    return int(TAB[c].sum())


def run(n, seed=0, iters=200000, tenure=14, init=None, verbose=True, out=None,
        patience=30000):
    rng = np.random.default_rng(seed)
    L, INC = K.load_board()
    LO = build_lineof(L)
    if init is None:
        S = list(rng.choice(400, size=n, replace=False))
    else:
        S = list(init)
        assert len(S) == n
    inS = np.zeros(400, dtype=bool)
    inS[S] = True
    c = np.bincount(INC[np.array(S)].ravel(), minlength=400).astype(np.int32)
    E = energy(c)
    target = 2000 - 8 * n
    best = E
    bestS = np.array(S)
    tabu = np.zeros(400, dtype=np.int64)
    t0 = time.time()
    it = 0
    since = 0
    while it < iters:
        it += 1
        Sp = np.flatnonzero(inS)
        Sq = np.flatnonzero(~inS)
        dadd = DADD[c]
        drem = DREM[c]
        addsum = dadd[INC[Sq]].sum(axis=1)
        remsum = drem[INC[Sp]].sum(axis=1)
        lid = LO[np.ix_(Sp, Sq)]
        corr = 2 * ((lid >= 0) & (c[np.maximum(lid, 0)] == 5))
        D = remsum[:, None] + addsum[None, :] - corr
        # tabu: p in S cannot be removed, q outside cannot be added, while tabu > it
        forbid_rem = tabu[Sp] > it
        forbid_add = tabu[Sq] > it
        allowed = ~forbid_rem[:, None] & ~forbid_add[None, :]
        asp = (D < 0) & (D + E < best)
        allowed = allowed | asp
        if not allowed.any():
            tabu[:] = 0
            allowed = np.ones_like(D, dtype=bool)
        Dm = np.where(allowed, D, 10 ** 6)
        flat = int(np.argmin(Dm))
        i, j = divmod(flat, Sq.size)
        p = int(Sp[i])
        q = int(Sq[j])
        d = int(Dm[i, j])
        # apply
        inS[p] = False
        inS[q] = True
        c[INC[p]] -= 1
        c[INC[q]] += 1
        E += d
        tabu[p] = it + tenure
        tabu[q] = it + tenure
        if E < best:
            best = E
            bestS = np.flatnonzero(inS)
            since = 0
            if verbose:
                print(f"it={it} best E={best} target={target} t={time.time()-t0:.1f}s",
                      flush=True)
            if best <= target:
                break
        else:
            since += 1
        if since > patience:
            # restart from best with perturbation (keep it a genuine SET of size n)
            inS[:] = False
            sel = [int(x) for x in bestS]
            kick = int(rng.integers(3, 7))
            for _ in range(kick):
                a = int(rng.choice(sel))
                sel.remove(a)
                b = int(rng.integers(0, 400))
                while b in sel:
                    b = int(rng.integers(0, 400))
                sel.append(b)
            assert len(set(sel)) == n, (len(set(sel)), n)
            inS[np.array(sel)] = True
            S = list(sel)
            c = np.bincount(INC[np.array(S)].ravel(), minlength=400).astype(np.int32)
            E = energy(c)
            tabu[:] = 0
            since = 0
            if verbose:
                print(f"it={it} restart from best E={best} (now {E})", flush=True)
    res = dict(n=n, seed=seed, iters=it, best_E=best, target=target,
               elapsed=time.time() - t0,
               stats=K.stats(sorted(bestS.tolist()), INC),
               points=sorted(int(x) for x in bestS))
    res["n_distinct"] = len(set(res["points"]))
    res["E_recomputed"] = int(TAB[K.counts(res["points"], INC)].sum())
    assert res["n_distinct"] == n, ("not a set of size n", res["n_distinct"], n)
    assert res["E_recomputed"] == res["stats"]["deficit"] + res["stats"]["excess"]
    if verbose:
        print(json.dumps({k: v for k, v in res.items() if k != "points"}), flush=True)
    if out:
        with open(out, "w", encoding="utf-8") as f:
            json.dump(res, f, indent=1)
        print("wrote", out, flush=True)
    return res


if __name__ == "__main__":
    n = int(sys.argv[1])
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    iters = int(sys.argv[3]) if len(sys.argv) > 3 else 200000
    init = None
    initfile = sys.argv[4] if len(sys.argv) > 4 else ""
    add = int(sys.argv[5]) if len(sys.argv) > 5 else -1
    if initfile:
        with open(initfile, "r", encoding="utf-8") as f:
            pts = json.load(f)["points"]
        rng = np.random.default_rng(seed)
        if add > 0:
            pool = [p for p in range(400) if p not in set(pts)]
            pts = list(pts) + list(rng.choice(pool, size=add, replace=False))
        elif add == 0:
            pts = list(pts)
        assert len(pts) == n, (len(pts), n)
        init = [int(x) for x in pts]
    out = f"tabu_n{n}_seed{seed}.json"
    run(n, seed, iters, init=init, out=out)
