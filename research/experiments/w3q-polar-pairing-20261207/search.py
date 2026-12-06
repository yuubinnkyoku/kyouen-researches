"""Find m-ovoids of W(3,q) by local search, and count small cases exhaustively.

Local search: simulated annealing on the defect  sum_L (|S cap L| - m)^2  over the
W-lines L, with |S| = m(q^2+1) held fixed by swaps.  A witness is only accepted when
the defect is exactly 0, so a success is an explicit verified object; a failure is
recorded as "no witness found" and never as evidence of non-existence.
"""

import random

import pg


def point_lines(G):
    """For every point, the list of isotropic (W-) line indices through it."""
    pl = [[] for _ in G.pts]
    for li in G.iso:
        for i in G.lines[li]:
            pl[i].append(li)
    assert all(len(x) == G.q + 1 for x in pl), "q+1 lines through every point"
    return pl


def anneal(G, m, seed=0, steps=200000, restarts=8):
    """Return a bitmask of an m-ovoid, or None."""
    rnd = random.Random(seed)
    n = len(G.pts)
    target = m * (G.q * G.q + 1)
    pl = point_lines(G)          # absolute line indices
    exp = 2.718281828459045
    for attempt in range(restarts):
        S = 0
        for i in rnd.sample(range(n), target):
            S |= 1 << i
        cnt = {li: bin(S & G.masks[li]).count("1") for li in G.iso}
        defect = sum((c - m) ** 2 for c in cnt.values())
        if defect == 0:
            return S
        mem = [i for i in range(n) if S >> i & 1]
        out = [i for i in range(n) if not (S >> i & 1)]
        mpos = {v: k for k, v in enumerate(mem)}
        opos = {v: k for k, v in enumerate(out)}
        for step in range(steps):
            if defect == 0:
                return S
            s = mem[rnd.randrange(len(mem))]
            t = out[rnd.randrange(len(out))]
            aff = sorted(set(pl[s]) | set(pl[t]))
            delta = 0
            for li in aff:
                c = cnt[li]
                nc = c - (1 if s in G.lines[li] else 0) + (1 if t in G.lines[li] else 0)
                delta += (nc - m) ** 2 - (c - m) ** 2
            temp = 2.0 * (1.0 - step / steps) + 0.02
            if delta <= 0 or rnd.random() < pow(exp, -delta / temp):
                for li in aff:
                    if s in G.lines[li]:
                        cnt[li] -= 1
                    if t in G.lines[li]:
                        cnt[li] += 1
                S ^= 1 << s
                S ^= 1 << t
                defect += delta
                # swap-remove bookkeeping
                mpos[t] = mpos.pop(s)
                mem[mpos[t]] = t
                opos[s] = opos.pop(t)
                out[opos[s]] = s
    return None


def enumerate_movoids(G, m, cap=None):
    """Exhaustive depth-first enumeration of m-ovoids (bitmasks). Yields masks."""
    q = G.q
    n = len(G.pts)
    target = m * (q * q + 1)
    lines = [sorted(G.lines[li]) for li in G.iso]
    # incidence: point -> lines, and for each line the points in order
    pl = point_lines(G)
    # state: per-line how many chosen, and per-point status (0 undecided, 1 in, -1 out)
    status = [0] * n
    cnt = [0] * len(G.iso)
    line_idx = {li: k for k, li in enumerate(G.iso)}
    pl_k = [[line_idx[li] for li in pl[i]] for i in range(n)]
    out = []

    def rec(pos, chosen):
        if cap is not None and len(out) >= cap:
            return
        if chosen == target:
            if all(c == m for c in cnt):
                mask = 0
                for i in range(n):
                    if status[i] == 1:
                        mask |= 1 << i
                out.append(mask)
            return
        if pos == n:
            return
        # bound: points left must cover the remaining quota
        if chosen + (n - pos) < target:
            return
        # feasible pruning: every line must be completable
        for k, L in enumerate(lines):
            have = cnt[k]
            free = sum(1 for i in L if status[i] == 0)
            if have > m or have + free < m:
                return
        # branch on this point
        for take in (1, 0):
            if take and chosen >= target:
                continue
            status[pos] = take
            for k in pl_k[pos]:
                cnt[k] += take
            ok = True
            for k in pl_k[pos]:
                if cnt[k] > m or cnt[k] + sum(1 for i in lines[k] if status[i] == 0) < m:
                    ok = False
                    break
            if ok:
                rec(pos + 1, chosen + take)
            for k in pl_k[pos]:
                cnt[k] -= take
            status[pos] = 0
        return

    rec(0, 0)
    return out
