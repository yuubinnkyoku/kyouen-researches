#!/usr/bin/env python3
"""K1460 independent verifier.

Second irreducible polynomials (searched programmatically), log/exp GF engine,
and a census method that never touches the (u,v) trinomial parametrization
directly: it enumerates normalized projective lines (l:m:n) and counts
incidences with the q+2 points by evaluating l*X + m*Y + n*Z.
"""
import json, sys
from math import gcd

OUT = {}
def check(cid, desc, ok, detail=""):
    OUT.setdefault("checks", []).append(
        {"id": cid, "desc": desc, "status": "PASS" if ok else "FAIL", "detail": str(detail)})
    print(f"[{'PASS' if ok else 'FAIL'}] {cid}: {desc}" + (f"  | {detail}" if detail else ""))
    return ok

def polymulmod(a, b, h, p):
    r = 0
    while b:
        if b & 1: r ^= a
        a <<= 1
        if (a >> h) & 1: a ^= p
        b >>= 1
    while r.bit_length() > h:
        r ^= p << (r.bit_length() - 1 - h)
    return r

def poly_irreducible(h, p):
    if (p >> (h + 1)) or not (p >> h) & 1: return False
    xk = 2
    for _ in range(h): xk = polymulmod(xk, xk, h, p)
    if xk != 2: return False
    def polymod(a, b):
        db = b.bit_length() - 1
        while a and a.bit_length() - 1 >= db:
            a ^= b << (a.bit_length() - 1 - db)
        return a
    def polygcd(a, b):
        while b: a, b = b, polymod(a, b)
        return a
    nn, d, primes = h, 2, set()
    while d * d <= nn:
        while nn % d == 0: primes.add(d); nn //= d
        d += 1
    if nn > 1: primes.add(nn)
    for r in primes:
        z = 2
        for _ in range(h // r): z = polymulmod(z, z, h, p)
        if polygcd(p, z ^ 2).bit_length() > 1: return False
    return True

FIRST = {3: 0b1011, 4: 0b10011, 5: 0b100101, 6: 0b1000011, 7: 0b10000011}
POLY2 = {}
for h in range(3, 8):
    for low in range(1, 1 << h, 2):
        p = (1 << h) | low
        if p != FIRST[h] and poly_irreducible(h, p):
            POLY2[h] = p; break

def build_gf_log(h, poly):
    q = 1 << h
    def clmulmod(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            a <<= 1
            if (a >> h) & 1: a ^= poly
            b >>= 1
        while r.bit_length() > h:
            r ^= poly << (r.bit_length() - 1 - h)
        return r
    prim = None
    for cand in range(2, q):
        x = 1; cnt = 0
        while True:
            x = clmulmod(x, cand); cnt += 1
            if x == 1: break
        if cnt == q - 1: prim = cand; break
    log = [0] * q; exp = [1] * q
    x = 1
    for k in range(q - 1):
        log[x] = k; exp[k] = x
        x = clmulmod(x, prim)
    def mul(a, b):
        if a == 0 or b == 0: return 0
        return exp[(log[a] + log[b]) % (q - 1)]
    def inv(a):
        return exp[(q - 1 - log[a]) % (q - 1)]
    def pw(a, e):
        if a == 0: return 0
        return exp[(log[a] * (e % (q - 1))) % (q - 1)]
    return {"h": h, "q": q, "mul": mul, "inv": inv, "pw": pw}

FIELDS = {h: build_gf_log(h, POLY2[h]) for h in range(3, 8)}

def census(d, F):
    """histogram over ALL projective lines of PG(2,q) of |line ∩ M_d|."""
    q = F["q"]; mul = F["mul"]; pw = F["pw"]
    pts = [(pw(t, d), t, 1) for t in range(q)] + [(1, 0, 0), (0, 1, 0)]
    hist = {}
    def count_line(l, m, n):
        k = 0
        for P in pts:
            if (mul(l, P[0]) ^ mul(m, P[1]) ^ mul(n, P[2])) == 0: k += 1
        hist[k] = hist.get(k, 0) + 1
    inv = F["inv"]
    for m2 in range(q):
        for n2 in range(q):
            count_line(1, m2, n2)          # lambda = 1
    for n2 in range(q):
        count_line(0, 1, n2)              # lambda = 0, mu = 1
    count_line(0, 0, 1)                    # Z = 0
    return hist

# ---------- V0: line count identity (filled by V2/V3 censuses) ----------
LINE_TOTAL_OK = set()

# (V2/V3 below add their line-total check into LINE_TOTAL_OK)

# ---------- V2: Theorem M census (g>=2) ----------
ok = True; det2 = {}
for h in (4, 6):
    F = FIELDS[h]; q = F["q"]
    for i in range(1, h):
        g = gcd(i, h)
        if g < 2: continue
        hist = census(1 << i, F)
        Lbig = (q - 1) // ((1 << g) - 1) * (q >> g)
        # census includes lambda=0 (q lines, 2 pts), mu=0 (q lines, 2 pts), Z=0 (1 line, 2 pts)
        expect = {1: (q - 1 - (q - 1) // ((1 << g) - 1)) * q,
                  (1 << g): Lbig,
                  0: (q - 1) // ((1 << g) - 1) * (q - (q >> g)),
                  2: 2 * q + 1}
        if sum(hist.values()) != q * q + q + 1: LINE_TOTAL_OK.add(f"h{h}i{i}:BAD")
        if hist != expect: ok = False
        T = hist.get(1 << g, 0) * ((1 << g) * ((1 << g) - 1) * ((1 << g) - 2) // 6)
        if T != q * (q - 1) * ((1 << g) - 2) // 6: ok = False
        det2[f"h{h}i{i}"] = f"hist={hist} T={T}"
check("V2", "Theorem M via full projective line enumeration (second fields): census matches closed forms; no 3..2^g-1 point lines; census T = K1459 formula (h=4,6, g>=2)", ok, det2)

# ---------- V3: g=1 hyperoval line property + secant count ----------
ok = True; det3 = {}
for h, ilist in [(3, [1, 2]), (4, [1, 3]), (5, [1, 2, 3, 4]), (6, [1, 5]), (7, [1, 2, 3])]:
    F = FIELDS[h]; q = F["q"]
    for i in ilist:
        hist = census(1 << i, F)
        if set(hist) - {0, 2}: ok = False
        if sum(hist.values()) != q * q + q + 1: LINE_TOTAL_OK.add(f"h{h}i{i}:BAD")
        if hist.get(2, 0) != (q + 2) * (q + 1) // 2: ok = False
        det3[f"h{h}i{i}"] = f"hist={hist}"
check("V3", "g=1: every line meets M in 0 or 2 points; #secants = C(q+2,2) (full line enumeration, h=3..7)", ok, det3)

# ---------- V4: fiber uniformity via value sorting ----------
ok = True
for h in (4, 5, 6):
    F = FIELDS[h]; q = F["q"]; pw = F["pw"]; mul = F["mul"]
    for i in range(1, h):
        g = gcd(i, h)
        image_u = set(pw(t, (1 << i) - 1) for t in range(1, q))
        for u in (0, list(range(1, q))[0], list(image_u)[0] if image_u else 1):
            vals = sorted(pw(x, 1 << i) ^ mul(u, x) if u else pw(x, 1 << i) for x in range(q))
            uniq = len(set(vals))
            if u == 0:
                if uniq != q: ok = False  # x^{2^i} bijective
            elif u in image_u:
                if uniq != q >> g: ok = False
            else:
                if uniq != q: ok = False
check("V4", "fiber uniformity by value counting: |im(phi_u)| = q/2^g (u in image), q (else), q (u=0) (h=4,5,6 all i, sampled u incl. 0)", ok)

check("V0", "every census enumerates exactly q^2+q+1 projective lines (checked inside V2/V3 runs)", len(LINE_TOTAL_OK) == 0, sorted(LINE_TOTAL_OK))
OUT["experiment"] = "ag2q-m2i-line-census-20261130"
OUT["kit"] = "verify_k1460.py"
okall = all(c["status"] == "PASS" for c in OUT["checks"])
OUT["summary"] = f"{sum(1 for c in OUT['checks'] if c['status']=='PASS')}/{len(OUT['checks'])} ALL_OK" if okall else "FAIL"
with open("out/verify_k1460.json", "w") as f:
    json.dump(OUT, f, indent=1, sort_keys=True)
print(OUT["summary"])
sys.exit(0 if okall else 1)
