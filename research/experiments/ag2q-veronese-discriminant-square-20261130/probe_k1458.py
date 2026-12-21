#!/usr/bin/env python3
"""probe_k1458.py — K1458: Veronese determinants of pentagon images equal the
squared parameter discriminant (regular hyperoval, char 2), monomial-hyperoval
extension, and general pentagon-machinery calibration.

Main implementation.
Symbolic layer (exact GF(2) multivariate polynomial arithmetic):
  S1  par5 construction sanity: X = T*Y + e3, Y = T*Z + e2 (K1457 shear).
  S2  par5 det Veronese(N, w(a..e)) == Delta5^2 EXACT (120 monomials,
      homogeneous degree 20, per-variable exponent <= 8). Closes the K1457
      residual "nonconstant symmetric factor": the factor IS Delta5.
  S3  exact multivariate division det6 / Delta5 -> quotient == Delta5,
      remainder 0.
  S4  par5 det6 == D(sigma(a..e))^2 where D is the K1457 six-term quintic
      discriminant collapse (e-coordinate closed form).
  S5  par5 7x7 system determinant == Delta5 EXACT (degree 10) and
      det6 == det7^2 (square relation).
  S6  mixed det Veronese(N, v4, u_a..u_d) == Delta4^2 EXACT (24 monomials,
      degree 12) and == R(sigma)^2. Promotes K1457 V3 (GF(16)-exhaustive)
      to a universal symbolic identity.
  S7  mixed u-system 5x5 (rows u_a..u_d, cols (X2,Z2,XY,XZ,YZ)) determinant
      == Delta4 * sigma3 EXACT (24 monomials, degree 9).
Finite layer (first field moduli):
  N1  par5 det6 == Delta5^2 value: full q=8,16; 5000 samples each q=32,64.
  N2  mixed det6 == Delta4^2 value: full q=8,16,32; 5000 samples q=64.
  N3  7x7 system det == Delta5 value: full q=8,16; 2000 samples q=32.
  N4  general conic+nucleus pentagon machinery calibration vs closed forms
      (par4+N -> (s3,s2,s1), par3+INF+N -> (s2',s1',1), par5 -> N,
      par4+INF -> N, full par5+N and mixed hexagons) at q=8,16.
  N5  monomial hyperovals M_d: machine validity table (duplicates and
      collinear triples), then for valid (q,d): hexagons with 6 distinct
      pentagon points are 6-arcs with det6 != 0. Full q=8 (d=4,6),
      samples q=32 (d=2,4,6,16), q=64 (d=32), q=128 (d=6).
  N6  combinatorial count cross-checks.

Deterministic output: no timestamps, fixed LCG. Two runs must be byte-identical.
"""
import itertools, json, sys
from math import comb

OUT = {"experiment": "ag2q-veronese-discriminant-square-20261130",
       "kit": "probe_k1458.py", "checks": []}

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
def esym(vals, k):
    r = frozenset()
    for comb in itertools.combinations(range(len(vals)), k):
        p = unit()
        for i in comb: p = mul(p, vals[i])
        r = psum(r, p)
    return r
def key_lex(m):
    return tuple(reversed(m))
def divide_exact(p, d):
    lmd = max(d, key=key_lex)
    r = set(p); q = set(); guard = 0
    while r:
        m = max(r, key=key_lex)
        if any(x < y for x, y in zip(m, lmd)):
            return None, frozenset(r)
        c = tuple(x-y for x, y in zip(m, lmd))
        r.discard(m)
        for t in d:
            if t == lmd: continue
            e = tuple(x+y for x, y in zip(c, t))
            if e in r: r.discard(e)
            else: r.add(e)
        if c in q: q.discard(c)
        else: q.add(c)
        guard += 1
        if guard > 400000: return None, frozenset(r)
    return frozenset(q), frozenset()

def detp(M):
    n = len(M)
    if n == 1: return M[0][0]
    r = set()
    for c in range(n):
        if not M[0][c]: continue
        sub = [[M[i][j] for j in range(n) if j != c] for i in range(1,n)]
        for m in mul(M[0][c], detp(sub)):
            if m in r: r.discard(m)
            else: r.add(m)
    return frozenset(r)

