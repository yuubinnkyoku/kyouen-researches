"""Independent sanity check for the literature note.

Builds the 52-point set = union of two ovoids from the Singer-cycle spread of
PG(3,5) (the De Finis 1986 construction), then verifies:
  * every plane meets it in 7 or 12 points  (type (7,12));
  * the associated projective code is [52,4] over F5 with weights 40 and 45;
  * weight distribution A_40 = 416, A_45 = 208;
  * the distance-45 graph on the 625 codewords is srg(625, 208, 63, 72),
    which is the row Brouwer's SRG table carries for
    "projective 5-ary [52,4] code with weights 40, 45".

Pure Python, no third-party imports.
"""

Q = 5
N = 4  # PG(3,5)


def poly_mul(a, b, mod):
    """Multiply two polynomials given as coefficient lists (low degree first)."""
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                res[i + j] = (res[i + j] + ai * bj) % Q
    # reduce
    dm = len(mod) - 1
    for k in range(len(res) - 1, dm - 1, -1):
        c = res[k]
        if c:
            res[k] = 0
            for j in range(dm + 1):
                res[k - dm + j] = (res[k - dm + j] - c * mod[j]) % Q
    return res[:dm]


def poly_pow(a, e, mod):
    r = [1] + [0] * (len(mod) - 2)
    b = a[:]
    while e:
        if e & 1:
            r = poly_mul(r, b, mod)
        b = poly_mul(b, b, mod)
        e >>= 1
    return r


def order_of_x(mod):
    o = 1
    cur = [1, 0, 0, 0]
    x = [0, 1, 0, 0]
    while True:
        cur = poly_mul(cur, x, mod)
        if cur == [1, 0, 0, 0]:
            return o
        o += 1
        if o > 700:
            return None


def find_primitive_mod():
    # monic degree-4 polys x^4 + a3 x^3 + a2 x^2 + a1 x + a0 with nonzero constant
    for a3 in range(Q):
        for a2 in range(Q):
            for a1 in range(Q):
                for a0 in range(1, Q):
                    mod = [a0, a1, a2, a3, 1]
                    if order_of_x(mod) == Q ** N - 1:
                        return mod
    raise RuntimeError("no primitive polynomial found")


MOD = find_primitive_mod()


def mul_alpha(v, e=1):
    """Multiply vector v (len 4, coeffs of 1,x,x^2,x^3) by alpha^e."""
    base = [0, 1, 0, 0]
    p = poly_pow(base, e, MOD)
    acc = [0] * (len(v) + len(p) - 1)
    for i, vi in enumerate(v):
        if vi:
            for j, pj in enumerate(p):
                acc[i + j] = (acc[i + j] + vi * pj) % Q
    dm = len(MOD) - 1
    for k in range(len(acc) - 1, dm - 1, -1):
        c = acc[k]
        if c:
            acc[k] = 0
            for j in range(dm + 1):
                acc[k - dm + j] = (acc[k - dm + j] - c * MOD[j]) % Q
    return acc[:dm]


def canon(v):
    for c in v:
        if c % Q:
            inv = pow(c, -1, Q)
            return tuple((x * inv) % Q for x in v)
    return None


def build_points():
    pts = []
    for a in range(Q):
        for b in range(Q):
            for c in range(Q):
                for d in range(Q):
                    v = (a, b, c, d)
                    if any(v):
                        t = canon(v)
                        if t not in pts:
                            pts.append(t)
    return sorted(pts)


POINTS = build_points()
assert len(POINTS) == 156, len(POINTS)


def singer_orbits():
    """Orbits of sigma^6 on the points, where sigma = mult by alpha."""
    seen = set()
    orbits = []
    for p in POINTS:
        if p in seen:
            continue
        orb = []
        cur = p
        while cur not in orb:
            orb.append(cur)
            cur = canon(mul_alpha(list(cur), 6))
        seen.update(orb)
        orbits.append(sorted(orb))
    return orbits


ORBITS = singer_orbits()
print("sigma^6 orbit sizes:", [len(o) for o in ORBITS])
assert all(len(o) == 26 for o in ORBITS)


def planes():
    out = []
    for a in range(Q):
        for b in range(Q):
            for c in range(Q):
                for d in range(Q):
                    n = (a, b, c, d)
                    if any(n):
                        t = canon(n)
                        if t not in out:
                            out.append(t)
    return sorted(out)


PLANES = planes()
assert len(PLANES) == 156, len(PLANES)


def dot(n, v):
    return sum(x * y for x, y in zip(n, v)) % Q


def analyse(setpoint):
    sp = set(setpoint)
    hist = {}
    for n in PLANES:
        k = sum(1 for p in setpoint if dot(n, p) == 0)
        hist[k] = hist.get(k, 0) + 1
    return hist


# union of the first two Singer ovoids
S52 = sorted(set(ORBITS[0]) | set(ORBITS[1]))
assert len(S52) == 52
print("plane intersection histogram:", analyse(S52))

# weight enumerator of the code spanned by the 52 columns
COLS = S52
words = {}
for a in range(Q):
    for b in range(Q):
        for c in range(Q):
            for d in range(Q):
                coef = (a, b, c, d)
                wt = 0
                for col in COLS:
                    if sum(x * y for x, y in zip(coef, col)) % Q:
                        wt += 1
                words[coef] = wt

wdist = {}
for w in words.values():
    wdist[w] = wdist.get(w, 0) + 1
print("weight distribution (all 625 words):", dict(sorted(wdist.items())))

# distance-45 graph on the 625 codewords
codes = [c for c in words]
deg = {}
lam = {}
mu = {}
for x in codes:
    wx = words[x]
    nb = set()
    for y in codes:
        if y == x:
            continue
        d = (words[tuple((xi - yi) % Q for xi, yi in zip(x, y))])
        if d == 45:
            nb.add(y)
    deg[x] = len(nb)
    lam[x] = None


def ndist(x, y):
    return words[tuple((xi - yi) % Q for xi, yi in zip(x, y))]


Ds = {x: set() for x in codes}
for i, x in enumerate(codes):
    for y in codes[i + 1:]:
        if ndist(x, y) == 45:
            Ds[x].add(y)
            Ds[y].add(x)

K = len(Ds[codes[0]])
lams, mus = set(), set()
for i, x in enumerate(codes):
    for y in codes[i + 1:]:
        common = len(Ds[x] & Ds[y])
        if y in Ds[x]:
            lams.add(common)
        else:
            mus.add(common)
print("SRG params from distance-45 graph: v=%d K=%d  lambda in %s  mu in %s"
      % (len(codes), K, sorted(lams), sorted(mus)))
