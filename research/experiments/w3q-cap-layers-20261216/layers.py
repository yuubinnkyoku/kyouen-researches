"""Cap counts by size, cap strata by span, and exact real-root counting.

Two independent ways to count caps of size k are implemented, because the round's
claims are counting claims and a single method could be wrong in a way its own test
cannot see:

  * `count_by_recursion`  -- canonical extension of caps, counts every size <= kmax.
  * `count_by_pairs`      -- N_2 = sum_i |N(i)|/2 and N_3 = sum_{pairs} |common|/3,
                             which touches only pairs, never triples.

They are cross-checked on every board where both are affordable.
"""

from fractions import Fraction as Frac


def popcount(x):
    return bin(x).count("1")


# ---------------------------------------------------------------- counting

def count_by_recursion(nonadj, kmax):
    """Number of caps of each size 1..kmax, by canonical extension."""
    n = len(nonadj)
    counts = [0] * (kmax + 1)
    counts[0] = 1

    def walk(avail, size):
        counts[size] += 1
        if size == kmax:
            return
        m = avail
        while m:
            bit = m & -m
            i = bit.bit_length() - 1
            walk(avail & nonadj[i] & ~((1 << (i + 1)) - 1), size + 1)
            m ^= bit

    walk((1 << n) - 1, 0)
    return counts


def _lowest(m):
    return (m & -m).bit_length() - 1


def count_by_pairs(nonadj):
    """(N_2, N_3) using pairs only.  Exact: each k-cap has C(k,2) pairs."""
    n = len(nonadj)
    n2 = 0
    for i in range(n):
        n2 += popcount(nonadj[i])
    assert n2 % 2 == 0
    n2 //= 2
    n3 = 0
    for i in range(n):
        m = nonadj[i] & ~((1 << (i + 1)) - 1)
        while m:
            bit = m & -m
            j = bit.bit_length() - 1
            n3 += popcount(nonadj[i] & nonadj[j])
            m ^= bit
    assert n3 % 3 == 0
    return n2, n3 // 3


def count_by_triples(nonadj):
    """N_4 using triples: each 4-cap has C(4,3) = 4 triples."""
    n = len(nonadj)
    total = 0
    for i in range(n):
        mi = nonadj[i] & ~((1 << (i + 1)) - 1)
        while mi:
            bi = mi & -mi
            j = bi.bit_length() - 1
            mj = mi & nonadj[j] & ~((1 << (j + 1)) - 1)
            while mj:
                bj = mj & -mj
                kk = bj.bit_length() - 1
                total += popcount(nonadj[i] & nonadj[j] & nonadj[kk])
                mj ^= bj
            mi ^= bi
    assert total % 4 == 0
    return total // 4


def enumerate_caps(nonadj, kmax):
    """All caps of size 1..kmax as tuples, each once."""
    n = len(nonadj)
    out = [[] for _ in range(kmax + 1)]
    out[0] = [()]

    def walk(prefix, avail):
        if len(prefix) < kmax:
            pass
        m = avail
        while m:
            bit = m & -m
            i = bit.bit_length() - 1
            nxt = prefix + (i,)
            if len(nxt) <= kmax:
                out[len(nxt)].append(nxt)
            walk(nxt, avail & nonadj[i] & ~((1 << (i + 1)) - 1))
            m ^= bit

    walk((), (1 << n) - 1)
    return out


# ---------------------------------------------------------------- linear algebra over GF

