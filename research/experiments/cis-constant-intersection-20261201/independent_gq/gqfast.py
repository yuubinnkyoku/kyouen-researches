"""Bitmask-fast exact enumerator for constant-intersection point sets.

Same algorithm as gqcore.enum_cis (block-driven DFS with full propagation,
branching on the smallest open block; a branch decides *all* points of that
block) but with integer bitmask state so that q=5 (156 points, 156 blocks)
is tractable.
"""
import itertools
import time


def enum_cis_fast(npts, blocks, k, t, cap=100000, deadline=None,
                  collect_limit=25):
    nb = len(blocks)
    blockmask = [0] * nb
    for bi, b in enumerate(blocks):
        m = 0
        for p in b:
            m |= 1 << p
        blockmask[bi] = m
    bop = [[] for _ in range(npts)]
    for bi, b in enumerate(blocks):
        for p in b:
            bop[p].append(bi)
    nfree = sum(1 for p in range(npts) if not bop[p])
    free_mult = 1 << nfree

    und = blockmask[:]
    usz = [k] * nb
    c1 = [0] * nb
    buckets = [set() for _ in range(k + 1)]
    buckets[k] = set(range(nb))
    ones = zeros = 0
    trail = []
    st = dict(count=0, nodes=0, complete=False, truncated=False,
              solutions=[], hit_deadline=False, hit_cap=False, nfree=nfree)
    popcount = int.bit_count
    clock = time.time

    def setp(p, val, queue):
        nonlocal ones, zeros
        bit = 1 << p
        if ones & bit:
            return val == 1
        if zeros & bit:
            return val == 0
        if val:
            ones |= bit
        else:
            zeros |= bit
        trail.append((p, val))
        for bi in bop[p]:
            o = usz[bi]
            und[bi] ^= bit
            usz[bi] = o - 1
            buckets[o].discard(bi)
            buckets[o - 1].add(bi)
            if val:
                c1[bi] += 1
            queue.append(bi)
        return True

    def propagate(queue):
        while queue:
            bi = queue.pop()
            c = c1[bi]
            u = und[bi]
            if u == 0:
                if c != t:
                    return False
                continue
            pc = popcount(u)
            if c > t or c + pc < t:
                return False
            if c == t:
                m = u
                while m:
                    low = m & -m
                    m ^= low
                    if not setp(low.bit_length() - 1, 0, queue):
                        return False
            elif c + pc == t:
                m = u
                while m:
                    low = m & -m
                    m ^= low
                    if not setp(low.bit_length() - 1, 1, queue):
                        return False
        return True

    def undo(mark):
        nonlocal ones, zeros
        while len(trail) > mark:
            p, val = trail.pop()
            bit = 1 << p
            if val:
                ones ^= bit
            else:
                zeros ^= bit
            for bi in bop[p]:
                o = usz[bi]
                und[bi] |= bit
                usz[bi] = o + 1
                buckets[o].discard(bi)
                buckets[o + 1].add(bi)
                if val:
                    c1[bi] -= 1

    def openblock():
        for s in range(1, k + 1):
            b = buckets[s]
            if b:
                return next(iter(b))
        return -1

    if not propagate(list(range(nb))):
        st["complete"] = True
        return st

    def dfs():
        nonlocal ones
        st["nodes"] += 1
        bi = openblock()
        if bi < 0:
            st["count"] += free_mult
            if len(st["solutions"]) < collect_limit:
                o = ones
                sol = []
                while o:
                    low = o & -o
                    o ^= low
                    sol.append(low.bit_length() - 1)
                st["solutions"].append(tuple(sol))
            if st["count"] >= cap:
                st["hit_cap"] = True
            return
        need = t - c1[bi]
        m = und[bi]
        cand = []
        while m:
            low = m & -m
            m ^= low
            cand.append(low.bit_length() - 1)
        mark = len(trail)
        for chosen in itertools.combinations(cand, need):
            ch = 0
            for p in chosen:
                ch |= 1 << p
            queue = []
            ok = True
            for p in cand:
                if not setp(p, 1 if (ch >> p) & 1 else 0, queue):
                    ok = False
                    break
            if ok and propagate(queue):
                dfs()
            undo(mark)
            if st["hit_cap"] or st["truncated"]:
                return
            if deadline is not None and clock() > deadline:
                st["hit_deadline"] = True
                st["truncated"] = True
                return

    dfs()
    st["complete"] = not st["truncated"]
    return st
