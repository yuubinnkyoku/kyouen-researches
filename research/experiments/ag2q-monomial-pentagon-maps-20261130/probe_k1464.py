#!/usr/bin/env python3
"""K1464 probe: pentagon maps of the monomial hyperovals M_d (char 2).

Model (K1453 conventions): P(t) = (t^d, t, 1), INF = (1,0,0), N = (0,1,0),
lines are coefficient triples (A,B,C) = Ax+By+Cz = 0.  The symbolic layer uses
FORMAL exponents (c1,c0) meaning c1*D + c0 with the exponent parameter D, so
every identity certified here is a universal char-2 polynomial identity valid
for every specialization D = d (all even d, in particular d = 2^i and Segre d).

Theorem PM (machine-certified here):
  pentagon point (common point of the five diagonal lines of the quadrants)
  of each 5-subset type of M_d:
    par4+N      Wp(a,b,c,u) = delta4(a,b,c,u) x delta3N(a,b,c)
    par4+INF    Wi(a,b,c,u) = delta4(a,b,c,u) x delta3I(a,b,c)
    par3+INF+N  Wn(a,b,c)   = delta2(a,b)     x delta3N(a,b,c)
    par5        U(a,b,c,u,v)= delta4(a,b,c,u) x delta4(a,b,c,v)
  with delta4/delta3N/delta3I/delta2 the K1453 Theorem A' closed forms.
  Concurrency is certified by dot-product identities (the point lies on all
  five diagonal lines of the 5-subset).

Checks:
  S1  raw delta lines reproduce K1453 A' forms exactly (par4) /
      proportionally (par3+N, par3+INF, par2).
  S2-S5  concurrency of the five quadrant diagonal lines for the four types,
      plus internal consistency (meet of two OTHER quadrant lines gives the
      same point) and nonzeroness of the formal coordinates.
  S6  D=2 collapse: Wp prop (sigma3,sigma2,sigma1), Wi prop N, Wn prop
      (sigma2',sigma1',1), U prop N (K1454 系H).
  S7  every coordinate vanishes under each substitution x_i := x_j
      (per-d divisibility by Delta of the parameter set).
  S8  homogeneity/bidegree/monomial-count report (deterministic fingerprint).
  N1  closed forms == conic-nucleus machinery, exhaustive q=8 (d=4,6) and
      q=16 (d=8), all four types.
  N2  same, fixed-LCG samples: q=32 d=2,4,6,8,16 / q=64 d=2,32 /
      q=128 d=2,4,6,8,16,32,64.
  N3  mirror corollary: tau(x,y,z)=(y,x,z) transports Wp^(d)(t) to
      Wi^(d')(t^d), d'=2^h/d, for valid power-of-two d.
  N4  hexagon {P(t1..t5),N}: the six pentagon points from the closed forms
      equal the machinery values (exhaustive q=8 d=4,6; samples q=16 d=8,
      q=32 d=4,6,8,16, q=64 d=32).
"""
import itertools, json, sys, time

# ================= symbolic layer (formal exponents (c1,c0) = c1*D+c0) =====
NV = 5
VN = ["a", "b", "c", "u", "v"]

def one(): return {tuple([(0,0)]*NV): 1}
def X(i, c1, c0):
    key = [(0,0)]*NV; key[i] = (c1, c0)
    return {tuple(key): 1}
def xexp(i): return X(i, 0, 1)
def add(p, q):
    r = dict(p)
    for k, v in q.items():
        if k in r: del r[k]
        else: r[k] = 1
    return r
def mul(p, q):
    r = {}
    for k1 in p:
        for k2 in q:
            k = tuple((e1[0]+e2[0], e1[1]+e2[1]) for e1, e2 in zip(k1, k2))
            if k in r: del r[k]
            else: r[k] = 1
    return r
def dot(p, l):
    r = {}
    for i in range(3): r = add(r, mul(p[i], l[i]))
    return r
def cross(p, q):
    return [add(mul(p[1], q[2]), mul(p[2], q[1])),
            add(mul(p[2], q[0]), mul(p[0], q[2])),
            add(mul(p[0], q[1]), mul(p[1], q[0]))]
def chord(i, j):
    return [add(xexp(i), xexp(j)),
            add(X(i,1,0), X(j,1,0)),
            add(mul(X(i,1,0), xexp(j)), mul(xexp(i), X(j,1,0)))]