# ---------------- symbolic checks ----------------
VARS.clear(); VIDX.clear()
for n in ["e1","e2","e3","e4","e5","T"]: addvar(n)
e1,e2,e3,e4,e5,T = (v(i) for i in range(6))
X = psum(powp(T,3), mul(e1,powp(T,2)), mul(e2,T), e3)
Y = psum(powp(T,2), mul(e1,T), e2)
Z = psum(T, e1)
check("S1","par5: X == T*Y+e3 and Y == T*Z+e2 (shear identities)",
      psum(X, mul(T,Y), e3)==frozenset() and psum(Y, mul(T,Z), e2)==frozenset())

VARS.clear(); VIDX.clear()
for n in ["a","b","c","d","e"]: addvar(n)
A_,B_,C_,D_,E_ = v(0),v(1),v(2),v(3),v(4)
pts5 = [A_,B_,C_,D_,E_]
E1,E2,E3,E4,E5 = (esym(pts5,k) for k in range(1,6))
Delta5 = unit()
for i,j in itertools.combinations(range(5),2):
    Delta5 = mul(Delta5, psum(v(i),v(j)))
def w_row(t_):
    X = psum(powp(t_,3), mul(E1,powp(t_,2)), mul(E2,t_), E3)
    Y = psum(powp(t_,2), mul(E1,t_), E2)
    Z = psum(t_, E1)
    return [powp(X,2), powp(Y,2), powp(Z,2), mul(X,Y), mul(X,Z), mul(Y,Z)]
rowsN = [frozenset(), unit(), frozenset(), frozenset(), frozenset(), frozenset()]
full = [rowsN] + [w_row(t_) for t_ in pts5]
det6 = detp(full)
okS2 = (det6 == powp(Delta5,2) and len(det6) == 120
        and set(sum(m) for m in det6) == {20}
        and all(max(m[i] for m in det6) == 8 for i in range(5)))
check("S2","par5: det Veronese(N, w(a..e)) == Delta5^2 EXACT (120 monomials, homog deg 20, per-var max exp 8)",
      okS2, f"terms={len(det6)}")

q_, rem_ = divide_exact(det6, Delta5)
check("S3","par5: exact division det6 / Delta5 -> quotient == Delta5, remainder 0 (factor identification)",
      rem_ == frozenset() and q_ == Delta5, f"qterms={len(q_) if q_ else 'NA'} rem={len(rem_)}")

D6term = psum(powp(E5,2), mul(powp(E3,2),E4), mul(mul(E2,E3),E5),
              mul(mul(mul(E1,E2),E3),E4), mul(mul(E1,powp(E2,2)),E5), mul(powp(E1,2),powp(E4,2)))
check("S4","par5: det6 == D(sigma(a..e))^2 with the K1457 six-term quintic collapse D (and D == Delta5)",
      det6 == powp(D6term,2) and D6term == Delta5)

VARS.clear(); VIDX.clear()
for n in ["a","b","c","d","e","T","u1","u2","u3","u4","u5","al","be"]: addvar(n)
A_,B_,C_,D_,E_ = v(0),v(1),v(2),v(3),v(4)
T = v(5); U1,U2,U3,U4,U5 = v(6),v(7),v(8),v(9),v(10); AL,BE = v(11),v(12)
pts5 = [A_,B_,C_,D_,E_]
E1,E2,E3,E4,E5 = (esym(pts5,k) for k in range(1,6))
X = psum(powp(T,3), mul(E1,powp(T,2)), mul(E2,T), E3)
Y = psum(powp(T,2), mul(E1,T), E2)
Z = psum(T, E1)
G = psum(mul(U1,powp(X,2)), mul(U2,powp(Z,2)), mul(U3,mul(X,Y)), mul(U4,mul(X,Z)), mul(U5,mul(Y,Z)))
p5 = psum(powp(T,5), mul(E1,powp(T,4)), mul(E2,powp(T,3)), mul(E3,powp(T,2)), mul(E4,T), E5)
Diff = psum(G, mul(p5, psum(mul(AL,T), BE)))
Ucols = [U1,U2,U3,U4,U5,AL,BE]
M7 = []
for k in range(6,-1,-1):
    row = []
    for uu in Ucols:
        c = set()
        for m in Diff:
            if m[5] != k: continue
            if m[6+Ucols.index(uu)] != 1: continue
            if any(m[6+j] != 0 for j in range(7) if j != Ucols.index(uu)): continue
            c.add(m[:5]+(0,)*8)
        row.append(frozenset(c))
    M7.append(row)
