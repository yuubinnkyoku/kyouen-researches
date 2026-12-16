"""Is the tritangent-plane / Eckardt-point correspondence a polarity?

In characteristic 2 the census finds as many Eckardt points as tritangent
planes, and the two families are the same 45 triples.  A polarity of
PG(3,q) sends a plane to a point, a line to a line, and a line contained in a
plane to a line through the image point.  So a polarity sigma with
sigma(X) = X would send the three lines of a tritangent plane H to three
lines through the point sigma(H): every tritangent plane would be an Eckardt
point, and the correspondence between the two families would be sigma.

Whether a correlation exists with sigma(plane) = point for the 45 (or 18)
observed pairs is a linear question.  Writing A for the 4x4 matrix of the
correlation and u for the covector of a plane, "A u is proportional to P" is
three bilinear equations per pair, each linear in the entries of A, so the
candidates form a subspace and the answer is whether it contains an
invertible matrix.
"""

import itertools

import pg3


def nullspace(F, rows, ncols):
    """Basis of the nullspace of the given rows over F."""
    m = [list(r) for r in rows]
    nrow = len(m)
    pivot_row = 0
    pivots = []
    for col in range(ncols):
        piv = None
        for r in range(pivot_row, nrow):
            if m[r][col]:
                piv = r
                break
        if piv is None:
            continue
        m[pivot_row], m[piv] = m[piv], m[pivot_row]
        inv = F.inv(m[pivot_row][col])
        m[pivot_row] = [F.mul(x, inv) for x in m[pivot_row]]
        for r in range(nrow):
            if r != pivot_row and m[r][col]:
                f = m[r][col]
                m[r] = [F.sub(m[r][c], F.mul(f, m[pivot_row][c])) for c in range(ncols)]
        pivots.append(col)
        pivot_row += 1
    free = [c for c in range(ncols) if c not in pivots]
    basis = []
    for fc in free:
        v = [F.zero] * ncols
        v[fc] = F.one
        for r, pc in enumerate(pivots):
            v[pc] = F.neg(m[r][fc])
        basis.append(v)
    return basis


def correlations(F, pairs):
    """The subspace of 4x4 matrices A with A u proportional to P for every
    (u, P) in pairs."""
    rows = []
    for plane_u, point_p in pairs:
        for a, b in itertools.combinations(range(4), 2):
            row = [F.zero] * 16
            for k in range(4):
                # (A u)_a * P_b - (A u)_b * P_a = 0 ; (A u)_a = sum_k A[a][k] u[k]
                row[a * 4 + k] = F.mul(plane_u[k], point_p[b])
                row[b * 4 + k] = F.sub(row[b * 4 + k], F.mul(plane_u[k], point_p[a]))
            rows.append(row)
    return nullspace(F, rows, 16)


def determinant(F, M):
    """Determinant of a 4x4 matrix over F by elimination."""
    m = [row[:] for row in M]
    det = F.one
    for col in range(4):
        piv = None
        for r in range(col, 4):
            if m[r][col]:
                piv = r
                break
        if piv is None:
            return F.zero
        if piv != col:
            m[col], m[piv] = m[piv], m[col]
            det = F.neg(det)
        det = F.mul(det, m[col][col])
        inv = F.inv(m[col][col])
        for r in range(col + 1, 4):
            if m[r][col]:
                f = F.mul(m[r][col], inv)
                m[r] = [F.sub(m[r][c], F.mul(f, m[col][c])) for c in range(4)]
    return det


def applies_to(F, A, vec):
    out = []
    for i in range(4):
        acc = F.zero
        for j in range(4):
            acc = F.add(acc, F.mul(A[i][j], vec[j]))
        out.append(acc)
    return tuple(out)