def lineNP(i): return [one(), {}, X(i, 1, 0)]
def lineINF(i): return [{}, one(), xexp(i)]
def δ4(i, j, k, l):
    return cross(cross(chord(i,j), chord(k,l)), cross(chord(i,k), chord(j,l)))
def δ3N(i, j, k):
    return cross(cross(chord(i,j), lineNP(k)), cross(chord(i,k), lineNP(j)))
def δ3I(i, j, k):
    return cross(cross(chord(i,j), lineINF(k)), cross(chord(i,k), lineINF(j)))
def δ2(i, j):
    return cross(cross(lineINF(i), lineNP(j)), cross(lineNP(i), lineINF(j)))
def nz(p): return len(p)

# K1453 A' closed forms
def Π3(i, j, k):
    return mul(mul(add(xexp(i), xexp(j)), add(xexp(i), xexp(k))), add(xexp(j), xexp(k)))
def Br1(i, j, k):
    t = mul(X(i,0,2), add(X(j,1,0), X(k,1,0)))
    t = add(t, mul(X(j,0,2), add(X(i,1,0), X(k,1,0))))
    t = add(t, mul(X(k,0,2), add(X(i,1,0), X(j,1,0))))
    return t
def Br2(i, j, k):
    t = mul(X(i,0,2), add(X(j,1,1), X(k,1,1)))
    t = add(t, mul(X(j,0,2), add(X(i,1,1), X(k,1,1))))
    t = add(t, mul(X(k,0,2), add(X(i,1,1), X(j,1,1))))
    return t
def δ4_form(i, j, k, l):
    idx = [i,j,k,l]; c0 = {}; c1 = {}; c2 = {}
    for w in range(4):
        rest = [idx[x] for x in range(4) if x != w]
        c0 = add(c0, mul(X(idx[w],2,0), Π3(*rest)))
        c1 = add(c1, mul(X(idx[w],2,0), Br1(*rest)))
        c2 = add(c2, mul(X(idx[w],2,0), Br2(*rest)))
    return [c0, c1, c2]
def Σord(i, j, k, f):
    r = {}
    for x, y in itertools.permutations([i,j,k], 2): r = add(r, f(x, y))
    return r
def δ3N_form(i, j, k):
    return [Σord(i,j,k, lambda x,y: mul(xexp(x), X(y,2,0))),
            Σord(i,j,k, lambda x,y: mul(X(x,1,0), X(y,2,0))),
            Σord(i,j,k, lambda x,y: mul(X(x,1,1), X(y,2,0)))]
def δ3I_form(i, j, k):
    return [Σord(i,j,k, lambda x,y: mul(xexp(x), X(y,0,2))),
            Σord(i,j,k, lambda x,y: mul(X(x,0,2), X(y,1,0))),
            Σord(i,j,k, lambda x,y: mul(X(x,0,2), X(y,1,1)))]
def δ2_form(i, j):
    return [add(xexp(i), xexp(j)),
            add(X(i,1,0), X(j,1,0)),
            add(X(i,1,1), X(j,1,1))]
def prop_eq(P, Q):
    for a in range(3):
        for b in range(a+1, 3):
            if nz(add(mul(P[a], Q[b]), mul(P[b], Q[a]))) != 0: return False
    return True
def exact_eq(P, Q):
    return all(add(P[i], Q[i]) == {} for i in range(3))
def subst(p, i, j):
    q = {}
    for k, v in p.items():
        nk = list(k)
        ne = (k[i][0]+k[j][0], k[i][1]+k[j][1])
        nk[i] = (0,0); nk[j] = ne
        nk = tuple(nk)
        if nk in q: del q[nk]
        else: q[nk] = 1
    return q
def vanish_subst(p, i, j): return len(subst(p, i, j)) == 0
def collapse(p, D):
    q = {}
    for k, v in p.items():
        nk = tuple((c1*D + c0) for c1, c0 in k)
        if nk in q: del q[nk]
        else: q[nk] = 1
    return q
def imul(p, q):
    r = {}
    for k1 in p:
        for k2 in q:
            k = tuple(a+b for a, b in zip(k1, k2))
            if k in r: del r[k]
            else: r[k] = 1
    return r
def iadd(p, q):
    r = dict(p)
    for k, v in q.items():
        if k in r: del r[k]
        else: r[k] = 1
    return r
def iprop_eq(P, Q):
    for a in range(3):
        for b in range(a+1, 3):
            if iadd(imul(P[a], Q[b]), imul(P[b], Q[a])) != {}: return False
    return True
