"""Exact finite-field arithmetic: GF(4), GF(16), GF(25).  Pure integer, no floats."""

# ---------------------------------------------------------------- GF(4)
# F_4 = F_2[w]/(w^2 + w + 1).  Element a + b*w encoded as a | (b<<1)  ->  {0,1,2,3}
GF4_ADD = [[a ^ b for b in range(4)] for a in range(4)]          # addition = xor


def _gf4_mul_raw(a, b):
    a0, a1 = a & 1, (a >> 1) & 1
    b0, b1 = b & 1, (b >> 1) & 1
    # w^2 = w + 1  (since w^2 + w + 1 = 0 in char 2)
    c0 = (a0 * b0 + a1 * b1) % 2
    c1 = (a0 * b1 + a1 * b0 + a1 * b1) % 2
    return c0 | (c1 << 1)


GF4_MUL = [[_gf4_mul_raw(a, b) for b in range(4)] for a in range(4)]


def gf4_name(x):
    return {0: "0", 1: "1", 2: "w", 3: "w2"}[x]


def gf4_sq(x):
    """Frobenius (= conjugation) of F_4 over F_2: x -> x^2."""
    return GF4_MUL[x][x]


def gf4_neg(x):
    return x           # char 2


def gf4_inv(x):
    assert x != 0
    for y in range(1, 4):
        if GF4_MUL[x][y] == 1:
            return y
    raise AssertionError


# ---------------------------------------------------------------- GF(16)
# F_16 = F_2[t]/(t^4 + t + 1); t^4 = t + 1.  Element encoded as 4-bit int.
_GF16_RED = 0b10011          # x^4 + x + 1


def gf16_mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & 0x10:
            a ^= _GF16_RED
    return r


def gf16_pow(a, e):
    r = 1
    while e:
        if e & 1:
            r = gf16_mul(r, a)
        a = gf16_mul(a, a)
        e >>= 1
    return r


# ---------------------------------------------------------------- GF(25)
# F_25 = F_5[i]/(i^2 - 2)  (2 is a non-residue mod 5).  a + b*i encoded as a + 5b.
GF25_P = 5
GF25_I2 = 2          # i^2 = 2


def gf25_add(x, y):
    a, b = x % 5, x // 5
    c, d = y % 5, y // 5
    return (a + c) % 5 + 5 * ((b + d) % 5)


def gf25_mul(x, y):
    a, b = x % 5, x // 5
    c, d = y % 5, y // 5
    # (a + b i)(c + d i) = ac + (ad + bc) i + bd i^2 = (ac + 2bd) + (ad+bc) i
    re = (a * c + GF25_I2 * b * d) % 5
    im = (a * d + b * c) % 5
    return re + 5 * im


def gf25_pow(x, e):
    r = 1
    while e:
        if e & 1:
            r = gf25_mul(r, x)
        x = gf25_mul(x, x)
        e >>= 1
    return r


def gf25_name(x):
    a, b = x % 5, x // 5
    return "%d+%di" % (a, b)


if __name__ == "__main__":
    # sanity checks
    # GF(4) is a field, w is a primitive cube root of unity
    els = list(range(4))
    assert all(GF4_MUL[GF4_MUL[a][b]][c] == GF4_MUL[a][GF4_MUL[b][c]]
               for a in els for b in els for c in els)
    assert GF4_MUL[2][2] == 3 and GF4_MUL[3][3] == 2 and GF4_MUL[2][3] == 1  # w^2=w+1, w^3=1
    print("GF(4) ok: w^2 =", gf4_name(GF4_MUL[2][2]), " w^3 =", gf4_name(GF4_MUL[2][GF4_MUL[2][2]]))
    assert len({GF4_MUL[a][b] for a in els for b in els}) == 4
    for a in range(1, 4):
        assert any(GF4_MUL[a][b] == 1 for b in range(4))
    # Frobenius of F_4 fixes F_2 and swaps w, w^2
    assert [gf4_sq(x) for x in els] == [0, 1, 3, 2]
    # x^3 = norm in F_2 for every x
    assert all(GF4_MUL[gf4_sq(x)][x] in (0, 1) for x in els)

    # GF(16) field + primitive element t
    e16 = list(range(16))
    assert all(gf16_mul(gf16_mul(a, b), c) == gf16_mul(a, gf16_mul(b, c))
               for a in e16 for b in e16 for c in e16)
    assert all(gf16_mul(a, b) == gf16_mul(b, a) for a in e16 for b in e16)
    assert len({gf16_mul(a, b) for a in e16 for b in e16}) == 16
    pw = [gf16_pow(2, k) for k in range(1, 16)]
    assert len(set(pw)) == 15, pw                       # t has order 15: primitive
    assert gf16_pow(2, 15) == 1
    # elements fixed by x->x^4 are exactly F_4
    fix4 = [x for x in e16 if gf16_pow(x, 4) == x]
    assert len(fix4) == 4, fix4

    # GF(25) field, element of order 3 exists
    e25 = list(range(25))
    assert len({gf25_mul(a, b) for a in e25 for b in e25}) == 25
    assert all(gf25_mul(gf25_mul(a, b), c) == gf25_mul(a, gf25_mul(b, c))
               for a in e25[:8] for b in e25[:8] for c in e25[:8])
    zeta = [x for x in e25 if x != 1 and gf25_pow(x, 3) == 1]
    assert len(zeta) == 2, zeta
    print("GF(25) ok, primitive cube roots:", [gf25_name(z) for z in zeta])
    print("field self-tests passed")
