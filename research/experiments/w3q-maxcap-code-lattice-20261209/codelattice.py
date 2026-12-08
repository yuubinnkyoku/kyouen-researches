"""Round 61: the top cap layer as a binary code and as an integer lattice.

Rounds 50-56 counted caps, 57 split strata into orbits, 58 measured distances
between two caps, 59 studied the algebra a stratum generates, 60 asked how the
top layer covers the layers below.  All of those treat caps as *objects*.  This
round changes the category: it takes the incidence vectors of the maximum caps
and asks what they generate.

For a board with point set P and maximum-cap family MAX (all caps of size
``alpha``) let ``A`` be the ``|P| x |MAX|`` 0/1 incidence matrix and put

    C = < 1_M : M in MAX >   over F_2,     L = < 1_M >   over Z.

Invariants computed exactly, for every board:

    rank_Q       rank of A over Q
    rank_Fp      rank of A over F_p, for p = 2, 3, 5, 7
    mult_p       rank_Q - rank_Fp
    dim C        = rank_F2, and dim C^perp = |P| - dim C
    index        [Z^P : L] = |det| of a nonsingular |P| x |P| minor, full-rank case

Only ``mult_p`` needs a word of explanation.  If the Smith normal form of ``A``
is diag(d_1, ..., d_r, 0, ...) with r = rank_Q(A), then reducing mod p kills
exactly those d_i divisible by p, so

    rank_Fp(A) = #{ i : p does not divide d_i } = r - #{ i : p | d_i },

i.e. ``mult_p`` is the exact number of invariant factors divisible by p.  It is
genuine Smith data, not a bound.  Note rank_Fp <= rank_Q always, so ``mult_p``
is never negative; that inequality is asserted at runtime.

The combinatorial readings, proved here and not assumed:

  * x in C^perp iff |supp(x) cap M| is even for every maximum cap M.  So a word
    of weight 1 exists iff some point lies in no maximum cap.
  * v in ker(A mod 2) -- an *even cover* -- is a set of maximum caps covering
    every point an even number of times.  dim ker = |MAX| - dim C.
  * every vector of L has coordinate sum divisible by alpha, hence alpha
    divides the index when L has full rank.
  * sum over M of 1_M = lambda * 1_P, with lambda the number of maximum caps
    through a point (constant when the point group is transitive).

Verification.  The MacWilliams identity is used as an independent gate on the
enumerators: it relates two separate computations (the enumerator of C and the
enumerator of C^perp actually obtained by solving the orthogonality system), so
it fails loudly if either side is wrong.  Both sides are only enumerated when
2^dim <= 2^20.
"""

import importlib.util
import os
import sys
from fractions import Fraction


HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
LAYER = os.path.join(EXP, "cap-layer-extension-20261209")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


L = _load("layer", os.path.join(LAYER, "extension.py"))
E = L.E


# ------------------------------------------------------------------- ranks

def rref_bitrows(vecs):
    """Reduced row echelon form of a set of F_2 vectors given as int bitmasks.

    Returns a dict pivot position -> row, where each row has its pivot as
    highest set bit and has **no other pivot position set**.  That extra
    property is what makes the kernel solve below a one-line back substitution.
    """
    piv = {}
    for v in vecs:
        w = v
        while w:
            p = w.bit_length() - 1
            if p in piv:
                w ^= piv[p]
            else:
                piv[p] = w
                break
    for p in sorted(piv, reverse=True):
        row = piv[p]
        for q in piv:
            if q != p and (piv[q] >> p) & 1:
                piv[q] ^= row
    return piv


def kernel_basis(piv, nfree_positions):
    """Basis of the null space of the RREF represented by ``piv``, as bitmasks."""
    free = [j for j in range(nfree_positions) if j not in piv]
    out = []
    for f in free:
        vec = 1 << f
        for p, row in piv.items():
            if bin(row & vec).count("1") % 2:
                vec |= 1 << p
        for row in piv.values():
            assert bin(vec & row).count("1") % 2 == 0, "null vector not orthogonal"
        out.append(vec)
    return out


