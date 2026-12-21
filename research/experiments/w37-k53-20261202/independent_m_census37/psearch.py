"""Point-swap tabu search for m-ovoids of W(3,7).

W(3,7) has no spread (a spread of W(3,q) is dual to an ovoid of Q(4,q), and
Q(4,q) has no ovoid for q odd), so the usual `spread CSP` decomposition does
not exist here.  We therefore work directly on the point set: keep |S| = 50m
fixed and swap one point of S against one point outside S, minimising

    E = sum over all 400 lines of (|S cap L| - m)^2 .

A move touches at most 8+8 lines, so a candidate move costs ~16 table lookups.
"""
from __future__ import annotations

import random
import time

import mlib


def point_search(m, lines, pl, points, deadline, seed, seeds=(), n_max=10 ** 6,
                 sample=26, log=None):
    rng = random.Random(seed)
    n = 400
    target = 50 * m
    ADD = [1 + 2 * (c - m) for c in range(9)]
    REM = [1 - 2 * (c - m) for c in range(9)]
    bform = mlib.bform

    c = [0] * n
    inS = [False] * n
    viol = set()
    vlist = []
    vpos = {}

    def vadd(L):
        if L not in viol:
            viol.add(L)
            vpos[L] = len(vlist)
            vlist.append(L)

    def vrem(L):
        if L in viol:
            i = vpos.pop(L)
            last = vlist.pop()
            if i < len(vlist):
                vlist[i] = last
                vpos[last] = i
            viol.discard(L)

    def rebuild():
        viol.clear()
        vlist.clear()
        vpos.clear()
        for L in range(n):
            if c[L] != m:
                vadd(L)

    E = 0

    def setS_bitmask(S):
        nonlocal E
        for p in range(n):
            inS[p] = bool((S >> p) & 1)
        for L in range(n):
            c[L] = 0
        for p in range(n):
            if inS[p]:
                for L in pl[p]:
                    c[L] += 1
        E = 0
        for L in range(n):
            E += (c[L] - m) ** 2
        rebuild()

    def setS_random():
        nonlocal E
        for p in range(n):
            inS[p] = False
        for p in rng.sample(range(n), target):
            inS[p] = True
        for L in range(n):
            c[L] = 0
        for p in range(n):
            if inS[p]:
                for L in pl[p]:
                    c[L] += 1
        E = 0
        for L in range(n):
            E += (c[L] - m) ** 2
        rebuild()

    def swap(p, q):
        """p in S, q outside S: remove p, add q.  Keeps E and `viol` in sync."""
        nonlocal E
        lp = pl[p]
        lq = pl[q]
        delta = 0
        for L in lp:
            cc = c[L]
            delta += (cc - 1 - m) ** 2 - (cc - m) ** 2
        for L in lq:
            if L not in lp:
                cc = c[L]
                delta += (cc + 1 - m) ** 2 - (cc - m) ** 2
        for L in lp:
            c[L] -= 1
        for L in lq:
            c[L] += 1
        inS[p] = False
        inS[q] = True
        E += delta
        for L in lp:
            if c[L] == m:
                vrem(L)
            else:
                vadd(L)
        for L in lq:
            if L in lp:
                continue
            if c[L] == m:
                vrem(L)
            else:
                vadd(L)

    setS_random()
    if seeds:
        setS_bitmask(seeds[rng.randrange(len(seeds))])
    E = 0
    for L in range(n):
        E += (c[L] - m) ** 2
    rebuild()

    found = []
    seen = set()
    tabu_until = [0] * n
    step = 0
    stale = 0
    bestE = E
    pt = points
    adds = [0] * 8

    while True:
        step += 1
        if (step & 127) == 0 and time.time() > deadline:
            break
        if E == 0:
            S = 0
            for p in range(n):
                if inS[p]:
                    S |= 1 << p
            if S not in seen:
                seen.add(S)
                found.append(S)
                if len(found) >= n_max:
                    break
            for _ in range(6):
                p = rng.randrange(n)
                q = rng.randrange(n)
                if inS[p] and not inS[q]:
                    swap(p, q)
            bestE = E
            stale = 0
            continue
        if not vlist:
            rebuild()
            if not vlist:
                break
        L = vlist[rng.randrange(len(vlist))]
        if c[L] > m:
            cand = [p for p in lines[L] if inS[p]]
            p = cand[rng.randrange(len(cand))]
            rem = 0
            for Li in pl[p]:
                rem += REM[c[Li]]
            best = None
            bestq = -1
            for _ in range(sample):
                if rng.random() < 0.65 and vlist:
                    R = vlist[rng.randrange(len(vlist))]
                    if c[R] < m:
                        pool = [qq for qq in lines[R] if not inS[qq]]
                        q = pool[rng.randrange(len(pool))]
                    else:
                        q = rng.randrange(n)
                else:
                    q = rng.randrange(n)
                if inS[q] or q == p:
                    continue
                for j, Li in enumerate(pl[q]):
                    adds[j] = ADD[c[Li]]
                d = rem + sum(adds)
                if bform(pt[p], pt[q]) == 0:
                    d -= 2
                if tabu_until[q] > step and d >= 0:
                    continue
                if best is None or d < best:
                    best = d
                    bestq = q
            if bestq < 0:
                q = rng.randrange(n)
                while inS[q]:
                    q = rng.randrange(n)
                bestq = q
            swap(p, bestq)
            tabu_until[p] = step + 5 + rng.randrange(10)
        else:
            cand = [q for q in lines[L] if not inS[q]]
            q = cand[rng.randrange(len(cand))]
            for j, Li in enumerate(pl[q]):
                adds[j] = ADD[c[Li]]
            add = sum(adds)
            best = None
            bestp = -1
            for _ in range(sample):
                if rng.random() < 0.65 and vlist:
                    R = vlist[rng.randrange(len(vlist))]
                    if c[R] > m:
                        pool = [pp for pp in lines[R] if inS[pp]]
                        p = pool[rng.randrange(len(pool))]
                    else:
                        p = rng.randrange(n)
                else:
                    p = rng.randrange(n)
                if not inS[p]:
                    continue
                rem = 0
                for Li in pl[p]:
                    rem += REM[c[Li]]
                d = rem + add
                if bform(pt[p], pt[q]) == 0:
                    d -= 2
                if tabu_until[p] > step and d >= 0:
                    continue
                if best is None or d < best:
                    best = d
                    bestp = p
            if bestp < 0:
                p = rng.randrange(n)
                while not inS[p]:
                    p = rng.randrange(n)
                bestp = p
            swap(bestp, q)
            tabu_until[bestp] = step + 5 + rng.randrange(10)
        if E < bestE:
            bestE = E
            stale = 0
        else:
            stale += 1
            if stale > 6000:
                setS_random()
                bestE = E
                stale = 0
    return found