def iσ(idx, r):
    out = {}
    for comb in itertools.combinations(idx, r):
        nk = [0]*NV
        for i in comb: nk[i] += 1
        nk = tuple(nk)
        if nk in out: del out[nk]
        else: out[nk] = 1
    return out
IONE = {tuple([0]*NV): 1}
def bidegree(p):
    return (sum(e[0] for e in next(iter(p))), sum(e[1] for e in next(iter(p)))) if p else None

# ================= finite-field layer (first moduli, K1458 lineage) ========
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
    m_ = h; primes = set(); dd = 2
    while dd*dd <= m_:
        while m_ % dd == 0: primes.add(dd); m_ //= dd
        dd += 1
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
            def pw(x, e):
                if e == 0: return 1
                if x == 0: return 0
                return exp[(log[x]*(e % (q-1))) % (q-1)] if e % (q-1) != 0 or x != 0 else x
            return {"q": q, "mul": mul, "inv": inv, "exp": exp, "log": log, "pw": pw}
    raise RuntimeError("no primitive element")

GF = {}
def gf(h):
    if h not in GF: GF[h] = make_gf(h, MODULI[h])
    return GF[h]

LCG_S = 20261131
def lcg():
    global LCG_S
    LCG_S = (1103515245*LCG_S + 12345) % (1 << 31)
    return LCG_S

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
def veronese_row(p, mul):
    x,y,z = p
    return [mul(x,x), mul(y,y), mul(z,z), mul(x,y), mul(x,z), mul(y,z)]
def conic_nucleus(pts, mul, inv):
    """Unique conic through a 5-arc; nucleus as polar kernel (probe route)."""
    A = [veronese_row(p, mul) for p in pts]
    cv = nullspace1(A, 6, mul, inv)
    if cv is None: return None
    a,b,c,d,e,f = cv
    rows = []
    for (px,py,pz) in pts:
        rows.append([mul(d,py)^mul(e,pz), mul(d,px)^mul(f,pz), mul(e,px)^mul(f,py)])
    nv = nullspace1(rows, 3, mul, inv)
    return nv
def eqproj(mul, inv, p, qq):
    for i in range(3):
        if qq[i] != 0:
            lam = mul(p[i], inv(qq[i]))
            return all(mul(lam, qq[j]) == p[j] for j in range(3))
    return all(x == 0 for x in p)

def ev(p, vals, d, F):
    """evaluate formal poly p at field values vals, exponent parameter d."""
    mul = F["mul"]; pw = F["pw"]
    r = 0
    for k in p:
        t = 1
        for i in range(NV):
            e = k[i][0]*d + k[i][1]
            if e:
                t = mul(t, pw(vals[i], e))
        r ^= t
    return r
def ev3(P, vals, d, F):
    return tuple(ev(c, vals, d, F) for c in P)

def md_point(t, d, F):
    pw = F["pw"]
    return (pw(t, d), t, 1)
def pentagon_mach(S, mul, inv):
    """machinery pentagon point of a 5-point list."""
    r = conic_nucleus(S, mul, inv)
    return r

# ================= checks =================================================
CHECKS = []
def check(cid, desc, ok, detail=""):
    CHECKS.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)})
    print(("PASS " if ok else "FAIL ") + cid + " " + desc)
    return ok

t0 = time.time()

# ---- S1: delta lines reproduce K1453 A' ----
ok = True
ok &= exact_eq(δ4(0,1,2,3), δ4_form(0,1,2,3))
ok &= prop_eq(δ3N(0,1,2), δ3N_form(0,1,2))
ok &= prop_eq(δ3I(0,1,2), δ3I_form(0,1,2))
ok &= prop_eq(δ2(0,1), δ2_form(0,1))
check("S1", "raw delta lines reproduce K1453 A' forms (par4 exact; par3+N/par3+INF/par2 proportional)", ok,
      f"monomials delta4 {[nz(c) for c in δ4(0,1,2,3)]}, delta3N {[nz(c) for c in δ3N(0,1,2)]}, delta2 {[nz(c) for c in δ2(0,1)]}")

# ---- S2-S5: pentagon maps + concurrency ----
Wp = cross(δ4(0,1,2,3), δ3N(0,1,2))
Wi = cross(δ4(0,1,2,3), δ3I(0,1,2))
Wn = cross(δ2(0,1), δ3N(0,1,2))
U  = cross(δ4(0,1,2,3), δ4(0,1,2,4))

