#!/usr/bin/env python3
"""verify_k1457.py — independent verification of K1457 (conic non-inscription).

Independent implementation choices vs probe_k1457.py:
  * GF arithmetic from log/exp tables built by a primitive-element search over
    SECOND irreducible moduli (h=2: x^2+x+1 only one exists; h=3: x^3+x^2+1;
    h=4: x^4+x^3+1; h=5: x^5+x^3+1; h=6: x^6+x^3+1), irreducibility asserted
    by an x^(2^h)==x + gcd test implemented with carry-less multiplication.
  * Invertibility/dependence via RREF rank computation (not determinant pivoting).
  * Key identities re-derived numerically from scratch:
      V4: det of the 7x7 par5 system (G-coefficients vs p5(alpha t+beta)) == Delta5
      V5: det of the 5x5 mixed system (H= A p4 + F(v4)) == Delta4
    (independent numeric re-derivation of the symbolic D and R).
  * V1/V2: discriminant identity proofs by EXHAUSTIVE multiset evaluation over
    GF(16) (individual degrees < 16, so exhaustiveness proves the GF(2) identity).
  * V3: det6(Veronese of mixed six points) == Delta4^2 exhaustive over GF(16)
    multisets (degree 12 < 16) — an independent proof of the mixed case.
  * V6/V7: full no-conic enumerations under the second moduli, q=8/16/32 full
    and q=64 full-mixed + sampled par5.
Deterministic; no timestamps.
"""
import itertools, json, sys

OUT = {"experiment": "ag2q-pentagon-conic-noninscription-20261130",
       "kit": "verify_k1457.py", "checks": []}

def check(cid, desc, ok, detail=""):
    OUT["checks"].append({"id": cid, "desc": desc,
                          "status": "PASS" if ok else "FAIL", "detail": str(detail)})
    print(f"[{cid}] {'PASS' if ok else 'FAIL'} {desc} {detail}")
    return ok

