"""W(3,7) frame-data loader and exact mod-7 geometry helpers.

Reads the tracked audit input frame_data.txt and the original dual_q7_m2.json.
Symplectic form used here: <x,y> = x0*y2 - x2*y0 + x1*y3 - x3*y1 (mod 7).
All 400 listed lines are verified to be totally isotropic subspaces, and every
orthogonal pair of distinct points lies on exactly one listed line.
"""
import os, json
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
EXP = os.path.join(ROOT, 'research', 'experiments', 'w37-3ovoid-satcl-20261205')
AUDIT = os.path.join(ROOT, 'research', 'experiments', 'w37-frame-pgl-orbit-20261225', 'input')
DATA = os.path.join(AUDIT, 'frame_data.txt')
DUAL = os.path.join(EXP, 'output', 'dual_q7_m2.json')
P = 7

# overlap-3 seed (PSp, matrix order 8)
M_O3 = [[3, 4, 0, 1], [3, 4, 6, 0], [3, 3, 0, 1], [4, 4, 6, 0]]
# overlap-2 seed (GSp similitude factor 2; matrix order 48, projective order 8, M^8 = 5 I)
M_O2 = [[6, 1, 6, 1], [1, 1, 0, 0], [0, 4, 4, 3], [0, 4, 6, 3]]
J = [[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]]


def load_data():
    with open(DATA) as f:
        toks = f.read().split()
    it = iter(toks)
    n, nl, ny = int(next(it)), int(next(it)), int(next(it))
    assert (n, nl, ny) == (400, 400, 100)
    pts = [tuple(int(next(it)) for _ in range(4)) for _ in range(n)]
    lines = [tuple(int(next(it)) for _ in range(8)) for _ in range(nl)]
    y0 = [int(next(it)) for _ in range(ny)]
    assert not list(it), 'trailing data in frame_data.txt'
    return pts, lines, y0


def symp(x, y):
    return sum(x[a] * J[a][b] * y[b] for a in range(4) for b in range(4)) % P


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(4)) % P for j in range(4)] for i in range(4)]


def matvec(M, v):
    return tuple(sum(M[r][c] * v[c] for c in range(4)) % P for r in range(4))


def canon_vec(w):
    """Canonical projective representative: first nonzero coordinate = 1."""
    k = next((i for i in range(4) if w[i] % P != 0), -1)
    if k < 0:
        return None
    f = pow(w[k] % P, -1, P)
    return tuple((x * f) % P for x in w)


def build_geometry():
    pts, lines, y0 = load_data()
    n = len(pts)
    pindex = {tuple(v): i for i, v in enumerate(pts)}
    lset = [frozenset(L) for L in lines]
    assert all(len(s) == 8 for s in lset)
    lop = {}
    for li, L in enumerate(lines):
        for a in range(8):
            for b in range(a + 1, 8):
                key = (min(L[a], L[b]), max(L[a], L[b]))
                assert key not in lop
                lop[key] = li
    # all listed lines are 2D totally isotropic subspaces; all orthogonal pairs covered
    orth = 0
    for p in range(n):
        for q in range(p + 1, n):
            if symp(pts[p], pts[q]) == 0:
                orth += 1
                assert (p, q) in lop, ('orthogonal pair not on a listed line', p, q)
    assert orth == len(lop) == 400 * 28
    for L in lines:
        u, v = pts[L[0]], pts[L[1]]
        span = set()
        for a in range(P):
            for b in range(P):
                if a == 0 and b == 0:
                    continue
                w = tuple((a * u[k] + b * v[k]) % P for k in range(4))
                span.add(canon_vec(w))
        assert span == {pts[x] for x in L}, ('listed line not a projective line', L)
    # matrix M maps each listed line to a listed line
    return pts, lines, y0, lset, lop, pindex


def similitude_info(M):
    """Return (c, projective_order, matrix_order, B) for M^T J M = c J."""
    MT = [[M[c][r] for c in range(4)] for r in range(4)]
    B = mm(mm(MT, J), M)
    i0, j0 = next((i, j) for i in range(4) for j in range(4) if J[i][j] % P != 0)
    c = B[i0][j0] * pow(J[i0][j0], -1, P) % P
    ok = all(B[i][j] % P == c * J[i][j] % P for i in range(4) for j in range(4))
    assert ok, 'M is not a symplectic similitude'
    ident = [[int(i == j) for j in range(4)] for i in range(4)]
    cur = ident
    proj_order = matrix_order = proj_scalar = None
    for k in range(1, 200):
        cur = mm(cur, M)
        diag = [cur[i][i] for i in range(4)]
        if matrix_order is None and cur == ident:
            matrix_order = k
        if proj_order is None and all(cur[i][j] == (diag[0] if i == j else 0) for i in range(4) for j in range(4)):
            proj_order = k
            proj_scalar = diag[0]
        if matrix_order is not None and proj_order is not None:
            break
    assert proj_order is not None and matrix_order is not None
    return dict(B=B, c=c, projective_order=proj_order, matrix_order=matrix_order, M_to_proj_order_scalar=proj_scalar)


def apply_M(M, pts, lines, lset, lop, pindex, line_indices):
    """Return (point permutation, list of image line indices of line_indices) for M."""
    perm = []
    for p, v in enumerate(pts):
        w = canon_vec(matvec(M, v))
        perm.append(pindex[w])
    assert sorted(perm) == list(range(400))
    out = []
    for li in line_indices:
        L = lines[li]
        a, b = perm[L[0]], perm[L[1]]
        key = (min(a, b), max(a, b))
        assert key in lop
        out.append(lop[key])
    return perm, out


def point_loads(lines, selected, n=400):
    c = [0] * n
    for li in selected:
        for p in lines[li]:
            c[p] += 1
    return c


def analyze_seed(name, M, pts, lines, y0, lset, lop, pindex):
    Y0set = set(y0)
    info = similitude_info(M)
    perm, Zall = apply_M(M, pts, lines, lset, lop, pindex, y0)
    Zset = set(Zall)
    assert len(Zset) == 100
    loadsY = point_loads(lines, y0)
    loadsZ = point_loads(lines, sorted(Zset))
    assert all(x == 2 for x in loadsY) and all(x == 2 for x in loadsZ)
    E = sorted(Zset & Y0set)
    Zfree = sorted(Zset - Y0set)
    U = sorted(set(range(400)) - Y0set - Zset)
    lf = point_loads(lines, Zfree)
    D = sorted(p for p in range(400) if lf[p] == 1)
    assert set(lf) == {1, 2}
    assert D == sorted(set().union(*(lset[e] for e in E))), 'deficit set is not union of omitted overlap lines'
    skew = all(not (lset[E[i]] & lset[E[j]]) for i in range(len(E)) for j in range(i + 1, len(E)))
    return dict(name=name, M=M, point_perm=perm, E=E, E_pairwise_skew=skew, Zfull=sorted(Zset),
                Zfree=Zfree, U=U, D=D, loads_Zfree={str(k): v for k, v in sorted(Counter(lf).items())},
                L1_Zfree=sum(abs(x - 2) for x in lf), L2sq_Zfree=sum((x - 2) ** 2 for x in lf),
                overlap=len(E), **info)