def rank_rows(rows, F):
    """Rank of a matrix given as a list of rows of field elements."""
    rows = [list(r) for r in rows if any(x != 0 for x in r)]
    if not rows:
        return 0
    ncol = len(rows[0])
    rank, where = 0, 0
    for col in range(ncol):
        piv = None
        for r in range(rank, len(rows)):
            if rows[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        inv = F.inv[rows[rank][col]]
        rows[rank] = [F.mul[inv][x] for x in rows[rank]]
        for r in range(len(rows)):
            if r != rank and rows[r][col] != 0:
                f = rows[r][col]
                rows[r] = [F.add[rows[r][c]][F.neg[F.mul[f][rows[rank][c]]]]
                           for c in range(ncol)]
        rank += 1
        if rank == len(rows):
            break
    return rank


def span_rank(board, cap):
    F = board["field"]
    rows = [list(board["points"][i]) for i in cap]
    return rank_rows(rows, F)


def gram_rank(board, cap):
    F = board["field"]
    form = board["form"]
    pts = board["points"]
    rows = [[form(pts[i], pts[j]) for j in cap] for i in cap]
    return rank_rows(rows, F)


def strata_census(board, nmax=None):
    """Census of caps by (size, dim span, rank of the Gram matrix)."""
    nonadj = _noncollinear(board)
    v = len(board["points"])
    census = {}
    stack = [((), (1 << v) - 1)]
    while stack:
        prefix, avail = stack.pop()
        if prefix:
            key = (len(prefix), span_rank(board, prefix), gram_rank(board, prefix))
            census[key] = census.get(key, 0) + 1
        if nmax is not None and len(prefix) >= nmax:
            continue
        m = avail
        while m:
            bit = m & -m
            i = bit.bit_length() - 1
            stack.append((prefix + (i,), avail & nonadj[i] & ~((1 << (i + 1)) - 1)))
            m ^= bit
    return {("%dx%d" % (k[1], k[2]), k[0]): c for k, c in census.items()}


def _noncollinear(board):
    v = len(board["points"])
    full = (1 << v) - 1
    col = board["collinear"]
    return [full & ~col[i] & ~(1 << i) for i in range(v)]


# ---------------------------------------------------------------- closed form

def binom(a, b):
    if b < 0 or b > a:
        return 0
    r = 1
    for i in range(b):
        r = r * (a - i) // (i + 1)
    return r


def hyperbolic_planes(q):
    """Non-degenerate 2-spaces of a 4-dimensional symplectic space."""
    total_2spaces = (q * q + 1) * (q * q + q + 1)
    lines = (q + 1) * (q * q + 1)
    return total_2spaces - lines


def predict_low(q, k):
    """Two-block formula for N_k(W(3,q)).  Only k = 2, 3: at k >= 4 the caps that
    span the whole space are missing from it, so it must not answer there."""
    if k not in (2, 3):
        raise ValueError("the two-block formula is only valid for k = 2, 3, not k = %r" % (k,))
    P = hyperbolic_planes(q)
    n = (q + 1) * (q * q + 1)
    return P * binom(q + 1, k) + n * binom(q + 1, k) * (q ** k - q * q)


def predict_low_blocks(q, k):
    P = hyperbolic_planes(q)
    n = (q + 1) * (q * q + 1)
    return {"2x2": P * binom(q + 1, k),
            "3x2": n * binom(q + 1, k) * (q ** k - q * q)}


# ---------------------------------------------------------------- polynomials

def _trim(p):
    p = [Frac(x) for x in p]
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def _deriv(p):
    p = _trim(p)
    if len(p) <= 1:
        return [Frac(0)]
    return _trim([p[i] * i for i in range(1, len(p))])


def _divmod_poly(a, b):
    a, b = _trim(a), _trim(b)
    db, lb = len(b) - 1, b[-1]
    q = [Frac(0)] * max(len(a) - db, 1)
    while len(a) - 1 >= db:
        c = a[-1] / lb
        sh = len(a) - 1 - db
        q[sh] = c
        for i in range(db + 1):
            a[sh + i] -= c * b[i]
        a = _trim(a)
        if len(a) == 1 and a[0] == 0:
            break
    return _trim(q), _trim(a)


def sturm_chain(p):
    chain = [_trim(p), _deriv(p)]
    while True:
        _, r = _divmod_poly(chain[-2], chain[-1])
        if len(r) == 1 and r[0] == 0:
            break
        chain.append([-c for c in r])
        if len(chain) > 300:
            raise RuntimeError("Sturm chain did not terminate")
    return chain


def _sign_changes(chain, x):
    vals = []
    for p in chain:
        s = Frac(0)
        for c in reversed(p):
            s = s * x + c
        if s != 0:
            vals.append(s)
    return sum(1 for i in range(len(vals) - 1) if (vals[i] > 0) != (vals[i + 1] > 0))


def cauchy_bound(coeffs):
    """Every real root lies inside [-B, B] for B = 1 + max |a_i / a_n| (Cauchy)."""
    c = _trim(coeffs)
    lead = abs(c[-1])
    if lead == 0:
        raise ValueError("leading coefficient must be non-zero")
    return 1 + max(abs(x) / lead for x in c[:-1])


def num_real_roots(coeffs):
    """Number of distinct real roots, by the Sturm sign-change count."""
    chain = sturm_chain(coeffs)
    big = Frac(cauchy_bound(coeffs))
    return _sign_changes(chain, -big) - _sign_changes(chain, big)


def log_concavity_ratios(coeffs):
    """c_k^2 / (c_{k-1} c_{k+1}) for the coefficient list, skipping zeros."""
    out = []
    c = coeffs
    for i in range(1, len(c) - 1):
        if c[i - 1] and c[i + 1]:
            out.append(Frac(c[i] * c[i], c[i - 1] * c[i + 1]))
    return out
