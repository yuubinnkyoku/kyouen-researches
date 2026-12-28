"""Fast vectorized validation of all 37296 known masks + fixed-P structure report."""
import os, sys, json, time, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
import numpy as np

t0 = time.time()
I = load_instance()
rows = read_census_table()
print('cnf sha', I['cnf_sha256'], 'clauses', len(I['clauses']))
print('pair_vars', I['pair_vars'])
print('pair_ends', I['pair_ends'])
print('D1', I['D1'])
masks_raw = load_known_masks()
N = len(masks_raw)
labels = [lab for lab, _ in masks_raw]
fulls = [m for _, m in masks_raw]
assert N == 37296
# residual 372-bit selected matrix via bit extraction
cand = I['cand']
X = np.zeros((N, 372), dtype=np.bool_)
for row, full in enumerate(fulls):
    X[row, :] = [(full >> cand[j]) & 1 for j in range(372)]
print('X built', round(time.time()-t0, 2), 'shape', X.shape, 'row sums unique', np.unique(X.sum(axis=1)))
# raw CNF validation vectorized
clauses = I['clauses']
ok = np.ones(N, dtype=np.bool_)
for cl in clauses:
    sat = np.zeros(N, dtype=np.bool_)
    for l in cl:
        if l > 0:
            sat |= X[:, l-1]
        else:
            sat |= ~X[:, -l-1]
    ok &= sat
print('raw CNF violations', int((~ok).sum()), 'elapsed', round(time.time()-t0, 2))
assert ok.all()
# geometry loads check using sparse multiplication over lines
# incidence matrix P x 372 bool -> loads = X.astype(uint8) @ inc.T; do in chunks
inc = np.zeros((400, 372), dtype=np.uint8)
for j, pts in enumerate(I['vp']):
    for p in pts:
        inc[p, j] = 1
dem = np.array(I['dem'], dtype=np.int32)
badloads = 0
for start in range(0, N, 4096):
    loads = X[start:start+4096].astype(np.int16) @ inc.T.astype(np.int16)
    badloads += int((loads != dem[None, :]).any(axis=1).sum())
print('geometry load violations', badloads, 'elapsed', round(time.time()-t0, 2))
assert badloads == 0
# pair mask for each row
pvs = I['pair_vars']
Pbits = X[:, pvs]
weights = np.array([1 << i for i in range(12)], dtype=np.int32)
pms = Pbits.astype(np.int32) @ weights
uniq, cnt = np.unique(pms, return_counts=True)
print('distinct P', len(uniq), 'sum', int(cnt.sum()))
assert len(uniq) == 148
by_p = {int(pm): np.where(pms == pm)[0].tolist() for pm in uniq}
# verify orbit weighted census sum and each P freq vs rep count
weighted = sum(r['orbit_size'] * r['count'] for r in rows)
print('weighted census expected sum', weighted)
freqs = {r['idx']: len(by_p.get(r['rep_mask'], [])) for r in rows if r['known']}
print('known reps frequencies', freqs)
for r in rows:
    if r['known']:
        assert len(by_p.get(r['rep_mask'], [])) == r['count'], r['idx']
# report structure for reps
svs = set(I['sing_vars']); nvs = set(I['neut_vars'])
for idx in [57, 16, 18, 2, 4, 13, 0, 1, 14, 15, 32, 34]:
    r = next(x for x in rows if x['idx'] == idx)
    pm = r['rep_mask']
    rows_i = by_p.get(pm, [])
    p_pairs = [i for i in range(12) if (pm >> i) & 1]
    print('\n=== idx', idx, 'k', r['k'], 'pairs', p_pairs, 'pm', pm, 'expected', r['count'], 'extracted', len(rows_i), 'distinct masks', len(set(tuple(X[i]) for i in rows_i)))
    blocks = collections.OrderedDict()
    for i in rows_i:
        sel = tuple(np.nonzero(X[i])[0].tolist())
        b = tuple(j for j in sel if j in svs)
        n = tuple(j for j in sel if j in nvs)
        blocks.setdefault(b, []).append((labels[i], n))
    for bi, (b, nlist) in enumerate(blocks.items()):
        print(' block', bi, 'singletons(endpoint,var):', [(I['var_pair'][j][1], j) for j in b])
        print('   neutral completions', len(nlist), [lab for lab, _ in nlist])
        if idx == 57:
            for lab, n in nlist:
                print('    ', lab, 'neut=', n)
    if idx == 57:
        for i in rows_i:
            sel = tuple(np.nonzero(X[i])[0].tolist())
            print(' model', labels[i], 'singletons(endpoint,var)=', sorted((I['var_pair'][j][1], j) for j in sel if j in svs), 'neut=', sorted(j for j in sel if j in nvs))
np.save(os.path.join(OUT, 'known_X.npy'), X)
np.save(os.path.join(OUT, 'known_pms.npy'), pms)
print('elapsed', round(time.time()-t0, 2))
