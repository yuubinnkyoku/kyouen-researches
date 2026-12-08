"""Fourth route to the characters: exact rational linear algebra on the chains.

The Hopf trace formula (capchar.signed_orbit_sum) gives H_1(M)'s character from
invariant-face counts, and the equivariant nerve lemma gives it again from the
nerve K_6.  Neither touches a boundary matrix.  This script does, and it does
not assume there is only one nonzero homology degree:

    tr(g | H_j) = tr(g | ker d_j) - tr(g | im d_{j+1}),

which holds because g preserves both spaces and im d_{j+1} sits inside ker d_j.
Both complexes are checked: H_1(M) against -psi_M, and H_2(Delta) against psi_D,
so the doily's two 10-dimensional modules each get a route that never uses the
character table.

The catch that makes this check worth writing: the action on oriented chains is
a *signed* permutation.  g sends [v_0 ... v_j] to [g v_0 ... g v_j], which is
the sorted image simplex times the sign of the reordering.  Dropping that sign
gives a matrix that does not commute with the boundary -- the same mistake, in
another guise, that the char-counting route has to avoid.

Traces on subspaces come from an integer basis B: with Gram G = B^T B and
c = G^{-1} B^T v the coordinates of v in B, the matrix of g in basis B is
assembled column by column and its trace taken.

Run:  python verify_trace.py        (asserts agreement, exits non-zero on drift)

Two complexes are checked: H_1(M) against -psi_M and H_2(Delta) against psi_Δ.
""

"""

import sys
from fractions import Fraction

import capchar as K


