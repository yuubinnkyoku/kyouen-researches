"""Exact finite-field helpers for the F7 Boolean Macaulay gate test (scratch only)."""
from __future__ import annotations

import json
import pathlib
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
FRAME_DATA = ROOT / "research/experiments/w37-frame-pgl-orbit-20261225/input/frame_data.txt"


def load_frame_data(path: pathlib.Path = FRAME_DATA):
    """Return (points, lines, rest) from frame_data.txt; indices are 0-based."""
    toks = path.read_text().split()
    npt, nln, nrest = int(toks[0]), int(toks[1]), int(toks[2])
    pos = 3
    points = []
    for _ in range(npt):
        points.append(tuple(int(x) for x in toks[pos:pos + 4]))
        pos += 4
    lines = []
    for _ in range(nln):
        # Each line row has q+1=8 entries for q=7; determine width from total.
        pass
    # remaining token count determines width of the line section
    rem = len(toks) - pos
    # lines are stored before rest; try width 8 and check rest parses cleanly
    lines = [tuple(int(x) for x in toks[pos + 8 * i: pos + 8 * i + 8]) for i in range(nln)]
    pos += 8 * nln
    rest = toks[pos:]
    return points, lines, rest


def incidence_from_lines(lines, n):
    N = np.zeros((len(lines), n), dtype=np.int64)
    for li, L in enumerate(lines):
        for p in L:
            N[li, p] += 1
    return N


def incidence_from_wplane(q):
    import sys
    d = str(ROOT / "research/experiments/w37-3ovoid-plane-20261205")
    if d not in sys.path:
        sys.path.insert(0, d)
    import wplane
    w = wplane.build(q)
    return w


def rref_mod(A, p):
    """Gauss-Jordan RREF over F_p (p small). Returns (R, pivot_cols)."""
    A = np.array(A, dtype=np.int64) % p
    m, n = A.shape
    piv = []
    r = 0
    for c in range(n):
        nzc = np.nonzero(A[r:, c])[0]
        if nzc.size == 0:
            continue
        i = r + int(nzc[0])
        if i != r:
            tmp = A[r].copy()
            A[r] = A[i]
            A[i] = tmp
        inv = pow(int(A[r, c]), -1, p)
        if inv != 1:
            A[r] = (A[r] * inv) % p
        col = A[:, c].copy()
        col[r] = 0
        rows = np.nonzero(col)[0]
        if rows.size:
            # each row <- row - col[row] * pivotrow
            A[rows] = (A[rows] - col[rows, None] * A[r][None, :]) % p
        piv.append(c)
        r += 1
        if r == m:
            break
    return A, piv


def rank_mod(A, p):
    return len(rref_mod(A, p)[1])


def nullspace_from_rref(R, piv, p):
    m, n = R.shape
    pivset = set(piv)
    free = [c for c in range(n) if c not in pivset]
    K = np.zeros((n, len(free)), dtype=np.int64)
    for j, f in enumerate(free):
        K[f, j] = 1
        for i, c in enumerate(piv):
            K[c, j] = (-int(R[i, f])) % p
    return K, free


def affine_setup(lines, n, m, p):
    """N x = m*1 over F_p, with x = x0 + K z, x0 = c0 * 1."""
    N = incidence_from_lines(lines, n)
    assert np.all(N.sum(axis=1) == lines[0].__len__())
    rowsum = int(N.sum(axis=1)[0])
    c0 = (m * pow(rowsum, -1, p)) % p
    x0 = np.full(n, c0, dtype=np.int64)
    assert np.all((N @ x0) % p == m % p)
    R, piv = rref_mod(N, p)
    K, free = nullspace_from_rref(R, piv, p)
    assert np.all((N @ K) % p == 0)
    return dict(N=N, x0=x0, K=K, free=free, R=R, piv=piv, rank=len(piv),
                nullity=len(free), rowsum=rowsum, p=p, m=m, n=n, c0=c0)


def encode_solution(setup, xstar):
    """Return z with xstar = x0 + K z mod p (xstar entries 0/1)."""
    p = setup["p"]
    xstar = np.array(xstar, dtype=np.int64) % p
    w = (xstar - setup["x0"]) % p
    z = w[setup["free"]] % p
    rec = (setup["x0"] + setup["K"] @ z) % p
    assert np.array_equal(rec, xstar), (rec[:20], xstar[:20])
    return z


def eval_quadrics_z(setup, z):
    """Evaluate q_i(z) for all i (elementwise). q_i = (u_i+x0_i)(u_i+x0_i-1)."""
    p = setup["p"]
    u = (setup["K"] @ (np.array(z, dtype=np.int64) % p)) % p
    x0 = setup["x0"]
    return ((u + x0) * (u + x0 - 1)) % p


def quad_coeffs(setup):
    """Dense coefficient arrays of q_i(z) over F_p.

    Returns (const[n], lin[n,r], quad[n,r*(r+1)/2]) with
    quad monomial order (a,b), 0<=a<=b<r, coefficient of z_a z_b.
    q_i = u_i^2 + (2 x0_i - 1) u_i + x0_i (x0_i - 1).
    """
    p = setup["p"]
    K = setup["K"].astype(np.int64) % p
    x0 = setup["x0"].astype(np.int64) % p
    n, r = K.shape
    const = (x0 * (x0 - 1)) % p
    lin = ((2 * x0 - 1)[:, None] * K) % p  # coeff of z_b
    pairs = [(a, b) for a in range(r) for b in range(a, r)]
    # q_i quadratic coefficient: z_a^2: K[i,a]^2 ; z_a z_b (a<b): 2 K[i,a] K[i,b]
    quad = np.empty((n, len(pairs)), dtype=np.int64)
    for j, (a, b) in enumerate(pairs):
        if a == b:
            quad[:, j] = (K[:, a] * K[:, a]) % p
        else:
            quad[:, j] = (2 * K[:, a] * K[:, b]) % p
    return const, lin, quad


def save_json(path, obj):
    def conv(o):
        if isinstance(o, np.integer):
            return int(o)
        if isinstance(o, np.bool_):
            return bool(o)
        if isinstance(o, np.ndarray):
            return o.tolist()
        if isinstance(o, dict):
            return {k: conv(v) for k, v in o.items()}
        if isinstance(o, (list, tuple)):
            return [conv(v) for v in o]
        return o
    pathlib.Path(path).write_text(json.dumps(conv(obj), indent=1))