def rank2(cols):
    """Rank over F_2, plus the input indices of a set of pivot columns."""
    piv, chosen = {}, []
    for idx, v in enumerate(cols):
        w = v
        while w:
            p = w.bit_length() - 1
            if p in piv:
                w ^= piv[p][1]
            else:
                piv[p] = (idx, w)
                chosen.append(idx)
                break
    return len(piv), chosen


def rank_mod(cols, p, nrows):
    """Rank over F_p, plus the input indices of a set of pivot columns."""
    piv, chosen = {}, []
    for idx, col in enumerate(cols):
        v = [0] * nrows
        for x in col:
            v[x] = 1
        while True:
            i = -1
            for j in range(nrows - 1, -1, -1):
                if v[j] % p:
                    i = j
                    break
            if i < 0:
                break
            if i in piv:
                f = v[i] % p
                v = [(a - f * b) % p for a, b in zip(v, piv[i])]
            else:
                inv = pow(v[i] % p, p - 2, p)
                v = [(a * inv) % p for a in v]
                piv[i] = v
                chosen.append(idx)
                break
    return len(piv), chosen


def is_prime(p):
    if p < 2:
        return False
    d = 2
    while d * d <= p:
        if p % d == 0:
            return False
        d += 1
    return True


def rank_q(rows, ncols):
    """Exact rank over Q by fraction-free elimination (Bareiss).

    Returns the rank and the indices of a set of *pivot columns*, which form an
    independent set: the submatrix on those columns has the same rank.  The
    division by the previous pivot is exact for Bareiss elimination; it is
    asserted rather than trusted, so a pivoting mistake cannot change the answer.
    """
    A = [list(r) for r in rows]
    nrows = len(A)
    if nrows == 0 or ncols == 0:
        return 0, []
    chosen = []
    r = 0
    prev = 1
    for c in range(ncols):
        piv = None
        for i in range(r, nrows):
            if A[i][c]:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][c]
        for i in range(r + 1, nrows):
            # Bareiss updates *every* row below the pivot, including rows whose
            # entry is already zero: skipping them breaks the exact division.
            for j in range(c + 1, ncols):
                num = pv * A[i][j] - A[i][c] * A[r][j]
                assert num % prev == 0, "Bareiss division was not exact"
                A[i][j] = num // prev
            A[i][c] = 0
        prev = pv
        chosen.append(c)
        r += 1
        if r == nrows:
            break
    return r, chosen


def determinant(rows):
    """Exact determinant of a square integer matrix, by Bareiss elimination."""
    n = len(rows)
    if n == 0:
        return 1
    A = [list(r) for r in rows]
    prev = 1
    sign = 1
    for c in range(n - 1):
        if A[c][c] == 0:
            for i in range(c + 1, n):
                if A[i][c]:
                    A[c], A[i] = A[i], A[c]
                    sign = -sign          # a row swap flips the determinant
                    break
            else:
                return 0
        pv = A[c][c]
        for i in range(c + 1, n):
            for j in range(c + 1, n):
                A[i][j] = (pv * A[i][j] - A[i][c] * A[c][j]) // prev
            A[i][c] = 0
        prev = pv
    return sign * A[n - 1][n - 1]


def lattice_basis(cols, n):
    """A lattice basis in row-echelon form, by incremental gcd insertion.

    ``cols`` are the generators as dense integer vectors of length ``n``; entries
    are not restricted to 0/1, so the routine is a general lattice tool.

    Each generator is reduced against the current basis using the Euclidean
    algorithm on the highest occupied coordinate, so the result is a basis of
    exactly the lattice generated by the input (only unimodular operations are
    used) with distinct pivots and zeros above each pivot.  Returns a dict
    pivot -> basis vector.
    """
    H = {}
    for col in cols:
        v = [int(x) for x in col]
        assert len(v) == n, "generator has the wrong ambient dimension"
        while True:
            i = -1
            for j in range(n - 1, -1, -1):
                if v[j]:
                    i = j
                    break
            if i < 0:
                break
            if i not in H:
                if v[i] < 0:
                    v = [-a for a in v]
                H[i] = v
                break
            a, b = H[i], v
            while b[i]:
                q = a[i] // b[i]
                a, b = b, [x - q * y for x, y in zip(a, b)]
            if a[i] < 0:
                a = [-x for x in a]
            assert a[i] > 0, "gcd step produced a non-positive pivot"
            H[i] = a
            v = b
    return H


