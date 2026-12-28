"""Round44 independent loader and validator for fixed-P completion counting.

Reads tracked residual CNF/census read-only. Writes nothing here.
"""
import os, json, hashlib, collections

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
R40 = os.path.join(ROOT, 'research', 'experiments', 'w37-c4-sat-enum-round40-20261227')
R41 = os.path.join(ROOT, 'research', 'experiments', 'w37-known-anchor-census-round41-20261227')
OUT = os.path.join(ROOT, 'scratch', 'pair-count-round44')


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
    hits1 = [sorted(set(pts) & set(D1)) for pts in vp]
    pair_vars = [j for j in range(nv) if len(hits1[j]) == 2]
    sing_vars = [j for j in range(nv) if len(hits1[j]) == 1]
    neut_vars = [j for j in range(nv) if len(hits1[j]) == 0]
    assert len(pair_vars) == 12 and len(sing_vars) == 144 and len(neut_vars) == 216
    d1set = set(D1)
    pair_ends = []
    for j in pair_vars:
        e = tuple(sorted(D1.index(p) for p in hits1[j]))
        pair_ends.append(e)
    flat = [x for e in pair_ends for x in e]
    assert sorted(flat) == list(range(24)), flat
    pair_d2 = [sorted(set(vp[j]) & set(D2)) for j in pair_vars]
    assert sum(len(s) for s in pair_d2) == 72 and len(set(x for s in pair_d2 for x in s)) == 72
    sing_by_end = collections.defaultdict(list)
    for j in sing_vars:
        e = D1.index(hits1[j][0])
        sing_by_end[e].append(j)
    assert all(len(sing_by_end[e]) == 6 for e in range(24))
    end_to_pair = {}
    for i, e in enumerate(pair_ends):
        for x in e:
            assert x not in end_to_pair
            end_to_pair[x] = i
    var_pair = {}
    for j in pair_vars:
        var_pair[j] = ('P', pair_vars.index(j))
    for j in sing_vars:
        var_pair[j] = ('S', D1.index(hits1[j][0]))
    for j in neut_vars:
        var_pair[j] = ('N', None)
    # raw residual CNF independently parsed and hash checked
    raw = open(os.path.join(R40, 'residual.cnf'), 'rb').read()
    sha = hashlib.sha256(raw).hexdigest()
    assert sha == meta['cnf_sha256'], (sha, meta['cnf_sha256'])
    clauses = []
    for line in raw.decode().splitlines():
        if line.startswith('p ') or not line.strip():
            continue
        lits = list(map(int, line.split()))
        assert lits[-1] == 0
        clauses.append(lits[:-1])
    assert len(clauses) == meta['nclauses'] == 20712
    return dict(meta=meta, lines=lines, cand=cand, dem=dem, vp=vp, inc=inc,
                D0=D0, D1=D1, D2=D2, hits1=hits1, pair_vars=pair_vars,
                sing_vars=sing_vars, neut_vars=neut_vars, pair_ends=pair_ends,
                pair_d2=pair_d2, sing_by_end=dict(sing_by_end),
                end_to_pair=end_to_pair, var_pair=var_pair,
                clauses=clauses, cnf_sha256=sha)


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
    out = []
    with open(os.path.join(R41, 'generated_raw_masks.tsv')) as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            lab, hx = line.rstrip('\n').split('\t')
            out.append((lab, int(hx, 16)))
    return out


def check_model(I, sel):
    """Validate a 0-based selected var index set against full 2-cover demands."""
    sel = set(sel)
    if len(sel) != 96:
        return False, 'size=%d' % len(sel)
    loads = [0] * 400
    for j in sel:
        assert 0 <= j < 372
        for p in I['vp'][j]:
            loads[p] += 1
    if any(loads[p] != I['dem'][p] for p in range(400)):
        bad = [(p, loads[p], I['dem'][p]) for p in range(400) if loads[p] != I['dem'][p]]
        return False, 'bad loads %s' % bad[:5]
    # raw CNF directly too
    for cl in I['clauses']:
        if not any((l > 0 and (l - 1) in sel) or (l < 0 and (-l - 1) not in sel) for l in cl):
            return False, 'clause violated %s' % cl
    return True, 'ok'


def p_of_sel(I, sel):
    pm = 0
    sel = set(sel)
    for i, j in enumerate(I['pair_vars']):
        if j in sel:
            pm |= 1 << i
    return pm


def extract_known_for_p(I, pm):
    """Return list of (label, sel tuple, block tuple, neutral tuple) for known masks with pair mask pm."""
    out = []
    for lab, full in load_known_masks():
        sel = tuple(j for j in range(372) if (full >> I['cand'][j]) & 1)
        if p_of_sel(I, sel) == pm:
            out.append((lab, sel, tuple(sorted(j for j in sel if j in set(I['sing_vars']))),
                        tuple(sorted(j for j in sel if j in set(I['neut_vars'])))))
    return out