ok = True
ok &= nz(dot(Wp, δ3N(0,1,3))) == 0
ok &= nz(dot(Wp, δ3N(0,2,3))) == 0
ok &= nz(dot(Wp, δ3N(1,2,3))) == 0
ok &= all(nz(c) > 0 for c in Wp)
Wp_alt = cross(δ3N(0,1,3), δ3N(0,2,3))
ok &= prop_eq(Wp, Wp_alt)
check("S2", "par4+N pentagon Wp = delta4(a,b,c,u) x delta3N(a,b,c) lies on all five quadrant diagonal lines; consistent under alt pair", ok,
      f"monomials {[nz(c) for c in Wp]}, bidegrees {[bidegree(c) for c in Wp]}")

ok = True
ok &= nz(dot(Wi, δ3I(0,1,3))) == 0
ok &= nz(dot(Wi, δ3I(0,2,3))) == 0
ok &= nz(dot(Wi, δ3I(1,2,3))) == 0
ok &= all(nz(c) > 0 for c in Wi)
Wi_alt = cross(δ3I(0,1,3), δ3I(0,2,3))
ok &= prop_eq(Wi, Wi_alt)
check("S3", "par4+INF pentagon Wi = delta4(a,b,c,u) x delta3I(a,b,c) concurrent; alt pair consistent", ok,
      f"monomials {[nz(c) for c in Wi]}, bidegrees {[bidegree(c) for c in Wi]}")

ok = True
ok &= nz(dot(Wn, δ2(0,2))) == 0
ok &= nz(dot(Wn, δ2(1,2))) == 0
ok &= nz(dot(Wn, δ3I(0,1,2))) == 0
ok &= all(nz(c) > 0 for c in Wn)
Wn_alt = cross(δ3N(0,1,2), δ3I(0,1,2))
ok &= prop_eq(Wn, Wn_alt)
check("S4", "par3+INF+N pentagon Wn = delta2(a,b) x delta3N(a,b,c) concurrent; alt pair consistent", ok,
      f"monomials {[nz(c) for c in Wn]}, bidegrees {[bidegree(c) for c in Wn]}")

ok = True
ok &= nz(dot(U, δ4(0,1,3,4))) == 0
ok &= nz(dot(U, δ4(0,2,3,4))) == 0
ok &= nz(dot(U, δ4(1,2,3,4))) == 0
ok &= all(nz(c) > 0 for c in U)
U_alt = cross(δ4(0,1,2,4), δ4(0,1,3,4))
ok &= prop_eq(U, U_alt)
check("S5", "par5 pentagon U = delta4(a,b,c,u) x delta4(a,b,c,v) concurrent; alt pair consistent", ok,
      f"monomials {[nz(c) for c in U]}, bidegrees {[bidegree(c) for c in U]}")

# ---- S6: D=2 collapse vs K1454 系H ----
Wp2 = [collapse(c, 2) for c in Wp]
Wi2 = [collapse(c, 2) for c in Wi]
Wn2 = [collapse(c, 2) for c in Wn]
U2 = [collapse(c, 2) for c in U]
ok = True
ok &= iprop_eq(Wp2, [iσ([0,1,2,3],3), iσ([0,1,2,3],2), iσ([0,1,2,3],1)])
ok &= iprop_eq(Wi2, [{}, IONE, {}])
ok &= iprop_eq(Wn2, [iσ([0,1,2],2), iσ([0,1,2],1), IONE])
ok &= iprop_eq(U2, [{}, IONE, {}])
check("S6", "D=2 collapse reproduces K1454 系H: Wp prop (sigma3,sigma2,sigma1), Wi prop N, Wn prop (sigma2',sigma1',1), U prop N", ok)

# ---- S7: diagonal vanishing (per-d Delta divisibility) ----
def Δpairs(nv): return [(i,j) for i in range(nv) for j in range(i+1,nv)]
ok = True
for P, nv in [(Wp,4), (Wi,4), (Wn,3), (U,5)]:
    for (i,j) in Δpairs(nv):
        for c in range(3):
            if not vanish_subst(P[c], i, j): ok = False
check("S7", "all coordinates of Wp/Wi/Wn/U vanish under every substitution x_i:=x_j  =>  for every d the coordinate polynomials are divisible by Delta(a,b,c,u)/Delta(a,b,c)/Delta(a,b,c,u,v)", ok)