def lattice_index(cols, n):
    """[Z^n : L] for L the column lattice, exactly.  Requires L of full rank.

    The row-echelon basis is triangular in the pivot coordinates, so the
    absolute value of its determinant -- the product of the pivot entries --
    is the index.  Returns None when the rank is below n, where the index is
    infinite and the only finite invariant is the product of the nonzero
    Smith factors, which this function does not report.
    """
    H = lattice_basis(cols, n)
    if len(H) != n:
        return None, len(H)
    prod = 1
    for p, row in H.items():
        prod *= abs(row[p])
    return prod, len(H)


# ------------------------------------------------------- binary code machinery

def enumerate_code(basis, budget):
    """All codewords of the F_2-span, as a weight histogram.  Exhaustive."""
    if 2 ** len(basis) > budget:
        raise RuntimeError("enumeration budget exceeded")
    words = [0]
    for b in basis:
        words = words + [w ^ b for w in words]
    hist = {}
    for w in words:
        k = bin(w).count("1")
        hist[k] = hist.get(k, 0) + 1
    return hist, words


def macwilliams(hist_c, dim_c, npoints):
    """Weight enumerator of C^perp from that of C, by the MacWilliams identity.

    W_{C^perp}(x, y) = 2^(-dim C) * W_C(x + y, x - y).  Setting x = 1 leaves a
    polynomial in y whose coefficient of y^m is B_m.
    """
    acc = [Fraction(0)] * (npoints + 1)
    for k, A in hist_c.items():
        for i in range(0, npoints - k + 1):
            ci = _binom(npoints - k, i)
            if not ci:
                continue
            for j in range(0, k + 1):
                cj = _binom(k, j)
                if not cj:
                    continue
                acc[i + j] += Fraction(A * ci * cj * ((-1) ** j))
    scale = Fraction(2) ** dim_c
    out = {}
    for m, v in enumerate(acc):
        if v:
            q = v / scale
            assert q.denominator == 1, "MacWilliams produced a non-integer"
            out[m] = int(q)
    return out


def _binom(n, k):
    if k < 0 or k > n:
        return 0
    out = 1
    for i in range(k):
        out = out * (n - i) // (i + 1)
    return out


# ----------------------------------------------------------------- the board

def board(name):
    """load_board plus the board's own name, which the census check needs."""
    b = L.load_board(name)
    b["name"] = name
    return b


# Owner of each maximum-cap census.  Round 61 enumerates every maximum layer
# itself; these constants are the independent quotation it is checked against.
EXPECTED_MAXCAPS = {
    "doily": 6,        # K1826: W(3,2) has exactly 6 ovoids, pairwise meeting once
    "GQ(2,4)": 72,     # K1867 line side {5:216, 6:72}; also K1890/K1891
    "W(3,3)": 2880,    # K1827 (q=3) and K1463
    "H(3,4)": 200,     # K1867 point side {5:216, 7:4320, 9:200}
    "W(3,4)": 120,     # K1863 saturation spectrum {..., 17:120}
}


def maxcap_matrix(b):
    """Incidence vectors of every maximum cap, as bitmasks over the points."""
    maxcaps, info = L.maximum_layer(b)
    assert info["exhausted"], "maximum-cap enumeration did not exhaust"
    for m in maxcaps:
        assert bin(m).count("1") == b["alpha"], "maximum cap of the wrong size"
    assert len(set(maxcaps)) == len(maxcaps), "duplicate maximum cap"
    return maxcaps, info