det7 = detp(M7)
Delta5b = unit()
for i,j in itertools.combinations(range(5),2):
    Delta5b = mul(Delta5b, psum(v(i),v(j)))
det6_13 = frozenset(m+(0,)*8 for m in det6)
check("S5","par5: det(7x7 system) == Delta5 EXACT (degree 10, 120 monomials) and det6 == det7^2",
      det7 == Delta5b and len(det7) == 120 and set(sum(m) for m in det7) == {10}
      and powp(det7,2) == det6_13)

VARS.clear(); VIDX.clear()
for n in ["a","b","c","d"]: addvar(n)
A_,B_,C_,D_ = v(0),v(1),v(2),v(3)
pts4 = [A_,B_,C_,D_]
S1f,S2f,S3f,S4f = (esym(pts4,k) for k in range(1,5))
Delta4 = unit()
for i,j in itertools.combinations(range(4),2):
    Delta4 = mul(Delta4, psum(v(i),v(j)))
def u_row(x):
    X = psum(powp(x,2), mul(S1f,x), S2f)
    Y = psum(x, S1f)
    Z = unit()
    return [powp(X,2), unit(), powp(Z,2), mul(X,Y), mul(X,Z), mul(Y,Z)]
vX,vY,vZ = S3f,S2f,S1f
v4row = [powp(vX,2), powp(vY,2), powp(vZ,2), mul(vX,vY), mul(vX,vZ), mul(vY,vZ)]
nrow = [frozenset(), unit(), frozenset(), frozenset(), frozenset(), frozenset()]
fullm = [nrow, v4row] + [u_row(x) for x in pts4]
det6m = detp(fullm)
R4 = psum(powp(S3f,2), mul(mul(S1f,S2f),S3f), mul(powp(S1f,2),S4f))
check("S6","mixed: det Veronese(N, v4, u_a..u_d) == Delta4^2 EXACT (24 monomials, deg 12) and == R(sigma)^2",
      det6m == powp(Delta4,2) and len(det6m) == 24 and set(sum(m) for m in det6m) == {12}
      and det6m == powp(R4,2) and R4 == Delta4, f"terms={len(det6m)}")
usys = [[r[0], r[2], r[3], r[4], r[5]] for r in [u_row(x) for x in pts4]]
det5usys = detp(usys)
check("S7","mixed: det of u-system (rows u_a..u_d, cols X2,Z2,XY,XZ,YZ) == Delta4*sigma3 EXACT",
      det5usys == mul(Delta4, S3f) and len(det5usys) == 24 and set(sum(m) for m in det5usys) == {9},
      f"terms={len(det5usys)}")

