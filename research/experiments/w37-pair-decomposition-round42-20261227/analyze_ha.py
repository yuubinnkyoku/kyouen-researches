import sys, os, collections
sys.path.insert(0, os.path.dirname(__file__))
from lib_residual import analyze, R39, R40
import numpy as np, json

A = analyze()
pvs = [j for j, l in A['pair_vars']]
pi = {j: i for i, j in enumerate(pvs)}
H = np.fromfile(os.path.join(R39, 'Hcand_144x372.u16'), dtype='<u2').reshape(144, 372).astype(int)
# H maps old candidate var index -> new candidate var index presumably. Check permutation rows.
assert all(sorted(H[r].tolist()) == list(range(372)) for r in range(144))
G = []
for r in range(144):
    perm = []
    ok = True
    for q in pvs:
        img = int(H[r, q])
        if img not in pi:
            ok = False; break
        perm.append(pi[img])
    if ok:
        G.append(tuple(perm))
print('rows mapping pairs to pairs', len(G), 'unique', len(set(G)))
Gset = sorted(set(G))
print('distinct G size', len(Gset))
# group generated closure
def comp(a, b): # a after b: a[b[i]]
    return tuple(a[b[i]] for i in range(12))
S = set(Gset)
while True:
    new = set(S)
    for a in S:
        for b in Gset:
            new.add(comp(a, b))
    if len(new) == len(S): break
    S = new
print('closure size', len(S))
# orbits on vertices, pairs, subsets
def orbit_members(seed_set):
    orb = set()
    for g in S:
        orb.add(tuple(sorted(g[i] for i in seed_set)))
    return sorted(orb)

print('vertex orbits', [orbit_members({i}) for i in range(1)])
# classify pairs within/cross and by orbits
for i in range(12):
    print(' vertex', i, 'orbit size', len(orbit_members({i})), 'members', [x[0] for x in orbit_members({i})])
for name, pairlist in [('withinA', [(a,b) for a in range(6) for b in range(a+1,6)]), ('withinB', [(a,b) for a in range(6,12) for b in range(a+1,12)]), ('cross', [(a,b) for a in range(6) for b in range(6,12)])]:
    orbs = []
    seen = set()
    for p in pairlist:
        o = tuple(orbit_members(set(p)))
        if o in seen: continue
        seen.add(o)
        orbs.append(o)
    print(name, 'pairs', len(pairlist), 'num orbits', len(orbs), 'orbits:', [(len(o), o[:3]) for o in orbs])
# H image on vertices: print generators
print('Gset sample:')
for g in Gset[:10]: print(g)
# write S mapping json for later
json.dump([list(g) for g in sorted(S)], open(os.path.join(os.path.dirname(__file__), 'G144_on_pairs.json'), 'w'))
