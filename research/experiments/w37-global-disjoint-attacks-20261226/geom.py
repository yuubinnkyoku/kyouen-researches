"""Self-contained W(3,7) frame-data loader + Y0 / Zfree construction."""
import os, json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
FRAME = os.path.join(ROOT, 'research', 'experiments', 'w37-frame-pgl-orbit-20261225', 'input', 'frame_data.txt')


def load():
    with open(FRAME) as f:
        tok = f.read().split()
    it = iter(tok)
    n, nl, ny = int(next(it)), int(next(it)), int(next(it))
    assert (n, nl, ny) == (400, 400, 100)
    pts = [tuple(int(next(it)) for _ in range(4)) for _ in range(n)]
    lines = [tuple(int(next(it)) for _ in range(8)) for _ in range(nl)]
    y0 = [int(next(it)) for _ in range(ny)]
    assert not list(it)
    return pts, lines, y0


def data():
    pts, lines, y0 = load()
    lset = [frozenset(L) for L in lines]
    assert all(len(s) == 8 for s in lset)
    A = np.zeros((400, 400), dtype=np.int32)
    for li in range(400):
        for p in lset[li]:
            A[p, li] = 1
    plines = [np.flatnonzero(A[p]).tolist() for p in range(400)]
    assert all(len(x) == 8 for x in plines)
    Y0 = set(y0)
    yload = A[:, y0].sum(axis=1)
    assert (yload == 2).all()
    # two overlap-2 images: derive from M2
    return dict(pts=pts, lines=lines, lset=lset, A=A, plines=plines, Y0=Y0, y0=y0)


def apply_M(M, only=None):
    d = data()
    pts = d['pts']; lines = d['lines']; lset = d['lset']; A = d['A']
    # canonical vector maps
    P = 7
    pindex = {v: i for i, v in enumerate(pts)}
    perm = []
    for v in pts:
        w = tuple(sum(M[r][c] * v[c] for c in range(4)) % P for r in range(4))
        k = next(i for i in range(4) if w[i] != 0)
        f = pow(w[k], -1, P)
        cw = tuple((x * f) % P for x in w)
        perm.append(pindex[cw])
    assert sorted(perm) == list(range(400))
    pl = [np.flatnonzero(A[q]).tolist() for q in range(400)]
    # line index lookup by point pair
    m = {}
    for li, L in enumerate(lines):
        for a in range(8):
            for b in range(a + 1, 8):
                m[(min(L[a], L[b]), max(L[a], L[b]))] = li
    out = {}
    for li in (range(400) if only is None else only):
        L = lines[li]
        a, b = perm[L[0]], perm[L[1]]
        out[li] = m[(min(a, b), max(a, b))]
    return perm, out


M_O2 = [[6, 1, 6, 1], [1, 1, 0, 0], [0, 4, 4, 3], [0, 4, 6, 3]]


def zfree_seed():
    d = data()
    Y0 = d['Y0']
    _, img = apply_M(M_O2, only=Y0)
    Z = set(img.values())
    assert len(Z) == 100
    # verify Z is 2-cover
    assert (d['A'][:, sorted(Z)].sum(axis=1) == 2).all()
    E = sorted(Z & Y0)
    Zfree = sorted(Z - Y0)
    U = sorted(set(range(400)) - Y0 - Z)
    assert E == [103, 117] and len(Zfree) == 98 and len(U) == 202
    return d, Zfree, U, E


def loads(sel):
    d = data()
    v = np.zeros(400, dtype=np.int32)
    for li in sel:
        v[list(d['lines'][li])] += 1
    return v


def check_cover(sel):
    """Return dict of verification checks for a candidate 100-line set."""
    d = data()
    lines = d['lines']; lset = d['lset']; Y0 = d['Y0']
    S = list(sel)
    ld = [0] * 400
    for li in S:
        for p in lines[li]:
            ld[p] += 1
    ys = [0] * 400
    for li in Y0:
        for p in lines[li]:
            ys[p] += 1
    checks = {
        'size_100_distinct': len(S) == 100 and len(set(S)) == 100,
        'indices_0_399': all(isinstance(x, int) and 0 <= x < 400 for x in S),
        'disjoint_Y0': len(set(S) & Y0) == 0,
        'point_loads_all_2': all(x == 2 for x in ld),
        'Y0_loads_all_2': all(x == 2 for x in ys),
    }
    return all(checks.values()), checks


if __name__ == '__main__':
    d, Zfree, U, E = zfree_seed()
    ld = loads(Zfree)
    print('E', E, 'Zfree', len(Zfree), 'U', len(U), 'loads', {int(k): int(v) for k, v in zip(*np.unique(ld, return_counts=True))})
    print('A rank', np.linalg.matrix_rank(d['A'].astype(float)))
    free = sorted(set(Zfree) | set(U))
    Af = d['A'][:, free]
    print('A_free rank', np.linalg.matrix_rank(Af.astype(float)))
