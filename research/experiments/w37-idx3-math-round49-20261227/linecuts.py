"""Line-level refinements of r48deep6: for each O6 pair pr and each E[pr]
neutral line j, the 4 points pts = U_pr cap h2[j]; summing their 4 exact
demand-2 equations gives a sound identity sum_l w_l x_l = 8 with
w_l = |h2[l] cap pts|.  Validate all 36 identities on all 37,296 census masks.
Also search for even smaller subsets (pairs of points) of U_pr.
"""
import sys, os, json, collections, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import base_model as M

V = json.load(open(os.path.join(HERE, 'refined_cuts_validation.json')))

def eq_for(pts):
    w = collections.Counter()
    for j in range(372):
        wt = sum(1 for p in M.h2[j] if p in pts)
        if wt:
            w[j] = wt
    return w

cuts = []
for side in ['cutsA', 'cutsB']:
    for c in V[side]:
        pr = tuple(c['pr']); U = set(c['U'])
        for j in M.E_var[pr]:
            pts = set(M.h2[j]) & U
            assert len(pts) == 4
            w = eq_for(pts)
            assert w[j] == 4 and sum(w.values()) == 32  # 4 points * 8 lines each
            cuts.append(dict(side=side, pr=list(pr), Eline=j, pts=sorted(pts), w={str(k): v for k, v in sorted(w.items())}, rhs=8))
print('line-level cuts', len(cuts))
# summarize coefficient patterns by type
ev = {j: pr for pr, js in M.E_var.items() for j in js}
mmv = {j: ab for ab, j in M.MM_var.items()}
type_of = {}
for j in range(372):
    if j in M.pvar: type_of[j] = 'PAIR'
    elif j in ev: type_of[j] = 'E'
    elif j in mmv: type_of[j] = 'MM'
    elif j in M.ZVars: type_of[j] = 'Z'
    elif j in M.svars: type_of[j] = 'S'
for c in cuts:
    pat = collections.Counter()
    for js, wt in c['w'].items():
        pat[(type_of[int(js)], wt)] += 1
    c['pattern'] = {('%s_%d' % k): v for k, v in sorted(pat.items())}
    if c is cuts[0] or c['side'] == 'cutsA' and c['pr'] == [0, 1]:
        print('ex', c['side'], c['pr'], 'Eline', c['Eline'], 'pts', c['pts'], 'pattern', c['pattern'])
print('distinct patterns:')
pats = collections.Counter(tuple(sorted(c['pattern'].items())) for c in cuts)
for p, n in pats.items(): print(n, dict(p))

# validate on all census masks
t0 = time.time()
masks = []
with open(os.path.join(M.ROOT, 'research/experiments/w37-known-anchor-census-round41-20261227/generated_raw_masks.tsv')) as f:
    for line in f:
        if line.startswith('#') or not line.strip(): continue
        _, hx = line.rstrip('\n').split('\t'); masks.append(int(hx, 16))
print('masks', len(masks))
# selected matrix: bool (cand[j] bit in mask)
sel = np.zeros((len(masks), 372), dtype=np.uint8)
for j in range(372):
    bit = M.cand[j]
    # vectorized bit extraction
    arr = np.array([(m >> bit) & 1 for m in masks], dtype=np.uint8)
    sel[:, j] = arr
fails = 0
for c in cuts:
    idx = [int(k) for k in c['w']]
    w = np.array([c['w'][str(k)] for k in idx], dtype=np.int32)
    vals = sel[:, idx] @ w
    bad = int(np.sum(vals != c['rhs']))
    if bad:
        print('FAIL', c['side'], c['pr'], c['Eline'], bad); fails += bad
print('total evaluations', len(masks) * len(cuts), 'failures', fails, 'elapsed', round(time.time() - t0, 2))
json.dump({'cuts': cuts, 'masks': len(masks), 'failures': fails}, open(os.path.join(HERE, 'linecuts_validation.json'), 'w'), indent=1)
