#!/usr/bin/env python3
"""probe_k1457.py — K1457: pentagon-image conic non-inscription (regular hyperoval, char 2).

Main implementation.
Symbolic layer (exact GF(2) multivariate polynomial arithmetic):
  S1-S6  par5+N hexagon: F(w(t)) vs p5(alpha*t+beta), triangular elimination,
         final 2x2 system, D = P1*Q2+Q1*P2, and D(sigma(a..e)) == Delta5.
  S7-S10 mixed hexagon: F(u_x) vs A*p4(x), elimination, F(v4) = A*R,
         R(sigma(a..d)) == Delta4, explicit family identities.
Finite layer (first field moduli, direct 6x6 Veronese determinants):
  N1  q=4  : the unique mixed hexagon (full hyperoval H) - no conic.
  N2  q=8  : full par5 (56) + full mixed (70).
  N3  q=16 : full par5 (4368) + full mixed (1820).
  N4  q=32 : full par5 (201376) + full mixed (35960)  [closes K1456 residual (a)].
  N5  q=64 : full mixed (635376) + par5 20000 LCG samples.
  N6  mixed det6 == Delta4^2 numeric samples q=32/64.
  N7  collision direction: repeated parameter => nonzero form exists (200 cases x2).
  N8  enumeration counts equal combinatorial values.

Deterministic output: no timestamps, fixed LCG. Two runs must be byte-identical.
"""
import itertools, json, sys

OUT = {"experiment": "ag2q-pentagon-conic-noninscription-20261130",
       "kit": "probe_k1457.py", "checks": []}

def check(cid, desc, ok, detail=""):
    OUT["checks"].append({"id": cid, "desc": desc,
                          "status": "PASS" if ok else "FAIL", "detail": str(detail)})
    print(f"[{cid}] {'PASS' if ok else 'FAIL'} {desc} {detail}")
    return ok

# ---------------- symbolic engine (GF(2) multivariate) ----------------
VARS = []; VIDX = {}
def addvar(name):
    if name in VIDX: return VIDX[name]
    VIDX[name] = len(VARS); VARS.append(name); return VIDX[name]
def unit():
    return frozenset({tuple([0]*len(VARS))})
def v(idx):
    return frozenset({tuple(1 if i==idx else 0 for i in range(len(VARS)))})
def psum(*polys):
    r = set()
    for p in polys:
        for m in p:
            if m in r: r.discard(m)
            else: r.add(m)
    return frozenset(r)
def mul(p, q):
    r = set()
    for m in p:
        for n in q:
            e = tuple(x+y for x,y in zip(m,n))
            if e in r: r.discard(e)
            else: r.add(e)
    return frozenset(r)
def powp(p, k):
    r = None
    for _ in range(k):
        r = p if r is None else mul(r, p)
    return unit() if r is None else r
def subst(p, idx, target):
    r = set()
    for m in p:
        if m[idx] == 0:
            if m in r: r.discard(m)
            else: r.add(m)
        else:
            base = tuple(x if i!=idx else 0 for i,x in enumerate(m))
            for n in mul(frozenset({base}), powp(target, m[idx])):
                if n in r: r.discard(n)
                else: r.add(n)
    return frozenset(r)
def coeff_of_t(poly, tidx, k):
    r = set()
    for m in poly:
        if m[tidx] == k:
            r.add(tuple(x if i!=tidx else 0 for i,x in enumerate(m)))
    return frozenset(r)
def tdeg(poly, tidx):
    return max((m[tidx] for m in poly), default=-1)
def ppoly(p):
    items = []
    for m in sorted(p, key=lambda t: (sum(t), t)):
        s = []
        for i, e in enumerate(m):
            if e == 1: s.append(VARS[i])
            elif e > 1: s.append(f"{VARS[i]}^{e}")
        items.append("*".join(s) if s else "1")
    return " + ".join(items) if items else "0"
def esym(vals, k):
    r = frozenset()
    for comb in itertools.combinations(range(len(vals)), k):
        p = unit()
        for i in comb: p = mul(p, vals[i])
        r = psum(r, p)
    return r