def rref(matrix, ncols):
    """Reduced row echelon form over Q."""
    rows = [[Fraction(x) for x in row] for row in matrix]
    pivots, r = [], 0
    for c in range(ncols):
        piv = None
        for i in range(r, len(rows)):
            if rows[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = rows[r][c]
        rows[r] = [x / inv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        pivots.append(c)
        r += 1
        if r == len(rows):
            break
    return rows, pivots


def _lcm(a, b):
    x, y = a, b
    while y:
        x, y = y, x % y
    return a * b // x


def nullspace(rows, ncols):
    """A basis of {x : A x = 0}, scaled to integer vectors."""
    red, pivots = rref(rows, ncols)
    free = [c for c in range(ncols) if c not in pivots]
    basis = []
    for f in free:
        vec = [Fraction(0)] * ncols
        vec[f] = Fraction(1)
        for i, c in enumerate(pivots):
            vec[c] = -red[i][f]
        denom = 1
        for x in vec:
            denom = _lcm(denom, x.denominator)
        basis.append([int(x * denom) for x in vec])
    return basis


def column_space(columns, nrows):
    """A basis of the span of ``columns``: the pivot columns of the matrix."""
    if not columns:
        return []
    rows = [[columns[j][i] for j in range(len(columns))] for i in range(nrows)]
    _, pivots = rref(rows, len(columns))
    return [list(columns[c]) for c in pivots]


def invert(matrix):
    n = len(matrix)
    aug = [[Fraction(matrix[i][j]) for j in range(n)]
           + [Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    red, pivots = rref(aug, 2 * n)
    assert pivots[:n] == list(range(n)), "the Gram matrix is singular"
    return [[red[i][n + j] for j in range(n)] for i in range(n)]


def trace_on_subspace(basis, n, perm):
    """Trace of the signed permutation action on span(basis).

    ``perm[i]`` is (target index, orientation sign) for the i-th face.
    """
    m = len(basis)
    gram = [[sum(basis[i][k] * basis[j][k] for k in range(n))
             for j in range(m)] for i in range(m)]
    inv = invert(gram)
    total = 0
    for j, b in enumerate(basis):
        moved = [0] * n
        for i, v in enumerate(b):
            if v:
                moved[perm[i][0]] += v * perm[i][1]
        rhs = [sum(basis[i][k] * moved[k] for k in range(n)) for i in range(m)]
        coords = [sum(inv[i][k] * rhs[k] for k in range(m)) for i in range(m)]
        total += coords[j]
    assert total.denominator == 1, ("the trace is not an integer", total)
    return int(total)


def sorted_sign(image):
    """The sign of reordering ``image`` into increasing order."""
    sign, seen = 1, [False] * len(image)
    for i in range(len(image)):
        if seen[i]:
            continue
        length, j = 0, i
        order = {v: k for k, v in enumerate(sorted(image))}
        j = order[image[i]]
        while not seen[j]:
            seen[j] = True
            length += 1
            j = order[image[j]]
        if length % 2 == 0:
            sign = -sign
    return sign


def face_permutation(perm, n, levels, j):
    """(target index, orientation sign) for every j-face."""
    index = {f: i for i, f in enumerate(levels[j])}
    out = []
    for f in levels[j]:
        verts = [i for i in range(n) if (f >> i) & 1]
        out.append((index[K.apply_mask(perm, f)],
                    sorted_sign([perm[v] for v in verts])))
    return out


def boundary(levels, index, j, n):
    cols = []
    for face in levels[j]:
        col = [0] * len(levels[j - 1])
        verts = [i for i in range(n) if (face >> i) & 1]
        for k, v in enumerate(verts):
            col[index[j - 1][face ^ (1 << v)]] += (-1) ** k
        cols.append(col)
    return cols


def homology_trace(levels, index, perm, n, j):
    """tr(perm | H_j) for one complex and one group element."""
    dj = boundary(levels, index, j, n)
    dnext = boundary(levels, index, j + 1, n)
    rows = [[dj[c][r] for c in range(len(dj))] for r in range(len(levels[j - 1]))]
    ker = nullspace(rows, len(levels[j]))
    im = column_space(dnext, len(levels[j]))
    for v in im:
        assert all(sum(row[i] * v[i] for i in range(len(v))) == 0
                   for row in rows), "im d_{j+1} is not inside ker d_j"
    fp = face_permutation(perm, n, levels, j)
    return (trace_on_subspace(ker, len(levels[j]), fp)
            - trace_on_subspace(im, len(levels[j]), fp))


def main():
    b = K.board("doily")
    n, alpha, adj = b["n"], b["alpha"], b["adj"]
    maxcaps = sorted(K.L.maximum_layer(b)[0])
    levels = K.C62.subcomplex_generated(maxcaps, alpha)
    index = [{f: i for i, f in enumerate(level)} for level in levels]

    def boundary_local(j):
        cols = []
        for face in levels[j]:
            col = [0] * len(levels[j - 1])
            verts = [i for i in range(n) if (face >> i) & 1]
            for k, v in enumerate(verts):
                col[index[j - 1][face ^ (1 << v)]] += (-1) ** k
            cols.append(col)
        return cols

    d1, d2 = boundary_local(1), boundary_local(2)
    # d1 d2 = 0, checked directly rather than assumed.
    for col in d2:
        out = [0] * len(levels[0])
        for e, val in enumerate(col):
            if val:
                for r in range(len(levels[0])):
                    out[r] += val * d1[e][r]
        assert not any(out), "the boundary does not square to zero"

    matrix = [[d1[c][r] for c in range(len(d1))] for r in range(len(levels[0]))]
    ker1 = nullspace(matrix, len(d1))
    im2 = column_space(d2, len(levels[1]))
    for v in im2:
        assert all(sum(row[i] * v[i] for i in range(len(v))) == 0 for row in matrix), \
            "im d2 is not inside ker d1"
    assert len(ker1) - len(im2) == 10, ("dim H_1(M) is not 10", len(ker1), len(im2))

    pairs, raw = K.doily_model()
    payload, raw2 = K.analyse("doily")
    model = raw2["model6"]
    labels = [K.cycle_type(model[g]) for g in raw2["reps"]]
    psi_m = dict(zip(labels, payload["maxcap"]["psi"]))
    psi_d = dict(zip(labels, payload["delta"]["psi"]))
    index_of = {g: i for i, g in enumerate(raw2["elems"])}
    class_of = raw2["class_of"]

    print("M: dim ker d1 %d  dim im d2 %d  dim H_1 %d"
          % (len(ker1), len(im2), len(ker1) - len(im2)))

    delta_levels, _ = K.C62.cap_levels(b)
    delta_index = [{f: i for i, f in enumerate(level)} for level in delta_levels]
    rows2 = [[boundary(delta_levels, delta_index, 2, n)[c][r]
              for c in range(len(delta_levels[2]))]
             for r in range(len(delta_levels[1]))]
    ker2 = nullspace(rows2, len(delta_levels[2]))
    im3 = column_space(boundary(delta_levels, delta_index, 3, n),
                       len(delta_levels[2]))
    print("Delta: dim ker d2 %d  dim im d3 %d  dim H_2 %d"
          % (len(ker2), len(im3), len(ker2) - len(im3)))
    assert len(ker1) - len(im2) == 10 and len(ker2) - len(im3) == 10
    checked = 0
    for sig in [(0, 1, 2, 3, 4, 5), (1, 0, 2, 3, 4, 5), (1, 2, 0, 3, 4, 5),
                (1, 0, 3, 2, 4, 5), (1, 2, 0, 4, 5, 3), (0, 2, 3, 4, 1, 5)]:
        g = [p for p, s in raw if s == sig][0]
        perm1 = face_permutation(g, n, levels, 1)
        tr_ker = trace_on_subspace(ker1, len(levels[1]), perm1)
        tr_im = trace_on_subspace(im2, len(levels[1]), perm1)
        tr_h1 = tr_ker - tr_im
        want = -psi_m[labels[class_of[g]]]      # H_1 sits in degree 1
        tr_h2 = homology_trace(delta_levels, delta_index, g, n, 2)
        want2 = psi_d[labels[class_of[g]]]      # H_2 sits in degree 2
        print("  %-22s H_1 %3d hopf %3d | H_2 %3d hopf %3d"
              % (str(sig), tr_h1, want, tr_h2, want2))
        assert tr_h1 == want, ("M: linear algebra and the trace formula disagree",
                               sig, tr_h1, want)
        assert tr_h2 == want2, ("Delta: linear algebra and the trace formula disagree",
                                sig, tr_h2, want2)
        checked += 1
    print("agreement on %d elements" % checked)


if __name__ == "__main__":
    main()
    sys.exit(0)
