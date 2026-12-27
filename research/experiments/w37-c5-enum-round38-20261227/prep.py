#!/usr/bin/env python3
"""Round38 task-182: independent clean-room prep for anchored induced-C5 residual completion.
Writes only under scratch/c5-enum-round38. Reads tracked geometry builder read-only.
"""
import sys, json, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'research/experiments/w37-global-spreads-round30-20261227'))
from geom30 import build
t0 = time.time()
geo = build()
lines = [tuple(int(x) for x in L) for L in geo['lines']]
through = [list(x) for x in geo['through']]
assert len(lines) == 400 and all(len(L) == 8 for L in lines)
# line intersection graph: share a point (distinct lines meet in 0 or 1 point)
adj = [0]*400
lps = [set(L) for L in lines]
for a in range(400):
    for b in range(a+1, 400):
        if len(lps[a] & lps[b]) == 1:
            adj[a] |= 1 << b
            adj[b] |= 1 << a
assert all(x.bit_count() == 56 for x in adj)
# tracked Y0, verified against round37 outer_apply seed and round36 results
Y0_HEX = '308a1051884806446242422070280c1419820486216120282442508c0d408424825111301094848454050480104204010181'
y0 = int(Y0_HEX, 16)
assert y0.bit_count() == 100 and y0 >> 400 == 0
ys = [l for l in range(400) if (y0 >> l) & 1]
load0 = [0]*400
for l in ys:
    for p in lines[l]:
        load0[p] += 1
assert load0 == [2]*400, 'Y0 not valid 2-cover in cleanroom geom'
# cross-check seed hex from tracked outer file
outer_seed = (ROOT / 'research/experiments/w37-outer-pgsp-round37-20261227/out/outer_apply.json').read_text()
assert Y0_HEX in outer_seed
# Find induced C5s inside Y0, lexicographically smallest sorted vertex tuple. Triangle-free cover, so
# enumerate a<b<c<d<e and check adjacency pattern is a 5-cycle (each vertex degree2 inside tuple).
ysset = set(ys)
cycles = []
# DFS paths anchored at smallest vertex a; then canonical sorted only when min==a
for a in ys:
    for b in ys:
        if b <= a or not ((adj[a] >> b) & 1): continue
        for c in ys:
            if c <= a or c == b or not ((adj[b] >> c) & 1): continue
            if (adj[a] >> c) & 1: continue  # no chord from a to c
            for d in ys:
                if d <= a or d in (b, c) or not ((adj[c] >> d) & 1): continue
                if (adj[b] >> d) & 1 or (adj[a] >> d) & 1: continue
                for e in ys:
                    if e <= a or e in (b, c, d) or not ((adj[d] >> e) & 1): continue
                    if not ((adj[e] >> a) & 1): continue
                    if (adj[e] >> b) & 1 or (adj[e] >> c) & 1: continue
                    if len({a,b,c,d,e}) == 5:
                        cycles.append((a,b,c,d,e))
# also make sure canonical orientation picks every cycle exactly once: a minimal and clockwise neighbor sorted
# above conditions allow both directions from minimal a; with a minimal, b<c one neighbor of a; each cycle yields two paths b,c or c,b; but requirement b<c? not enforced b<c; add comparison of two neighbors not needed; dedupe sets for count
cyc_sets = sorted({tuple(sorted(c)) for c in cycles})
print('induced C5s inside Y0: directed paths', len(cycles), 'unique vertex sets', len(cyc_sets), flush=True)
assert len(cyc_sets) > 0
# verify each candidate cycle via edge count inside tuple = 5 and induced degrees all 2
for cy in cyc_sets:
    assert all(((adj[cy[i]] >> cy[j]) & 1) for i in range(5) for j in range(5) if i != j) == False
    assert sum((adj[u] >> v) & 1 for i,u in enumerate(cy) for v in cy[i+1:]) == 5