# ---------------- symbolic checks ----------------
# === par5+N ===
for n in ["e1","e2","e3","e4","e5","t","u1","u2","u3","u4","u5","al","be"]:
    addvar(n)
(i_e1,i_e2,i_e3,i_e4,i_e5,i_t,i_u1,i_u2,i_u3,i_u4,i_u5,i_al,i_be) = range(13)
e1,e2,e3,e4,e5 = v(i_e1),v(i_e2),v(i_e3),v(i_e4),v(i_e5)
t = v(i_t); u1,u2,u3,u4,u5 = v(i_u1),v(i_u2),v(i_u3),v(i_u4),v(i_u5)
al,be = v(i_al),v(i_be)
X = psum(powp(t,3), mul(e1,powp(t,2)), mul(e2,t), e3)
Y = psum(powp(t,2), mul(e1,t), e2)
Z = psum(t, e1)
G = psum(mul(u1,powp(X,2)), mul(u2,powp(Z,2)), mul(u3,mul(X,Y)), mul(u4,mul(X,Z)), mul(u5,mul(Y,Z)))
check("S1","par5: G(t)=F(w(t)) with b=0 has t-degree 6 and t^6 coeff u1",
      tdeg(G,i_t)==6 and coeff_of_t(G,i_t,6)==frozenset({tuple(1 if i==i_u1 else 0 for i in range(13))}))
p5 = psum(powp(t,5), mul(e1,powp(t,4)), mul(e2,powp(t,3)), mul(e3,powp(t,2)), mul(e4,t), e5)
Diff = psum(G, mul(p5, psum(mul(al,t), be)))
eqs = {k: coeff_of_t(Diff, i_t, k) for k in range(7)}
check("S2a","par5: raw eq6==u1+al and eq5==u3+be+al*e1",
      eqs[6]==psum(u1,al) and eqs[5]==psum(u3,be,mul(al,e1)))
for k in range(7): eqs[k] = subst(eqs[k], i_u1, al)
for k in range(7): eqs[k] = subst(eqs[k], i_u3, psum(be, mul(al,e1)))
check("S2b","par5: reduced eq4==u4+al*(e2+e1^2)+be*e1",
      eqs[4]==psum(u4, mul(al,e2), mul(be,e1), mul(al,powp(e1,2))))
for k in range(7): eqs[k] = subst(eqs[k], i_u4, psum(mul(al,powp(e1,2)), mul(al,e2), mul(be,e1)))
check("S2c","par5: reduced eq3==u5+al*(e3+e1^3)+be*(e2+e1^2)",
      eqs[3]==psum(u5, mul(al,e3), mul(be,e2), mul(be,powp(e1,2)), mul(al,powp(e1,3))))
fval = frozenset(m for m in eqs[3] if m[i_u5]==0)
assert all(m[i_u5] in (0,1) for m in eqs[3]) and any(m[i_u5]==1 for m in eqs[3])
for k in range(7): eqs[k] = subst(eqs[k], i_u5, fval)
check("S2d","par5: reduced eq2==u2+al*(e4+e1*e3+e1^4)+be*(e1*e2+e1^3)",
      eqs[2]==psum(u2, mul(al,e4), mul(mul(al,e1),e3), mul(mul(be,e1),e2), mul(be,powp(e1,3)), mul(al,powp(e1,4))))
cval = frozenset(m for m in eqs[2] if m[i_u2]==0)
for k in range(7): eqs[k] = subst(eqs[k], i_u2, cval)
check("S3","par5: triangular elimination zeroes eq6..eq2",
      all(eqs[k]==frozenset() for k in [6,5,4,3,2]))
P1 = psum(e5, mul(powp(e1,2),e3), powp(e1,5))
Q1 = psum(e4, mul(powp(e1,2),e2), powp(e1,4))
P2 = psum(powp(e3,2), mul(mul(e1,e2),e3), mul(powp(e1,2),e4), mul(powp(e1,4),e2), powp(e1,6))
Q2 = psum(e5, mul(e2,e3), mul(e1,powp(e2,2)), mul(powp(e1,2),e3), powp(e1,5))
check("S4","par5: final system eq1=al*P1+be*Q1, eq0=al*P2+be*Q2 with closed forms",
      eqs[1]==psum(mul(al,P1),mul(be,Q1)) and eqs[0]==psum(mul(al,P2),mul(be,Q2)))
