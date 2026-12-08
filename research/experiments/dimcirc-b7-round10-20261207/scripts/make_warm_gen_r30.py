#!/usr/bin/env python3
# make_warm_gen_r30.py — gen-profile (slack-1) Sum2 warm start for b=7 m=17 T=36.
# Profile (8,6,0,0): 8 triple rows + 6 pair rows, Sum2 uses 30 of 31 sums in
# [1,31] (exactly one missing). Exact-cover DFS over sums with triple masks
# (z1<z2<z3, sums z1+z2 < z1+z3 < z2+z3 distinct) and canonical pairs
# (floor((s-1)/2), s - floor((s-1)/2)). Rows get groups in a seeded permutation.
# The state satisfies hard constraints (row sizes, Sum2 disjoint) but has
# violated quads — SA starts there (same contract as make_warm27.js).
# Usage: python3 make_warm_gen_r30.py <b> <m> <T> <n3> <n2> <seed> <outfile>
import json, sys, random

b = int(sys.argv[1]); m = int(sys.argv[2]); T = int(sys.argv[3])
n3 = int(sys.argv[4]); n2 = int(sys.argv[5]); seed = int(sys.argv[6]); outp = sys.argv[7]
U = 2 * m - 3
R = 2 * b
assert 3 * n3 + 2 * n2 == T and 3 * n3 + n2 <= U and n3 + n2 <= R
rng = random.Random(seed)

# triple masks
triples = []  # (frozenset sums, (z1,z2,z3))
seen = set()
for z1 in range(m):
    for z2 in range(z1 + 1, m):
        for z3 in range(z2 + 1, m):
            sums = (z1 + z2, z1 + z3, z2 + z3)
            key = sums
            if key in seen:
                continue
            seen.add(key)
            triples.append((sums, (z1, z2, z3)))
triples_by_sum = {}
for sums, zs in triples:
    for s in sums:
        triples_by_sum.setdefault(s, []).append((sums, zs))

def canon_pair(s):
    a = (s - 1) // 2
    return (a, s - a)

def solve(mu):
    # cover all sums in [1,U] except mu with n3 triples + n2 pairs
    sums = [s for s in range(1, U + 1) if s != mu]
    # order sums by fewest triple options (MRV)
    sums.sort(key=lambda s: len(triples_by_sum.get(s, [])))
    used = set()
    groups = []
    def dfs(i, ntr, npa):
        if ntr == 0 and npa == 0:
            return True
        if i >= len(sums):
            return False
        s = sums[i]
        if s in used:
            return dfs(i + 1, ntr, npa)
        # need to cover s now
        if ntr > 0:
            opts = triples_by_sum.get(s, [])[:]
            rng.shuffle(opts)
            for sums3, zs in opts:
                if any(x in used for x in sums3):
                    continue
                if max(sums3) > U:
                    continue
                used.update(sums3)
                groups.append(("t", zs, sums3))
                if dfs(i + 1, ntr - 1, npa):
                    return True
                groups.pop()
                used.difference_update(sums3)
        if npa > 0:
            p = canon_pair(s)
            if p[0] < m and p[1] < m and s not in used:
                used.add(s)
                groups.append(("p", p, (s,)))
                if dfs(i + 1, ntr, npa - 1):
                    return True
                groups.pop()
                used.discard(s)
        return False
    if dfs(0, n3, n2):
        return list(groups)
    return None

sol = None
for mu in [1, 2, 3, 5, 8, 13, 21, 31, 30, 29, 7, 11, 17, 25, 4, 6, 9, 10, 12, 14, 15, 16, 18, 19, 20, 22, 23, 24, 26, 27, 28]:
    sol = solve(mu)
    if sol:
        break
assert sol, "no exact cover found"
n_tr = [g for g in sol if g[0] == "t"]
n_pa = [g for g in sol if g[0] == "p"]
assert len(n_tr) == n3 and len(n_pa) == n2

rows = [(x, y) for x in range(2) for y in range(b)]
rng.shuffle(rows)
pts = []
for i, g in enumerate(sol):
    x, y = rows[i]
    for z in g[1]:
        pts.append(x + 2 * (y + b * z))
pts.sort()
sums_used = sorted(set(s for g in sol for s in g[2]))
assert len(sums_used) == 3 * n3 + n2
doc = {"box": [2, b, m], "profile": [n3, n2, T - 3 * n3 - 2 * n2, R - n3 - n2 - (T - 3 * n3 - 2 * n2)],
       "target": T, "warm": f"sum2-gen slack1 missing={mu} seed={seed}",
       "witness": pts}
json.dump(doc, open(outp, "w"), indent=1)
print(outp, "profile", doc["profile"], "missing", mu, "size", len(pts))