# ---- S8: fingerprint ----
det = {"Wp": [nz(c) for c in Wp], "Wi": [nz(c) for c in Wi],
       "Wn": [nz(c) for c in Wn], "U": [nz(c) for c in U],
       "bideg": {"Wp": [bidegree(c) for c in Wp], "Wi": [bidegree(c) for c in Wi],
                 "Wn": [bidegree(c) for c in Wn], "U": [bidegree(c) for c in U]}}
check("S8", "deterministic fingerprint (monomial counts, bidegrees (D-part, const-part))", True, json.dumps(det, sort_keys=True))

# ---- N1/N2: closed forms == conic-nucleus machinery ----
def sample_params(F, k):
    q = F["q"]
    s = set()
    while len(s) < k:
        s.add(lcg() % q)
    return sorted(s)

def compare_type(F, d, params, kind):
    """compare closed-form pentagon vs machinery for one case."""
    mul, inv = F["mul"], F["inv"]
    if kind == "par4N":
        S = [md_point(t, d, F) for t in params] + [(0,1,0)]
        m = pentagon_mach(S, mul, inv)
        vals = [params[0], params[1], params[2], params[3], 0]
        c = ev3(Wp, vals, d, F)
    elif kind == "par4I":
        S = [md_point(t, d, F) for t in params] + [(1,0,0)]
        m = pentagon_mach(S, mul, inv)
        vals = [params[0], params[1], params[2], params[3], 0]
        c = ev3(Wi, vals, d, F)
    elif kind == "par3IN":
        S = [md_point(t, d, F) for t in params] + [(1,0,0), (0,1,0)]
        m = pentagon_mach(S, mul, inv)
        vals = [params[0], params[1], params[2], 0, 0]
        c = ev3(Wn, vals, d, F)
    else:  # par5
        S = [md_point(t, d, F) for t in params]
        m = pentagon_mach(S, mul, inv)
        c = ev3(U, params, d, F)
    if m is None:
        return None
    return eqproj(mul, inv, m, c)

N1stats = {}
def run_full(h, d):
    F = gf(h); mul, inv, q = F["mul"], F["inv"], F["q"]
    bad = 0; tot = 0; nondef = 0
    for kind, k, fcnt in [("par4N",4,1),("par4I",4,1),("par3IN",3,1),("par5",5,1)]:
        for params in itertools.combinations(range(q), k):
            r = compare_type(F, d, list(params), kind)
            tot += 1
            if r is None: nondef += 1
            elif not r: bad += 1
    N1stats[f"q{q}d{d}"] = f"checked={tot} nondef={nondef} bad={bad}"
    return bad == 0

ok = True
ok &= run_full(3, 4)
ok &= run_full(3, 6)
check("N1", "closed forms == conic-nucleus machinery, exhaustive q=8 (d=4 and d=6), all four types", ok, json.dumps(N1stats, sort_keys=True))

ok = True
ok &= run_full(4, 8)
check("N1b", "same, exhaustive q=16 d=8 (the K1459-erratum valid case)", ok, json.dumps(N1stats, sort_keys=True))

N2stats = {}
def run_samples(h, d, count):
    F = gf(h); mul, inv, q = F["mul"], F["inv"], F["q"]
    bad = 0; tot = 0; nondef = 0
    for kind, k in [("par4N",4),("par4I",4),("par3IN",3),("par5",5)]:
        for _ in range(count):
            params = sample_params(F, k)
            r = compare_type(F, d, params, kind)
            tot += 1
            if r is None: nondef += 1
            elif not r: bad += 1
    N2stats[f"q{q}d{d}"] = f"checked={tot} nondef={nondef} bad={bad}"
    return bad == 0

for h, d, cnt in [(5,2,300),(5,4,300),(5,6,300),(5,8,300),(5,16,300),
                  (6,2,300),(6,32,300),
                  (7,2,200),(7,4,200),(7,6,200),(7,8,200),(7,16,200),(7,32,200),(7,64,200)]:
    ok &= run_samples(h, d, cnt)
check("N2", "closed forms == conic-nucleus machinery, fixed-LCG samples (q=32 d=2,4,6,8,16; q=64 d=2,32; q=128 d=2,4,6,8,16,32,64)", ok, json.dumps(N2stats, sort_keys=True))