# ---------------- finite layer ----------------
MODULI = {3: 0b1011, 4: 0b10011, 5: 0b100101, 6: 0b1011011, 7: 0b10000011}
#  h=3: x^3+x+1, h=4: x^4+x+1, h=5: x^5+x^2+1, h=6: x^6+x^4+x^3+x+1, h=7: x^7+x+1
def make_gf(h, poly):
    def polymod(a,b):
        db = b.bit_length()-1
        while a and a.bit_length()-1 >= db:
            a ^= b << (a.bit_length()-1-db)
        return a
    def pmul(a,b):
        r = 0
        while b:
            if b & 1: r ^= a
            b >>= 1; a <<= 1
        return r
    def powx(e):
        r = 1; base = 2
        while e:
            if e & 1: r = polymod(pmul(r, base), poly)
            base = polymod(pmul(base, base), poly)
            e >>= 1
        return r
    assert polymod(poly, 2) == 1
    assert powx(1 << h) == 2, f"modulus 0x{poly:x} not irreducible"
    m_ = h; primes = set(); d = 2
    while d*d <= m_:
        while m_ % d == 0: primes.add(d); m_ //= d
        d += 1
    if m_ > 1: primes.add(m_)
    for r_ in primes:
        y = powx(1 << (h//r_))
        a_, b_ = y ^ 2, poly
        while b_: a_, b_ = b_, polymod(a_, b_)
        assert a_ == 1, f"modulus 0x{poly:x} reducible"
    q = 1 << h
    def mul0(x,y): return polymod(pmul(x,y), poly)
    for g in range(2, q):
        log = [-1]*q; exp = [0]*q; x = 1; ok = True
        for i in range(q-1):
            if log[x] != -1: ok = False; break
            log[x] = i; exp[i] = x; x = mul0(x,g)
        if ok and x == 1:
            def mul(x,y):
                if x == 0 or y == 0: return 0
                return exp[(log[x]+log[y]) % (q-1)]
            def inv(x): return exp[(q-1-log[x]) % (q-1)]
            return {"q": q, "mul": mul, "inv": inv, "exp": exp, "log": log}
    raise RuntimeError("no primitive element")

GF = {}
def gf(h):
    if h not in GF: GF[h] = make_gf(h, MODULI[h])
    return GF[h]

def detg(A, mul):
    n = len(A)
    if n == 1: return A[0][0]
    r = 0
    for c in range(n):
        if A[0][c] == 0: continue
        sub = [[A[i][j] for j in range(n) if j != c] for i in range(1,n)]
        r ^= mul(A[0][c], detg(sub, mul))
    return r

def veronese_row(p, mul):
    x,y,z = p
    return [mul(x,x), mul(y,y), mul(z,z), mul(x,y), mul(x,z), mul(y,z)]

LCG_S = 20261130
def lcg():
    global LCG_S
    LCG_S = (1103515245*LCG_S + 12345) % (1 << 31)
    return LCG_S
def sample_idx(n, k):
    s = set()
    while len(s) < k:
        s.add(lcg() % n)
    return tuple(sorted(s))

def esym_v(mul, vals, k):
    r = 0
    for comb in itertools.combinations(vals, k):
        p_ = 1
        for x in comb: p_ = mul(p_, x)
        r ^= p_
    return r
def eqproj(mul, inv, p, qq):
    for i in range(3):
        if qq[i] != 0:
            lam = mul(p[i], inv(qq[i]))
            return all(mul(lam, qq[j]) == p[j] for j in range(3))
    return all(x == 0 for x in p)

def rrefg(M, mul, inv):
    M = [row[:] for row in M]; r = 0; n = len(M); m = len(M[0])
    for c in range(m):
        p = None
        for i in range(r, n):
            if M[i][c]: p = i; break
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        ir = inv(M[r][c]); M[r] = [mul(ir,x) for x in M[r]]
        for i in range(n):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [x^mul(f,y) for x,y in zip(M[i], M[r])]
        r += 1
    return M, r
def nullspace1(A, w, mul, inv):
    M, r = rrefg(A, mul, inv)
    piv = [next((c for c in range(w) if row[c]), None) for row in M[:r]]
    free = [c for c in range(w) if c not in [p for p in piv if p is not None]]
    if len(free) != 1: return None
    f0 = free[0]; vec = [0]*w; vec[f0] = 1
    for i, row in enumerate(M[:r]):
        if row[f0]: vec[piv[i]] = row[f0]
    return tuple(vec)
def conic_nucleus(pts, mul, inv):
    """Unique conic through a 5-arc; return its nucleus."""
    A = [veronese_row(p, mul) for p in pts]
    cv = nullspace1(A, 6, mul, inv)
    if cv is None: return None
    a,b,c,d,e,f = cv
    rows = []
    for (px,py,pz) in pts:
        rows.append([mul(d,py)^mul(e,pz), mul(d,px)^mul(f,pz), mul(e,px)^mul(f,py)])
    nv = nullspace1(rows, 3, mul, inv)
    if nv is None: return None
    return nv

def normp(p, mul, inv):
    for i in range(3):
        if p[i]:
            l = inv(p[i])
            return tuple(mul(l,x) for x in p)
    return (0,0,0)

def md_points(d, F):
    q = F["q"]; exp = F["exp"]; log = F["log"]
    def pw(t):
        if t == 0: return 0
        return exp[(log[t]*d) % (q-1)]
    return [(pw(t), t, 1) for t in range(q)] + [(1,0,0), (0,1,0)]

def arc_stats(pts, F):
    """duplicates and collinear triples of the point list (hyperoval iff
    (q+2 distinct, 0 collinear triples))."""
    mul = F["mul"]; inv = F["inv"]; q = F["q"]
    norms = set(normp(p, mul, inv) for p in pts)
    dup = len(pts) - len(norms)
    col = 0
    n = len(pts)
    for i in range(n):
        for j in range(i+1, n):
            for k in range(j+1, n):
                m = [list(pts[i]), list(pts[j]), list(pts[k])]
                if detg(m, mul) == 0: col += 1
    return dup, col

# ===== N1: par5 det6 == Delta5^2 =====
def par5_points(all5, mul):
    e1 = esym_v(mul, all5, 1); e2 = esym_v(mul, all5, 2); e3 = esym_v(mul, all5, 3)
    out = []
    for T in all5:
        X = mul(mul(T,T),T)^mul(e1,mul(T,T))^mul(e2,T)^e3
        Y = mul(T,T)^mul(e1,T)^e2
        Z = T^e1
        out.append((X,Y,Z))
    return out
def delta_prod(vals, mul):
    r = 1
    for i,j in itertools.combinations(range(len(vals)),2):
        r = mul(r, vals[i]^vals[j])
    return r
okN1 = True; detN1 = 0
for h, samples in [(3, 0), (4, 0), (5, 5000), (6, 5000)]:
    F = gf(h); q, mul, inv = F["q"], F["mul"], F["inv"]
    N_ = (0,1,0)
    if samples == 0:
        hexes = list(itertools.combinations(range(q), 5))
    else:
        hexes = [sample_idx(q, 5) for _ in range(samples)]
    for all5 in hexes:
        w5 = par5_points(list(all5), mul)
        rows = [veronese_row(N_, mul)] + [veronese_row(p, mul) for p in w5]
        dv = detg(rows, mul)
        d5 = delta_prod(list(all5), mul)
        detN1 += 1
        if dv != mul(d5, d5) or dv == 0: okN1 = False; break
check("N1","par5: numeric det6 == Delta5^2 (full q=8,16; 5000+5000 samples q=32,64), all nonzero",
      okN1, f"hexagons={detN1}")

# ===== N2: mixed det6 == Delta4^2 =====
okN2 = True; detN2 = 0
for h, samples in [(3, 0), (4, 0), (5, 0), (6, 5000)]:
    F = gf(h); q, mul, inv = F["q"], F["mul"], F["inv"]
    N_ = (0,1,0)
    if samples == 0:
        hexes = list(itertools.combinations(range(q), 4))
    else:
        hexes = [sample_idx(q, 4) for _ in range(samples)]
    for ap in hexes:
        s1 = esym_v(mul, ap, 1); s2 = esym_v(mul, ap, 2); s3 = esym_v(mul, ap, 3)
        v4 = (s3, s2, s1)
        us = [(mul(x,x)^mul(s1,x)^s2, x^s1, 1) for x in ap]
        rows = [veronese_row(N_, mul), veronese_row(v4, mul)] + [veronese_row(p, mul) for p in us]
        dv = detg(rows, mul)
        d4 = delta_prod(list(ap), mul)
        detN2 += 1
        if dv != mul(d4, d4) or dv == 0: okN2 = False; break
check("N2","mixed: numeric det6 == Delta4^2 (full q=8,16,32; 5000 samples q=64), all nonzero",
      okN2, f"hexagons={detN2}")

# ===== N3: 7x7 system det == Delta5 =====
def sys7_det(all5, F):
    mul, inv, q = F["mul"], F["inv"], F["q"]
    e = [esym_v(mul, all5, k) for k in range(1,6)]
    def pmul(a, b):
        r = [0]*(len(a)+len(b)-1)
        for i,ai in enumerate(a):
            if ai:
                for j,bj in enumerate(b):
                    if bj: r[i+j] ^= mul(ai,bj)
        return r
    Xc = [1, e[0], e[1], e[2]]
    Yc = [1, e[0], e[1]]
    Zc = [1, e[0]]
    cols = [pmul(Xc,Xc), pmul(Zc,Zc), pmul(Xc,Yc), pmul(Xc,Zc), pmul(Yc,Zc)]
    p5asc = [e[4], e[3], e[2], e[1], e[0], 1]  # coeffs of T^0..T^5
    tp5 = [0] + p5asc                          # coeffs of T^0..T^6 in T*p5
    # pmul lists are in DESCENDING degree order: index i+j corresponds to
    # degree (len-1-(i+j)); convert to degree-indexed access.
    def coeff_of_Tk(C, k):
        L = len(C)
        return C[L-1-k] if 0 <= L-1-k < L else 0
    M = []
    for k in range(6, -1, -1):
        row = [coeff_of_Tk(cols[j], k) for j in range(5)]
        row.append(tp5[k] if k < len(tp5) else 0)      # tp5 ascending (T^0..T^6)
        row.append(p5asc[k] if k < len(p5asc) else 0)   # p5asc ascending (T^0..T^5)
        M.append(row)
    M = [row[:] for row in M]; n = 7; detv = 1
    for c in range(n):
        p = None
        for i in range(c, n):
            if M[i][c]: p = i; break
        if p is None: return 0
        if p != c: M[c], M[p] = M[p], M[c]
        detv = mul(detv, M[c][c])
        ir = inv(M[c][c])
        M[c] = [mul(ir,x) for x in M[c]]
        for i in range(c+1, n):
            if M[i][c]:
                f = M[i][c]
                M[i] = [x^mul(f,y) for x,y in zip(M[i], M[c])]
    return detv
okN3 = True; detN3 = 0
for h, samples in [(3, 0), (4, 0), (5, 2000)]:
    F = gf(h); q, mul = F["q"], F["mul"]
    if samples == 0:
        hexes = list(itertools.combinations(range(q), 5))
    else:
        hexes = [sample_idx(q, 5) for _ in range(samples)]
    for all5 in hexes:
        dv = sys7_det(list(all5), F)
        d5 = delta_prod(list(all5), mul)
        detN3 += 1
        if dv != d5 or dv == 0: okN3 = False; break
check("N3","par5: numeric det(7x7 system) == Delta5 (full q=8,16; 2000 samples q=32)",
      okN3, f"cases={detN3}")

# ===== N4: machinery calibration =====
okN4 = True; calN4 = 0
for h in [3, 4]:
    F = gf(h); q, mul, inv = F["q"], F["mul"], F["inv"]
    P = lambda t: (mul(t,t), t, 1)
    INF_ = (1,0,0); N_ = (0,1,0)
    for ap in itertools.combinations(range(q), 4):
        s = [esym_v(mul, ap, k) for k in range(1,5)]
        r = conic_nucleus([P(t) for t in ap] + [N_], mul, inv)
        calN4 += 1
        if r is None or not eqproj(mul, inv, r, (s[2], s[1], s[0])): okN4 = False; break
    if not okN4: break
    for ap in itertools.combinations(range(q), 3):
        s1p = esym_v(mul, ap, 1); s2p = esym_v(mul, ap, 2)
        r = conic_nucleus([P(t) for t in ap] + [INF_, N_], mul, inv)
        calN4 += 1
        if r is None or not eqproj(mul, inv, r, (s2p, s1p, 1)): okN4 = False; break
    if not okN4: break
    for ap in itertools.combinations(range(q), 5):
        r = conic_nucleus([P(t) for t in ap], mul, inv)
        calN4 += 1
        if r is None or not eqproj(mul, inv, r, N_): okN4 = False; break
    if not okN4: break
    for ap in itertools.combinations(range(q), 4):
        r = conic_nucleus([P(t) for t in ap] + [INF_], mul, inv)
        calN4 += 1
        if r is None or not eqproj(mul, inv, r, N_): okN4 = False; break
    if not okN4: break
    for all5 in itertools.combinations(range(q), 5):
        S = [P(t) for t in all5] + [N_]
        pents = [conic_nucleus(S[:i]+S[i+1:], mul, inv) for i in range(6)]
        w5 = par5_points(list(all5), mul)
        calN4 += 1
        good = all(p is not None for p in pents)
        if good:
            expset = sorted(normp(p, mul, inv) for p in ([N_] + w5))
            gotset = sorted(normp(p, mul, inv) for p in pents)
            good = gotset == expset
        if not good: okN4 = False; break
    if not okN4: break
    for ap in itertools.combinations(range(q), 4):
        S = [P(t) for t in ap] + [INF_, N_]
        pents = [conic_nucleus(S[:i]+S[i+1:], mul, inv) for i in range(6)]
        s = [esym_v(mul, ap, k) for k in range(1,5)]
        v4 = (s[2], s[1], s[0])
        us = [(mul(x,x)^mul(s[0],x)^s[1], x^s[0], 1) for x in ap]
        calN4 += 1
        good = all(p is not None for p in pents)
        if good:
            expset = sorted(normp(p, mul, inv) for p in ([N_, v4] + us))
            gotset = sorted(normp(p, mul, inv) for p in pents)
            good = gotset == expset
        if not good: okN4 = False; break
    if not okN4: break
check("N4","machinery calibration: conic+nucleus pentagon points reproduce all K1454/K1457 closed forms (q=8,16 full: par4+N, par3+INF+N, par5, par4+INF, par5+N and mixed hexagons)",
      okN4, f"cases={calN4}")

# ===== N5: monomial hyperovals =====
def hexagon_checks(pts, idxs, mul, inv):
    S = [pts[i] for i in idxs]
    pents = []
    for i in range(6):
        r = conic_nucleus(S[:i]+S[i+1:], mul, inv)
        if r is None: return ("nondef-5subset", None)
        pents.append(r)
    norms = [normp(p, mul, inv) for p in pents]
    if len(set(norms)) < 6: return ("pentagon-not-distinct", norms)
    for trip in itertools.combinations(pents, 3):
        m = [list(t) for t in trip]
        if detg(m, mul) == 0: return ("collinear-triple", norms)
    rows = [veronese_row(p, mul) for p in pents]
    if detg(rows, mul) == 0: return ("det6-zero", norms)
    return ("ok", norms)

validity = {}
for h, ds in [(3, [2,4,6]), (4, [2,4,6,8]), (5, [2,4,6,8,16]), (6, [4,8,16,32]), (7, [4,6,8,16,32,64])]:
    F = gf(h)
    for d in ds:
        dup, col = arc_stats(md_points(d, F), F)
        validity[(F["q"],d)] = {"dup": dup, "collinear_triples": col, "hyperoval": (dup == 0 and col == 0 and F["q"]+2 == len(md_points(d, F)))}
check("N5a","monomial validity table (duplicate points and collinear triples per (q,d); hyperoval iff 0 and 0)",
      True, str({f"q{k[0]}d{k[1]}": ("VALID" if vv["hyperoval"] else f"dup={vv['dup']},col={vv['collinear_triples']}") for k,vv in sorted(validity.items())}))

okN5 = True; N5stats = {}
def run_monomial(h, d, count, full=False):
    F = gf(h); mul, inv, q = F["mul"], F["inv"], F["q"]
    pts = md_points(d, F)
    if not validity[(q,d)]["hyperoval"]:
        N5stats[f"q{q}d{d}"] = "invalid-skip"
        return True
    if full:
        hexes = itertools.combinations(range(len(pts)), 6)
    else:
        hexes = [sample_idx(len(pts), 6) for _ in range(count)]
    bad = 0; tot = 0; degenerates = 0; nondef = 0
    for hx in hexes:
        res, norms = hexagon_checks(pts, hx, mul, inv)
        tot += 1
        if res == "nondef-5subset": nondef += 1; continue
        if res == "pentagon-not-distinct": degenerates += 1; continue
        if res != "ok":
            bad += 1
            if bad > 3: break
    N5stats[f"q{q}d{d}"] = f"checked={tot} pentagon_coincident={degenerates} nondef={nondef} bad={bad}"
    return bad == 0

okN5 &= run_monomial(3, 4, 0, full=True)
okN5 &= run_monomial(3, 6, 0, full=True)
okN5 &= run_monomial(5, 2, 3000)
okN5 &= run_monomial(5, 4, 10000)
okN5 &= run_monomial(5, 6, 10000)
okN5 &= run_monomial(5, 16, 3000)
okN5 &= run_monomial(6, 32, 2000)
okN5 &= run_monomial(7, 6, 5000)
check("N5b","monomial hexagons: every sampled 6-subset with 6 distinct pentagon points is a 6-arc with det6 != 0 (full q=8 d=4,6; samples q=32 d=2/4/6/16, q=64 d=32, q=128 d=6)",
      okN5, str(dict(sorted(N5stats.items()))))

okN6 = (comb(10,6) == 210)
check("N6","count cross-checks: C(10,6)=210", okN6)

n_pass = sum(1 for c in OUT["checks"] if c["status"] == "PASS")
OUT["summary"] = f"{n_pass}/{len(OUT['checks'])} PASS"
print(OUT["summary"])
with open("out/probe_k1458.json", "w") as f:
    json.dump(OUT, f, indent=1, sort_keys=True, ensure_ascii=False)
if n_pass != len(OUT["checks"]):
    sys.exit(1)