# pick lexicographically first induced cycle (vertex set); orient via graph traversal to cyclic order
cyc = cyc_sets[0]
# recover cyclic order
order = [cyc[0]]
nb = [v for v in cyc if (adj[cyc[0]] >> v) & 1]
assert len(nb) == 2
order.append(nb[0])
while len(order) < 5:
    cur = order[-1]
    nxt = [v for v in cyc if v not in order and ((adj[cur] >> v) & 1)]
    assert len(nxt) == 1, (cyc, order, nxt)
    order.append(nxt[0])
assert (adj[order[-1]] >> order[0]) & 1
order = tuple(order)
print('chosen induced C5 cyclic order', order, 'sorted', tuple(sorted(order)), flush=True)
# verify anchor edges and nonedges
for i in range(5):
    for j in range(5):
        if i == j: continue
        actual = bool((adj[order[i]] >> order[j]) & 1)
        expected = (j == (i+1)%5 or i == (j+1)%5)
        assert actual == expected, (i,j,actual,expected)
# anchor load contributions and saturated points
sat = []
for i in range(5):
    inter = set(lines[order[i]]) & set(lines[order[(i+1)%5]])
    assert len(inter) == 1
    sat.append(next(iter(inter)))
assert len(set(sat)) == 5
anchor_load = [0]*400
for l in order:
    for p in lines[l]:
        anchor_load[p] += 1
assert all(anchor_load[p] == 2 for p in sat)
one_pts = [p for p in range(400) if anchor_load[p] == 1]
zero_pts = [p for p in range(400) if anchor_load[p] == 0]
print('sat points', sat, 'load1', len(one_pts), 'load0', len(zero_pts), flush=True)
assert len(sat) == 5 and len(one_pts) == 30 and len(zero_pts) == 365
assert sum(anchor_load) == 40
anchor = set(order)
# candidates: not anchor, and avoid every saturated (already load2) point
cand = []
for l in range(400):
    if l in anchor: continue
    if any(p in sat for p in lines[l]): continue
    cand.append(l)
print('candidates N', len(cand), flush=True)
# residual demands equal 2 - anchor_load at all points, but only points with demand > 0 can be hit
d = [2 - anchor_load[p] for p in range(400)]
assert sum(d) == 760
for l in cand:
    for p in lines[l]:
        assert d[p] > 0, (l, p, d[p])
assert all(d[p] == 0 for p in sat)
# verify counts of incidences/demands
assert sum(d[p] for p in range(400) if d[p] > 0) == 760
# sanity: residual lines needed = 95 since 8*95=760
# Also confirm Y0 itself contains anchor so its residual selection is a valid solution to residual model
assert all((y0 >> l) & 1 for l in order)
y0_res = [j for j, l in enumerate(cand) if (y0 >> l) & 1]
assert len(y0_res) == 95
check = [0]*400
for l in order: 
    for p in lines[l]: check[p] += 1
for j in y0_res:
    for p in lines[cand[j]]: check[p] += 1
assert check == [2]*400
print('Y0 residual valid: selected', len(y0_res), 'demands check all2; elapsed', round(time.time()-t0,2), flush=True)
# save compact json used by CP-SAT/hint scripts
out = dict(anchor_order=list(order), anchor_sorted=list(sorted(order)), sat=sat,
           one_pts=one_pts, cand=cand, d=d, y0_hex=Y0_HEX, y0_res=y0_res,
           lines=[list(L) for L in lines], adj=[str(a) for a in adj],
           cycles_in_Y0_count=len(cyc_sets), seconds=round(time.time()-t0,3))
(HERE/'stats.json').write_text(json.dumps(out, indent=1))
# C++ backtracker input format: N nAnchor, anchor lines, candidate lines, 8 points per candidate, demands d[400]
with (HERE/'residual_input.txt').open('w') as f:
    f.write(f'{len(cand)} 5\n')
    f.write(' '.join(map(str, order)) + '\n')
    for l in cand:
        f.write(str(l) + '\n')
    for l in cand:
        f.write(' '.join(map(str, lines[l])) + '\n')
    f.write(' '.join(map(str, d)) + '\n')
# hint candidate indices for C++ ordering, one per line
(HERE/'y0_residual_indices.txt').write_text('\n'.join(map(str, y0_res)) + '\n')
print('PREP_DONE elapsed', round(time.time()-t0,3), flush=True)