def analyse(b, primes=(3, 5, 7), budget=1 << 20, zbudget=1_500_000):
    """Every invariant of this round for one board."""
    n, alpha = b["n"], b["alpha"]
    maxcaps, info = maxcap_matrix(b)
    ncap = len(maxcaps)
    sups = [tuple(E.bits(m)) for m in maxcaps]
    inc = [set(s) for s in sups]

    # Real census cross-check: the count of maximum caps is compared against the
    # item that owns it, so a broken enumeration cannot pass silently.  These
    # constants are quoted, not recomputed.
    name = b.get("name")
    assert name is not None, "board() must tag the board with its name"
    assert name in EXPECTED_MAXCAPS, "no cited census for board %r" % name
    assert ncap == EXPECTED_MAXCAPS[name], (
        "maximum-cap count %d disagrees with the cited census %d for %s"
        % (ncap, EXPECTED_MAXCAPS[name], name))

    deg = [0] * n
    for s in sups:
        for x in s:
            deg[x] += 1
    # sum(deg) == ncap * alpha is a tautology (every cap contributes exactly
    # alpha incidences); the informative half is that the degree is constant.
    assert sum(deg) == ncap * alpha
    assert min(deg) > 0, "a point lies in no maximum cap, so d_perp = 1"

    rows = [[1 if x in inc[j] else 0 for j in range(ncap)] for x in range(n)]
    r2, piv2 = rank2(maxcaps)
    rq, qcols = rank_q(rows, ncap)
    pr = {"2": r2}
    for p in primes:
        assert is_prime(p)
        pr[str(p)], _ = rank_mod(sups, p, n)
    for p, v in pr.items():
        assert v <= rq, "mod-%s rank exceeded the rank over Q" % p

    rep = {
        "points": n,
        "maxcaps": ncap,
        "alpha": alpha,
        "rank_Q": rq,
        "rank_Fp": pr,
        "mult_p": {p: rq - v for p, v in pr.items()},
        "dim_C": r2,
        "dim_Cperp": n - r2,
        "point_degree": min(deg),
        "nodes": info.get("nodes"),
    }

    # --- the lattice: exact index when full rank, primitivity in general
    if rq == n:
        mat = [[rows[x][j] for j in qcols] for x in range(n)]
        minor = abs(determinant(mat))
        assert minor != 0, "the Q-pivot minor is singular over Z"
        idx, basis_rank = lattice_index(
            [[1 if x in inc[j] else 0 for x in range(n)] for j in range(ncap)], n)
        assert idx is not None and basis_rank == n, "HNF basis lost rank"
        assert minor % idx == 0, "index does not divide the pivot minor"
        rep["index"] = idx
        rep["full_rank_minor_det"] = minor
        assert idx % alpha == 0, "alpha does not divide the index"
        val = {}
        for p, m in rep["mult_p"].items():
            v = 0
            while idx % (int(p) ** (v + 1)) == 0:
                v += 1
            assert v >= m, "index has fewer %s-factors than Smith invariants" % p
            val[p] = v
        rep["index_valuation"] = val
    else:
        # A rank-r minor of determinant +-1 certifies that the lattice is
        # primitive, i.e. equal to (Q-span) intersect Z^n: the saturation index
        # divides every rank-r minor, so gcd 1 forces it to be 1.
        rowsel = None
        for pstr, pv in sorted(pr.items(), key=lambda kv: int(kv[0])):
            if pv == rq:
                _, rowsel = rank_mod(
                    [tuple(j for j in range(ncap) if rows[x][j]) for x in range(n)],
                    int(pstr), ncap)
                break
        assert rowsel is not None, (
            "no tested prime attains rank_Q, so no rank-r minor could be formed; "
            "the lattice section would be silently empty")
        mat = [[rows[rowsel[i]][qcols[j]] for j in range(rq)]
               for i in range(rq)]
        det = abs(determinant(mat))
        assert det != 0, "the rank-r minor is singular"
        rep["rank_minor_det"] = det
        rep["primitive"] = (det == 1)
        for p, m in rep["mult_p"].items():
            v = 0
            while det % (int(p) ** (v + 1)) == 0:
                v += 1
            assert v >= m, "rank minor has fewer %s-factors than Smith invariants" % p
        # The saturation index divides every rank-r minor and is divisible
        # by p^mult_p for each p.  When the valuations of the minor match
        # mult_p exactly and the minor has no prime factor outside the
        # tested set, the two bounds meet and the index *is* the minor.
        tested = {int(p) for p in rep["mult_p"]}
        factors = _small_primes(det)
        rest = det
        for q in factors:
            while rest % q == 0:
                rest //= q
        # Sound only if every prime factor of the minor was actually tested:
        # a factor outside {2,3,5,7} would leave its valuation unconstrained.
        if (rest == 1
                and all(q in tested for q in factors)
                and all(_valuation(det, int(p)) == m
                        for p, m in rep["mult_p"].items())):
            rep["saturation_index"] = det

    # --- enumerators, where affordable
    piv = rref_bitrows(maxcaps)
    basis = [piv[p] for p in sorted(piv, reverse=True)]
    assert len(basis) == r2, "echelon basis has the wrong size"
    hist = dhist = None
    if 2 ** len(basis) <= budget:
        hist, _ = enumerate_code(basis, budget)
        rep["weight_enumerator_C"] = {str(k): v for k, v in sorted(hist.items())}
        rep["min_weight_C"] = min(k for k in hist if k)
    if len(basis) == n:
        rep["dual_is_zero"] = True
        dhist = {0: 1}
    elif 2 ** (n - len(basis)) <= budget:
        dbasis = kernel_basis(piv, n)
        assert len(dbasis) == n - r2, "dual basis has the wrong dimension"
        dhist, _ = enumerate_code(dbasis, budget)
        rep["weight_enumerator_Cperp"] = {str(k): v for k, v in sorted(dhist.items())}
        rep["min_weight_Cperp"] = min([k for k in dhist if k], default=None)
    if dhist is not None and len(dhist) > 1:
        rep["dual_word_count"] = sum(dhist.values()) - 1
    if hist is not None and dhist is not None:
        rep["macwilliams_agrees"] = (macwilliams(hist, r2, n) == dhist)
        assert rep["macwilliams_agrees"], "MacWilliams identity failed"

    # --- the two minimum zero-sum questions
    # point columns: a subset of points meeting every maximum cap evenly
    pts = [sum(1 << j for j in range(ncap) if (maxcaps[j] >> x) & 1) for x in range(n)]
    w, verified = min_zero_sum(pts, zbudget)
    rep["dual_distance"] = w
    if w is None:
        rep["dual_distance_lower_bound"] = verified + 1
    else:
        rep["dual_distance_witness"] = _witness(pts, w)
        if _binom(n, w) <= zbudget:
            rep["dual_distance_count"] = count_zero_sums(pts, w, zbudget)
    # cap columns: an even cover, i.e. a mod-2 dependency among maximum caps
    kerdim = ncap - r2
    rep["even_cover_dim"] = kerdim
    w2, verified2 = min_zero_sum(maxcaps, zbudget)
    rep["min_even_cover"] = w2
    if w2 is None:
        rep["min_even_cover_lower_bound"] = verified2 + 1
    else:
        cov = [0] * n
        for j in _witness(maxcaps, w2):
            for x in E.bits(maxcaps[j]):
                cov[x] += 1
        rep["min_even_cover_witness"] = list(_witness(maxcaps, w2))
        rep["min_even_cover_coverage"] = {str(k): v for k, v in
                                          sorted(_hist(cov).items())}
        if _binom(ncap, w2) <= zbudget:
            rep["min_even_cover_count"] = count_zero_sums(maxcaps, w2, zbudget)
    # Second, independent route for kappa, available exactly when the kernel is
    # small enough to enumerate: list every element of ker(A mod 2) and take the
    # minimum weight.  This is not the same algorithm as the meet in the middle.
    if kerdim and kerdim <= 20:
        pivA = rref_bitrows([
            sum(1 << j for j in range(ncap) if x in inc[j]) for x in range(n)])
        kb = kernel_basis(pivA, ncap)
        assert len(kb) == kerdim, "kernel dimension disagrees with |MAX| - dim C"
        _, kwords = enumerate_code(kb, budget)
        kmin = min(bin(w).count("1") for w in kwords if w)
        if w2 is not None:
            assert kmin == w2, "the two kappa routes disagree"
        else:
            assert kmin > verified2, "kernel enumeration beat the kappa lower bound"
    # An exhaustive dual enumeration settles the dual distance outright; the
    # meet-in-the-middle result must agree with it.
    if "min_weight_Cperp" in rep:
        if rep.get("dual_distance") is not None:
            assert rep["dual_distance"] == rep["min_weight_Cperp"],                 "meet-in-the-middle and the dual enumerator disagree"
        else:
            # The enumerator found a word the meet-in-the-middle could not reach;
            # its certified lower bound must still be strictly below it.
            assert rep["min_weight_Cperp"] > verified,                 "the dual enumerator beat the meet-in-the-middle lower bound"
        rep["dual_distance"] = rep["min_weight_Cperp"]
        rep.pop("dual_distance_lower_bound", None)
    return rep, maxcaps