D5 = psum(mul(P1,Q2), mul(Q1,P2))
D5c = psum(powp(e5,2), mul(powp(e3,2),e4), mul(mul(e2,e3),e5),
           mul(mul(mul(e1,e2),e3),e4), mul(mul(e1,powp(e2,2)),e5), mul(powp(e1,2),powp(e4,2)))
check("S5","par5: D = P1Q2+Q1P2 collapses to 6-term form", D5==D5c, f"terms={len(D5)}")
VARS.clear(); VIDX.clear()
for n in ["a","b","c","d","e"]: addvar(n)
A_,B_,C_,D_,E_ = v(0),v(1),v(2),v(3),v(4)
S1_,S2_,S3_,S4_,S5_ = (esym([A_,B_,C_,D_,E_],k) for k in range(1,6))
Dsig = psum(powp(S5_,2), mul(powp(S3_,2),S4_), mul(mul(S2_,S3_),S5_),
            mul(mul(mul(S1_,S2_),S3_),S4_), mul(mul(S1_,powp(S2_,2)),S5_), mul(powp(S1_,2),powp(S4_,2)))
Delta5 = unit()
for i,j in itertools.combinations(range(5),2):
    Delta5 = mul(Delta5, psum(v(i),v(j)))
check("S6","par5: D(sigma(a..e)) == Delta5 = prod_{i<j}(a_i+a_j) EXACT (120 monomials)",
      Dsig==Delta5, f"terms={len(Dsig)}/{len(Delta5)}")
# === mixed ===
VARS.clear(); VIDX.clear()
for n in ["x","s1","s2","s3","s4","U1","U2","U3","U4","U5"]: addvar(n)
(i_x,i_s1,i_s2,i_s3,i_s4,i_U1,i_U2,i_U3,i_U4,i_U5) = range(10)
x = v(i_x); s1,s2,s3,s4 = v(i_s1),v(i_s2),v(i_s3),v(i_s4)
U1,U2,U3,U4,U5 = v(i_U1),v(i_U2),v(i_U3),v(i_U4),v(i_U5)
Xm = psum(powp(x,2), mul(s1,x), s2)
Ym = psum(x, s1)
H = psum(mul(U1,powp(Xm,2)), U2, mul(U3,mul(Xm,Ym)), mul(U4,Xm), mul(U5,Ym))
p4 = psum(powp(x,4), mul(s1,powp(x,3)), mul(s2,powp(x,2)), mul(s3,x), s4)
Dm = psum(H, mul(U1,p4))
meqs = {k: coeff_of_t(Dm, i_x, k) for k in range(5)}
mexp3 = psum(U3, mul(U1,s1))
mexp2 = psum(U4, mul(U1,s2), mul(U1,powp(s1,2)))
check("S7","mixed: eq4 auto, eq3=U3+U1*s1, eq2=U4+U1*(s2+s1^2) closed forms",
      meqs[4]==frozenset() and meqs[3]==mexp3 and meqs[2]==mexp2)
for k in range(5): meqs[k] = subst(meqs[k], i_U3, mul(U1,s1))
Eval_ = mul(U1, psum(s2, powp(s1,2)))
for k in range(5): meqs[k] = subst(meqs[k], i_U4, Eval_)
Fval = frozenset(m for m in meqs[1] if m[i_U5]==0)
assert all(m[i_U5] in (0,1) for m in meqs[1]) and any(m[i_U5]==1 for m in meqs[1])
for k in range(5): meqs[k] = subst(meqs[k], i_U5, Fval)
Cval = frozenset(m for m in meqs[0] if m[i_U2]==0)
assert all(m[i_U2] in (0,1) for m in meqs[0]) and any(m[i_U2]==1 for m in meqs[0])
for k in range(5): meqs[k] = subst(meqs[k], i_U2, Cval)
check("S8","mixed: elimination zeroes eq3..eq0",
      all(meqs[k]==frozenset() for k in [3,2,1,0]))
