"""gfpg.py - GF(p^h) arithmetic tables + PG(2,q) point/line/conic utilities.

Self-contained implementation for the K1430 experiment kit.
GF construction: prime field -> polynomial ring mod an irreducible polynomial.
Encodings: elements are small ints in [0,q); for GF(p^h) with p prime, an
element a_0 + a_1 t + ... is encoded as sum a_i * p^i (little-endian digits).
"""
import itertools

# irreducible moduli (coefficient-digit encoding, little endian, over GF(p))
MODULI = {
    4: (2, 0b111),        # t^2+t+1
    8: (2, 0b1011),       # t^3+t+1
    16: (2, 0b10011),     # t^4+t+1
    32: (2, 0b100101),    # t^5+t^2+1
    64: (2, 0b1000011),   # t^6+t+1
    128: (2, 0b10000011), # t^7+t+1
    256: (2, 0x11d),      # t^8+t^4+t^3+t^2+1
    9: (3, 10),          # t^2+1 over GF(3): digits (1,0,1) base 3
    25: (5, 27),         # t^2+2 over GF(5): digits (2,0,1) base 5
    27: (3, 0b1001),      # t^3+2? -> handled specially; use t^3-t+... see below
}

class GF:
    """Galois field GF(p^h) with table arithmetic."""
    def __init__(self, q):
        self.q = q
        if q in (2, 3, 5, 7, 11, 13, 31, 121 // 11):
            self.p, self.h, self.mod = q, 1, None
        else:
            self.p, self.mod = MODULI[q]
            self.h = len(self._digits(self.mod)) - 1
        p = self.p
        # digit-wise addition/subtraction (componentwise mod p)
        def _add(a, b):
            va = a; vb = b; s = 0; pp = 1
            for _ in range(self.h if self.mod else 1):
                s += ((va % p) + (vb % p)) % p * pp
                va //= p; vb //= p; pp *= p
            return s
        def _sub(a, b):
            va = a; vb = b; s = 0; pp = 1
            for _ in range(self.h if self.mod else 1):
                s += ((va % p) - (vb % p)) % p * pp
                va //= p; vb //= p; pp *= p
            return s
        self.add_t = [[_add(a, b) for b in range(q)] for a in range(q)]
        self.sub_t = [[_sub(a, b) for b in range(q)] for a in range(q)]
        mul = [[0] * q for _ in range(q)]
        if self.mod is None:
            for a in range(q):
                for b in range(q):
                    mul[a][b] = (a * b) % q
        else:
            for a in range(q):
                for b in range(q):
                    mul[a][b] = self._polymul(a, b)
        self.mul_t = mul
        inv = [0] * q
        for a in range(1, q):
            for b in range(1, q):
                if mul[a][b] == 1:
                    inv[a] = b
                    break
        self.inv_t = inv
        # log/exp not needed; table only

    def _digits(self, a):
        p = self.p
        out = []
        while a > 0:
            out.append(a % p)
            a //= p
        return out

    def _polymul(self, a, b):
        p, h, mod = self.p, self.h, self.mod
        A = self._digits(a)
        B = self._digits(b)
        C = [0] * (2 * h + 1)
        for i, ca in enumerate(A):
            for j, cb in enumerate(B):
                C[i + j] = (C[i + j] + ca * cb) % p
        # reduce modulo `mod` (degree h); C has degree <= 2h-2
        mdig = self._digits(mod)  # length h+1
        for d in range(2 * h - 2, h - 1, -1):
            c = C[d]
            if c:
                for i in range(h + 1):
                    C[d - h + i] = (C[d - h + i] - c * mdig[i]) % p
                C[d] = 0
        # encode back
        val = 0
        pp = 1
        for i in range(h):
            val += C[i] * pp
            pp *= p
        return val

    def add(self, a, b):
        return self.add_t[a][b]

    def mul(self, a, b):
        return self.mul_t[a][b]

    def inv(self, a):
        assert a != 0
        return self.inv_t[a]

    def neg(self, a):
        return self.sub_t[a][0]


class PG2:
    """Projective plane PG(2,q): points as canonical tuples, lines as frozensets."""
    def __init__(self, gf):
        self.gf = gf
        self.q = gf.q
        pts = []
        seen = set()
        # enumerate all nonzero (x,y,z) up to scalar; canonical: first nonzero coord == 1
        rng = range(gf.q)
        for x in rng:
            for y in rng:
                for z in rng:
                    if (x, y, z) == (0, 0, 0):
                        continue
                    can = self._canon((x, y, z))
                    if can not in seen:
                        seen.add(can)
                        pts.append(can)
        # sort deterministically: by (x,y,z) tuple with z=... keep insertion order but sort by rank of "affine first"? keep sorted by tuple
        pts.sort()
        self.points = pts
        self.n = len(pts)
        assert self.n == gf.q * gf.q + gf.q + 1, (self.n, gf.q)
        self.index = {p: i for i, p in enumerate(pts)}
        # lines through pairs (for small q), built lazily
        self._line_cache = {}

    def _canon(self, p):
        g = self.gf
        x, y, z = p
        if x != 0:
            s = g.inv(x)
            return (1, g.mul(s, y), g.mul(s, z))
        if y != 0:
            s = g.inv(y)
            return (0, 1, g.mul(s, z))
        return (0, 0, 1)

    def cross(self, a, b):
        g = self.gf
        # line (u,v,w) with ux+vy+wz=0 through a,b: cross product
        u = g.sub_t[g.mul(a[1], b[2])][g.mul(a[2], b[1])]
        v = g.sub_t[g.mul(a[2], b[0])][g.mul(a[0], b[2])]
        w = g.sub_t[g.mul(a[0], b[1])][g.mul(a[1], b[0])]
        return (u, v, w)

    def collinear(self, a, b, c):
        g = self.gf
        u, v, w = self.cross(a, b)
        if (u, v, w) == (0, 0, 0):
            return True
        return (g.add(g.add(g.mul(u, c[0]), g.mul(v, c[1])), g.mul(w, c[2]))) == 0

    def line_points(self, a, b):
        key = (a, b)
        lp = self._line_cache.get(key)
        if lp is None:
            u, v, w = self.cross(a, b)
            assert (u, v, w) != (0, 0, 0)
            g = self.gf
            lp = []
            for pt in self.points:
                if (g.add(g.add(g.mul(u, pt[0]), g.mul(v, pt[1])), g.mul(w, pt[2]))) == 0:
                    lp.append(pt)
            assert len(lp) == self.q + 1
            lp = tuple(sorted(lp))
            self._line_cache[key] = lp
        return lp


def eval_q(gf, coeffs, pt):
    """coeffs = (a,b,c,f,g,h) for Q = a x^2+b y^2+c z^2+f xy+g xz+h yz."""
    a, b, c, f, g, h = coeffs
    x, y, z = pt
    m = gf.mul
    s = gf.add
    t = m(x, x)
    acc = m(a, t)
    acc = s(acc, m(b, m(y, y)))
    acc = s(acc, m(c, m(z, z)))
    acc = s(acc, m(f, m(x, y)))
    acc = s(acc, m(g, m(x, z)))
    acc = s(acc, m(h, m(y, z)))
    return acc


def zero_set(gf, coeffs, pg):
    return tuple(p for p in pg.points if eval_q(gf, coeffs, p) == 0)


def is_nonsingular(gf, coeffs):
    """Nonsingular conic criterion.
    odd char: det symmetric matrix [[a,f/2,g/2],[f/2,b,h/2],[g/2,h/2,c]] != 0.
    char 2: polar matrix [[0,f,g],[f,0,h],[g,h,0]] must have rank 2
            (>=2 of f,g,h nonzero) and Q(radical) != 0.
    """
    a, b, c, f, g, h = coeffs
    if gf.p != 2:
        inv2 = gf.inv(2)
        m = gf.mul
        # det of [[a,f/2,g/2],[f/2,b,h/2],[g/2,h/2,c]]
        f2, g2, h2 = m(inv2, f), m(inv2, g), m(inv2, h)
        t1 = gf.sub_t[m(b, c)][m(h2, h2)]
        t2 = gf.sub_t[m(f2, c)][m(h2, g2)]
        t3 = gf.sub_t[m(f2, h2)][m(b, g2)]
        det = gf.add(gf.add(m(a, t1), gf.sub_t[0][m(f2, t2)]), m(g2, t3))
        return det != 0
    else:
        # char 2: polar matrix P=[[0,f,g],[f,0,h],[g,h,0]] is alternating;
        # rank(P) in {0,2}; rank 2 iff (f,g,h) != (0,0,0).
        # nonsingular conic iff rank(P)=2 and Q(r)=0 is false on rad(P),
        # i.e. Q(r)!=0 for a radical vector r (nucleus has Q(r)!=0? no: the
        # radical vector r satisfies Q(r)!=0 exactly for nonsingular conics).
        if f == 0 and g == 0 and h == 0:
            return False
        if f != 0:
            rad = (gf.mul(h, f), gf.mul(g, f), gf.mul(f, f))
        elif g != 0:
            rad = (h, g, 0)
        else:
            rad = (1, 0, 0)
        return eval_q(gf, coeffs, rad) != 0


def solve_linear(gf, rows, ncols):
    """Solve homogeneous system rows x v = 0 over gf.
    Returns (basis of solution space, rank). Gaussian elimination."""
    m = [list(r) for r in rows]
    nrows = len(m)
    rank = 0
    piv_cols = []
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, nrows):
            if m[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        invp = gf.inv(m[r][c])
        for j in range(ncols):
            m[r][j] = gf.mul(m[r][j], invp)
        for i in range(nrows):
            if i != r and m[i][c] != 0:
                fac = m[i][c]
                for j in range(ncols):
                    m[i][j] = gf.sub_t[m[i][j]][gf.mul(fac, m[r][j])]
        piv_cols.append(c)
        rank += 1
        r += 1
        if r == nrows:
            break
    free_cols = [c for c in range(ncols) if c not in piv_cols]
    basis = []
    for fc in free_cols:
        v = [0] * ncols
        v[fc] = 1
        for i, pc in enumerate(piv_cols):
            v[pc] = gf.neg(m[i][fc]) if False else gf.sub_t[0][m[i][fc]]
        basis.append(v)
    return basis, rank


def conic_through(gf, pg, pts5):
    """Unique conic through 5 points in general position.
    Returns coeffs (a,b,c,f,g,h) up to scalar, or None if solution space != 1-dim."""
    rows = []
    for p in pts5:
        x, y, z = p
        m = gf.mul
        rows.append([m(x, x), m(y, y), m(z, z), m(x, y), m(x, z), m(y, z)])
    basis, rank = solve_linear(gf, rows, 6)
    if rank != 5:
        return None
    assert len(basis) == 1
    return tuple(basis[0])
