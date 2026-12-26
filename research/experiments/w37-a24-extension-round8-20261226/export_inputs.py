import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'research/experiments/w37-3ovoid-plane-20261205'))
import wplane
W = wplane.build(7)
lines = [sorted(L) for L in W['iso_lines']]
D = json.load(open(os.path.join(HERE, 'setup_data.json')))
with open(os.path.join(HERE, 'geom.txt'), 'w') as f:
    for L in lines:
        f.write(' '.join(map(str, L)) + '\n')

def loads(C):
    L = [400 and 0]*400
    for li in C:
        for p in lines[li]:
            L[p] += 1
    return L
def hist(L):
    h = {}
    for x in L: h[x] = h.get(x, 0) + 1
    return h

# A orientation: C0_A size200
A = D['A']; R = D['R']
for tag, arr, fn in [('A', A, 'target_A.txt'), ('R', R, 'target_R.txt'), ('R', R, 'forbid_A.txt'), ('A', A, 'forbid_R.txt'), ('C0_A', D['C0_A'], 'C0_A.txt')]:
    open(os.path.join(HERE, fn), 'w').write('\n'.join(map(str, arr)) + '\n')

# R orientation: C0_R size201 -> choose best size200 by removing one movable-old line, and write top candidates
C0R = set(D['C0_R'])
best = None
rows = []
for x in sorted(C0R - set(R)):
    C = sorted(C0R - {x})
    L = loads(C)
    E = sum((v-4)**2 for v in L)
    rows.append((E, x, hist(L)))
rows.sort()
for E, x, h in rows[:10]:
    print('R size200 by removing', x, 'E', E, 'hist', h)
bestE, bestx, _ = rows[0]
C0R200 = sorted(C0R - {bestx})
open(os.path.join(HERE, 'C0_R200.txt'), 'w').write('\n'.join(map(str, C0R200)) + '\n')
D['C0_R200'] = C0R200; D['C0_R200_removed'] = bestx; D['C0_R200_E'] = bestE
json.dump(D, open(os.path.join(HERE, 'setup_data.json'), 'w'))
print('best R start E', bestE)