# F(v4) with v4=(s3,s2,s1); reconstruct conic coefficients symbolically:
# U1->U1, U3->U1*s1, U4->U1*(s2+s1^2), U5->Fval, U2->Cval
Fv4 = psum(mul(U1,powp(s3,2)), mul(Cval,powp(s1,2)), mul(mul(U1,s1),mul(s3,s2)),
          mul(Eval_,mul(s3,s1)), mul(Fval,mul(s2,s1)))
Rc = psum(powp(s3,2), mul(mul(s1,s2),s3), mul(powp(s1,2),s4))
# extract: Fv4 must be U1 * Rc  (check by substituting U1 -> unit? rather divide)
# verify: Fv4 + mul(U1,Rc) == 0
check("S9","mixed: F(v4) == U1 * (s3^2+s1*s2*s3+s1^2*s4)", psum(Fv4, mul(U1,Rc))==frozenset(),
      f"R terms={len(Rc)}")
VARS.clear(); VIDX.clear()
for n in ["a","b","c","d"]: addvar(n)
A_,B_,C_,D_ = v(0),v(1),v(2),v(3)
T1_,T2_,T3_,T4_ = (esym([A_,B_,C_,D_],k) for k in range(1,5))
Rsig = psum(powp(T3_,2), mul(mul(T1_,T2_),T3_), mul(powp(T1_,2),T4_))
Delta4 = unit()
for i,j in itertools.combinations(range(4),2):
    Delta4 = mul(Delta4, psum(v(i),v(j)))
check("S10","mixed: R(sigma(a..d)) == Delta4 = prod_{i<j}(a_i+a_j) EXACT (24 monomials)",
      Rsig==Delta4, f"terms={len(Rsig)}/{len(Delta4)}")

