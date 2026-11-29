#!/usr/bin/env python3
# Independent verifier for the K1433 kit (pure Python, no shared code with the C++ path).
# GF(8) = GF(2)[x]/(x^3+x+1); points of PG(2,8): affine (x,y,1) id=x+8*y,
# infinity (1,t,0) id=64+t, (0,1,0) id=72.
import sys, json, hashlib, time
from itertools import combinations

MUL = [[0]*8 for _ in range(8)]
for a in range(8):
    for b in range(8):
        r, aa, bb = 0, a, b
        while bb:
            if bb & 1: r ^= aa
            bb >>= 1; aa <<= 1
            if aa & 8: aa ^= 0xB
        MUL[a][b] = r & 7
INV = {a: x for a in range(1, 8) for x in range(1, 8) if MUL[a][x] == 1}

pts = []
for y in range(8):
    for x in range(8): pts.append((x, y, 1))
for t in range(8): pts.append((1, t, 0))
pts.append((0, 1, 0))
assert len(pts) == 73
pid = {p: i for i, p in enumerate(pts)}

def norm(x, y, z):
    if z: iz = INV[z]; return pid[(MUL[x][iz], MUL[y][iz], 1)]
    if y:
        if x: ix = INV[x]; return pid[(1, MUL[y][ix], 0)]
        return pid[(0, 1, 0)]
    return pid[(1, 0, 0)]

# lines as frozensets, built independently: all (a,b,c) up to scale
lines = set()
for a in range(8):
    for b in range(8):
        for c in range(8):
            if (a, b, c) == (0, 0, 0): continue
            s = frozenset(i for i, (x, y, z) in enumerate(pts)
                          if MUL[a][x] ^ MUL[b][y] ^ MUL[c][z] == 0)
            if len(s) == 9: lines.add(s)
assert len(lines) == 73, len(lines)
line_of = {}
for li, s in enumerate(lines):
    for p in s: line_of.setdefault(p, []).append(s)
assert all(len(v) == 9 for v in line_of.values())

def is_arc(S):
    S = set(S)
    for a, b in combinations(S, 2):
        for L in line_of[a]:
            if b in L and any(c in L for c in S if c not in (a, b)):
                return False
    return True

res = {}
def put(k, v): res[k] = v

# ---- V1: census file: 10-arcs, distinct, sorted ----
data = open(sys.argv[1], 'rb').read()
assert len(data) % 10 == 0
H = len(data)//10
census = set()
arc_ok = True
for i in range(H):
    t = tuple(sorted(data[10*i:10*i+10]))
    assert all(v < 73 for v in t)
    if t in census: arc_ok = False
    census.add(t)
    if not is_arc(t): arc_ok = False
put('v1_census_hyperovals', H)
put('v1_all_distinct_10arcs', arc_ok)
assert arc_ok and H == 32704

# ---- V2: forms -> conics -> nucleus -> regular hyperovals; set equality with census ----
t0 = time.time()
conics = []
n_forms = 0
for a in range(8):
    for b in range(8):
        for c in range(8):
            for d in range(8):
                for e in range(8):
                    for g in range(8):
                        co = (a, b, c, d, e, g)
                        if co == (0,)*6: continue
                        fz = co.index(next(v for v in co if v))
                        if co[fz] != 1: continue
                        n_forms += 1
                        zs = [i for i, (x, y, z) in enumerate(pts)
                              if (MUL[a][MUL[x][x]] ^ MUL[b][MUL[y][y]] ^ MUL[c][MUL[z][z]]
                                  ^ MUL[d][MUL[x][y]] ^ MUL[e][MUL[x][z]] ^ MUL[g][MUL[y][z]]) == 0]
                        if len(zs) != 9: continue
                        # exclude double line: all zeros on one line
                        if any(all(z in L for z in zs) for L in line_of[zs[0]]): continue
                        conics.append((co, zs))
put('v2_forms_up_to_scalar', n_forms)
put('v2_conics', len(conics))
assert len(conics) == 32704
# nucleus via tangent-line intersection (polar), independent formula: tangent at P:
# coeff of (x,y,z) = (d*Py ^ e*Pz, d*Px ^ g*Pz, e*Px ^ g*Py)
def tangent(co, P):
    a, b, c, d, e, g = co
    x, y, z = pts[P]
    return (MUL[d][y] ^ MUL[e][z], MUL[d][x] ^ MUL[g][z], MUL[e][x] ^ MUL[g][y])
def cross(u, v):
    return (MUL[u[1]][v[2]] ^ MUL[u[2]][v[1]],
            MUL[u[2]][v[0]] ^ MUL[u[0]][v[2]],
            MUL[u[0]][v[1]] ^ MUL[u[1]][v[0]])
reg = set()
nuc_pos = {}
kcount = {7: 0, 8: 0, 9: 0}
nuc_aff = {7: 0, 8: 0, 9: 0}
for co, zs in conics:
    t1 = tangent(co, zs[0]); t2 = tangent(co, zs[1])
    nuc = norm(*cross(t1, t2))
    # verify on third tangent and off-conic
    t3 = tangent(co, zs[2])
    x, y, z = pts[nuc]
    assert (MUL[t3[0]][x] ^ MUL[t3[1]][y] ^ MUL[t3[2]][z]) == 0
    a, b, c, d, e, g = co
    fv = (MUL[a][MUL[x][x]] ^ MUL[b][MUL[y][y]] ^ MUL[c][MUL[z][z]]
          ^ MUL[d][MUL[x][y]] ^ MUL[e][MUL[x][z]] ^ MUL[g][MUL[y][z]])
    assert fv != 0
    reg.add(tuple(sorted(zs + [nuc])))
    k = sum(1 for p in zs if p < 64)
    kcount[k] += 1
    if nuc < 64: nuc_aff[k] += 1
