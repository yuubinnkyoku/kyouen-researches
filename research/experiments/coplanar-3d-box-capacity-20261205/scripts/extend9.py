#!/usr/bin/env python3
"""Try to extend the (3,4,4) 9-witness (embedded in 4x4x4) by 2 stones in the x=3 slice."""
from itertools import combinations
W9 = [(0,0,0),(0,0,1),(0,1,2),(1,1,0),(1,2,3),(1,3,1),(2,0,3),(2,1,3),(2,3,1)]
cands = [(3,y,z) for y in range(4) for z in range(4)]
def det4(p,q,r,s):
    rows = [(*p,1),(*q,1),(*r,1),(*s,1)]
    total = 0
    import itertools
    for perm in itertools.permutations(range(4)):
        sgn = 1
        for i in range(4):
            for j in range(i+1,4):
                if perm[i] > perm[j]: sgn = -sgn
        prod = 1
        for i in range(4): prod *= rows[i][perm[i]]
        total += sgn*prod
    return total
def coll(p,q,r):
    u = [q[i]-p[i] for i in range(3)]; v = [r[i]-p[i] for i in range(3)]
    return (u[0]*v[1]==u[1]*v[0] and u[0]*v[2]==u[2]*v[0] and u[1]*v[2]==u[2]*v[1])
ok = 0
for pair in combinations(cands, 2):
    W = W9 + list(pair)
    bad = False
    for t in combinations(range(11), 3):
        if coll(*[W[i] for i in t]): bad = True; break
    if not bad:
        for q4 in combinations(range(11), 4):
            if det4(*[W[i] for i in q4]) == 0: bad = True; break
    if not bad:
        ok += 1
        print("EXTENDED:", sorted(W))
print(f"extendable pairs: {ok}/120")

