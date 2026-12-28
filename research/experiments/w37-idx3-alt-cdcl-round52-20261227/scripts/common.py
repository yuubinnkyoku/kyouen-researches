"""Independent loader for round43 verification. Reads tracked inputs read-only."""
import os, json, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
R40 = os.path.join(ROOT, 'research', 'experiments', 'w37-c4-sat-enum-round40-20261227')
R41 = os.path.join(ROOT, 'research', 'experiments', 'w37-known-anchor-census-round41-20261227')
ORBITS = os.path.join(R41, 'pairline_orbit_census_round42.tsv')

def load_meta():
    with open(os.path.join(R40, 'cnf_meta.json')) as f:
        return json.load(f)

def load_orbits():
    rows = []
    with open(ORBITS) as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            p = line.rstrip('\n').split('\t')
            rows.append(dict(idx=int(p[0]), k=int(p[1]), mask=int(p[2]),
                             pairs=p[3], orbit_size=int(p[4]), known=int(p[5]),
                             count=int(p[6])))
    assert len(rows) == 112 and [r['idx'] for r in rows] == list(range(112))
    return rows

def load_masks():
    out = []
    with open(os.path.join(R41, 'generated_raw_masks.tsv')) as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            lab, hx = line.rstrip('\n').split('\t')
            out.append((lab, int(hx, 16)))
    return out

def incidence():
    meta = load_meta()
    lines = [list(map(int, l)) for l in meta['lines']]   # 400 x 8
    cand = list(map(int, meta['cand']))                 # 372
    dem = list(map(int, meta['dem']))                   # 400
    inc = [[] for _ in range(400)]                      # point -> candidate idx
    for j, l in enumerate(cand):
        for p in lines[l]:
            inc[p].append(j)
    pv = [j for j in range(372) if len([p for p in lines[cand[j]] if dem[p] == 1]) == 2]
    assert len(pv) == 12
    return dict(meta=meta, lines=lines, cand=cand, dem=dem, inc=inc, pv=pv)

if __name__ == '__main__':
    A = incidence()
    lines, cand, dem, inc, pv = A['lines'], A['cand'], A['dem'], A['inc'], A['pv']
    print('D1 degrees', collections.Counter(len(inc[p]) for p in range(400) if dem[p] == 1))
    print('D2 degrees', collections.Counter(len(inc[p]) for p in range(400) if dem[p] == 2))
    print('D0 incidences', [len(inc[p]) for p in range(400) if dem[p] == 0][:10])
    typ = collections.Counter(sum(1 for p in lines[cand[j]] if dem[p] == 1) for j in range(372))
    print('candidate types (D1 hits)', typ)
    print('pv', pv)
    print('cand lines of pv', [cand[j] for j in pv])