# ---------------- finite layer ----------------
def make_gf(h, poly):
    """GF(2^h) via log/exp tables from a primitive element search; asserts modulus irreducible."""
    def polymod(a, b):
        db = b.bit_length()-1
        while a.bit_length()-1 >= db and a:
            a ^= b << (a.bit_length()-1-db)
        return a
    def polymul(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            b >>= 1; a <<= 1
        return r
    # irreducibility: x^(2^h) == x mod p, and gcd(x^(2^(h/r))-x, p) = 1 for prime r|h
    def powx(e):
        r = 1; base = 2
        while e:
            if e & 1: r = polymod(polymul(r, base), poly)
            base = polymod(polymul(base, base), poly)
            e >>= 1
        return r
    assert polymod(poly, 2) == 1
    assert powx(1 << h) == 2, f"modulus 0x{poly:x} not irreducible (x^(2^h) != x)"
    primes = set()
    m = h
    d = 2
    while d*d <= m:
        while m % d == 0: primes.add(d); m //= d
        d += 1
    if m > 1: primes.add(m)
    for r in primes:
        y = powx(1 << (h//r))
        # gcd(y - x, poly) must be 1  (y-x = y xor 2)
        a_, b_ = y ^ 2, poly
        while b_:
            a_, b_ = b_, polymod(a_, b_)
        assert a_ == 1, f"modulus 0x{poly:x} reducible (factor for r={r})"
    q = 1 << h
    def mulint(x, y):
        return polymod(polymul(x, y), poly)
    # primitive element search
    gen = None
    for g in range(2, q):
        seen = set(); x_ = 1
        for _ in range(q-1):
            if x_ in seen: break
            seen.add(x_); x_ = mulint(x_, g)
        if len(seen) == q-1:
            gen = g; break
    assert gen is not None
    exp = [0]*(q-1); log = [0]*q
    x_ = 1
    for i in range(q-1):
        exp[i] = x_; log[x_] = i
        x_ = mulint(x_, gen)
    assert x_ == 1
    class GF:
        pass
    Q = q-1
    def mul(a, b):
        if a == 0 or b == 0: return 0
        return exp[(log[a]+log[b]) % Q]
    def inv(a):
        assert a != 0
        return exp[(Q - log[a]) % Q]
    return mul, inv, q

def det6(rows, mul, inv):
    M = [row[:] for row in rows]; n = 6; det = 1
    for c in range(n):
        p = None
        for i in range(c, n):
            if M[i][c]: p = i; break
        if p is None: return 0
        if p != c: M[c], M[p] = M[p], M[c]
        pv = M[c][c]; det = mul(det, pv); iv = inv(pv)
        for i in range(c+1, n):
            if M[i][c]:
                r = mul(M[i][c], iv)
                M[i] = [a ^ mul(r, b) for a, b in zip(M[i], M[c])]
    return det

def E_(mul, vals, k):
    s = 0
    for comb in itertools.combinations(vals, k):
        p = 1
        for x in comb: p = mul(p, x)
        s ^= p
    return s

def par5_pts(mul, vals):
    e1 = E_(mul, vals, 1); e2 = E_(mul, vals, 2); e3 = E_(mul, vals, 3)
    pts = [(0,1,0)]
    for tt in vals:
        X = mul(mul(tt,tt),tt) ^ mul(e1,mul(tt,tt)) ^ mul(e2,tt) ^ e3
        Y = mul(tt,tt) ^ mul(e1,tt) ^ e2
        pts.append((X, Y, tt ^ e1))
    return pts

def mixed_pts(mul, vals):
    s1 = E_(mul, vals, 1); s2 = E_(mul, vals, 2); s3 = E_(mul, vals, 3)
    pts = [(0,1,0), (s3, s2, s1)]
    for i in range(len(vals)):
        rest = [vals[j] for j in range(len(vals)) if j != i]
        pts.append((mul(rest[0],rest[1]) ^ mul(rest[0],rest[2]) ^ mul(rest[1],rest[2]),
                    rest[0]^rest[1]^rest[2], 1))
    return pts

def vero(mul, pts):
    return [[mul(X,X),mul(Y,Y),mul(Z,Z),mul(X,Y),mul(X,Z),mul(Y,Z)] for X,Y,Z in pts]

MODULI = {2:0b111, 3:0b1011, 4:0b10011, 5:0b100101, 6:0b1010011}  # x^h... filled below
MODULI = {2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101, 6: 0b1000000001000001}
# x^6+x^15? NO: define properly: h=6 modulus x^6+x^4+x^3+x+1 = 0b1011011
MODULI[6] = 0b1011011

def lcg(seed):
    s = seed
    while True:
        s = (1103515245*s + 12345) % (1 << 31)
        yield s

def enum_no_conic(h, kind, limit=None, sample=None, seed=1):
    mul, inv, q = make_gf(h, MODULI[h])
    gen = lcg(seed)
    n = 5 if kind == "par5" else 4
    total = 0; bad = 0
    if sample is None:
        it = itertools.combinations(range(q), n)
    else:
        def samp():
            while True:
                vals = sorted(set(gen.__next__() % q for _ in range(n)))
                if len(vals) == n:
                    yield tuple(vals)
        it = samp()
    for vals in it:
        if limit is not None and total >= limit: break
        total += 1
        pts = par5_pts(mul, vals) if kind == "par5" else mixed_pts(mul, vals)
        d6 = det6(vero(mul, pts), mul, inv)
        if d6 == 0: bad += 1
    return total, bad

# N1: q=4 full hyperoval = mixed (0,1,2,3)
mul4, inv4, q4 = make_gf(2, MODULI[2])
pts4 = mixed_pts(mul4, (0,1,2,3))
check("N1","q=4: unique mixed hexagon (full H, params 0,1,2,3) has det6 != 0",
      det6(vero(mul4, pts4), mul4, inv4) != 0)

t8p, b8p = enum_no_conic(3, "par5"); t8m, b8m = enum_no_conic(3, "mixed")
check("N2","q=8 full: no conic through pentagon image (par5 56 + mixed 70)",
      (t8p,t8m,b8p,b8m)==(56,70,0,0), f"par5 {t8p}/{b8p} mixed {t8m}/{b8m}")
t16p, b16p = enum_no_conic(4, "par5"); t16m, b16m = enum_no_conic(4, "mixed")
check("N3","q=16 full: no conic (par5 4368 + mixed 1820)",
      (t16p,t16m,b16p,b16m)==(4368,1820,0,0), f"par5 {t16p}/{b16p} mixed {t16m}/{b16m}")
t32p, b32p = enum_no_conic(5, "par5"); t32m, b32m = enum_no_conic(5, "mixed")
check("N4","q=32 full: no conic (par5 201376 + mixed 35960) [K1456 mixed-q32 residual closed]",
      (t32p,t32m,b32p,b32m)==(201376,35960,0,0), f"par5 {t32p}/{b32p} mixed {t32m}/{b32m}")
t64m, b64m = enum_no_conic(6, "mixed")
t64p, b64p = enum_no_conic(6, "par5", sample=True, limit=20000)
check("N5","q=64: full mixed 635376 no conic + par5 20000 LCG samples no conic",
      b64m == 0 and b64p == 0, f"mixed {t64m}/{b64m} par5 {t64p}/{b64p}")

# N6: mixed det6 == Delta4^2 numeric samples at q=32/64
def det6_eq_disc(h, trials, seed):
    mul, inv, q = make_gf(h, MODULI[h])
    gen = lcg(seed)
    ok = 0
    for _ in range(trials):
        while True:
            vals = tuple(gen.__next__() % q for _ in range(4))
            if len(set(vals)) == 4: break
        d4 = 1
        for i, j in itertools.combinations(range(4), 2):
            d4 = mul(d4, vals[i] ^ vals[j])
        d6 = det6(vero(mul, mixed_pts(mul, vals)), mul, inv)
        if d6 == mul(d4, d4): ok += 1
    return ok, trials
ok32, n32 = det6_eq_disc(5, 3000, 42)
ok64, n64 = det6_eq_disc(6, 3000, 43)
check("N6","mixed: det6 == Delta4^2 numeric (q=32/64, 3000+3000 samples)",
      ok32 == n32 and ok64 == n64, f"{ok32}/{n32} {ok64}/{n64}")

# N7: collision direction — repeated parameter admits a nonzero form
def collision_forms(h, kind, trials, seed):
    mul, inv, q = make_gf(h, MODULI[h])
    gen = lcg(seed)
    found = 0
    for _ in range(trials):
        a = gen.__next__() % q; b_ = gen.__next__() % q
        if kind == "par5":
            vals = (a, a, gen.__next__() % q, gen.__next__() % q, gen.__next__() % q)
            pts = par5_pts(mul, vals)
        else:
            vals = (a, a, b_, gen.__next__() % q)
            pts = mixed_pts(mul, vals)
        if det6(vero(mul, pts), mul, inv) == 0:
            found += 1
    return found, trials
f5, n5c = collision_forms(5, "par5", 100, 7)
f4, n4c = collision_forms(5, "mixed", 100, 8)
check("N7","collision iff-direction: repeated parameter => nonzero form exists (100+100 at q=32)",
      f5 == n5c and f4 == n4c, f"par5 {f5}/{n5c} mixed {f4}/{n4c}")

# N8: counts match combinatorics (already in N2-N5 details); restate
check("N8","enumeration counts equal C(q,5)/C(q,4)",
      (t8p,t16p,t32p,t64m)==(56,4368,201376,635376))

OUT["summary"] = {
    "checks_total": len(OUT["checks"]),
    "checks_passed": sum(1 for c in OUT["checks"] if c["status"]=="PASS"),
    "theorem": "pentagon image of a hexagon in the regular hyperoval is never co-conic (universal, char 2)",
    "key_identities": ["D5 = P1Q2+Q1P2 = Delta5(a..e)", "R = s3^2+s1*s2*s3+s1^2*s4 = Delta4(a..d)",
                        "mixed det6(Veronese) = Delta4^2"],
}
with open("out/probe_k1457.json", "w") as f:
    json.dump(OUT, f, indent=1, sort_keys=True)
print("ALL:", OUT["summary"]["checks_passed"], "/", OUT["summary"]["checks_total"])
sys.exit(0 if OUT["summary"]["checks_passed"]==OUT["summary"]["checks_total"] else 1)
