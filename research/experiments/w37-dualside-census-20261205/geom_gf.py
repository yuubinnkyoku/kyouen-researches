"""GF(q) 上の W(3,q) 構成（q=9 の GF(9) を含む）。

GF(9) = F_3[x]/(x^2+1)。元は整数 0..8 で a + b*x <-> a + 3b。
"""
import itertools


class PrimeField:
    def __init__(self, q):
        self.q = q
        self.zero, self.one = 0, 1

    def add(self, a, b):
        return (a + b) % self.q

    def neg(self, a):
        return (-a) % self.q

    def mul(self, a, b):
        return (a * b) % self.q

    def inv(self, a):
        assert a != 0
        return pow(a, -1, self.q)

    def elements(self):
        return list(range(self.q))


class GF9:
    """a + b*x, x^2 = -1 = 2 (mod 3)。"""

    q = 9

    def __init__(self):
        self.zero, self.one = 0, 1

    @staticmethod
    def _ab(a):
        return a % 3, a // 3

    @staticmethod
    def _pack(x, y):
        return (x % 3) + 3 * (y % 3)

    def add(self, a, b):
        a1, b1 = self._ab(a)
        a2, b2 = self._ab(b)
        return self._pack(a1 + a2, b1 + b2)

    def neg(self, a):
        a1, b1 = self._ab(a)
        return self._pack(-a1, -b1)

    def mul(self, a, b):
        a1, b1 = self._ab(a)
        a2, b2 = self._ab(b)
        # (a1+b1 x)(a2+b2 x) = a1a2 - b1b2 + (a1b2+a2b1) x   (x^2 = -1)
        return self._pack(a1 * a2 - b1 * b2, a1 * b2 + a2 * b1)

    def inv(self, a):
        assert a != 0
        a1, b1 = self._ab(a)
        norm = (a1 * a1 + b1 * b1) % 3  # (a+bx)(a-bx)
        assert norm != 0
        n = pow(norm, -1, 3)
        return self._pack(a1 * n, -b1 * n)

    def elements(self):
        return list(range(9))


def field(q):
    return PrimeField(q) if q in (2, 3, 5, 7, 11, 13) else GF9()


def build(q):
    F = field(q)
    E = F.elements()
    pts, idx = [], {}
    for v in itertools.product(E, repeat=4):
        if not any(v):
            continue
        k = next(i for i, c in enumerate(v) if c)
        iv = F.inv(v[k])
        w = tuple(F.mul(c, iv) for c in v)
        if w not in idx:
            idx[w] = len(pts)
            pts.append(w)
    P = len(pts)

    def B(u, v):
        t = F.add(
            F.neg(F.mul(u[0], v[1])), F.mul(u[1], v[0])
        )
        t = F.add(t, F.mul(u[2], v[3]))
        return F.add(t, F.neg(F.mul(u[3], v[2])))

    def normalize(z):
        k = next(i for i, c in enumerate(z) if c)
        iv = F.inv(z[k])
        return tuple(F.mul(c, iv) for c in z)

    def span2(p, w):
        out = {idx[normalize(w)]}
        for s in E:
            z = tuple(F.add(p[i], F.mul(s, w[i])) for i in range(4))
            if any(z):
                out.add(idx[normalize(z)])
        return frozenset(out)

    def hyperplane_basis(v):
        e = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
        cs = [B(v, x) for x in e]
        piv = next(i for i, c in enumerate(cs) if c)
        basis = []
        iv = F.inv(cs[piv])
        for i in range(4):
            if i == piv:
                continue
            w = [0, 0, 0, 0]
            w[i] = F.one
            w[piv] = F.neg(F.mul(cs[i], iv))
            basis.append(tuple(w))
        return basis

    lines = set()
    for p in pts:
        b1, b2, _ = hyperplane_basis(p)
        cands = [b2] + [
            tuple(F.add(b1[i], F.mul(t, b2[i])) for i in range(4)) for t in E
        ]
        for w in cands:
            if not any(w):
                continue
            s = span2(p, w)
            if len(s) == q + 1:
                lines.add(s)
    lines = sorted(lines, key=lambda s: tuple(sorted(s)))
    return pts, lines


def incidence(q):
    pts, lines = build(q)
    P, L = len(pts), len(lines)
    A = [[0] * P for _ in range(L)]
    for li, ln in enumerate(lines):
        for p in ln:
            A[li][p] = 1
    return pts, lines, A


def check(q):
    pts, lines = build(q)
    P, L = len(pts), len(lines)
    assert P == (q + 1) * (q * q + 1), (q, P)
    assert L == (q + 1) * (q * q + 1), (q, L)
    assert all(len(ln) == q + 1 for ln in lines), "line size"
    d = [0] * P
    for ln in lines:
        for p in ln:
            d[p] += 1
    assert all(x == q + 1 for x in d), "lines per point"
    return P, L
