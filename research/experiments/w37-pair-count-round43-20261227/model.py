"""Independent loader/model for fixed-P completion counting (round43).

Reads tracked cnf_meta.json and generated_raw_masks.tsv read-only.
Only scratch/pair-count-round43 is written.
"""
import os, json, hashlib, collections

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
R40 = os.path.join(ROOT, 'research', 'experiments', 'w37-c4-sat-enum-round40-20261227')
R41 = os.path.join(ROOT, 'research', 'experiments', 'w37-known-anchor-census-round41-20261227')

def load_instance():
    meta = json.load(open(os.path.join(R40, 'cnf_meta.json')))
    lines = [list(map(int, l)) for l in meta['lines']]
    cand = list(map(int, meta['cand']))
    dem = list(map(int, meta['dem']))
    nv = meta['nvars']
    assert nv == 372 and len(cand) == nv and len(lines) == 400 and len(dem) == 400
    vp = [lines[cand[j]] for j in range(nv)]
    inc = [[] for _ in range(400)]
    for j, pts in enumerate(vp):
        assert len(pts) == 8 and len(set(pts)) == 8
        for p in pts:
            inc[p].append(j)
    D1 = [p for p in range(400) if dem[p] == 1]
    D2 = [p for p in range(400) if dem[p] == 2]
    D0 = [p for p in range(400) if dem[p] == 0]
    assert len(D1) == 24 and len(D2) == 372 and len(D0) == 4
    # classify by D1 incidence
    hits1 = [sorted(set(pts) & set(D1)) for pts in vp]
    pair_vars = [j for j in range(nv) if len(hits1[j]) == 2]
    sing_vars = [j for j in range(nv) if len(hits1[j]) == 1]
    neut_vars = [j for j in range(nv) if len(hits1[j]) == 0]
    assert len(pair_vars) == 12 and len(sing_vars) == 144 and len(neut_vars) == 216
    # pair lines endpoints in D1 order, verify disjoint D1 pair matching
    d1set = set(D1)
    pair_ends = []
    for j in pair_vars:
        e = tuple(sorted(D1.index(p) for p in hits1[j]))
        pair_ends.append(e)
    flat = [x for e in pair_ends for x in e]
    assert sorted(flat) == list(range(24)), flat
    # pair D2 point-set disjointness
    pair_d2 = [sorted(set(vp[j]) & set(D2)) for j in pair_vars]
    assert sum(len(s) for s in pair_d2) == 72 and len(set(x for s in pair_d2 for x in s)) == 72
    # singleton by endpoint
    sing_by_end = collections.defaultdict(list)
    for j in sing_vars:
        e = D1.index(hits1[j][0])
        sing_by_end[e].append(j)
    assert all(len(sing_by_end[e]) == 6 for e in range(24))
    # block index for each D1 endpoint: pair i owns its two endpoints
    end_to_pair = {}
    for i, e in enumerate(pair_ends):
        for x in e:
            assert x not in end_to_pair
            end_to_pair[x] = i
    # variable index to pair / endpoint
    var_pair = {}
    for j in pair_vars:
        var_pair[j] = ('P', pair_ends[pair_vars.index(j)])
    for j in sing_vars:
        var_pair[j] = ('S', D1.index(hits1[j][0]))
    for j in neut_vars:
        var_pair[j] = ('N', None)
    return dict(meta=meta, lines=lines, cand=cand, dem=dem, vp=vp, inc=inc,
                D0=D0, D1=D1, D2=D2, hits1=hits1, pair_vars=pair_vars,
                sing_vars=sing_vars, neut_vars=neut_vars, pair_ends=pair_ends,
                pair_d2=pair_d2, sing_by_end=dict(sing_by_end),
                end_to_pair=end_to_pair, var_pair=var_pair)

def read_census_table():
    rows = []
    with open(os.path.join(R41, 'pairline_orbit_census_round42.tsv')) as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            p = line.rstrip('\n').split('\t')
            pairs = tuple(int(x) for x in p[3].split(',')) if p[3] else ()
            rows.append(dict(idx=int(p[0]), k=int(p[1]), rep_mask=int(p[2]), rep_pairs=pairs,
                             orbit_size=int(p[4]), known=int(p[5]), count=int(p[6])))
    return rows

def load_known_masks():
    """Return list of (label, 400-bit int full mask, 372-bit var mask)."""
    out = []
    with open(os.path.join(R41, 'generated_raw_masks.tsv')) as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            lab, hx = line.rstrip('\n').split('\t')
            m = int(hx, 16)
            out.append((lab, m))
    return out

def bitmask_of_selected(instance, selected):
    cand = instance['cand']
    m = 0
    for j in selected:
        m |= 1 << cand[j]
    return m

if __name__ == '__main__':
    I = load_instance()
    print('pair_vars', I['pair_vars'])
    print('pair_ends', I['pair_ends'])
    print('pair_d2', I['pair_d2'])
    print('D1', I['D1'])
    print('incidence hist', dict(collections.Counter(len(I['inc'][p]) for p in range(400))))
    print('D2 incidence hist', dict(collections.Counter(len(I['inc'][p]) for p in I['D2'])))
    # validate raw CNF SHA and clauses against incidence model
    raw = open(os.path.join(R40, 'residual.cnf'), 'rb').read()
    sha = hashlib.sha256(raw).hexdigest()
    print('cnf sha matches meta:', sha == I['meta']['cnf_sha256'], sha)
    clauses = []
    for line in raw.decode().splitlines():
        if line.startswith('p '):
            assert line.split() == ['p', 'cnf', '372', '20712']
            continue
        lits = list(map(int, line.split()))
        assert lits[-1] == 0
        clauses.append(lits[:-1])
    kinds = collections.Counter()
    for cl in clauses:
        if len(cl) == 2 and all(x < 0 for x in cl):
            kinds['amo2'] += 1
        elif all(x > 0 for x in cl):
            kinds['pos_alo'] += 1
        elif len(cl) == 3 and all(x < 0 for x in cl):
            kinds['amo3'] += 1
        else:
            kinds['other'] += 1
    print('clause kinds', dict(kinds), 'n', len(clauses))
    rows = read_census_table()
    assert len(rows) == 112
    print('census rows sum orbit sizes', sum(r['orbit_size'] for r in rows), 'known weighted', sum(r['orbit_size']*r['count'] for r in rows))