# ---- N3: mirror tau ----
N3stats = {}
def run_mirror(h, d, count):
    F = gf(h); mul, inv, q = F["mul"], F["inv"], F["q"]; pw = F["pw"]
    dp = (1 << h) // d if (d & (d-1)) == 0 else None
    assert dp is not None and d*dp == (1 << h)
    bad = 0; tot = 0
    for _ in range(count):
        t = sample_params(F, 4)
        vals = [t[0], t[1], t[2], t[3], 0]
        w = ev3(Wp, vals, d, F)
        tau_w = (w[1], w[0], w[2])
        s = [pw(x, d) for x in t]
        vals2 = [s[0], s[1], s[2], s[3], 0]
        w2 = ev3(Wi, vals2, dp, F)
        tot += 1
        if not eqproj(mul, inv, tau_w, w2): bad += 1
    N3stats[f"q{q}d{d}dprime{dp}"] = f"checked={tot} bad={bad}"
    return bad == 0

ok = True
for h, d, cnt in [(5,2,200),(5,4,200),(5,8,200),(5,16,200),
                  (6,2,200),(6,32,200),
                  (7,2,150),(7,4,150),(7,8,150),(7,16,150),(7,32,150),(7,64,150)]:
    ok &= run_mirror(h, d, cnt)
check("N3", "mirror corollary: tau(Wp^(d)(t1..t4)) == Wi^(d')(t1^d..t4^d), d'=2^h/d (all valid power-of-two d up to q=128)", ok, json.dumps(N3stats, sort_keys=True))

# ---- N4: hexagon {P(t1..t5), N} pentagon sets ----
N4stats = {}
def run_hex(h, d, count, full=False):
    F = gf(h); mul, inv, q = F["mul"], F["inv"], F["q"]
    bad = 0; tot = 0; nondef = 0; coincide = 0
    hexes = itertools.combinations(range(q), 5) if full else \
            [tuple(sample_params(F, 5)) for _ in range(count)]
    for ts in hexes:
        ts = list(ts)
        S = [md_point(t, d, F) for t in ts] + [(0,1,0)]
        mach = []
        deg = False
        for i in range(6):
            m = pentagon_mach(S[:i]+S[i+1:], mul, inv)
            if m is None: deg = True; break
            mach.append(m)
        tot += 1
        if deg: nondef += 1; continue
        # closed forms, ordered like mach: drop finite i -> Wp(rest_i), drop N -> U
        closed = []
        for i in range(5):
            rest = [ts[j] for j in range(5) if j != i]
            vals = [rest[0], rest[1], rest[2], rest[3], 0]
            closed.append(ev3(Wp, vals, d, F))
        closed.append(ev3(U, ts, d, F))
        okall = all(eqproj(mul, inv, mach[i], closed[i]) for i in range(6))
        if d == (1 << (h-1)):
            # conic-inscribed case: all six pentagon points coincide at INF
            okall &= all(eqproj(mul, inv, m, (1,0,0)) for m in mach)
            coincide += 1
        if not okall: bad += 1
    N4stats[f"q{q}d{d}"] = f"checked={tot} nondef={nondef} bad={bad} conic_coincident_INF={coincide}"
    return bad == 0

ok = True
ok &= run_hex(3, 4, 0, full=True)
ok &= run_hex(3, 6, 0, full=True)
ok &= run_hex(4, 8, 400)
for h, d, cnt in [(4,2,300),(5,2,200),(5,4,200),(5,6,200),(5,8,200),(5,16,200),
                  (6,2,200),(6,32,200),(7,2,150),(7,4,150),(7,6,150),(7,8,150),
                  (7,16,150),(7,32,150),(7,64,150)]:
    ok &= run_hex(h, d, cnt)
check("N4", "hexagon {P(t1..t5),N}: six pentagon points from closed forms {five Wp, U} equal machinery values; for d=2^(h-1) all six coincide at INF (conic X^2+YZ case) (exhaustive q=8 d=4,6; samples incl. regular d=2 regressions)", ok, json.dumps(N4stats, sort_keys=True))

elapsed = round(time.time()-t0, 1)
allok = all(c["ok"] for c in CHECKS)
out = {"checks": CHECKS, "all_ok": allok,
       "kit": "K1464 monomial pentagon maps", "seed": LCG_S}
with open("out/probe_k1464.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1, sort_keys=True, ensure_ascii=False)
    f.write("\n")
print(f"ALL_OK={allok} elapsed={elapsed}s checks={len(CHECKS)}")
sys.exit(0 if allok else 1)
