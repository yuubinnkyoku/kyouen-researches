"""Using the best (order 56) symplectic matrix found, compute its orbit
decomposition on the 400 lines, and check whether Y0 and the free-line set
are unions of line orbits (which would enable orbit-level m=4 search).

    python orbit_analysis.py
"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "w37-3ovoid-plane-20261205"))
import wplane

fix = json.load(open(os.path.join(HERE, "output", "dual_q7_m2.json")))
Y = set(fix["solution"])
q = fix["q"]
geo = wplane.build(q)
lines = geo["iso_lines"]
nlines = len(lines)
idx_line = {frozenset(L): i for i, L in enumerate(lines)}

M = np.load(os.path.join(HERE, "output", "singer_M3.npy"))
def apply_M_pt(M, p_vec):
    return wplane.canon(list((M @ np.array(p_vec, dtype=int)) % q), q)
pts = geo["pts"]; pidx = {p:i for i,p in enumerate(pts)}

# point permutation
pt_perm = []
for p in pts:
    pt_perm.append(pidx[apply_M_pt(M, list(p))])

# line permutation: map each line's point set
def map_line_points(L):
    new = sorted(pidx[apply_M_pt(M, list(pts[p]))] for p in L)
    fs = frozenset(new)
    return idx_line[fs]

line_perm = [map_line_points(L) for L in lines]

# order of line perm
cur = line_perm[:]; order=1
while not all(cur[i]==i for i in range(nlines)):
    cur = [line_perm[cur[i]] for i in range(nlines)]
    order += 1
    if order > nlines+5: break
print("line perm order:", order)

# orbits on lines
visited=[False]*nlines; orbits=[]
for i in range(nlines):
    if visited[i]: continue
    orb=[]; j=i
    while not visited[j]:
        visited[j]=True; orb.append(j); j=line_perm[j]
    orbits.append(orb)
print("num line orbits:", len(orbits))
print("line orbit sizes:", sorted(set(len(o) for o in orbits)))

# is Y0 a union of line orbits?
Y_orbits = [o for o in orbits if set(o) <= Y or set(o) & Y == set()]
y_union = all((set(o) <= Y) or (set(o).isdisjoint(Y)) for o in orbits)
print("Y0 is union of line orbits:", y_union)
# how many orbits are fully inside Y0
full_in_Y = sum(1 for o in orbits if set(o) <= Y)
print("orbits fully in Y0:", full_in_Y, "of", len(orbits))

# free lines
free = [i for i in range(nlines) if i not in Y]
free_union = all((set(o) <= set(free)) or (set(o).isdisjoint(free)) for o in orbits)
print("free set is union of line orbits:", free_union)

rec = {"line_perm_order": order, "num_line_orbits": len(orbits),
       "line_orbit_sizes": sorted(len(o) for o in orbits),
       "Y0_union_of_orbits": y_union, "free_union_of_orbits": free_union,
       "orbits_fully_in_Y0": full_in_Y}
json.dump(rec, open(os.path.join(HERE, "output", "orbit_analysis.json"), "w"), indent=1)
print("saved")
