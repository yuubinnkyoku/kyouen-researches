#!/usr/bin/env python3
# PG(2,4) contrast census for the K1433 kit: hyperovals, conics, representation multiplicity.
# GF(4) = GF(2)[x]/(x^2+x+1) (mod 0x7). Points: affine (x,y,1) id=x+4*y; (1,t,0) id=16+t; (0,1,0) id=20.
import sys, json
from itertools import combinations

def mul(a, b):
    r, aa, bb = 0, a, b
    while bb:
        if bb & 1: r ^= aa
        bb >>= 1; aa <<= 1
        if aa & 4: aa ^= 0x7
    return r & 3
INV = {a: x for a in range(1, 4) for x in range(1, 4) if mul(a, x) == 1}

pts = [(x, y, 1) for y in range(4) for x in range(4)] + [(1, t, 0) for t in range(4)] + [(0, 1, 0)]
assert len(pts) == 21
pid = {p: i for i, p in enumerate(pts)}
lines = set()
for a in range(4):
    for b in range(4):
        for c in range(4):
            if (a, b, c) == (0, 0, 0): continue
            s = frozenset(i for i, (x, y, z) in enumerate(pts)
                          if mul(a, x) ^ mul(b, y) ^ mul(c, z) == 0)
            if len(s) == 5: lines.add(s)
assert len(lines) == 21
line_of = {}
for s in lines:
    for p in s: line_of.setdefault(p, []).append(s)
assert all(len(v) == 5 for v in line_of.values())

# hyperovals = 6-arcs, DFS
hyps = set()
def is_arc(S):
    S = set(S)
    for a, b in combinations(S, 2):
        for L in line_of[a]:
            if b in L and any(c in L for c in S if c not in (a, b)): return False
    return True
def dfs(depth, start, chosen):
    if depth == 6:
        if is_arc(chosen): hyps.add(tuple(chosen))
        return
    for p in range(start, 21):
        chosen.append(p); dfs(depth+1, p+1, chosen); chosen.pop()
dfs(0, 0, [])

# conics from quadratic forms up to scalar
conics = []
for a in range(4):
    for b in range(4):
        for c in range(4):
            for d in range(4):
                for e in range(4):
                    for g in range(4):
                        co = (a, b, c, d, e, g)
                        if co == (0,)*6: continue
                        fz = co.index(next(v for v in co if v))
                        if co[fz] != 1: continue
                        zs = [i for i, (x, y, z) in enumerate(pts)
                              if (mul(a, mul(x, x)) ^ mul(b, mul(y, y)) ^ mul(c, mul(z, z))
                                  ^ mul(d, mul(x, y)) ^ mul(e, mul(x, z)) ^ mul(g, mul(y, z))) == 0]
                        if len(zs) != 5: continue
                        if any(all(z in L for z in zs) for L in line_of[zs[0]]): continue
                        conics.append((co, zs))
assert len(conics) == 1008, len(conics)

def tangent(co, P):
    a, b, c, d, e, g = co
    x, y, z = pts[P]
    return (mul(d, y) ^ mul(e, z), mul(d, x) ^ mul(g, z), mul(e, x) ^ mul(g, y))
def cross(u, v):
    return (mul(u[1], v[2]) ^ mul(u[2], v[1]),
            mul(u[2], v[0]) ^ mul(u[0], v[2]),
            mul(u[0], v[1]) ^ mul(u[1], v[0]))
def norm(x, y, z):
    if z: iz = INV[z]; return pid[(mul(x, iz), mul(y, iz), 1)]
    if y:
        if x: ix = INV[x]; return pid[(1, mul(y, ix), 0)]
        return pid[(0, 1, 0)]
    return pid[(1, 0, 0)]

# (conic, nucleus) -> hyperoval representation map
rep = {}
kcount = {3: 0, 4: 0, 5: 0}; nuc_aff = {3: 0, 4: 0, 5: 0}
for co, zs in conics:
    nuc = norm(*cross(tangent(co, zs[0]), tangent(co, zs[1])))
    t3 = tangent(co, zs[2]); x, y, z = pts[nuc]
    assert (mul(t3[0], x) ^ mul(t3[1], y) ^ mul(t3[2], z)) == 0
    a, b, c, d, e, g = co
    assert (mul(a, mul(x, x)) ^ mul(b, mul(y, y)) ^ mul(c, mul(z, z))
            ^ mul(d, mul(x, y)) ^ mul(e, mul(x, z)) ^ mul(g, mul(y, z))) != 0
    h = tuple(sorted(zs + [nuc]))
    assert is_arc(h)
    rep[h] = rep.get(h, 0) + 1
    k = sum(1 for p in zs if p < 16)
    kcount[k] += 1
    if nuc < 16: nuc_aff[k] += 1

# every conic's hyperoval is a hyperoval; coverage: reps keys == hyps?
assert set(rep.keys()) == hyps, (len(rep), len(hyps))
mult = {}
for h, m in rep.items(): mult[m] = mult.get(m, 0) + 1
fully_affine = sum(1 for h in hyps if all(p < 16 for p in h))
# AG(2,4) 6-caps: DFS over affine points
def dfs_aff(depth, start, chosen, blocked):
    if depth == 6:
        return (1, 1 if is_arc_cap(chosen) else 0)
    tot = cap = 0
    for p in range(start, 16):
        if (blocked >> p) & 1: continue
        nb = blocked | (1 << p)
        for c in chosen:
            for L in line_of[p]:
                if c in L:
                    for r in L:
                        if r < 16: nb |= 1 << r
        chosen.append(p)
        t2, c2 = dfs_aff(depth+1, p+1, chosen, nb)
        tot += t2; cap += c2; chosen.pop()
    return tot, cap
def is_arc_cap(chosen):
    # 6 affine points, no 3 on a PG line (affine cap condition identical)
    return is_arc(chosen)
tot6, cap6 = dfs_aff(0, 0, [], 0)
# all AG 6-caps are fully-affine hyperovals?
hyp_aff = set(h for h in hyps if all(p < 16 for p in h))
all_caps_are_hyps = True
# enumerate AG 6-caps explicitly and compare
caps = set()
def dfs_caps(depth, start, chosen, blocked):
    if depth == 6:
        caps.add(tuple(chosen)); return
    for p in range(start, 16):
        if (blocked >> p) & 1: continue
        nb = blocked | (1 << p)
        for c in chosen:
            for L in line_of[p]:
                if c in L:
                    for r in L:
                        if r < 16: nb |= 1 << r
        chosen.append(p); dfs_caps(depth+1, p+1, chosen, nb); chosen.pop()
dfs_caps(0, 0, [], 0)
out = {
 'hyperovals_pg24': len(hyps),
 'conics': len(conics),
 'conics_by_affine_k': kcount,
 'nucleus_affine_by_k': nuc_aff,
 'representation_multiplicity_dist': mult,
 'fully_affine_hyperovals': fully_affine,
 'ag6_caps': len(caps),
 'ag6_caps_equal_fully_affine_hyperovals': caps == hyp_aff,
}
assert len(hyps) == 168
assert len(conics) == 1008
assert kcount == {3: 480, 4: 240, 5: 288}, kcount
assert nuc_aff == {3: 480, 4: 0, 5: 288}, nuc_aff
assert mult == {6: 168}, mult
assert fully_affine == 48
assert len(caps) == 48 and caps == hyp_aff
json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else 'q4_contrast.json', 'w'), indent=1, sort_keys=True)
print(json.dumps(out, indent=1))
print("Q4-CONTRAST ALL=PASS")
