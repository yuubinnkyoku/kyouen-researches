"""Independent re-derivation of CLAIM D: the explicit cubic surface

  F = x^3 + x^2 y + x^2 z + x^2 w + x y z + x w^2 + y^2 z + y^2 w + y z^2 + y z w + y w^2
      + z^3 + z w^2      over F_2

Its numbers of projective points over F_2, F_4, F_8, F_16, F_32, and the absence of singular
points over F_2, F_4, F_8, F_16 (a projective point is singular iff all four partial
derivatives vanish there).  No repository modules are imported.
"""

import itertools
import json
from collections import Counter

# ---------------------------------------------------------------- GF(2^m) --------------
MODS = {1: 0b11, 2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101, 6: 0b1000011}


def poly_rem(a, b):
    db = b.bit_length() - 1
    while a and a.bit_length() - 1 >= db:
        a ^= b << (a.bit_length() - 1 - db)
    return a


class GF(object):
    def __init__(self, m):
        self.m = m
        self.q = 1 << m
        self.mod = MODS[m]

    def mul(self, a, b):
        r = 0
        x, y = a, b
        while y:
            if y & 1:
                r ^= x
            y >>= 1
            x <<= 1
        for d in range(2 * self.m - 2, self.m - 1, -1):
            if (r >> d) & 1:
                r ^= self.mod << (d - self.m)
        return r

    def pw(self, a, e):
        r = 1
        while e:
            if e & 1:
                r = self.mul(r, a)
            a = self.mul(a, a)
            e >>= 1
        return r

    def inv(self, a):
        if a == 0:
            raise ZeroDivisionError
        return self.pw(a, self.q - 2) if self.q > 2 else 1


def normalise(f, P):
    for i, x in enumerate(P):
        if x:
            ix = f.inv(x)
            return tuple(1 if k == i else f.mul(y, ix) for k, y in enumerate(P))
    raise ValueError("zero vector")


def pg3(f):
    out = set()
    for v in itertools.product(range(f.q), repeat=4):
        if any(v):
            out.add(normalise(f, v))
    return sorted(out)


# ---------------------------------------------------------------- the surface ----------
# monomials of F, as exponent vectors (x, y, z, w)
TERMS = [(3, 0, 0, 0), (2, 1, 0, 0), (2, 0, 1, 0), (2, 0, 0, 1), (1, 1, 1, 0),
         (1, 0, 0, 2), (0, 2, 1, 0), (0, 2, 0, 1), (0, 1, 2, 0), (0, 1, 1, 1),
         (0, 1, 0, 2), (0, 0, 3, 0), (0, 0, 1, 2)]


def derivative(terms, k):
    """Formal d/dt_k in characteristic 2: coefficient e_k reduced mod 2."""
    out = []
    for e in terms:
        if e[k] % 2 == 1:
            e2 = list(e)
            e2[k] -= 1
            out.append(tuple(e2))
    return out


def eval_monomials(f, terms, pt):
    acc = 0
    for e in terms:
        term = 1
        for coord, k in zip(pt, e):
            for _ in range(k):
                term = f.mul(term, coord)
        acc ^= term
    return acc


def eval_poly(f, terms, pt):
    return eval_monomials(f, terms, pt)


def count_points(m):
    f = GF(m)
    pts = pg3(f)
    n = 0
    for P in pts:
        if eval_poly(f, TERMS, P) == 0:
            n += 1
    return n, len(pts)


def singular_points(m):
    f = GF(m)
    derivs = [derivative(TERMS, k) for k in range(4)]
    out = []
    for P in pg3(f):
        if all(eval_poly(f, d, P) == 0 for d in derivs):
            out.append(list(P))
    return out


def print_polynomial():
    names = "xyzw"
    def fmt(e):
        parts = []
        for c, k in zip(names, e):
            if k == 1:
                parts.append(c)
            elif k > 1:
                parts.append("%s^%d" % (c, k))
        return "".join(parts)
    print("F =", " + ".join(fmt(e) for e in TERMS))
    for k, nm in enumerate(names):
        d = derivative(TERMS, k)
        print("  dF/d%s = %s" % (nm, " + ".join(fmt(e) for e in d)))


def main():
    print_polynomial()
    counts = {}
    for m in (1, 2, 3, 4, 5):
        n, total = count_points(m)
        counts[str(2 ** m)] = {"points_on_surface": n, "pg3_points": total}
        print("q = %2d : #F_q-points = %5d   (of %5d projective points)" % (2 ** m, n, total))
    singular = {}
    for m in (1, 2, 3, 4):
        s = singular_points(m)
        singular[str(2 ** m)] = s
        print("singular points over F_%2d : %d %s" % (2 ** m, len(s), s))
    # bonus, not part of the claim: also F_32
    s32 = singular_points(5)
    print("singular points over F_32 (bonus, not claimed): %d %s" % (len(s32), s32[:4]))
    claimed_counts = {"2": 7, "4": 29, "8": 73, "16": 241, "32": 1057}
    counts_ok = all(counts[k]["points_on_surface"] == v for k, v in claimed_counts.items())
    smooth_ok = all(len(singular[str(2 ** m)]) == 0 for m in (1, 2, 3, 4))
    taus = [ (counts[str(2 ** k)]["points_on_surface"] - 1 - 4 ** k) // (2 ** k) for k in range(1, 6)]
    print()
    print("counts match the claim:", counts_ok,
          "| no singular point over F_2,F_4,F_8,F_16:", smooth_ok)
    print("implied power sums t_1..t_5 = tr(U^k):", taus,
          "  (smooth surface: #X(F_q) = 1 + q^2 + q t_1)")
    out = {"terms": [list(e) for e in TERMS], "counts": counts,
           "singular": singular, "singular_F32_bonus": s32,
           "claimed": claimed_counts, "counts_ok": counts_ok, "smooth_ok": smooth_ok,
           "power_sums": taus}
    with open("out_d.json", "w") as fh:
        json.dump(out, fh, indent=1)
    return out


if __name__ == "__main__":
    main()
