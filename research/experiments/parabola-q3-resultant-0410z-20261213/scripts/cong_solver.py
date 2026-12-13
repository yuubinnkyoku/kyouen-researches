"""cong_solver.py -- exact quadratic congruence solver S^2 = c (mod m).

Pure Python 3, no dependencies. Used by the budget-1 moment-candidate
search (K2231 congruence direct-solve method): moment candidates S satisfy
S^2 = c (mod D') where D' = D/gcd(2A, D), D = k^2-5k+8.

factorize(n) -> dict {p: e} (Miller-Rabin + Pollard-Brent rho)
solve_x2(c, m, fac=None) -> list of residue classes (r, M) meaning
    x = r (mod M)  covers ALL integer solutions of x^2 = c (mod m)
(the union of the returned classes is exactly the solution set).

Validation: k=115965452 reproduces the published moment candidates
S = +-10,614,118; k=19 reproduces S = +-3 (see q3_resultant anchors).
"""
import random
from math import gcd

def _mr_witness(n, a):
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    x = pow(a, d, n)
    if x == 1 or x == n - 1:
        return False
    for _ in range(r - 1):
        x = x * x % n
        if x == n - 1:
            return False
    return True

_MR_BASES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]

def is_prime(n):
    if n < 2:
        return False
    for p in _MR_BASES:
        if n % p == 0:
            return n == p
    for a in _MR_BASES:
        if _mr_witness(n, a):
            return False
    return True

def _pollard_brent(n):
    if n % 2 == 0:
        return 2
    rng = random.Random(n)
    while True:
        y = rng.randrange(1, n)
        c = rng.randrange(1, n)
        m = 128
        g = r = q = 1
        x = ys = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += m
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g

def factorize(n):
    """Return {p: e} for n >= 1."""
    out = {}
    if n <= 1:
        return out
    small = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59,
             61, 67, 71, 73, 79, 83, 89, 97]
    for p in small:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    stack = [n] if n > 1 else []
    while stack:
        v = stack.pop()
        if v == 1:
            continue
        if is_prime(v):
            out[v] = out.get(v, 0) + 1
            continue
        d = _pollard_brent(v)
        stack.append(d)
        stack.append(v // d)
    return out

def _tonelli(n, p):
    """Square root of n modulo odd prime p (n must be a QR mod p)."""
    n %= p
    if n == 0:
        return 0
    if pow(n, (p - 1) // 2, p) != 1:
        return None
    if p % 4 == 3:
        return pow(n, (p + 1) // 4, p)
    q = p - 1
    s = 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    m, c, t, r = s, pow(z, q, p), pow(n, q, p), pow(n, (q + 1) // 2, p)
    while t != 1:
        i = 0
        t2 = t
        while t2 != 1:
            t2 = t2 * t2 % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c = i, b * b % p
        t, r = t * c % p, r * b % p
    return r

def _lift_sqrt_odd(t, c, p, e):
    """Lift t^2 = c (mod p) to t^2 = c (mod p^e), p odd prime, p does not
    divide 2t. Standard Hensel lift."""
    f = p
    pe = p ** e
    while f < pe:
        w = (t * t - c) // f
        u = (-w) * pow(2 * t, -1, p) % p
        t = t + f * u
        f *= p
    return t % pe

def _solve_p2(c, p, e):
    """Classes (r, M) for x^2 = c (mod p^e), p = 2."""
    pe = 2 ** e
    c %= pe
    if c == 0:
        return [(0, 2 ** ((e + 1) // 2))]
    v = 0
    cc = c
    while cc % 2 == 0:
        cc //= 2
        v += 1
    if v >= e:
        return [(0, 2 ** ((e + 1) // 2))]
    if v % 2 == 1:
        return []
    h = v // 2
    f = e - v  # need y^2 = cc (mod 2^f), cc odd
    if f == 1:
        yclasses = [(1, 2)]
    elif f == 2:
        if cc % 4 != 1:
            return []
        yclasses = [(1, 4), (3, 4)]
    else:
        if cc % 8 != 1:
            return []
        t = 1
        j = 3
        while j < f:
            if (t * t - cc) % (2 ** (j + 1)) != 0:
                t += 2 ** (j - 1)
            j += 1
        mod = 2 ** f
        yclasses = [(t % mod, mod), (-t % mod, mod),
                    ((t + mod // 2) % mod, mod), ((-t + mod // 2) % mod, mod)]
    out = []
    for (r, M) in yclasses:
        out.append(((r << h) % (M << h), M << h))
    return out

def _solve_pp(c, p, e):
    """Classes (r, M) for x^2 = c (mod p^e), p odd prime."""
    pe = p ** e
    c %= pe
    if c == 0:
        return [(0, p ** ((e + 1) // 2))]
    v = 0
    cc = c
    while cc % p == 0:
        cc //= p
        v += 1
    if v >= e:
        return [(0, p ** ((e + 1) // 2))]
    if v % 2 == 1:
        return []
    h = v // 2
    f = e - v
    t = _tonelli(cc, p)
    if t is None:
        return []
    t = _lift_sqrt_odd(t, cc, p, f)
    mod = p ** f
    out = []
    for r in (t % mod, (-t) % mod):
        out.append(((r * p ** h) % (mod * p ** h), mod * p ** h))
    return out

def solve_x2(c, m, fac=None):
    """All classes (r, M): x^2 = c (mod m) iff x = r (mod M) for some class."""
    if m <= 1:
        return [(0, 1)]
    c %= m
    if c == 0:
        return [(0, m)]
    if fac is None:
        fac = factorize(m)
    classes = [(0, 1)]
    for (p, e) in sorted(fac.items()):
        pe_classes = _solve_p2(c, p, e) if p == 2 else _solve_pp(c, p, e)
        if not pe_classes:
            return []
        new = []
        for (r1, M1) in classes:
            for (r2, M2) in pe_classes:
                # CRT: x = r1 mod M1, x = r2 mod M2 (coprime)
                inv = pow(M1 % M2, -1, M2)
                t = (r2 - r1) * inv % M2
                new.append((r1 + M1 * t, M1 * M2))
        classes = new
    return sorted(classes)

def _selftest():
    import random as _r
    rng = _r.Random(42)
    for _ in range(300):
        m = rng.randrange(2, 5000)
        c = rng.randrange(0, m)
        cls = solve_x2(c, m)
        sols = set()
        for (r, M) in cls:
            j = 0
            while True:
                found = False
                for x in ({r + j * M} if j == 0 else {r + j * M, r - j * M}):
                    if 0 <= x < m:
                        sols.add(x)
                        found = True
                if r + j * M >= m and r - j * M < 0:
                    break
                j += 1
                if j > m:
                    break
        direct = {x for x in range(m) if x * x % m == c}
        assert sols == direct, f"solve_x2 mismatch m={m} c={c}: {sols} vs {direct}"
    # big-number spot checks
    assert factorize(2 ** 4 * 11 * 7001 * 43656053933) == {2: 4, 11: 1, 7001: 1, 43656053933: 1}
    print("cong_solver selftest PASS (300 random moduli + big factorization)")

if __name__ == "__main__":
    _selftest()
