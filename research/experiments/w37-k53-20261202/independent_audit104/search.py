"""Min-conflicts / tabu swap search for m-ovoids of W(3,q)  (fresh code, audit104).

State: S (0/1 vector, |S| = m(q^2+1) fixed), cnt[L] = |S cap L| for the isotropic (GQ) lines.
Cost: sum_L (cnt[L]-m)^2  (zero <=> m-ovoid).
Move: swap a in S with b not in S.
delta(a->b) = plus[b] - minus[a] - 4*cnt[shared line ab]      (exact, O(1))
plus[p]  = sum_{L ni p} (2 cnt[L] + 1),   minus[p] = sum_{L ni p} (2 cnt[L] - 1)
"""
from __future__ import annotations
import numpy as np


def _init(b, S, m):
    n, nl = b.np, b.nl_iso
    cnt = np.zeros(nl + 1, np.int64)          # slot -1 stays 0
    for p in np.where(S)[0]:
        cnt[b._inc[p]] += 1
    plus = np.zeros(n, np.int64)
    minus = np.zeros(n, np.int64)
    for p in range(n):
        if len(b._inc[p]):
            plus[p] = (2 * cnt[b._inc[p]] + 1).sum()
            minus[p] = (2 * cnt[b._inc[p]] - 1).sum()
    cost = int(((cnt[:nl] - m) ** 2).sum())
    return cnt, plus, minus, cost


def _move(b, S, cnt, plus, minus, a, bb, m):
    la, lb = b._inc[a], b._inc[bb]
    shared = b.iso_line_of[a][bb]
    S[a] = False
    S[bb] = True
    cnt[la] -= 1
    if shared >= 0:
        cnt[shared] += 1
    cnt[lb] += 1
    if shared >= 0:
        cnt[shared] -= 1
    # update plus/minus on touched points
    for L in la:
        if L == shared:
            continue
        for p in b._linelist[L]:
            plus[p] -= 2
            minus[p] -= 2
    for L in lb:
        if L == shared:
            continue
        for p in b._linelist[L]:
            plus[p] += 2
            minus[p] += 2


def prepare(b):
    if not hasattr(b, "_inc"):
        b._inc = [np.array(t, dtype=np.int64) for t in b.inc]
        b._linelist = [list(L) for L in b.iso_lines]
        b._CL = np.array(b.iso_line_of, dtype=np.int64)
    return b


def find_movoid(b, m, rng, restarts=80, sweeps=4000, verbose=False):
    prepare(b)
    n, nl, q = b.np, b.nl_iso, b.q
    size = m * (q * q + 1)
    best = 1 << 30
    for attempt in range(restarts):
        S = np.zeros(n, bool)
        S[rng.choice(n, size, replace=False)] = True
        cnt, plus, minus, cost = _init(b, S, m)
        for step in range(sweeps):
            if cost == 0:
                return sorted(int(x) for x in np.where(S)[0])
            A = np.where(S)[0]
            B = np.where(~S)[0]
            D = plus[B][None, :] - minus[A][:, None] - 4 * cnt[b._CL[np.ix_(A, B)]]
            flat = int(np.argmin(D))
            if D.flat[flat] >= 0:
                for _ in range(4):                      # random kick
                    a = int(rng.choice(np.where(S)[0]))
                    bb = int(rng.choice(np.where(~S)[0]))
                    _move(b, S, cnt, plus, minus, a, bb, m)
                cost = int(((cnt[:nl] - m) ** 2).sum())
                continue
            i, j = divmod(flat, len(B))
            a, bb = int(A[i]), int(B[j])
            _move(b, S, cnt, plus, minus, a, bb, m)
            cost += int(D[i, j])
        best = min(best, cost)
        if verbose:
            print("   restart", attempt, "cost", cost, "best", best, flush=True)
    return None


def find_many(b, m, k, rng, restarts=80, sweeps=4000, verbose=False):
    out, seen, tries = [], set(), 0
    while len(out) < k and tries < 60 * k + 300:
        tries += 1
        S = find_movoid(b, m, rng, restarts=restarts, sweeps=sweeps, verbose=verbose)
        if S is None:
            continue
        key = tuple(S)
        if key in seen:
            continue
        seen.add(key)
        out.append(S)
    return out
