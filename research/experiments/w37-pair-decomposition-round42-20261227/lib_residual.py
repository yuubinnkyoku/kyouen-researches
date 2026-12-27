"""Shared loading/analysis helpers for pair-decomposition task-201.

Reads tracked inputs read-only. All outputs stay under scratch/pair-decomp-round42.
"""
import json, os, collections
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
R40 = os.path.join(ROOT, 'research', 'experiments', 'w37-c4-sat-enum-round40-20261227')
R41 = os.path.join(ROOT, 'research', 'experiments', 'w37-known-anchor-census-round41-20261227')
R39 = os.path.join(ROOT, 'research', 'experiments', 'w37-c4-sym-round39-20261227')
R37 = os.path.join(ROOT, 'research', 'experiments', 'w37-c4-anchor-round37-20261227')

def load_meta():
    with open(os.path.join(R40, 'cnf_meta.json')) as f:
        return json.load(f)

def load_masks():
    """Return list of (label, 400-bit int mask) for all 37296 known census masks."""
    out = []
    with open(os.path.join(R41, 'generated_raw_masks.tsv')) as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            lab, hx = line.rstrip('\n').split('\t')
            out.append((lab, int(hx, 16)))
    return out

def analyze():
    meta = load_meta()
    lines = [list(map(int, l)) for l in meta['lines']]  # 400 lines x 8 points
    cand = list(map(int, meta['cand']))                 # 372 line ids
    dem = np.array(meta['dem'], dtype=int)               # demand per point, len 400
    D1 = [p for p in range(400) if dem[p] == 1]
    D2 = [p for p in range(400) if dem[p] == 2]
    D0 = [p for p in range(400) if dem[p] == 0]
    d1idx = {p: i for i, p in enumerate(D1)}
    d2idx = {p: i for i, p in enumerate(D2)}
    # line incidence on points
    line_hits_D1 = [[p for p in lines[l] if dem[p] == 1] for l in cand]
    line_hits_D2 = [[p for p in lines[l] if dem[p] == 2] for l in cand]
    line_hits_D0 = [[p for p in lines[l] if dem[p] == 0] for l in cand]
    pair_vars = [(i, l) for i, l in enumerate(cand) if len(line_hits_D1[i]) == 2]
    sing_vars = [(i, l) for i, l in enumerate(cand) if len(line_hits_D1[i]) == 1]
    neut_vars = [(i, l) for i, l in enumerate(cand) if len(line_hits_D1[i]) == 0]
    return dict(meta=meta, lines=lines, cand=cand, dem=dem, D0=D0, D1=D1, D2=D2,
                d1idx=d1idx, d2idx=d2idx, line_hits_D1=line_hits_D1,
                line_hits_D2=line_hits_D2, line_hits_D0=line_hits_D0,
                pair_vars=pair_vars, sing_vars=sing_vars, neut_vars=neut_vars)

if __name__ == '__main__':
    A = analyze()
    meta, lines, cand, dem = A['meta'], A['lines'], A['cand'], A['dem']
    print('nvars', meta['nvars'], 'nclauses', meta['nclauses'])
    print('D0', A['D0'])
    print('D1', A['D1'])
    print('len D2', len(A['D2']))
    print('pair_vars', len(A['pair_vars']), 'sing_vars', len(A['sing_vars']), 'neut_vars', len(A['neut_vars']))
    pv = [i for i, l in A['pair_vars']]
    print('pair var indices', pv)
    # expected mapping from task
    exp = {3:(0,6),7:(1,15),19:(2,14),22:(3,17),34:(4,16),40:(5,13),48:(7,23),110:(8,22),171:(9,21),233:(10,20),247:(11,19),364:(12,18)}
    for i,(j,l) in enumerate(A['pair_vars']):
        ends = tuple(A['d1idx'][p] for p in A['line_hits_D1'][j])
        d2pts = A['line_hits_D2'][j]
        print(f'pair{j} line{l} ends{sorted(ends)} expected{exp[j]} D2={d2pts} nD0={len(A["line_hits_D0"][j])}')
    # singleton per D1 point
    sing_by_end = collections.defaultdict(list)
    for j, l in A['sing_vars']:
        e = A['d1idx'][A['line_hits_D1'][j][0]]
        sing_by_end[e].append(j)
    print('singles per D1 point', {k:len(v) for k,v in sorted(sing_by_end.items())})
    # D2 point incidence counts over all candidates, and by type
    inc = collections.defaultdict(list)
    for j,l in enumerate(cand):
        for p in A['line_hits_D2'][j]:
            inc[p].append(j)
    cnt = collections.Counter(len(v) for v in inc.values())
    print('D2 candidate incidence count histogram', dict(sorted(cnt.items())))
    # degrees split by type
    def typ(j):
        return len(A['line_hits_D1'][j])
    for p in A['D2']:
        t = collections.Counter(typ(j) for j in inc[p])
        # print unusual ones: incidence6 or points hit by pair lines?
        pass
    bydeg = collections.defaultdict(list)
    for p in A['D2']:
        bydeg[(len(inc[p]), tuple(sorted(collections.Counter(typ(j) for j in inc[p]).items())))].append(p)
    for k,v in sorted(bydeg.items()):
        print('D2 group deg/typecounts', k, 'count', len(v), 'sample', v[:8])
    # pair line D2 overlaps
    psets = {j: set(A['line_hits_D2'][j]) for j,l in A['pair_vars']}
    print('pair-line pairwise D2 intersections:')
    pvs = [j for j,l in A['pair_vars']]
    for a in range(len(pvs)):
        for b in range(a+1,len(pvs)):
            inter = psets[pvs[a]] & psets[pvs[b]]
            if inter: print(' ', pvs[a], pvs[b], sorted(inter))
    # also pair-line candidate var intersections in general (D2 points)
    # full model count from masks
    masks = load_masks()
    print('masks', len(masks))
    pidx = {j:i for i,j in enumerate(pvs)}
    maskset = np.zeros((len(masks), 372), dtype=np.uint8)
    for r,(lab,m) in enumerate(masks):
        for j in range(372):
            if (m >> cand[j]) & 1: maskset[r,j] = 1
    print('row sums', collections.Counter(maskset.sum(axis=1).tolist()))
    print('pair counts per mask', collections.Counter(maskset[:,pvs].sum(axis=1).tolist()))
    freqs = collections.Counter()
    for r in range(len(masks)):
        pm = 0
        for i,j in enumerate(pvs):
            if maskset[r,j]: pm |= 1 << i
        freqs[pm] += 1
    print('distinct pair subsets', len(freqs), 'freq hist', dict(sorted(collections.Counter(freqs.values()).items())))
