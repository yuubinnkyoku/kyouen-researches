"""GF(4) arithmetic and the projective geometry of PG(3,4).

Elements are encoded as integers 0,1,2,3 with 2 = w, 3 = w^2 = w + 1, and
w^2 + w + 1 = 0.  Multiplication goes through a log/antilog table because
F_4^* is cyclic of order 3; that table is built here rather than hard coded so
the module can state its own consistency conditions.
"""

# --- field -----------------------------------------------------------------

_ADD = [[a ^ b for b in range(4)] for a in range(4)]

# F_4^* is cyclic of order 3 with generator 2 = w, and 3 = w^2 = w + 1.
_EXP = {0: 1, 1: 2, 2: 3}
_LOG = {1: 0, 2: 1, 3: 2}
_MUL = [[0] * 4 for _ in range(4)]
for _a in range(4):
    for _b in range(4):
        if _a and _b:
            _MUL[_a][_b] = _EXP[(_LOG[_a] + _LOG[_b]) % 3]

Q = 4
N = 4


def add(a, b):
    return _ADD[a][b]


def mul(a, b):
    return _MUL[a][b]


def neg(a):
    return a  # characteristic 2


def inv(a):
    if a == 0:
        raise ZeroDivisionError("0 has no inverse in F_4")
    for b in (1, 2, 3):
        if mul(a, b) == 1:
            return b
    raise ZeroDivisionError(a)


def sq(a):
    return mul(a, a)


def cube(a):
    return mul(mul(a, a), a)


def pow_(a, e):
    out = 1
    for _ in range(e):
        out = mul(out, a)
    return out


def normalize(v):
    """Projective normalisation: first nonzero coordinate becomes 1."""
    for x in v:
        if x != 0:
            c = inv(x)
            return tuple(mul(c, y) for y in v)
    raise ValueError("zero vector has no projective class")


def is_zero(v):
    return all(x == 0 for x in v)


def all_points(n=N, q=Q):
    seen, out = set(), []
    import itertools
    for v in itertools.product(range(q), repeat=n):
        if is_zero(v):
            continue
        p = normalize(v)
        if p not in seen:
            seen.add(p)
            out.append(p)
    return sorted(out)


def dot(u, p):
    s = 0
    for x, y in zip(u, p):
        s = add(s, mul(x, y))
    return s


def span2(p, r):
    """The projective line through two independent points."""
    out = set()
    for a in range(Q):
        for b in range(Q):
            v = tuple(add(mul(a, x), mul(b, y)) for x, y in zip(p, r))
            if not is_zero(v):
                out.add(normalize(v))
    return frozenset(out)


def all_lines():
    pts = all_points()
    lines = set()
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            lines.add(span2(pts[i], pts[j]))
    return sorted(lines, key=sorted)


def all_hyperplanes():
    import itertools
    return sorted(set(normalize(v) for v in itertools.product(range(Q), repeat=N)
                      if not is_zero(v)))


def mat_vec(m, v):
    return tuple(_sum(mul(m[r][c], v[c]) for c in range(len(v)))
                 for r in range(len(m)))


def _sum(terms):
    s = 0
    for t in terms:
        s = add(s, t)
    return s


def det(m):
    n = len(m)
    if n == 1:
        return m[0][0]
    s = 0
    for c in range(n):
        if m[0][c] == 0:
            continue
        minor = [row[:c] + row[c + 1:] for row in m[1:]]
        s = add(s, mul(m[0][c], det(minor)))
    return s


def mat_mul(a, b):
    n, m, k = len(a), len(b[0]), len(b)
    return [[_sum(mul(a[i][t], b[t][j]) for t in range(k)) for j in range(m)]
            for i in range(n)]


def weight(v):
    return sum(1 for x in v if x != 0)