def _valuation(x, p):
    v = 0
    while x % (int(p) ** (v + 1)) == 0:
        v += 1
    return v


def _small_primes(x, upto=97):
    out = []
    for q in range(2, upto + 1):
        if is_prime(q) and x % q == 0:
            out.append(q)
    return out


def _hist(values):
    out = {}
    for v in values:
        out[v] = out.get(v, 0) + 1
    return out


def _witness(cols, w):
    """The lexicographically first w-subset of columns summing to zero."""
    from itertools import combinations
    for S in combinations(range(len(cols)), w):
        s = 0
        for i in S:
            s ^= cols[i]
        if s == 0:
            return list(S)
    raise RuntimeError("no zero-sum witness found at weight %d" % w)

# ------------------------------------------------- minimum zero-sum subsets

def min_zero_sum(cols, budget=1_500_000):
    """Smallest number of columns whose sum is zero over F_2, exactly.

    Meet in the middle on the two halves of a candidate weight ``w``.  Only
    *collisions* are tested, never disjointness, and that is sound here: if an
    ``a``-set and a ``b``-set with ``a + b = w`` have equal sums, their
    symmetric difference is a zero-sum of size ``w - 2t`` for the overlap
    ``t <= min(a, b)``.  Since the loop excludes every smaller weight first,
    a collision at step ``w`` can only come from a genuine weight-``w``
    zero-sum (for even ``w`` the split is ``w/2 - 1`` and ``w/2 + 1`` so that
    the two halves can never be the same set).

    Weights are searched in increasing order, so the first hit is the minimum.
    The search stops when the middle level would exceed ``budget`` entries;
    in that case the returned weight is None and the second entry is the
    largest weight that was excluded exhaustively.
    """
    n = len(cols)
    if any(c == 0 for c in cols):
        return 1, None
    seen = set()
    for c in cols:
        if c in seen:
            return 2, None
        seen.add(c)
    verified = min(2, n)
    for w in range(3, n + 1):
        a = w // 2 if w % 2 else w // 2 - 1
        b = w - a
        if not (1 <= a < b):
            break
        if _binom(n, a) > budget or _binom(n, b) > budget:
            break
        left = set()
        for S in _comb_iter(n, a):
            s = 0
            for i in S:
                s ^= cols[i]
            left.add(s)
        hit = False
        for S in _comb_iter(n, b):
            s = 0
            for i in S:
                s ^= cols[i]
            if s in left:
                hit = True
                break
        if hit:
            return w, None
        verified = w
    return None, verified


def count_zero_sums(cols, w, budget=1_500_000):
    """Number of ``w``-subsets of columns summing to zero.  Exhaustive."""
    n = len(cols)
    if _binom(n, w) > budget:
        raise RuntimeError("counting budget exceeded at weight %d" % w)
    cnt = 0
    for S in _comb_iter(n, w):
        s = 0
        for i in S:
            s ^= cols[i]
        if s == 0:
            cnt += 1
    return cnt


def _comb_iter(n, k):
    """Iterate over k-subsets of range(n) as tuples (itertools-free order)."""
    from itertools import combinations
    return combinations(range(n), k)
