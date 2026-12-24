"""GF(2) rank and component analysis of the m=4 incidence system.

Rows: 400 point + 400 plane equations (sum free vars = 2, hence = 0 mod 2).
Columns: 300 free lines.  Compute rank over GF(2), nullity, and connected
components of the row-column incidence graph.  If the system splits into small
components, exact enumeration over GF(2) (and lifting) becomes feasible.

    python gf2_rank.py
"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))
import wplane
from extend_cnf import plane_lines_cache

fix = json.load(open(os.path.join(HERE, "output", "dual_q7_m2.json")))
fixed = set(fix["solution"]); q = fix["q"]; m = 4
geo = wplane.build(q); nl = len(geo["iso_lines"]); free = [i for i in range(nl) if i not in fixed]
n = geo["n"]; pl = plane_lines_cache(geo)
nrows = 2*n; ncols = len(free)
M = np.zeros((nrows, ncols), dtype=np.uint8)
for ri, L in enumerate(free):
    for p in geo["iso_lines"][L]:
        M[p, ri] = 1
    for pi in range(n):
        if L in pl[pi]:
            M[n+pi, ri] = 1

# GF(2) rank via Gaussian elimination
A = M.copy()
rank = 0
pivot_cols = []
r = 0
for c in range(ncols):
    # find pivot row
    found = None
    for rr in range(r, nrows):
        if A[rr, c] & 1:
            found = rr; break
    if found is None:
        continue
    A[[r, found]] = A[[found, r]]
    for rr in range(nrows):
        if rr != r and (A[rr, c] & 1):
            A[rr] ^= A[r]
    pivot_cols.append(c)
    r += 1
    if r == nrows: break
rank = r
print("rows", nrows, "cols", ncols)
print("GF(2) rank", rank, "nullity", ncols - rank)
print("num mod-2 solutions", 2**(ncols-rank))

# connected components of bipartite incidence graph (rows+cols)
# edges where M[row,col]=1
parent = list(range(nrows+ncols))
def find(x):
    while parent[x]!=x:
        parent[x]=parent[parent[x]]; x=parent[x]
    return x
def union(a,b):
    ra,rb=find(a),find(b)
    if ra!=rb: parent[ra]=rb
for i in range(nrows):
    for j in range(ncols):
        if M[i,j]&1:
            union(i, nrows+j)
from collections import Counter
comp = Counter()
for v in range(nrows+ncols):
    comp[find(v)] += 1
# component sizes in terms of rows/cols
comps = {}
for i in range(nrows):
    root = find(i)
    comps.setdefault(root, [0,0])
    comps[root][0]+=1
for j in range(ncols):
    root = find(nrows+j)
    comps.setdefault(root, [0,0])
    comps[root][1]+=1
sizes = sorted((rc[0], rc[1]) for rc in comps.values())
print("num components", len(sizes))
print("component (rows,cols) sizes:", sizes)
# save
json.dump({"rows":nrows,"cols":ncols,"gf2_rank":rank,"nullity":ncols-rank,
           "num_components":len(sizes),"components":sizes},
          open(os.path.join(HERE,"output","gf2_rank.json"),"w"), indent=1)