def make_gf2h(h, poly):
    def polymod(a, b):
        db = b.bit_length()-1
        while a and a.bit_length()-1 >= db:
            a ^= b << (a.bit_length()-1-db)
        return a
    def clmul(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            b >>= 1; a <<= 1
        return r
    def powx(e):
        r, base = 1, 2
        while e:
            if e & 1: r = polymod(clmul(r, base), poly)
            base = polymod(clmul(base, base), poly)
            e >>= 1
        return r
    assert poly & 1 and polymod(poly, 2) == 1
    assert powx(1 << h) == 2, "modulus not irreducible: x^(2^h) != x"
    m, primes = h, set()
    d = 2
    while d*d <= m:
        while m % d == 0: primes.add(d); m //= d
        d += 1
    if m > 1: primes.add(m)
    for r in primes:
        a_, b_ = powx(1 << (h//r)) ^ 2, poly
        while b_: a_, b_ = b_, polymod(a_, b_)
        assert a_ == 1, "modulus reducible"
    q = 1 << h
    gen = None
    for g in range(2, q):
        x_, cnt = 1, 0
        seen = {1}
        while True:
            x_ = polymod(clmul(x_, g), poly)
            if x_ in seen: break
            seen.add(x_); cnt += 1
        if len(seen) == q-1:
            gen = g; break
    assert gen is not None
    LOG = [None]*q; EXP = [None]*(q-1)
    x_ = 1
    for i in range(q-1):
        EXP[i] = x_; LOG[x_] = i
        x_ = polymod(clmul(x_, gen), poly)
    assert x_ == 1 and LOG[0] is None
    Q = q-1
    def mul(a, b):
        if a == 0 or b == 0: return 0
        return EXP[(LOG[a]+LOG[b]) % Q]
    def inv(a):
        return EXP[(Q - LOG[a]) % Q]
    return mul, inv, q

def rank(rows, n, mul, inv):
    """RREF rank of list-of-rows over GF."""
    M = [r[:] for r in rows]; r = 0
    for c in range(n):
        p = None
        for i in range(r, len(M)):
            if M[i][c]: p = i; break
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        iv = inv(M[r][c])
        M[r] = [mul(x, iv) for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                M[i] = [a ^ mul(M[i][c], b) for a, b in zip(M[i], M[r])]
        r += 1
    return r

def det(rows, mul, inv):
    """Determinant via Gaussian elimination, product of pivots (col sign ignored, char 2)."""
    M = [r[:] for r in rows]; n = len(M); d = 1
    for c in range(n):
        p = None
        for i in range(c, n):
            if M[i][c]: p = i; break
        if p is None: return 0
        M[c], M[p] = M[p], M[c]
        pv = M[c][c]; d = mul(d, pv); iv = inv(pv)
        for i in range(c+1, n):
            if M[i][c]:
                f = mul(M[i][c], iv)
                M[i] = [a ^ mul(f, b) for a, b in zip(M[i], M[c])]
    return d

MOD2 = {2: 0b111, 3: 0b1101, 4: 0b11001, 5: 0b101001, 6: 0b1001001}

def Esym(mul, vals, k):
    s = 0
    for comb in itertools.combinations(vals, k):
        p = 1
        for x in comb: p = mul(p, x)
        s ^= p
    return s

def par5_pts(mul, vals):
    e1 = Esym(mul, vals, 1); e2 = Esym(mul, vals, 2); e3 = Esym(mul, vals, 3)
    pts = [(0,1,0)]
    for t in vals:
        pts.append((mul(mul(t,t),t) ^ mul(e1,mul(t,t)) ^ mul(e2,t) ^ e3,
                    mul(t,t) ^ mul(e1,t) ^ e2, t ^ e1))
    return pts

def mixed_pts(mul, vals):
    s1 = Esym(mul, vals, 1); s2 = Esym(mul, vals, 2); s3 = Esym(mul, vals, 3)
    pts = [(0,1,0), (s3, s2, s1)]
    for i in range(len(vals)):
        rest = [vals[j] for j in range(len(vals)) if j != i]
        pts.append((mul(rest[0],rest[1]) ^ mul(rest[0],rest[2]) ^ mul(rest[1],rest[2]),
                    rest[0]^rest[1]^rest[2], 1))
    return pts

def vero_rows(mul, pts):
    return [[mul(X,X),mul(Y,Y),mul(Z,Z),mul(X,Y),mul(X,Z),mul(Y,Z)] for X,Y,Z in pts]

def multiset_id_proof(h, nvar, lhs_fn, rhs_fn):
    """Exhaustive multiset proof of lhs==rhs over GF(2^h); both sides symmetric."""
    mul, inv, q = make_gf2h(h, MOD2[h])
    ok = 0; total = 0
    for ms in itertools.combinations_with_replacement(range(q), nvar):
        total += 1
        if lhs_fn(mul, ms) == rhs_fn(mul, ms): ok += 1
    return ok, total

# V1: quintic discriminant identity, exhaustive GF(16) multisets (deg 10 < 16)
def D5_expr(mul, vals):
    e1,e2,e3,e4,e5 = (Esym(mul, vals, k) for k in range(1,6))
    return (mul(e5,e5) ^ mul(mul(e3,e3),e4) ^ mul(mul(e2,e3),e5)
            ^ mul(mul(mul(e1,e2),e3),e4) ^ mul(mul(e1,mul(e2,e2)),e5)
            ^ mul(mul(e1,e1),mul(e4,e4)))
def Delta(mul, vals):
    r = 1
    for i, j in itertools.combinations(range(len(vals)), 2):
        r = mul(r, vals[i] ^ vals[j])
    return r
okV1, totV1 = multiset_id_proof(4, 5, D5_expr, Delta)
check("V1","quintic identity D(sigma)==Delta5 proven by exhaustive GF(16) multisets (deg 10<16)",
      okV1 == totV1, f"{okV1}/{totV1}")

# V2: quartic identity, exhaustive GF(16) and GF(32) multisets
def R4_expr(mul, vals):
    s1,s2,s3,s4 = (Esym(mul, vals, k) for k in range(1,5))
    return mul(s3,s3) ^ mul(mul(s1,s2),s3) ^ mul(mul(s1,s1),s4)
okV2a, totV2a = multiset_id_proof(4, 4, R4_expr, Delta)
okV2b, totV2b = multiset_id_proof(5, 4, R4_expr, Delta)
check("V2","quartic identity R(sigma)==Delta4 proven by exhaustive GF(16)+GF(32) multisets",
      okV2a == totV2a and okV2b == totV2b, f"{okV2a}/{totV2a} {okV2b}/{totV2b}")

# V3: det6(Veronese mixed pts) == Delta4^2 exhaustive GF(16) multisets (deg 12 < 16)
def det6_mixed(mul, vals):
    mul_, inv_, q_ = CUR[0], CUR[1], CUR[2]
    return det(vero_rows(mul_, mixed_pts(mul_, vals)), mul_, inv_)
CUR = [None]
def run_v3():
    mul, inv, q = make_gf2h(4, MOD2[4])
    CUR = [mul, inv, q]
    ok = 0; total = 0
    for ms in itertools.combinations_with_replacement(range(q), 4):
        total += 1
        d6 = det(vero_rows(mul, mixed_pts(mul, ms)), mul, inv)
        d4 = 1
        for i, j in itertools.combinations(range(4), 2):
            d4 = mul(d4, ms[i] ^ ms[j])
        if d6 == mul(d4, d4): ok += 1
    return ok, total
okV3, totV3 = run_v3()
check("V3","mixed det6(Veronese)==Delta4^2 proven by exhaustive GF(16) multisets (deg 12<16)",
      okV3 == totV3, f"{okV3}/{totV3}")

# V4: par5 7x7 system determinant == Delta5, numeric re-derivation (q=16/32/64 samples)
def par5_det7(h, trials, seed):
    mul, inv, q = make_gf2h(h, MOD2[h])
    s = seed; ok = 0
    def nxt():
        nonlocal s
        s = (1103515245*s + 12345) % (1<<31)
        return s % q
    for _ in range(trials):
        vals = sorted(set(nxt() for _ in range(5)))
        if len(vals) != 5: continue
        e1,e2,e3,e4,e5 = (Esym(mul, vals, k) for k in range(1,6))
        # G(t) = u1 X^2 + u2 Z^2 + u3 XY + u4 XZ + u5 YZ ; rows t^6..t^0
        # X=t^3+e1t^2+e2t+e3, Y=t^2+e1t+e2, Z=t+e1 as polys in t over GF
        T = [1, 0, 0, 0, 0, 0, 0]
        Xc = [0]*7; Yc = [0]*7; Zc = [0]*7
        Xc[3] ^= 1; Xc[2] ^= e1; Xc[1] ^= e2; Xc[0] ^= e3
        Yc[2] ^= 1; Yc[1] ^= e1; Yc[0] ^= e2
        Zc[1] ^= 1; Zc[0] ^= e1
        def sq(c):
            r = [0]*7
            for i, x in enumerate(c):
                if x: r[min(2*i, 6)] ^= mul(x, x)
            return r
        def pr(a, b):
            r = [0]*7
            for i, x in enumerate(a):
                if not x: continue
                for j, y in enumerate(b):
                    if y and i+j <= 6: r[i+j] ^= mul(x, y)
            return r
        X2, Z2 = sq(Xc), sq(Zc)
        XY, XZ, YZ = pr(Xc, Yc), pr(Xc, Zc), pr(Yc, Zc)
        p5 = [e5, e4, e3, e2, e1, 1, 0]   # t^0..t^6
        p5t = [0, e5, e4, e3, e2, e1, 1]
        rows = []
        for k in range(7):  # t^6 down to t^0
            row = [X2[k], Z2[k], XY[k], XZ[k], YZ[k], p5t[k], p5[k]]
            rows.append(row)
        d7 = det(rows, mul, inv)
        d5 = 1
        for i, j in itertools.combinations(range(5), 2):
            d5 = mul(d5, vals[i] ^ vals[j])
        if d7 == d5: ok += 1
    return ok, trials
o16, n16 = par5_det7(4, 500, 3)
o32, n32 = par5_det7(5, 500, 4)
o64, n64 = par5_det7(6, 500, 5)
check("V4","par5: det of 7x7 system == Delta5 (numeric re-derivation, 500 each at q=16/32/64)",
      o16 == n16 and o32 == n32 and o64 == n64, f"{o16}/{n16} {o32}/{n32} {o64}/{n64}")

# V5: mixed 5x5 system determinant == Delta4 (numeric re-derivation)
def mixed_det5(h, trials, seed):
    mul, inv, q = make_gf2h(h, MOD2[h])
    s = seed; ok = 0
    def nxt():
        nonlocal s
        s = (1103515245*s + 12345) % (1<<31)
        return s % q
    for _ in range(trials):
        vals = sorted(set(nxt() for _ in range(4)))
        if len(vals) != 4: continue
        s1,s2,s3,s4 = (Esym(mul, vals, k) for k in range(1,5))
        # H(x) = U1 X^2 + U2 + U3 XY + U4 X + U5 Y ; X=x^2+s1x+s2, Y=x+s1
        # rows x^3..x^0 coefficients of H - U1*p4, plus F(v4) row
        # X2 = x^4 + s1^2 x^2 + s2^2 ; XY = x^3 + (s2+s1^2) x + s1 s2 ; X = x^2+s1x+s2 ; Y = x+s1
        # H coeffs: x^4: U1 ; x^3: U3 ; x^2: U1 s1^2 + U4 ; x^1: U3(s2+s1^2) + U4 s1 + U5 ; x^0: U1 s2^2 + U2 + U3 s1 s2 + U4 s2 + U5 s1
        # minus U1*p4 = U1 x^4 + U1 s1 x^3 + U1 s2 x^2 + U1 s3 x + U1 s4
        # columns [U1, U2, U3, U4, U5]; rows = coefficients of H(x) - U1*p4(x) at x^3..x^0, then F(v4)
        r3 = [s1, 0, 1, 0, 0]
        r2 = [mul(s1,s1) ^ s2, 0, 0, 1, 0]
        r1 = [s3, 0, s2 ^ mul(s1,s1), s1, 1]
        r0 = [mul(s2,s2) ^ s4, 1, mul(s1,s2), s2, s1]
        # F(v4) row with v4=(s3,s2,s1): U1 s3^2 + U2 s1^2 + U3 s3 s2 + U4 s3 s1 + U5 s2 s1
        rv = [mul(s3,s3), mul(s1,s1), mul(s3,s2), mul(s3,s1), mul(s2,s1)]
        d5 = det([r3, r2, r1, r0, rv], mul, inv)
        dd = 1
        for i, j in itertools.combinations(range(4), 2):
            dd = mul(dd, vals[i] ^ vals[j])
        if d5 == dd: ok += 1
    return ok, trials
m16, k16 = mixed_det5(4, 500, 6)
m32, k32 = mixed_det5(5, 500, 7)
m64, k64 = mixed_det5(6, 500, 8)
check("V5","mixed: det of 5x5 system == Delta4 (numeric re-derivation, 500 each at q=16/32/64)",
      m16 == k16 and m32 == k32 and m64 == k64, f"{m16}/{k16} {m32}/{k32} {m64}/{k64}")

# V6: full no-conic enumerations under second moduli (RREF rank 6)
def enum_full(h, kind):
    mul, inv, q = make_gf2h(h, MOD2[h])
    n = 5 if kind == "par5" else 4
    total = 0; bad = 0
    for vals in itertools.combinations(range(q), n):
        total += 1
        pts = par5_pts(mul, vals) if kind == "par5" else mixed_pts(mul, vals)
        if rank(vero_rows(mul, pts), 6, mul, inv) < 6: bad += 1
    return total, bad
e8p, b8p = enum_full(3, "par5"); e8m, b8m = enum_full(3, "mixed")
e16p, b16p = enum_full(4, "par5"); e16m, b16m = enum_full(4, "mixed")
check("V6","q=8/16 full (2nd moduli, rank-6 test): no form vanishes on all six points",
      b8p == 0 and b8m == 0 and b16p == 0 and b16m == 0,
      f"q8 {e8p}/{b8p}+{e8m}/{b8m} q16 {e16p}/{b16p}+{e16m}/{b16m}")
e32p, b32p = enum_full(5, "par5"); e32m, b32m = enum_full(5, "mixed")
check("V7","q=32 full (2nd moduli): no form (par5 201376 + mixed 35960)",
      b32p == 0 and b32m == 0, f"{e32p}/{b32p} {e32m}/{b32m}")

# V8: q=64 full mixed + par5 samples (2nd moduli)
mul64, inv64, q64 = make_gf2h(6, MOD2[6])
tot = 0; bad = 0
for vals in itertools.combinations(range(q64), 4):
    tot += 1
    if rank(vero_rows(mul64, mixed_pts(mul64, vals)), 6, mul64, inv64) < 6: bad += 1
s = 9; okS = 0; totS = 0
def nxt64():
    global s
    s = (1103515245*s + 12345) % (1<<31)
    return s % q64
for _ in range(20000):
    vals = sorted(set(nxt64() for _ in range(5)))
    if len(vals) == 5:
        totS += 1
        if rank(vero_rows(mul64, par5_pts(mul64, vals)), 6, mul64, inv64) == 6: okS += 1
check("V8","q=64 (2nd moduli): full mixed 635376 + par5 20000 samples, rank 6 always",
      bad == 0 and okS == totS, f"mixed {tot}/{bad} par5 {okS}/{totS}")

OUT["summary"] = {
    "checks_total": len(OUT["checks"]),
    "checks_passed": sum(1 for c in OUT["checks"] if c["status"]=="PASS"),
    "independent_routes": ["exhaustive multiset identity proofs over GF(16)/GF(32)",
                            "numeric 7x7/5x5 determinant re-derivations",
                            "second irreducible moduli", "RREF rank instead of determinant"],
}
with open("out/verify_k1457.json", "w") as f:
    json.dump(OUT, f, indent=1, sort_keys=True)
print("ALL:", OUT["summary"]["checks_passed"], "/", OUT["summary"]["checks_total"])
sys.exit(0 if OUT["summary"]["checks_passed"]==OUT["summary"]["checks_total"] else 1)
