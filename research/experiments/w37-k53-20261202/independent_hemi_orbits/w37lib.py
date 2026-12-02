"""Independent rebuild of W(3,7) inside the *same* point labelling as the board
file used by the w37-k53 experiment, plus explicit Sp(4,7) generators.

Model (matches independent_orbits_fix/SUMMARY.md §1):
  points = 1-dim subspaces of F_7^4, canonical representative = first nonzero
           entry equal to 1, point ids assigned in increasing base-7 value of
           that representative (0..399).
  lines  = totally isotropic 2-spaces for
           B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 over F_7 (q = 7).

Nothing here is imported from the earlier experiments except the raw board file
(which is *checked* against the rebuild) and the JSON of the six 4-ovoids.
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path

Q = 7
N = 4
NPOINTS = 400
NLINES = 400

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
BOARD_FILE = EXP / "independent_dfs" / "w37_board.txt"
BOARD_FILE_ALT = EXP / "independent_m3_partitions" / "board_w37.txt"
FOUR_OVOIDS = EXP / "independent_m4_construct" / "four_ovoids.json"


# ---------------------------------------------------------------- field ops
def canon(v):
    """canonical representative of the 1-dim subspace spanned by v (v != 0)."""
    for c in v:
        if c % Q:
            inv = pow(c % Q, -1, Q)
            return tuple((x * inv) % Q for x in v)
    raise ValueError("zero vector")


def index_of(v):
    return sum(c * (Q ** (N - 1 - i)) for i, c in enumerate(v))


def build_points():
    """all 400 points, as canonical tuples, in increasing base-7 value order."""
    seen = {}
    for v in itertools.product(range(Q), repeat=N):
        if not any(v):
            continue
        c = canon(v)
        seen[index_of(c)] = c
    assert len(seen) == NPOINTS, len(seen)
    vals = sorted(seen)
    pts = [seen[k] for k in vals]
    assert all(index_of(pts[i]) < index_of(pts[i + 1]) for i in range(NPOINTS - 1))
    idx = {p: i for i, p in enumerate(pts)}
    return pts, idx


def bform(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % Q


def span_points(x, y, idx):
    """the 8 points of the projective line <x,y>."""
    out = set()
    for a in range(Q):
        for b in range(Q):
            if a == 0 and b == 0:
                continue
            out.add(idx[canon(tuple((a * x[i] + b * y[i]) % Q for i in range(N)))])
    assert len(out) == Q + 1
    return frozenset(out)


def build_all_lines(pts, idx):
    """all 2850 lines of PG(3,7) as frozensets, split into isotropic/non-isotropic."""
    lines = {}
    for i in range(NPOINTS):
        for j in range(i + 1, NPOINTS):
            L = span_points(pts[i], pts[j], idx)
            if L not in lines:
                lines[L] = bform(pts[i], pts[j]) == 0
    iso = [L for L, t in lines.items() if t]
    noniso = [L for L, t in lines.items() if not t]
    return iso, noniso


def load_board_lines(path=None):
    path = Path(path) if path else (BOARD_FILE if BOARD_FILE.exists() else BOARD_FILE_ALT)
    rows = []
    for raw in path.read_text().splitlines():
        raw = raw.strip()
        if not raw or raw.startswith("#"):
            continue
        vals = [int(x) for x in raw.split()]
        if len(vals) == 8:
            rows.append(tuple(sorted(vals)))
    assert len(rows) == NLINES, len(rows)
    return rows


# ---------------------------------------------------------------- the group
def jmat():
    J = [[0] * N for _ in range(N)]
    J[0][1], J[1][0] = 1, -1
    J[2][3], J[3][2] = 1, -1
    return J


def is_symplectic(M):
    """M^T J M == J (mod 7), i.e. M in Sp(4,7)."""
    J = jmat()
    MtJ = [[sum(M[k][i] * J[k][l] for k in range(N)) % Q for l in range(N)] for i in range(N)]
    prod = [[sum(MtJ[i][k] * M[k][j] for k in range(N)) % Q for j in range(N)] for i in range(N)]
    return all(prod[i][j] == J[i][j] % Q for i in range(N) for j in range(N))


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(N)) % Q for j in range(N)] for i in range(N)]


def identity():
    return [[1 if i == j else 0 for j in range(N)] for i in range(N)]


def apply_mat(M, v):
    return canon(tuple(sum(M[i][j] * v[j] for j in range(N)) % Q for i in range(N)))


def perm_of_mat(M, pts):
    return tuple(pts.index(apply_mat(M, p)) if False else -1 for p in pts)  # replaced below


def perm_from_mat(M, pts, idx):
    return tuple(idx[apply_mat(M, p)] for p in pts)


def candidate_generators():
    """a list of named candidate matrices; the caller keeps those in Sp(4,7)."""
    cands = []
    # root subgroups inside each symplectic 2-block
    for lam in (1, 2, 3):
        A = identity(); A[0][1] = lam; cands.append(("x0+=%d*x1" % lam, A))
        A = identity(); A[1][0] = lam; cands.append(("x1+=%d*x0" % lam, A))
        A = identity(); A[2][3] = lam; cands.append(("x2+=%d*x3" % lam, A))
        A = identity(); A[3][2] = lam; cands.append(("x3+=%d*x2" % lam, A))
        # the two "mixed" root subgroups
        A = identity(); A[0][2] = lam; A[1][3] = lam; cands.append(("x0+=%d*x2,x1+=%d*x3" % (lam, lam), A))
        A = identity(); A[2][0] = lam; A[3][1] = lam; cands.append(("x2+=%d*x0,x3+=%d*x1" % (lam, lam), A))
        A = identity(); A[0][3] = lam; A[2][1] = lam; cands.append(("x0+=%d*x3,x2+=%d*x1" % (lam, lam), A))
        A = identity(); A[3][0] = lam; A[1][2] = lam; cands.append(("x3+=%d*x0,x1+=%d*x2" % (lam, lam), A))
        # diagonal torus
        A = identity(); A[0][0] = lam; A[1][1] = pow(lam, -1, Q); A[2][2] = lam; A[3][3] = pow(lam, -1, Q)
        cands.append(("diag(%d,1/%d,%d,1/%d)" % (lam, lam, lam, lam), A))
        A = identity(); A[0][0] = lam; A[1][1] = pow(lam, -1, Q); A[2][2] = pow(lam, -1, Q); A[3][3] = lam
        cands.append(("diag(%d,1/%d,1/%d,%d)" % (lam, lam, lam, lam), A))
    # block swap x <-> y (the two symplectic planes)
    S = [[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]]
    cands.append(("swap_planes", S))
    # scalar -I (acts trivially on points)
    cands.append(("-I", [[-1 if i == j else 0 for j in range(N)] for i in range(N)]))
    return cands


def sp_generators(pts, idx, want=4):
    """verified generators of Sp(4,7) acting on the 400 points."""
    keep = []
    for name, M in candidate_generators():
        M = [[x % Q for x in row] for row in M]
        if not is_symplectic(M):
            continue
        keep.append((name, M))
    return keep


def perm_apply(p, x):
    return p[x]


def compose(p, q):
    """(p o q)(x) = p[q[x]]"""
    return tuple(p[q[i]] for i in range(len(q)))


# ---------------------------------------------------------------- invariants
def popcount(x):
    return bin(x).count("1")


def mask_of(points):
    m = 0
    for p in points:
        m |= 1 << p
    return m


def isotropic_hist(mask, iso_masks):
    h = [0] * (Q + 2)
    for M in iso_masks:
        h[popcount(mask & M)] += 1
    return h


def noniso_profile(mask, noniso_masks):
    n = [0] * (Q + 2)
    for M in noniso_masks:
        n[popcount(mask & M)] += 1
    return n


def Kt(nj, t):
    tot = 0
    for j in range(len(nj)):
        if j >= t:
            c = 1
            for i in range(t):
                c = c * (j - i) // (i + 1)
            tot += c * nj[j]
    return tot


def load_four_ovoids():
    raw = json.loads(FOUR_OVOIDS.read_text())
    ov = raw["ovoids"]
    out = []
    for key in ov:
        entry = ov[key]
        pts = entry["points"] if "points" in entry else entry
        out.append((key.replace("ov_", ""), sorted(int(x) for x in pts)))
    out.sort(key=lambda t: t[0])
    return out
