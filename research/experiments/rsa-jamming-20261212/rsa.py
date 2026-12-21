"""Random sequential adsorption (jamming) of safe sets on the square board.

Process: repeatedly add a stone at a uniformly random still-safe empty point
until the set is maximal (jammed).  We measure the distribution of the jammed
size J on n x n boards and compare it with the known minimum-maximal sizes
s_8 = 8 (K0032) and s_10 = 10 (K0034).

Safety bookkeeping (the fast path): a point p is unsafe iff some triple of
placed stones forms a forbidden quadruple with p, i.e. the generalized-circle
determinant det[[x^2+y^2, x, y, 1]] == 0 for the 4 points.  For a fixed triple
(a, b, s) that determinant is affine in p's row:
alpha*(x^2+y^2) + beta*x + gamma*y + delta, where the coefficients are the
signed 3x3 minors of the triple.  After placing s, the newly threatened points
are therefore the lattice points on the circle/line through each pair (a, b)
of earlier stones together with s.  For each x the equation is quadratic in y;
solving it with integer discriminants enumerates exactly those points.

The direct predicate (plain 4x4 integer determinant, Bareiss) is kept as the
independent checker: test_rsa.py asserts the minor form vanishes exactly
where the direct determinant does (random quadruples), and that jammed sets
produced by the fast path are genuinely maximal under the direct predicate.

Standard library only (matches the locked repo environment).
"""

import itertools
from math import isqrt


def det4(rows):
    """Direct 4x4 determinant (Bareiss) of rows [x^2+y^2, x, y, 1]."""
    m = [list(r) for r in rows]
    prev = 1
    sign = 1
    n = 4
    for k in range(n - 1):
        if m[k][k] == 0:
            swap = next((i for i in range(k + 1, n) if m[i][k] != 0), None)
            if swap is None:
                return 0
            m[k], m[swap] = m[swap], m[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                m[i][j] = (m[i][j] * m[k][k] - m[i][k] * m[k][j]) // prev
            m[i][k] = 0
        prev = m[k][k]
        if prev == 0:
            return 0
    return sign * m[n - 1][n - 1]


def is_forbidden_direct(pts):
    return det4([[x * x + y * y, x, y, 1] for (x, y) in pts]) == 0


def triple_minors(a, b, s):
    """Signed minors (alpha, beta, gamma, delta) of rows a, b, s such that
    det[p, a, b, s] = alpha*(x^2+y^2) + beta*x + gamma*y + delta for p=(x,y)
    (up to an overall sign, irrelevant for zeroness)."""
    rows = [[x * x + y * y, x, y, 1] for (x, y) in (a, b, s)]

    def minor3(cols):
        m = [[rows[r][c] for c in cols] for r in range(3)]
        return (
            m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
        )

    # Cofactors of p's row in the 4x4 determinant with p first:
    # coefficient of row entry j is (-1)^j * minor deleting column j.
    return (
        minor3((1, 2, 3)),
        -minor3((0, 2, 3)),
        minor3((0, 1, 3)),
        -minor3((0, 1, 2)),
    )


def circle_line_points(coeffs, n):
    """All lattice points (x, y) in [0, n)^2 with
    alpha*(x^2+y^2) + beta*x + gamma*y + delta == 0."""
    alpha, beta, gamma, delta = coeffs
    out = []
    for x in range(n):
        c = alpha * x * x + beta * x + delta  # alpha*y^2 + gamma*y + c == 0
        if alpha == 0:
            if gamma == 0:
                if c == 0:
                    out.extend((x, y) for y in range(n))
            else:
                num = -c
                if num % gamma == 0:
                    y = num // gamma
                    if 0 <= y < n:
                        out.append((x, y))
            continue
        disc = gamma * gamma - 4 * alpha * c
        if disc < 0:
            continue
        d = isqrt(disc)
        if d * d != disc:
            continue
        for num in (-gamma - d, -gamma + d):
            den = 2 * alpha
            if num % den == 0:
                y = num // den
                if 0 <= y < n:
                    out.append((x, y))
    return out


def is_maximal_direct(placed, n):
    """Independent check: placed set is safe and every empty point completes
    a forbidden quadruple with some placed triple."""
    placed = list(placed)
    occupied = set(placed)
    for quad in itertools.combinations(placed, 4):
        if is_forbidden_direct(quad):
            return False
    triples = list(itertools.combinations(placed, 3))
    for x in range(n):
        for y in range(n):
            if (x, y) in occupied:
                continue
            if not any(is_forbidden_direct(t + ((x, y),)) for t in triples):
                return False
    return True


def rsa_run(n, rng):
    """One RSA run on the n x n board.  rng is a random.Random.
    Returns the jammed set as a list of (x, y)."""
    available = [[True] * n for _ in range(n)]  # available[x][y]
    placed = []
    while True:
        choices = [(x, y) for x in range(n) for y in range(n) if available[x][y]]
        if not choices:
            return placed
        s = rng.choice(choices)
        placed.append(s)
        available[s[0]][s[1]] = False
        # Threaten points p for which some pair (a, b) of earlier stones has
        # {a, b, s, p} forbidden.
        if len(placed) >= 3:
            for a, b in itertools.combinations(placed[:-1], 2):
                for (x, y) in circle_line_points(triple_minors(a, b, s), n):
                    available[x][y] = False
