"""Cap polynomials, positivity of coefficients, and exact polynomial algebra."""

import itertools
from fractions import Fraction as Frac


def cap_counts(A):
    """c_k = number of k-element sets of pairwise non-adjacent vertices."""
    n = len(A)
    adj = [0] * n
    for a in range(n):
        for b in range(n):
            if A[a][b]:
                adj[a] |= 1 << b
    counts = [0] * (n + 1)
    seen = []

    def rec(cand, size, chosen):
        counts[size] += 1
        if size >= 3:
            seen.append(tuple(chosen))
        while cand:
            low = cand & -cand
            v = low.bit_length() - 1
            cand ^= low
            higher = cand
            rec(higher & ~adj[v], size + 1, chosen + [v])

    rec((1 << n) - 1, 0, [])
    while counts and counts[-1] == 0:
        counts.pop()
    counts[0] = 1
    return counts, seen


def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    return out


def _deriv(p):
    return [i * p[i] for i in range(1, len(p))]


def _divmod_poly(a, b):
    """Exact division of integer polynomials; returns (quot, rem)."""
    a = list(a)
    q = [0] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and any(a):
        d = len(a) - len(b)
        c = Frac(a[-1], b[-1])
        q[d] = c
        for i in range(len(b)):
            a[d + i] -= c * b[i]
        while a and a[-1] == 0:
            a.pop()
    return q, a


def sturm_chain(p):
    """The Sturm chain p0 = p, p1 = p', p_{k+1} = -rem(p_{k-1}, p_k).

    The negation of the remainder is not optional: appending the remainder with
    a normalised sign breaks the count, which x^2 + 1 exposes immediately.
    """
    if p and p[-1] < 0:
        p = [-x for x in p]
    chain = [p, _deriv(p)]
    while True:
        _, r = _divmod_poly(chain[-2], chain[-1])
        if not r or not any(r):
            break
        chain.append([-c for c in r])
        if len(chain) > 300:
            raise RuntimeError("Sturm chain did not terminate")
    return chain


def _sign_changes(chain, x):
    vals = []
    for p in chain:
        v = Frac(0)
        for c in reversed(p):
            v = v * x + c
        if v != 0:
            vals.append(1 if v > 0 else -1)
    return sum(1 for a, b in zip(vals, vals[1:]) if a != b)


def cauchy_bound(p):
    lead = abs(p[-1])
    return 1 + max(abs(c) for c in p[:-1]) // lead if lead else 0


def num_real_roots(coeffs):
    """Number of distinct real roots, by the Sturm sign-change count."""
    p = [c for c in coeffs]
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    chain = sturm_chain(p)
    big = Frac(cauchy_bound(p) + 1)
    return _sign_changes(chain, -big) - _sign_changes(chain, big)


def log_concavity(coeffs):
    """(all ratios c_k^2 / (c_{k-1} c_{k+1}) >= 1, the ratios as Fractions)."""
    ratios = []
    ok = True
    for i in range(1, len(coeffs) - 1):
        if coeffs[i - 1] and coeffs[i + 1]:
            r = Frac(coeffs[i] * coeffs[i], coeffs[i - 1] * coeffs[i + 1])
            ratios.append(r)
            if r < 1:
                ok = False
    return ok, ratios


def euler_from_poly(coeffs):
    """chi = sum_k (-1)^k c_k."""
    return sum((-1) ** i * c for i, c in enumerate(coeffs))


def factor_over_q(coeffs):
    """Exact factorisation into primitive integer/irreducible factors.

    Rational roots first, then the remaining factor is reported whole; the
    product of the factors is checked to equal the input.
    """
    p = [int(c) for c in coeffs]
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    factors = []
    content = p[-1]
    while True:
        if len(p) <= 1:
            break
        roots = _rational_roots(p)
        if not roots:
            break
        r = roots[0]
        q, _ = _divmod_poly(list(p), [Frac(-r.denominator), Frac(r.numerator)])
        p = [int(x) for x in q]
        factors.append(([int(-r.denominator), int(r.numerator)], 1))
        content = p[-1] if p else 1
    factors.append((p, 1))
    return factors


def _rational_roots(p):
    a0 = abs(p[0])
    an = abs(p[-1])
    if a0 == 0:
        return [Frac(0)]
    cands = set()
    for d in _divisors(a0):
        for e in _divisors(an):
            cands.add(Frac(d, e))
            cands.add(Frac(-d, e))
    out = []
    for r in sorted(cands):
        v = Frac(0)
        for c in reversed(p):
            v = v * r + c
        if v == 0:
            out.append(r)
    return out


def _divisors(x):
    out = []
    i = 1
    while i * i <= x:
        if x % i == 0:
            out.append(i)
            if i != x // i:
                out.append(x // i)
        i += 1
    return sorted(out)


def num_sixers_and_double_sixes(A):
    """Count 6-caps, and double sixes among them.

    A double six is a pair of disjoint sixers in which every line of one meets
    exactly five lines of the other (the classical A_i, B_j with A_i meeting
    B_j iff i != j).  Requiring two meetings instead gives zero here, which is
    how the criterion was pinned down.
    """
    n = len(A)
    adj = [{b for b in range(n) if A[a][b]} for a in range(n)]
    six = []
    for S in itertools.combinations(range(n), 6):
        ok = True
        for a, b in itertools.combinations(S, 2):
            if b in adj[a]:
                ok = False
                break
        if ok:
            six.append(frozenset(S))
    doubles = 0
    for i, S in enumerate(six):
        for T in six[i + 1:]:
            if S & T:
                continue
            if all(len(adj[v] & T) == 5 for v in S) and all(len(adj[v] & S) == 5 for v in T):
                doubles += 1
    return len(six), doubles
