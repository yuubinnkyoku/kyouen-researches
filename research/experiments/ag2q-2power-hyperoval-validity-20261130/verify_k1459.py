#!/usr/bin/env python3
"""K1459 independent verifier.

Independent implementation of Theorem V / Theorem T / Corollary L:
  - second irreducible polynomials found by programmatic search with a
    proper irreducibility test (different from the probe's fixed table)
  - GF arithmetic via log/exp tables with a searched primitive element
    (different engine from the probe's carry-less q x q tables)
  - collinearity via per-pair line construction + incidence counting
    (no 3x3 determinants at all)
  - gcd identity re-checked via math.gcd on big integers AND via set
    equality in the fields
"""
import json, itertools, sys, time
from math import gcd

OUT = {}
def check(cid, desc, ok, detail=""):
    OUT.setdefault("checks", []).append(
        {"id": cid, "desc": desc, "status": "PASS" if ok else "FAIL", "detail": str(detail)})
    print(f"[{'PASS' if ok else 'FAIL'}] {cid}: {desc}" + (f"  | {detail}" if detail else ""))
    return ok

def poly_irreducible(h, p):
    """p = integer with bit h set, degree h over GF(2)."""
    if p >> (h + 1): return False
    if not (p >> h) & 1: return False
    # x^(2^h) == x mod p
    def polymulmod(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            a <<= 1
            if (a >> h) & 1: a ^= p
            b >>= 1
        # reduce high bits of r
        while r.bit_length() > h:
            hb = r.bit_length() - 1
            r ^= p << (hb - h)
        return r
    # square-and-multiply for x^(2^k): repeatedly square x
    xk = 2  # x
    for _ in range(h):
        xk = polymulmod(xk, xk)  # x^(2^k) by repeated squaring? x^2, x^4, ...
    if xk != 2: return False
    # no intermediate subfield: gcd(x^(2^(h/r)) - x, p) = 1 for prime r | h
    # (done via checking that x^(2^(h/r)) - x and p share no root is hard;
    #  we use the standard test with the order of x)
    # simpler robust test: p irreducible iff x^(2^h) = x and for each prime
    # divisor r of h, gcd(x^(2^(h/r)) + x, p) = 1  -- implement gcd of polys
    def polygcd(a, b):
        while b:
            a, b = b, polymod(a, b)
        return a
    def polymod(a, b):
        db = b.bit_length() - 1
        while a.bit_length() - 1 >= db and a:
            a ^= b << (a.bit_length() - 1 - db)
        return a
    n = h
    primes = set(); nn = n; d = 2
    while d * d <= nn:
        while nn % d == 0: primes.add(d); nn //= d
        d += 1
    if nn > 1: primes.add(nn)
    for r in primes:
        # z = x^(2^(h/r)) mod p by repeated squaring
        z = 2
        for _ in range(h // r):
            z = polymulmod(z, z)
        g = polygcd(p, z ^ 2)
        if g.bit_length() > 1: return False
    return True

def find_second_poly(h, first):
    for low in range(1, 1 << h, 2):
        p = (1 << h) | low
        if p == first: continue
        if poly_irreducible(h, p): return p
    return None

def build_gf_log(h, poly):
    q = 1 << h
    # find primitive element
    def clmulmod(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            a <<= 1
            if (a >> h) & 1: a ^= poly
            b >>= 1
        while r.bit_length() > h:
            hb = r.bit_length() - 1
            r ^= poly << (hb - h)
        return r
    prim = None
    for cand in range(2, q):
        x = 1; cnt = 0
        while True:
            x = clmulmod(x, cand); cnt += 1
            if x == 1: break
        if cnt == q - 1:
            prim = cand; break
    log = [0] * q; exp = [1] * q
    x = 1
    for k in range(q - 1):
        log[x] = k; exp[k] = x
        x = clmulmod(x, prim)
    assert x == 1
    def mul(a, b):
        if a == 0 or b == 0: return 0
        return exp[(log[a] + log[b]) % (q - 1)]
    def inv(a):
        assert a != 0
        return exp[(q - 1 - log[a]) % (q - 1)]
    def pw(a, e):
        if a == 0: return 0
        return exp[(log[a] * (e % (q - 1))) % (q - 1)]
    return {"h": h, "q": q, "mul": mul, "inv": inv, "pw": pw,
            "exp": exp, "log": log, "poly": poly}

FIRST = {3: 0b1011, 4: 0b10011, 5: 0b100101, 6: 0b1000011, 7: 0b10000011}
POLY2 = {h: find_second_poly(h, FIRST[h]) for h in range(3, 8)}
ok = all(p is not None for p in POLY2.values())
check("V0", "second irreducible polynomials found programmatically (independent of probe's fixed table)", ok, {f"h{h}": hex(p) for h, p in POLY2.items()})

FIELDS = {h: build_gf_log(h, POLY2[h]) for h in range(3, 8)}

def md_points(d, F):
    q = F["q"]; pw = F["pw"]
    return [(pw(t, d), t, 1) for t in range(q)] + [(1, 0, 0), (0, 1, 0)]

def norm_line(l, m, n, F):
    inv = F["inv"]
    if l: k = inv(l); return (1, F["mul"](m, k), F["mul"](n, k))
    if m: k = inv(m); return (0, 1, F["mul"](n, k))
    return (0, 0, 1)

def incidence_stats(d, F):
    """line-based: for each pair of points build the line, count incidences;
    returns (n_distinct_points, max_line_incidence, total_collinear_triples)."""
    q = F["q"]; mul = F["mul"]
    pts = md_points(d, F)
    ndist = len(set(pts))
    counts = {}
    n = len(pts)
    for i in range(n):
        Xi, Yi, Zi = pts[i]
        for j in range(i + 1, n):
            Xj, Yj, Zj = pts[j]
            l = F["mul"](Xi, Yj) ^ F["mul"](Xj, Yi)
            m = F["mul"](Xj, Zi) ^ F["mul"](Xi, Zj)
            nn = F["mul"](Yi, Zj) ^ F["mul"](Yj, Zi)
            if (l, m, nn) == (0, 0, 0):
                counts[("DUP", i, j)] = counts.get(("DUP", i, j), 0) + 1
                continue
            key = norm_line(l, m, nn, F)
            counts[key] = counts.get(key, 0) + 1
    # a line containing k of the points is seen C(k,2) times
    maxk = 0; T = 0
    for key, c in counts.items():
        if key[0] == "DUP": continue
        # c = C(k,2) -> k
        k = round((1 + (1 + 8 * c) ** 0.5) / 2)
        if k * (k - 1) // 2 != c:
            return (ndist, -1, -1)  # inconsistent
        maxk = max(maxk, k)
        T += k * (k - 1) * (k - 2) // 6
    return ndist, maxk, T

# ---------- V1: Theorem V and T by line incidence ----------
okV = True; okT = True; tab = {}
t0 = time.time()
for h in range(3, 8):
    F = FIELDS[h]; q = F["q"]
    for i in range(1, h):
        d = 1 << i
        ndist, maxk, T = incidence_stats(d, F)
        g = gcd(i, h)
        hyper = (ndist == q + 2 and maxk <= 2)
        if hyper != (g == 1): okV = False
        predT = q * (q - 1) * ((1 << g) - 2) // 6
        if T != predT: okT = False
        tab[f"h{h}d{d}"] = f"maxk={maxk} T={T} predT={predT}"
check("V1", "Theorem V (hyperoval iff gcd(i,h)=1) and Theorem T (T=q(q-1)(2^g-2)/6) via independent line-incidence counting (h=3..7, all i)", okV and okT, tab)

# ---------- V2: K1458 observed table reconciliation (line method) ----------
K1458_OBSERVED = {"q8d2":"VALID","q8d4":"VALID","q8d6":"VALID",
  "q16d2":"VALID","q16d4":"dup=0,col=80","q16d6":"dup=0,col=80","q16d8":"VALID",
  "q32d2":"VALID","q32d4":"VALID","q32d6":"VALID","q32d8":"VALID","q32d16":"VALID",
  "q64d4":"dup=0,col=1344","q64d8":"dup=0,col=4032","q64d16":"dup=0,col=1344","q64d32":"VALID",
  "q128d4":"VALID","q128d6":"VALID","q128d8":"VALID","q128d16":"VALID","q128d32":"VALID","q128d64":"VALID"}
GRID = [(3, [2,4,6]), (4, [2,4,6,8]), (5, [2,4,6,8,16]),
        (6, [4,8,16,32]), (7, [4,6,8,16,32,64])]
ok = True; tab2 = {}
for h, ds in GRID:
    F = FIELDS[h]; q = F["q"]
    for d in ds:
        ndist, maxk, T = incidence_stats(d, F)
        got = "VALID" if (ndist == q + 2 and maxk <= 2) else f"dup={q+2-ndist},col={T}"
        tab2[f"q{q}d{d}"] = got
        if got != K1458_OBSERVED[f"q{q}d{d}"]: ok = False
check("V2", "K1458 N5a table reproduced by the independent line-incidence method, incl. q16d8=VALID (item prose erratum)", ok, tab2)

# ---------- V3: kernel / root sets in the second fields ----------
ok = True
for h, F in FIELDS.items():
    q = F["q"]; pw = F["pw"]
    for i in range(0, h + 1):
        g = gcd(i, h)
        ker = frozenset(t for t in range(q) if pw(t, 1 << i) ^ t == 0)
        # F_{2^g} computed independently: closure of {0,1} under field ops? no:
        # use the criterion t^(2^g) = t, evaluated by repeated squaring
        fg = frozenset(t for t in range(q) if pw(t, 1 << g) == t)
        if ker != fg or len(ker) != 1 << g: ok = False
        roots1 = frozenset(t for t in range(1, q) if pw(t, (1 << i) - 1) == 1)
        if roots1 != frozenset(x for x in fg if x != 0): ok = False
check("V3", "kernel of x^(2^i)+x equals {t : t^(2^g)=t} and nonzero roots of x^(2^i-1)=1 equal F_{2^g}^* (second fields, h=3..7)", ok)

# ---------- V4: Corollary L ----------
ok = True; tab4 = {}
for h in (4, 6):
    F = FIELDS[h]; q = F["q"]; pw = F["pw"]
    for i in range(1, h):
        g = gcd(i, h)
        if g < 2: continue
        image = set()
        for t in range(1, q):
            image.add(pw(t, (1 << i) - 1))
        if len(image) != (q - 1) // ((1 << g) - 1): ok = False
        for u in image:
            roots = [t for t in range(q) if pw(t, 1 << i) ^ F["mul"](u, t) == 0]
            if len(roots) != (1 << g): ok = False
        for u in range(1, q):
            if u in image: continue
            roots = [t for t in range(q) if pw(t, 1 << i) ^ F["mul"](u, t) == 0]
            if roots != [0]: ok = False
        tab4[f"h{h}i{i}"] = f"image={len(image)} big_lines={len(image)}"
check("V4", "Corollary L: 2^g-point v=0 lines exactly for u in im(x^(2^i-1)), count (q-1)/(2^g-1), others single point (second fields)", ok, tab4)

# ---------- V5: gcd identity, two routes ----------
ok = True
for h in range(2, 25):
    for i in range(h + 1):
        if gcd((1 << i) - 1, (1 << h) - 1) != (1 << gcd(i, h)) - 1: ok = False
# second route inside fields: |roots of x^(2^i-1)=1| == 2^gcd(i,h)-1 already in V3
check("V5", "integer identity gcd(2^i-1,2^h-1)=2^gcd(i,h)-1 via math.gcd (h<=24), cross-checked set-theoretically in V3", ok)

# ---------- V6: mirror ----------
ok = True
for h in range(4, 8):
    F = FIELDS[h]
    for i in range(1, h):
        if set(md_points(1 << i, F)) != set((y, x, z) for (x, y, z) in md_points(1 << (h - i), F)):
            ok = False
check("V6", "mirror M_{2^i} = tau(M_{2^{h-i}}) (second fields, h=4..7)", ok)

# ---------- V7: d=1 scope guard ----------
F = FIELDS[3]; q = F["q"]
ndist, maxk, T = incidence_stats(1, F)
check("V7", "d=1: all P(t) on one line (maxk=q), triples C(q,3)=56 at q=8, N/INF outside",
      ndist == q + 2 and maxk == q and T == 56, f"ndist={ndist} maxk={maxk} T={T}")

OUT["experiment"] = "ag2q-2power-hyperoval-validity-20261130"
OUT["kit"] = "verify_k1459.py"
OUT["summary"] = f"{sum(1 for c in OUT['checks'] if c['status']=='PASS')}/{len(OUT['checks'])} ALL_OK" \
    if all(c["status"] == "PASS" for c in OUT["checks"]) else "FAIL"
with open("out/verify_k1459.json", "w") as f:
    json.dump(OUT, f, indent=1, sort_keys=True)
print(OUT["summary"])
sys.exit(0 if all(c["status"] == "PASS" for c in OUT["checks"]) else 1)
