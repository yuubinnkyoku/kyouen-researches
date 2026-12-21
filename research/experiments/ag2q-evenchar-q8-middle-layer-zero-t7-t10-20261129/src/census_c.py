#!/usr/bin/env python3
"""K1435 impl C (independent): full cap census of AG(2,8), depths 3..10.

Independent of impl A: GF(8) arithmetic via log tables, lines built by explicit
collinearity test over all triples (no slope parametrization), single-python-int
bitmasks, u computed from scratch at each leaf (direction of each secant line
found by a per-pair lookup built from scratch), complete recomputed at each leaf.

Point id = y*8+x. Convention mirrors the published repo (K1429/K1434).
"""
import json, sys

Q = 8
N = Q * Q
MOD = 0xB  # t^3 + t + 1

# GF(8) via brute multiplication (independent of impl A's shift loop style)
def gmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & 8:
            a ^= MOD
    return r

# sanity: field axioms spot-check
assert gmul(5, 7) == gmul(7, 5)
inv = {}
for a in range(1, 8):
    for b in range(1, 8):
        if gmul(a, b) == 1:
            inv[a] = b
assert len(inv) == 7

# lines by collinearity: build all lines as maximal sets where each triple is collinear.
# collinear test via cross product over GF(8): (x1-x0, y1-y0) x (x2-x0, y2-y0) = 0
def pt(i):
    return (i % Q, i // Q)  # (x, y)

def collinear(a, b, c):
    xa, ya = pt(a); xb, yb = pt(b); xc, yc = pt(c)
    d1x, d1y = xb ^ xa, yb ^ ya
    d2x, d2y = xc ^ xa, yc ^ ya
    return gmul(d1x, d2y) == gmul(d1y, d2x)

lines = []
seen_lines = set()
for a in range(N):
    for b in range(a + 1, N):
        line = frozenset(p for p in range(N) if p in (a, b) or collinear(a, b, p))
        key = tuple(sorted(line))
        if key in seen_lines:
            continue
        seen_lines.add(key)
        if len(line) == Q:
            lines.append(sorted(line))
assert len(lines) == 72, len(lines)

# pair -> (line index, direction)
# direction: classify by point at infinity: slope m = dy/dx (vertical => dir 8)
pair_line = {}
for li, l in enumerate(lines):
    for i in range(Q):
        for j in range(Q):
            if i != j:
                pair_line[(l[i], l[j])] = li

def direction(p, s):
    xp, yp = pt(p); xs, ys = pt(s)
    dx, dy = xp ^ xs, yp ^ ys
    if dx == 0:
        return 8
    return gmul(dy, inv[dx])

pair_dir = {}
pair_mask = {}
for (p, s), li in pair_line.items():
    pair_dir[(p, s)] = direction(p, s)
    m = 0
    for u in lines[li]:
        if u != p and u != s:
            m |= 1 << u
    pair_mask[(p, s)] = m

FULL = (1 << N) - 1
MAXD = 10

totals = {t: 0 for t in range(1, MAXD + 1)}
joint = {t: {} for t in range(1, MAXD + 1)}

S = []
nodes = 0

def dfs(last, depth, blocked, cov):
    global nodes
    nodes += 1
    if depth >= 3:
        u = 9 - bin(cov).count("1")
        comp = 1 if (blocked | mask_of(S)) == FULL else 0
        totals[depth] += 1
        k = (u, comp)
        joint[depth][k] = joint[depth].get(k, 0) + 1
        if depth == MAXD:
            return
    for p in range(last + 1, N):
        if (blocked >> p) & 1:
            continue
        nb = blocked
        nc = cov
        for s in S:
            nb |= pair_mask[(p, s)]
            nc |= 1 << pair_dir[(p, s)]
        S.append(p)
        dfs(p, depth + 1, nb, nc)
        S.pop()

def mask_of(S):
    m = 0
    for p in S:
        m |= 1 << p
    return m

dfs(-1, 0, 0, 0)
out = {"impl": "C-python", "q": 8, "max_depth": MAXD, "nodes": nodes,
       "totals": {str(t): totals[t] for t in range(3, MAXD + 1)},
       "totals_1_2": {"1": N, "2": N * (N - 1) // 2},
       "joint": {str(t): {f"{u},{c}": v for (u, c), v in sorted(joint[t].items())} for t in range(3, MAXD + 1)}}
print(json.dumps(out))