put('v2_regular_hyperovals_distinct', len(reg))
assert len(reg) == 32704
assert reg == census, "regular construction != census"
put('v2_set_equality', True)
put('v2_k_count', kcount)
put('v2_nucleus_affine', nuc_aff)
assert kcount == {7: 16128, 8: 4032, 9: 12544}
assert nuc_aff == {7: 16128, 8: 0, 9: 12544}

# ---- V3: dictionaries, identity, disjointness, cap-ness, fully-affine count ----
s_conic = set(); s_nuc = set()
for co, zs in conics:
    aff = [p for p in zs if p < 64]
    for c6 in combinations(aff, 6): s_conic.add(c6)
    t1 = tangent(co, zs[0]); t2 = tangent(co, zs[1])
    nuc = norm(*cross(t1, t2))
    if nuc < 64:
        for c5 in combinations(aff, 5): s_nuc.add(tuple(sorted((nuc,) + c5)))
put('v3_s_conic', len(s_conic)); put('v3_s_nuc', len(s_nuc))
assert len(s_conic) == 1279488, len(s_conic)
assert len(s_nuc) == 1919232, len(s_nuc)
assert not (s_conic & s_nuc)
put('v3_disjoint', True)
identity = kcount[9]*126 + kcount[7]*21
put('v3_identity', identity)
assert identity == 1919232 == len(s_nuc)
# spot cap-ness: every s_nuc and s_conic member is a 6-cap: check all (exhaustive over 3.2M is slow; check structurally impossible cheaply? verify subset of 20000 random + all derived from conics are caps because conic points: any 6 points of a conic form cap (conic line intersection <=2, classical). nucleus sets: {nuc}+5 conic pts: hyperoval subset -> arc subset -> cap; verified by construction being subsets of arcs (reg hyperovals are 10-arcs by V1 census equality + is_arc). So cap-ness is implied. Record a direct check on 20k samples.
import random
rng = random.Random(12345)
sample = rng.sample(sorted(s_nuc), 20000) + rng.sample(sorted(s_conic), 20000)
put('v3_sample_cap_checks', sum(1 for s in sample if is_arc(s)))
assert all(is_arc(s) for s in sample)
# fully affine hyperovals
fully = sum(1 for t in census if all(p < 64 for p in t))
put('v3_fully_affine_hyperovals', fully)
assert fully == 12544

# ---- V4: independent AG(2,8) 6-cap census (chunked by first point if argv[3] given) ----
# blocked masks: for pair (p,q) affine: mask of affine points on line pq
pair_mask = [[0]*64 for _ in range(64)]
for p in range(64):
    for q in range(p+1, 64):
        m = 0
        for L in line_of[p]:
            if q in L:
                for r in L:
                    if r < 64: m |= 1 << r
        pair_mask[p][q] = pair_mask[q][p] = m
FULL = (1 << 64) - 1
p0lo, p0hi = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 64)
tot = con = nuc = comp = mid = pgext = 0
def dfs(depth, start, chosen, blk):
    global tot, con, nuc, comp, mid, pgext
    if depth == 6:
        tot += 1
        key = tuple(chosen)
        if key in s_conic: con += 1; return
        if key in s_nuc: nuc += 1; return
        if blk == FULL:
            comp += 1
            # PG-extendable? any infinity point addable
            for q in range(64, 73):
                blocked_pg = False
                for a2, b2 in combinations(chosen, 2):
                    for L in line_of[a2]:
                        if b2 in L and q in L: blocked_pg = True; break
                    if blocked_pg: break
                if not blocked_pg: pgext += 1; break
            return
        mid += 1; return
    for p in range(start, 64):
        if (blk >> p) & 1: continue
        nb = blk | (1 << p)
        for c in chosen: nb |= pair_mask[p][c]
        chosen.append(p)
        dfs(depth+1, p+1, chosen, nb)
        chosen.pop()
for p0 in range(p0lo, p0hi):
    dfs(1, p0+1, [p0], 1 << p0)
out = {'p0_range': [p0lo, p0hi], 'total': tot, 'conic': con, 'hyperoval_nuc': nuc,
       'complete': comp, 'middle': mid, 'complete_but_pg_ext': pgext,
       'wall_s': round(time.time()-t0, 1)}
res['v4_ag6_census'] = out
json.dump(res, open(sys.argv[5], 'w'), indent=1, sort_keys=True)
json.dump(out, open(sys.argv[4], 'w'), indent=1)
if p0lo == 0 and p0hi == 64:
    assert tot == 4158336 and con == 1279488 and nuc == 1919232 and comp == 959616 and mid == 0 and pgext == 0
    print("VERIFY-INDEP ALL=PASS")
print("VERIFY-INDEP CHUNK:", json.dumps(out))
