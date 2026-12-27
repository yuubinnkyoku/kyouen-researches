"""Parse round38/39 residual inputs; validate baseline; expose numpy model."""
from pathlib import Path
import numpy as np, collections
HERE = Path(__file__).resolve().parent

def load():
    tok = open(HERE/'enum_input.txt').read().split()
    it = iter(tok)
    N = int(next(it)); nC4 = int(next(it))
    C4 = [int(next(it)) for _ in range(nC4)]
    candLine = [int(next(it)) for _ in range(N)]
    pts = np.array([[int(next(it)) for _ in range(8)] for _ in range(N)], dtype=np.int32)
    d = np.array([int(next(it)) for _ in range(400)], dtype=np.int32)
    assert int(next(it, -999)) == -999
    pmask = np.zeros((400, N), dtype=np.uint8)
    for j in range(N):
        for p in pts[j]: pmask[p, j] = 1
    Hcand = np.fromfile(HERE/'Hcand_144x372.u16', dtype='<u2').reshape(144, N).astype(np.int32)
    Hpoint = np.fromfile(HERE/'Hpoint_144x400.u16', dtype='<u2').reshape(144, 400).astype(np.int32)
    Hline = np.fromfile(HERE/'H_144x400.u16', dtype='<u2').reshape(144, 400).astype(np.int32)
    return dict(N=N, nC4=nC4, C4=C4, candLine=candLine, pts=pts, d=d, pmask=pmask,
                Hcand=Hcand, Hpoint=Hpoint, Hline=Hline)

def masks_from_tsv(path):
    out = []
    for ln in open(path):
        if not ln.strip(): continue
        r = ln.rstrip('\n').split('\t')
        out.append((int(r[0]), int(r[1], 16), r))
    return out

if __name__ == '__main__':
    M = load()
    d = M['d']
    print('N', M['N'], 'd hist', collections.Counter(d.tolist()))
    print('cand lines anchors?', [c in M['C4'] for c in M['candLine']][:5], 'cand count', len(set(M['candLine'])))
    print('demand sum', d.sum(), 'expected selected', d.sum()//8)
    # H consistency
    Hc = M['Hcand']; Hp = M['Hpoint']; Hl = M['Hline']
    assert all(sorted(Hc[h].tolist()) == list(range(M['N'])) for h in range(144))
    assert all(sorted(Hl[h].tolist()) == list(range(400)) for h in range(144))
    # check H preserves candidate set c and action compatibility with Hline/Hpoint
    cand = M['candLine']
    for h in range(144):
        for j in range(M['N']):
            assert Hl[h][cand[j]] == cand[Hc[h][j]], (h,j)
    # H preserves demands
    for h in range(144):
        for p in range(400):
            assert d[Hp[h][p]] == d[p]
    # H preserves point-line incidence
    pm = M['pmask']
    for h in range(144):
        for j in range(M['N']):
            for p in M['pts'][j]:
                assert pm[Hp[h][p], Hc[h][j]] == 1
    print('H consistency OK')
    import json
    st = json.load(open(HERE/'anchor_stats.json'))
    assert st['C4'] == M['C4'] and st['cand'] == cand and st['d'] == d.tolist()
    all_lines = st['lines']
    assert len(all_lines) == 400 and all(len(L) == 8 for L in all_lines)
    # reconstruct all-line point incidence from anchor_stats and cross-check candidates
    lpts = np.zeros((400, 400), dtype=np.uint8)
    for l, L in enumerate(all_lines):
        for p in L: lpts[p, l] = 1
    for j, l in enumerate(cand):
        for p in M['pts'][j]: assert lpts[p, l] == 1
    base = masks_from_tsv(HERE/'base_out.tsv')
    print('baseline n', len(base))
    # expand full masks and validate loads
    loads_ok = 0
    for idx, m, r in base:
        lines = [l for l in range(400) if (m >> l) & 1]
        assert len(lines) == 100
        assert all(l in lines for l in M['C4'])
        assert all(400 > l >= 0 for l in lines)
        load = lpts[:, lines].sum(axis=1)
        assert (load == 2).all(), (idx, np.unique(load, return_counts=True))
        loads_ok += 1
    print('baseline all valid loads2', loads_ok)
    # H-orbit stats on baseline residual masks
    residual = []
    for idx, m, r in base:
        residual.append(np.array([(m >> cand[j]) & 1 for j in range(M['N'])], dtype=np.uint8))
    residual = np.array(residual)
    print('residual sums hist', collections.Counter(residual.sum(axis=1).tolist()))
    print('Y0 residual pop', int(sum((np.array(residual[0]) * 1).astype(bool))))
    # orbit canonical representatives under Hcand, and stabilizers
    orbs = {}
    for i in range(len(base)):
        x = residual[i]
        best = None
        stab = 0
        for h in range(144):
            y = x[Hc[h]]
            key = y.tobytes()
            if best is None or key < best[0]: best = (key, y)
            if np.array_equal(y, x): stab += 1
        orbs.setdefault(best[0], []).append(i)
    print('distinct H-orbits baseline', len(orbs), 'multiplicity', collections.Counter(len(v) for v in orbs.values()))
    print('stabilizers', collections.Counter(sum(1 for h in range(144) if np.array_equal(residual[i][Hc[h]], residual[i])) for i in range(len(base))))
    # verify canonical representative checks: each canonical rep's orbit members
    print('union sizes', sum(144//sum(1 for h in range(144) if np.array_equal(residual[v[0]][Hc[h]], residual[v[0]])) for v in orbs.values()))
