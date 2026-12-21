"""Exact solver for x^2 = c (mod m), returning solution classes as (residue, modulus) pairs.
Validated against brute force. Used by the budget-2 moment scan."""
from math import gcd, isqrt

def factorize(n):
    f = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            f[p] = f.get(p,0)+1; n //= p
        p += 1 if p == 2 else 2
    if n > 1: f[n] = f.get(n,0)+1
    return f

def legendre(a, p):
    a %= p
    if a == 0: return 0
    return 1 if pow(a,(p-1)//2,p) == 1 else -1

def tonelli(a, p):
    """sqrt of a mod p (odd prime), a QR. Returns r with r^2=a mod p, r in [0,p)."""
    a %= p
    if a == 0: return 0
    assert legendre(a,p) == 1
    if p % 4 == 3: return pow(a, (p+1)//4, p)
    # Tonelli-Shanks
    q, s = p-1, 0
    while q % 2 == 0: q //= 2; s += 1
    z = 2
    while legendre(z, p) != -1: z += 1
    m, c, t, r = s, pow(z,q,p), pow(a,q,p), pow(a,(q+1)//2,p)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2*t2 % p; i += 1
        b = pow(c, 1 << (m-i-1), p)
        m, c = i, b*b % p
        t = t*c % p
        r = r*b % p
    return r

def solve_pp(c, p, v):
    """Classes (r, mod) for x^2 = c mod p^v. Odd p."""
    pv = p**v
    c %= pv
    if c == 0:
        return [(0, p**((v+1)//2))]
    t = 0; cc = c
    while cc % p == 0: cc //= p; t += 1
    if t >= v:  # c == 0 mod pv handled above; defensive
        return [(0, p**((v+1)//2))]
    if t % 2 == 1:
        return []
    u = cc
    if legendre(u, p) != 1:
        return []
    r = tonelli(u, p)
    # Hensel lift r to root of u mod p^(v-t)
    pw = v - t
    mod = p
    rr = r
    while mod < p**pw:
        # lift rr mod mod -> mod* p
        rr = (rr - (rr*rr - u) * pow(2*rr, -1, p*mod)) % (p*mod)
        mod *= p
    half = p**t  # t even
    hs = p**(t//2)
    modulus = p**(pw + t//2)
    sols = [(hs*rr % modulus, modulus), (modulus - hs*rr % modulus, modulus)]
    return sols

def solve_2pp(c, a):
    """Classes for x^2 = c mod 2^a."""
    if a == 0: return [(0,1)]
    m = 1 << a
    c %= m
    if c == 0:
        return [(0, 1 << ((a+1)//2))]
    t = 0; cc = c
    while cc % 2 == 0: cc //= 2; t += 1
    if t >= a:  # defensive
        return [(0, 1 << ((a+1)//2))]
    if t % 2 == 1: return []
    u = cc
    s = a - t  # need y^2 = u mod 2^s, y = x / 2^{t/2}
    if s == 1:
        ys = [(1, 2)]
    elif s == 2:
        if u % 4 != 1: return []
        ys = [(1,4),(3,4)]
    else:
        if u % 8 != 1: return []
        # solutions of y^2 = u mod 2^s (u odd, u=1 mod 8): exactly 4 for s>=3.
        # lift level by level: S_{j+1} = {r, r+2^j : r in S_j, x^2 = u mod 2^(j+1)}
        Ss = [1, 3, 5, 7]   # mod 8
        mod = 8
        while mod < (1 << s):
            newS = []
            for r in Ss:
                for x in (r, r + mod):
                    if (x*x - u) % (2*mod) == 0:
                        newS.append(x)
            Ss = newS
            mod *= 2
        ys = [(r, 1 << s) for r in sorted(set(x % (1 << s) for x in Ss))]
    hs = 1 << (t//2)
    out = []
    for (y, ymod) in ys:
        xmod = ymod * hs
        out.append((y*hs % xmod, xmod))
    return out

def crt2(r1, m1, r2, m2):
    g = gcd(m1, m2)
    if (r2 - r1) % g != 0: return None
    l = m1 // g * m2
    m1g = m1 // g
    inv = pow(m1g % (m2//g) if m2//g > 1 else 1, -1, m2//g) if m2//g > 1 else 0
    # simpler: use extended gcd
    def egcd(a,b):
        if b == 0: return (a,1,0)
        g2,x,y = egcd(b, a % b)
        return (g2, y, x - (a//b)*y)
    g2, s_, _ = egcd(m1, m2)
    diff = (r2 - r1) // g2
    l = m1 // g2 * m2
    x = (r1 + m1 * (diff * s_)) % l
    return (x, l)

def solve_x2(c, m, fac=None):
    """All classes (r, mod) with union = {x : x^2 = c mod m}."""
    if fac is None: fac = factorize(m)
    class_sets = []
    for p, v in fac.items():
        if p == 2:
            cs = solve_2pp(c, v)
        else:
            cs = solve_pp(c, p, v)
        if not cs: return []
        class_sets.append(cs)
    # CRT combine
    combos = [(0, 1)]
    for cs in class_sets:
        new = []
        for (r0, m0) in combos:
            for (r, mm) in cs:
                res = crt2(r0, m0, r, mm)
                if res: new.append(res)
        combos = new
        if not combos: return []
    # normalize: residue in [0, mod)
    return sorted(set((r % M, M) for (r, M) in combos))

def brute_x2(c, m):
    return sorted(set(x for x in range(m) if (x*x - c) % m == 0))

def classes_cover(classes, m):
    """Set of x mod m covered by classes (r, M) (M | m)."""
    covered = set()
    for (r, M) in classes:
        # M divides m
        step = M
        x = r % m
        while x < m:
            covered.add(x); x += step
    return covered

if __name__ == "__main__":
    import random
    random.seed(2026)
    bad = 0; tested = 0
    for trial in range(30000):
        m = random.randint(2, 2000)
        c = random.randint(0, m-1)
        cls = solve_x2(c, m)
        cov = classes_cover(cls, m)
        brt = set(brute_x2(c, m))
        tested += 1
        if cov != brt:
            bad += 1
            if bad < 8: print("MISMATCH", c, m, sorted(cov), sorted(brt))
    print(f"solve_x2 vs brute: {tested} random cases, mismatches={bad}")
    # targeted: prime powers, 2-powers, c=0 cases
    for m in [2,4,8,16,32,64,128,256,1024,2048, 3,9,27,81,243, 5,25,125, 7,49, 11,121, 49, 98, 44, 92, 112, 704, 3424, 15008]:
        for c in list(range(0, min(m, 60))) + [m-1, m//2]:
            cls = solve_x2(c, m)
            if classes_cover(cls, m) != set(brute_x2(c, m)):
                print("MISMATCH targeted", c, m); bad += 1
    print("targeted cases done, total mismatches:", bad)
