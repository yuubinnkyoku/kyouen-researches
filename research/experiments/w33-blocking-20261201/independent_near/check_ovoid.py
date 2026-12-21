"""Independent structural check for N(30) = 0.

A 10-point blocking set in W(3,3) must meet each of the 40 lines exactly once
(10 points x 4 lines = 40 incidences), hence its 10 points are pairwise
non-collinear and cover all lines: an ovoid.

This script computes the clique number of the non-collinearity graph
(maximum partial ovoid), counts the maximum cliques, and checks whether any
10-clique covers all 40 lines.
"""
from w33_board import build

pts, line_pts, line_pt_mask, point_lines, cover, pair_line = build()
n = 40
adj = [0] * n
for p in range(n):
    m = 0
    for q in range(n):
        if p != q and pair_line.get((p, q)) is None:   # non-collinear
            m |= 1 << q
    adj[p] = m
assert all(a.bit_count() == 27 for a in adj)

maxsize = [0]
nodes = [0]


def expand(R, P):
    nodes[0] += 1
    if R.bit_count() > maxsize[0]:
        maxsize[0] = R.bit_count()
    while P:
        if R.bit_count() + P.bit_count() <= maxsize[0]:
            return
        b = P & -P
        p = b.bit_length() - 1
        P ^= b
        expand(R | b, P & adj[p])


expand(0, (1 << n) - 1)
print("clique number of non-collinearity graph (max partial ovoid):", maxsize[0])
print("nodes:", nodes[0])

# enumerate ALL cliques of exactly maxsize (increasing order => each once)
cnt = [0]
allsets = []


def enum(R, P, target):
    if R.bit_count() == target:
        cnt[0] += 1
        allsets.append(R)
        return
    while P:
        if R.bit_count() + P.bit_count() < target:
            return
        b = P & -P
        p = b.bit_length() - 1
        P ^= b
        enum(R | b, P & adj[p], target)


enum(0, (1 << n) - 1, maxsize[0])
print("number of maximum cliques:", cnt[0])

if maxsize[0] >= 10:
    ten = []

    def enum_k(R, P, target):
        if R.bit_count() == target:
            ten.append(R)
            return
        while P:
            if R.bit_count() + P.bit_count() < target:
                return
            b = P & -P
            p = b.bit_length() - 1
            P ^= b
            enum_k(R | b, P & adj[p], target)

    enum_k(0, (1 << n) - 1, 10)
    ovoids = 0
    for R in ten:
        hit = 0
        for p in range(40):
            if (R >> p) & 1:
                hit |= cover[p]
        if hit == (1 << 40) - 1:
            ovoids += 1
    print("10-cliques:", len(ten), " of which cover all 40 lines:", ovoids)
else:
    print("no 10-clique exists => no 10-point blocking set (N(30) = 0)")
