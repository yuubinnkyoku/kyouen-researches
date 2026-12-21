"""W(3,q) chart graph = Cayley graph of the Heisenberg group H_3(F_q).

Conventions (verified against PG(3,q) coordinates in verify_geometry()):
  vertex  <-> (t, u1, u2) in F_q^3  <->  1-space of (u1, u2, 1, t) in F_q^4
  collinear  <=>  B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2 = 0
             <=>  t - s + w(u,v) = 0,   w(u,v) = u1 v2 - u2 v1
  group law  (t,u)(s,v) = (t + s - w(u,v), u + v)      [so that g^-1 h in S iff t-s+w=0]
  connection set S = {(0, u1, u2) : (u1,u2) != 0},  |S| = q^2 - 1.
Element index: i = (t*q + u1)*q + u2.
"""
import numpy as np


def gmul(q):
    """multiplication table of the group, as an int array [n,n]."""
    n = q ** 3
    T = np.zeros((n, n), dtype=np.int64)
    U1 = (np.arange(n) // q) % q
    U2 = np.arange(n) % q
    TT = np.arange(n) // (q * q)
    for g in range(n):
        t, u1, u2 = TT[g], U1[g], U2[g]
        w = (u1 * U2 - u2 * U1) % q          # w(u,v) for every v at once
        T[g] = (((t + TT - w) % q) * q + (u1 + U1) % q) * q + (u2 + U2) % q
    return T


def ginv(q, T):
    n = q ** 3
    e = 0
    inv = np.zeros(n, dtype=np.int64)
    for g in range(n):
        inv[g] = np.nonzero(T[g] == e)[0][0]
    return inv


def build_graph(q, T, inv):
    """adjacency matrix of the chart Cayley graph.  g ~ h  iff  g^-1 h in S."""
    n = q ** 3
    U1 = (np.arange(n) // q) % q
    U2 = np.arange(n) % q
    S = np.arange(1, q * q)          # t=0, (u1,u2) != (0,0)
    Sset = set(int(s) for s in S)
    A = np.zeros((n, n), dtype=np.int8)
    for g in range(n):
        row = T[inv[g]]                                  # g^-1 h over all h = T[inv[g],:]
        A[g] = np.isin(row, list(Sset))
    assert (A == A.T).all() and (np.diag(A) == 0).all()
    return A


# ---------------------------------------------------------------- Fourier side
def rho(q, m, t, u1, u2):
    """q x q unitary matrix of the irreducible rep rho_m at g=(t,u1,u2).
    rho_m(t,u) e_x = omega^{m(t + u2 x + u1 u2)} e_{x+u1},  omega = exp(2 pi i / q)."""
    w = np.exp(2j * np.pi / q)
    M = np.zeros((q, q), dtype=complex)
    for x in range(q):
        M[(x + u1) % q, x] = w ** ((m * (t + 2 * u2 * x + u1 * u2)) % q)
    return M


def rho_block(q, m, D):
    """sum_{g in D} rho_m(g).  D is an iterable of (t,u1,u2)."""
    B = np.zeros((q, q), dtype=complex)
    for (t, u1, u2) in D:
        B += rho(q, m, t, u1, u2)
    return B


def char(q, a, b, t, u1, u2):
    return np.exp(2j * np.pi * ((a * u1 + b * u2) % q) / q)


def classes(q):
    """the four difference classes: {e}, D1 (same fibre), S (edges), D2 (generic)."""
    e = [(0, 0, 0)]
    D1 = [(t, 0, 0) for t in range(1, q)]
    S = [(0, u1, u2) for u1 in range(q) for u2 in range(q) if (u1, u2) != (0, 0)]
    D2 = [(t, u1, u2) for t in range(1, q) for u1 in range(q) for u2 in range(q)
          if (u1, u2) != (0, 0)]
    assert len(D1) == q - 1 and len(S) == q * q - 1 and len(D2) == (q - 1) * (q * q - 1)
    return e, D1, S, D2


# ------------------------------------------------------- geometric verification
def verify_geometry(q, A):
    """independent check: build the chart from PG(3,q) 1-spaces, collinearity
    via the symplectic form, and compare to A."""
    pts = []
    for u1 in range(q):
        for u2 in range(q):
            for t in range(q):
                pts.append((u1, u2, 1, t))
    n = q ** 3
    assert len(pts) == n
    B = np.zeros((n, n), dtype=np.int8)
    for i in range(n):
        x0, x1, x2, x3 = pts[i]
        B[i] = [0 if ((x0 * pts[j][1] - x1 * pts[j][0] + x2 * pts[j][3] - x3 * pts[j][2]) % q)
                else 1 for j in range(n)]
    np.fill_diagonal(B, 0)          # self-collinearity is not an edge
    assert (B == B.T).all() and (np.diag(B) == 0).all()
    # pts index (u1,u2,t) -> cayley index t*q^2+u1*q+u2
    perm = np.array([(t * q + u1) * q + u2 for u1 in range(q) for u2 in range(q) for t in range(q)])
    Bc = B[np.ix_(perm, perm)]
    bad = int((A[np.ix_(perm, perm)] != B).sum())
    return bad, int(A.sum() // 2), int(B.sum() // 2)


def spectrum_from_blocks(q):
    """eigenvalues of the adjacency operator of the Cayley graph, via the Fourier
    blocks: 49 characters (chi(D1)=q-1, chi(D2)=-q+1 for nontrivial chi, chi(S)=q^2-1)
    and 6 blocks rho_m(A) = sum_{g in S} rho_m(g)."""
    e, D1, S, D2 = classes(q)
    vals = []
    # trivial character
    vals.append(('char(0,0)', float(len(S))))
    for a in range(q):
        for b in range(q):
            if (a, b) == (0, 0):
                continue
            vals.append(('char', float(sum(char(q, a, b, *g).real for g in S))))
    blocks = []
    for m in range(1, q):
        Bm = rho_block(q, m, S)
        ev = np.linalg.eigvalsh((Bm + Bm.conj().T) / 2)
        blocks.append((m, ev, np.abs(Bm - Bm.conj().T).max()))
        for v in ev:
            vals.extend([('rho%d' % m, float(v))] * q)   # multiplicity q in the regular rep
    return vals, blocks
