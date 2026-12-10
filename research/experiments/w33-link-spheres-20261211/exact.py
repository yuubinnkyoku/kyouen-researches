"""Exact integral homology: Smith normal form of a compressed Morse complex.

Every Betti number in this lane before this round was either an F_p rank or a
rank over Q of a Morse differential.  Both leave the same question open: an F_p
rank of a chain complex is

    beta_i(F_p) = beta_i(Z) + t_i(p) + t_{i-1}(p),

so a free summand Z and a summand Z/p are indistinguishable, and a finite search
over primes can never exclude a large one.  The invariant factors of the Morse
differential settle it outright, and after compression the matrices are small
enough that exact arithmetic finishes.

For a chain complex of free abelian groups with boundary matrices D_p and c_p
cells in dimension p:

    H_p = Z^{beta_p} + sum_{d | an invariant factor of D_{p+1}, d > 1} Z/d,
    beta_p = c_p - rank D_p - rank D_{p+1}.

The torsion of H_p comes from the *next* differential only, because
H_p = ker D_p / im D_{p+1} and the torsion of that quotient is the torsion of
coker D_{p+1}.
"""

import copy


# ------------------------------------------------------------------- matrices

def rank(matrix):
    """Rank over Q, by fraction-free elimination mod nothing: exact integers."""
    if not matrix:
        return 0
    a = [list(row) for row in matrix]
    m, n = len(a), len(a[0])
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if a[i][c]:
                piv = i
                break
        if piv is None:
            continue
        a[r], a[piv] = a[piv], a[r]
        for i in range(r + 1, m):
            if a[i][c]:
                p, q = a[r][c], a[i][c]
                for k in range(c, n):
                    a[i][k] = a[i][k] * p - a[r][k] * q
                g = 0
                for k in range(c, n):
                    g = _gcd(g, a[i][k])
                if g > 1:
                    for k in range(c, n):
                        a[i][k] //= g
        r += 1
        if r == m:
            break
    return r


def _gcd(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def invariant_factors(matrix):
    """The invariant factors d_1 | d_2 | ... of an integer matrix, 1's included.

    Textbook Smith normal form: repeatedly bring the smallest nonzero entry of
    the remaining submatrix to the pivot position, clear its row and column by
    division with remainder (swapping whenever a remainder survives, which is
    what makes the pivot strictly decrease and the loop terminate), then check
    that the pivot divides the whole remaining block.  If it does not, the
    offending row is added to the pivot row and the pivot step is repeated.
    """
    if not matrix:
        return []
    a = copy.deepcopy(matrix)
    m, n = len(a), len(a[0])
    out = []
    t = 0
    while t < m and t < n:
        pos = None
        best = None
        for i in range(t, m):
            for j in range(t, n):
                v = abs(a[i][j])
                if v and (best is None or v < best):
                    best = v
                    pos = (i, j)
        if pos is None:
            break
        i, j = pos
        a[t], a[i] = a[i], a[t]
        for row in a:
            row[t], row[j] = row[j], row[t]
        for _step in range(10000):
            # clear the column below the pivot
            for i in range(t + 1, m):
                if a[i][t]:
                    q = a[i][t] // a[t][t]
                    for k in range(t, n):
                        a[i][k] -= q * a[t][k]
                    if a[i][t]:
                        a[t], a[i] = a[i], a[t]
                        break
            else:
                # clear the row right of the pivot
                for j in range(t + 1, n):
                    if a[t][j]:
                        q = a[t][j] // a[t][t]
                        for k in range(t, m):
                            a[k][j] -= q * a[k][t]
                        if a[t][j]:
                            for row in a:
                                row[t], row[j] = row[j], row[t]
                            break
                else:
                    # pivot divides its row and column; does it divide the block?
                    bad = None
                    for i in range(t + 1, m):
                        for j in range(t + 1, n):
                            if a[i][j] % a[t][t]:
                                bad = i
                                break
                        if bad is not None:
                            break
                    if bad is None:
                        break
                    for k in range(n):
                        a[t][k] += a[bad][k]
                    continue
                continue
        else:
            raise RuntimeError("Smith normal form did not converge at pivot %d" % t)
        out.append(abs(a[t][t]))
        t += 1
    return out


# ------------------------------------------------------------------ homology

def homology(crit_counts, diffs):
    """Exact H_* from critical counts and Morse differentials.

    ``diffs[p]`` is {critical p-cell: {critical (p-1)-cell: coefficient}}.
    Returns a list of (dimension, free rank, sorted torsion factors).
    """
    top = len(crit_counts) - 1
    ranks = [0] * (top + 2)
    tors = [[] for _ in range(top + 2)]
    for p in range(1, top + 1):
        d = (diffs[p] if isinstance(diffs, list) else diffs.get(p)) or {}
        invs = invariant_factors(_full(d, crit_counts, p)) if d else []
        ranks[p] = len(invs)
        tors[p - 1] = sorted(v for v in invs if v > 1)
    out = []
    for p in range(top + 1):
        beta = crit_counts[p] - ranks[p] - ranks[p + 1]
        out.append((p, beta, sorted(tors[p])))
    return out


def _full(diff_p, crit_counts, p):
    """Dense D_p over the full critical sets, with dimensions taken from counts."""
    rows = sorted(diff_p)
    cols = sorted({b for t in diff_p.values() for b in t})
    cidx = {b: j for j, b in enumerate(cols)}
    mat = [[0] * crit_counts[p - 1] for _ in rows]
    for i, x in enumerate(rows):
        for b, c in diff_p[x].items():
            mat[i][cidx[b]] += c
    return mat
