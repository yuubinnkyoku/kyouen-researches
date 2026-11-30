"""Methodology sanity check: run the same constant-intersection DFS on W(3,2).

W(3,2) = GQ(2,2) = complement of the triangular graph T(6):
points = 2-subsets of {1..6} (15 points), adjacency = disjointness,
lines = partitions of {1..6} into 3 pairs (15 lines, 3 points each).
Ovoids (constant-1 sets of size 5) are exactly the six stars, so the expected
counts are m=0:1, m=1:6, m=2:6, m=3:1 (m=2 by complement).
"""
import itertools
from math import comb

pts = [frozenset(p) for p in itertools.combinations(range(6), 2)]
idx = {p: i for i, p in enumerate(pts)}
n = len(pts)

lines_set = set()


def match(rem, pairs):
    if not rem:
        lines_set.add(tuple(sorted(idx[frozenset(p)] for p in pairs)))
        return
    a = rem[0]
    for k in range(1, len(rem)):
        b = rem[k]
        match(rem[1:k] + rem[k + 1:], pairs + [(a, b)])


match(list(range(6)), [])
lines = sorted(lines_set)
NL = len(lines)
point_lines = [[] for _ in range(n)]
for li, L in enumerate(lines):
    for p in L:
        point_lines[p].append(li)

print("points", n, "lines", NL, "line sizes", set(len(L) for L in lines),
      "point degrees", set(len(x) for x in point_lines))


def count_constant(m, cap_nodes=10 ** 7):
    target = 5 * m
    COMB = [[comb(i, j) if j <= i else 0 for j in range(4)] for i in range(4)]
    ones = [0] * NL
    freec = [len(L) for L in lines]
    pstate = [0] * n
    count = 0
    nodes = 0
    aborted = False

    def propagate(o, f, ps, q):
        while q:
            l = q.pop()
            ol, fl = o[l], f[l]
            if ol > m or ol + fl < m:
                return False
            if ol == m:
                for p in lines[l]:
                    if ps[p] == 0:
                        ps[p] = -1
                        for ll in point_lines[p]:
                            f[ll] -= 1
                            if f[ll] < 0 or o[ll] + f[ll] < m:
                                return False
                            q.append(ll)
            elif ol + fl == m:
                for p in lines[l]:
                    if ps[p] == 0:
                        ps[p] = 1
                        for ll in point_lines[p]:
                            o[ll] += 1
                            f[ll] -= 1
                            if o[ll] > m or o[ll] + f[ll] < m:
                                return False
                            q.append(ll)
        return True

    def rec(o, f, ps, ctot, ftot):
        nonlocal count, nodes, aborted
        nodes += 1
        if nodes > cap_nodes:
            aborted = True
            return
        if ctot > target or ctot + ftot < target:
            return
        best = -1
        bestkey = 1 << 60
        for l in range(NL):
            if o[l] < m:
                key = COMB[f[l]][m - o[l]]
                if key < bestkey:
                    bestkey = key
                    best = l
                    if key == 1:
                        break
        if best < 0:
            count += 1
            return
        l = best
        need = m - o[l]
        freep = [p for p in lines[l] if ps[p] == 0]
        for combi in itertools.combinations(freep, need):
            o2, f2, ps2 = o[:], f[:], ps[:]
            q = []
            ok = True
            for p in freep:
                if p in combi:
                    ps2[p] = 1
                    for ll in point_lines[p]:
                        o2[ll] += 1
                        f2[ll] -= 1
                        if o2[ll] > m or o2[ll] + f2[ll] < m:
                            ok = False
                            break
                        q.append(ll)
                else:
                    ps2[p] = -1
                    for ll in point_lines[p]:
                        f2[ll] -= 1
                        if f2[ll] < 0 or o2[ll] + f2[ll] < m:
                            ok = False
                            break
                        q.append(ll)
                if not ok:
                    break
            if not ok:
                continue
            if propagate(o2, f2, ps2, q):
                c2 = sum(1 for x in ps2 if x == 1)
                ft2 = sum(1 for x in ps2 if x == 0)
                rec(o2, f2, ps2, c2, ft2)
            if aborted:
                return

    rec(ones, freec, pstate, 0, n)
    return count, nodes, aborted


expected = {0: 1, 1: 6, 2: 6, 3: 1}
allok = True
for m in range(4):
    c, nodes, ab = count_constant(m)
    ok = (c == expected[m] and not ab)
    allok &= ok
    print("m=%d count=%d expected=%d nodes=%d aborted=%s %s" % (
        m, c, expected[m], nodes, ab, "OK" if ok else "MISMATCH"))
print("ALL OK" if allok else "FAILED")
