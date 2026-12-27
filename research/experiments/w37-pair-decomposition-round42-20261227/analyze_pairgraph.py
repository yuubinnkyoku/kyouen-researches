import sys, os, collections
sys.path.insert(0, os.path.dirname(__file__))
from lib_residual import analyze
import numpy as np

A = analyze()
lines = A['lines']; cand = A['cand']; dem = A['dem']
pvs = [j for j, l in A['pair_vars']]
svs = [j for j, l in A['sing_vars']]
nvs = [j for j, l in A['neut_vars']]
pi = {q: i for i, q in enumerate(pvs)}
pair_pts = {q: set(lines[cand[q]]) for q in pvs}
D2 = set(A['D2'])

def met_at_D2(j):
    pts = set(lines[cand[j]]) & D2
    return tuple(sorted(pi[q] for q in pvs if pts & (pair_pts[q] & D2)))

# Singleton relations own -> other
print('Singleton: own pair -> other pair met at D2 (counts per own pair over its12 singles)')
sing_map = collections.defaultdict(list)
for j in svs:
    u = A['line_hits_D1'][j][0]
    own = [q for q in pvs if u in pair_pts[q]][0]
    m = [x for x in met_at_D2(j)]
    assert len(m) == 1, (j, m)
    sing_map[pi[own]].append(m[0])
for i in range(12):
    print(' own', i, '-> other counts', dict(sorted(collections.Counter(sing_map[i]).items())))
# Neutral meet sets
sets = collections.Counter()
for j in nvs:
    sets[met_at_D2(j)] += 1
print('Neutral meet sets counts:')
for k, v in sorted(sets.items(), key=lambda kv: (len(kv[0]), kv[0])):
    print(' ', k, v)
# Check whether meet-set sizes2 form edges maybe graph
print('number neutral meet sets', len(sets))
# check which pairlines co-occur with which in neutral sets
co = np.zeros((12, 12), int)
for s, c in sets.items():
    for a in s:
        for b in s:
            if a != b: co[a, b] += c
print('cooccurrence matrix neutral:')
print(co)
# For each singleton line belongs to endpoint; list endpoints and their other-pair
# Print H action? later
