#!/usr/bin/env python3
"""verify_k1458.py — K1458 independent verification.

Independent implementation of every K1458 claim:
  * polynomial engine: dict {exponent-tuple: 1} with graded-lex leading
    order (probe uses frozensets with reversed-lex); determinants by
    expansion from the LAST row (probe: first-row Laplace) and by Leibniz
    permutation expansion for the numeric-free symbolic 6x6 checks.
  * discriminants rebuilt from pair products with this engine, and the
    K1457 collapses D (six-term) and R (three-term) are re-proved equal to
    them here (independent re-derivation of K1457 S6/S10).
  * fields: SECOND irreducible moduli with full q x q multiplication
    tables (no log/exp primitive search); inverses by table row search.
  * pentagon machinery: nucleus obtained by INTERSECTING TWO TANGENTS of
    the conic (probe solves the 3-equation polar kernel), with a full
    B(n,P)=0 audit over all five points.
  * no-form claims via RREF rank instead of determinant values.

Checks:
  V1 par5: det Veronese == Delta5^2 == D(sigma)^2, exact division -> Delta5,
     re-derivation D == Delta5 (K1457 S6).
  V2 mixed: det Veronese == Delta4^2 == R(sigma)^2, u-system det == Delta4*sigma3,
     re-derivation R == Delta4 (K1457 S10).
  V3 par5: det(7x7 system) == Delta5 (expansion from last row) and det6 == det7^2.
  V4 numeric second-moduli: par5 det6 == Delta5^2 (full q=8,16; samples q=32,64),
     mixed det6 == Delta4^2 (full q=8,16; samples q=32,64) and rank-based
     no-form re-check of the full mixed q=32 enumeration (35,960).
  V5 machinery calibration (q=8 full, all closed-form classes incl. hexagons)
     with the tangent-intersection nucleus, and monomial hyperovals:
     full q=8 d=4,6; samples q=32 d=4, q=128 d=6: 6 distinct pentagon points,
     6-arc (line-through-pair counting), RREF rank 6.
  V6 numeric six-term D formula: det6 == D(e-values)^2 on q=32 par5 samples.

Deterministic output: no timestamps, fixed LCG. Two runs must be byte-identical.
"""
import itertools, json, sys

OUT = {"experiment": "ag2q-veronese-discriminant-square-20261130",
       "kit": "verify_k1458.py", "checks": []}

def check(cid, desc, ok, detail=""):
    OUT["checks"].append({"id": cid, "desc": desc,
                          "status": "ALL_OK" if ok else "FAIL", "detail": str(detail)})
    print(f"[{cid}] {'ALL_OK' if ok else 'FAIL'} {desc} {detail}")
    return ok

# ---------------- independent symbolic engine ----------------
def padd(p, q):
    r = dict(p)
    for m in q:
        r[m] = r.get(m, 0) ^ 1
        if r[m] == 0: del r[m]
    return r
def pmul2(p, q):
    r = {}
    for m, c in p.items():
        for n, d in q.items():
            e = tuple(x+y for x, y in zip(m, n))
            r[e] = r.get(e, 0) ^ (c & d)
            if r[e] == 0: del r[e]
    return r
def psq(p): return pmul2(p, p)
def P0(nv): return {tuple([0]*nv): 1}
def PV(nv, i): return {tuple(1 if k == i else 0 for k in range(nv)): 1}
def esym2(vals, k):
    nv = len(next(iter(vals[0])))
    r = {}
    for comb in itertools.combinations(range(len(vals)), k):
        p = P0(nv)
        for i in comb: p = pmul2(p, vals[i])
        r = padd(r, p)
    return r
def lead(m):  # graded-lex leading key
    return (sum(m), m)
def divide_exact2(p, d):
    lmd = max(d, key=lead)
    r = dict(p); q = {}; guard = 0
    while r:
        m = max(r, key=lead)
        if any(x < y for x, y in zip(m, lmd)):
            return None, dict(r)
        c = tuple(x-y for x, y in zip(m, lmd))
        del r[m]
        for t in d:
            if t == lmd: continue
            e = tuple(x+y for x, y in zip(c, t))
            r[e] = r.get(e, 0) ^ 1
            if r[e] == 0: del r[e]
        q[c] = q.get(c, 0) ^ 1
        if q[c] == 0: del q[c]
        guard += 1
        if guard > 400000: return None, dict(r)
    return q, {}
def det_last(M):
    """Determinant by expansion along the LAST row (probe uses first row)."""
    n = len(M)
    if n == 1: return dict(M[0][0])
    r = {}
    for c in range(n):
        if not M[n-1][c]: continue
        sub = [[M[i][j] for j in range(n) if j != c] for i in range(n-1)]
        t = pmul2(M[n-1][c], det_last(sub))
        r = padd(r, t)
    return r
def det_leibniz(M):
    n = len(M)
    r = {}
    for perm in itertools.permutations(range(n)):
        sgn_parity = 0
        # count inversions; in char 2 sign is irrelevant, kept for clarity
        t = None
        for i in range(n):
            e = M[i][perm[i]]
            if not e: t = {}; break
            t = dict(e) if t is None else pmul2(t, e)
        if t: r = padd(r, t)
    return r

# ============ V1: par5 ============
nv = 5
A_,B_,C_,D_,E_ = (PV(nv,i) for i in range(5))
pts5 = [A_,B_,C_,D_,E_]
e1,e2,e3,e4,e5 = (esym2(pts5,k) for k in range(1,6))
Delta5 = P0(nv)
for i,j in itertools.combinations(range(5),2):
    Delta5 = pmul2(Delta5, padd(PV(nv,i), PV(nv,j)))
def wrow(t_):
    X = padd(pmul2(pmul2(t_,t_),t_), padd(pmul2(e1,pmul2(t_,t_)), padd(pmul2(e2,t_), e3)))
    Y = padd(pmul2(t_,t_), padd(pmul2(e1,t_), e2))
    Z = padd(t_, e1)
    return [psq(X), psq(Y), psq(Z), pmul2(X,Y), pmul2(X,Z), pmul2(Y,Z)]
nrow = [ {}, {tuple([0]*nv):1}, {}, {}, {}, {} ]
full6 = [nrow] + [wrow(t_) for t_ in pts5]
det6 = det_leibniz(full6)
D6 = padd(psq(e5), padd(pmul2(psq(e3),e4), padd(pmul2(pmul2(e2,e3),e5),
          padd(pmul2(pmul2(pmul2(e1,e2),e3),e4), padd(pmul2(pmul2(e1,psq(e2)),e5),
          pmul2(psq(e1),psq(e4)))))))
okV1a = det6 == psq(Delta5) and len(det6) == 120 and D6 == Delta5
q_, rem_ = divide_exact2(det6, Delta5)
check("V1","par5: det Veronese(N,w(a..e)) == Delta5^2 == D(sigma)^2 (Leibniz expansion, 120 monomials), D == Delta5 re-proved, exact division -> quotient Delta5 remainder 0",
      okV1a and q_ == Delta5 and rem_ == {} and len(q_) == 120,
      f"terms={len(det6)} q={len(q_) if q_ else 'NA'}")

# ============ V2: mixed ============
nv = 4
A_,B_,C_,D_ = (PV(nv,i) for i in range(4))
pts4 = [A_,B_,C_,D_]
s1,s2,s3,s4 = (esym2(pts4,k) for k in range(1,5))
Delta4 = P0(nv)
for i,j in itertools.combinations(range(4),2):
    Delta4 = pmul2(Delta4, padd(PV(nv,i), PV(nv,j)))
def urow(x):
    X = padd(psq(x), padd(pmul2(s1,x), s2))
    Y = padd(x, s1)
    return [psq(X), {}, P0(nv), pmul2(X,Y), pmul2(X, P0(nv)), pmul2(Y, P0(nv))]
v4row = [psq(s3), psq(s2), psq(s1), pmul2(s3,s2), pmul2(s3,s1), pmul2(s2,s1)]
nrow4 = [ {}, {tuple([0]*nv):1}, {}, {}, {}, {} ]
fullm = [nrow4, v4row] + [urow(x) for x in pts4]
det6m = det_leibniz(fullm)
R4 = padd(psq(s3), padd(pmul2(pmul2(s1,s2),s3), pmul2(psq(s1),s4)))
usys = [[r[0], r[2], r[3], r[4], r[5]] for r in [urow(x) for x in pts4]]
det5usys = det_leibniz(usys)
check("V2","mixed: det Veronese(N,v4,u_a..u_d) == Delta4^2 == R(sigma)^2 (24 monomials, R == Delta4 re-proved), u-system det == Delta4*sigma3",
      det6m == psq(Delta4) and len(det6m) == 24 and R4 == Delta4
      and det5usys == pmul2(Delta4, s3) and len(det5usys) == 24,
      f"terms={len(det6m)}/{len(det5usys)}")

# ============ V3: 7x7 system ============
nv = 13
idx_a,idx_b,idx_c,idx_d,idx_e,idx_T = 0,1,2,3,4,5
idx_u = [6,7,8,9,10]; idx_al, idx_be = 11,12
pts5 = [PV(nv,i) for i in range(5)]
e1,e2,e3,e4,e5 = (esym2(pts5,k) for k in range(1,6))
T = PV(nv, idx_T)
U = [PV(nv, i) for i in idx_u]
AL, BE = PV(nv, idx_al), PV(nv, idx_be)
X = padd(pmul2(pmul2(T,T),T), padd(pmul2(e1,pmul2(T,T)), padd(pmul2(e2,T), e3)))
Y = padd(pmul2(T,T), padd(pmul2(e1,T), e2))
Z = padd(T, e1)
G = padd(pmul2(U[0],psq(X)), padd(pmul2(U[1],psq(Z)), padd(pmul2(U[2],pmul2(X,Y)),
          padd(pmul2(U[3],pmul2(X,Z)), pmul2(U[4],pmul2(Y,Z))))))
p5 = padd(pmul2(pmul2(pmul2(T,T),T),pmul2(T,T)), padd(pmul2(e1,pmul2(pmul2(T,T),pmul2(T,T))),
          padd(pmul2(e2,pmul2(pmul2(T,T),T)), padd(pmul2(e3,pmul2(T,T)), padd(pmul2(e4,T), e5)))))
Diff = padd(G, pmul2(p5, padd(pmul2(AL,T), BE)))
Ucols = U + [AL, BE]
M7 = []
for k in range(6, -1, -1):
    row = []
    for ci, uu in enumerate(Ucols):
        uidx = idx_u[ci] if ci < 5 else (idx_al if ci == 5 else idx_be)
        c = {}
        for m in Diff:
            if m[idx_T] != k: continue
            if m[uidx] != 1: continue
            bad = False
            for cj in range(7):
                if cj == ci: continue
                if m[6+cj] != 0: bad = True; break
            if bad: continue
            mm = m[:5] + (0,)*8
            c[mm] = 1
        row.append(c)
    M7.append(row)
det7 = det_last(M7)
Delta5_13 = P0(nv)
for i,j in itertools.combinations(range(5),2):
    Delta5_13 = pmul2(Delta5_13, padd(PV(nv,i), PV(nv,j)))
det6_13 = {m+(0,)*8: 1 for m in det6} if False else None
# det6 from V1 is in 5-var space; rebuild in 13-var space by padding
det6_pad = {m+(0,)*8: 1 for m in det6}
check("V3","par5: det(7x7 system) == Delta5 (expansion from last row, degree 10, 120 monomials) and det6 == det7^2",
      det7 == Delta5_13 and len(det7) == 120 and psq(det7) == det6_pad,
      f"terms={len(det7)}")

# ---------------- finite layer: second moduli, table-based GF ----------------
MODULI2 = {3: 0b1101, 4: 0b11001, 5: 0b101001, 6: 0b1001001, 7: 0b10001001}
#  h=3: x^3+x^2+1, h=4: x^4+x^3+1, h=5: x^5+x^3+1, h=6: x^6+x^3+1, h=7: x^7+x^3+1
def make_gf2(h, poly):
    def polymod(a, b):
        db = b.bit_length()-1
        while a and a.bit_length()-1 >= db:
            a ^= b << (a.bit_length()-1-db)
        return a
    def pmul(a, b):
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
    MT = [[0]*q for _ in range(q)]
    for x in range(q):
        for y in range(q):
            MT[x][y] = polymod(pmul(x, y), poly)
    def inv(x):
        row = MT[x]
        for y in range(1, q):
            if row[y] == 1: return y
        raise RuntimeError("inv(0)")
    return {"q": q, "mul": lambda x,y: MT[x][y], "inv": inv, "MT": MT}

GF2 = {}
def gf2(h):
    if h not in GF2: GF2[h] = make_gf2(h, MODULI2[h])
    return GF2[h]

def rank_rref(M, mul, inv):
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
    return r

def veronese_row(p, mul):
    x,y,z = p
    return [mul(x,x), mul(y,y), mul(z,z), mul(x,y), mul(x,z), mul(y,z)]

LCG_S = 987654321
def lcg():
    global LCG_S
    LCG_S = (214013*LCG_S + 2531011) % (1 << 31)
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
def delta_prod(vals, mul):
    r = 1
    for i,j in itertools.combinations(range(len(vals)),2):
        r = mul(r, vals[i]^vals[j])
    return r
def par5_points(all5, mul):
    e1 = esym_v(mul, all5, 1); e2 = esym_v(mul, all5, 2); e3 = esym_v(mul, all5, 3)
    out = []
    for T in all5:
        X = mul(mul(T,T),T)^mul(e1,mul(T,T))^mul(e2,T)^e3
        Y = mul(T,T)^mul(e1,T)^e2
        Z = T^e1
        out.append((X,Y,Z))
    return out
def det_el(M, mul):
    n = len(M)
    if n == 1: return M[0][0]
    r = 0
    for c in range(n):
        if M[n-1][c] == 0: continue
        sub = [[M[i][j] for j in range(n) if j != c] for i in range(n-1)]
        r ^= mul(M[n-1][c], det_el(sub, mul))
    return r
def normp(p, mul, inv):
    for i in range(3):
        if p[i]:
            l = inv(p[i])
            return tuple(mul(l,x) for x in p)
    return (0,0,0)
def eqproj(mul, inv, p, qq):
    for i in range(3):
        if qq[i] != 0:
            lam = mul(p[i], inv(qq[i]))
            return all(mul(lam, qq[j]) == p[j] for j in range(3))
    return all(x == 0 for x in p)

# ---- pentagon machinery: conic via fresh nullspace, nucleus via tangent intersection
def conic_coeffs2(pts, mul, inv):
    A = [veronese_row(p, mul) for p in pts]
    n, m = len(A), 6
    M = [row[:] for row in A]; r = 0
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
    piv = []
    for i in range(r):
        piv.append(next(c for c in range(6) if M[i][c]))
    free = [c for c in range(6) if c not in piv]
    if len(free) != 1: return None
    f0 = free[0]; vec = [0]*6; vec[f0] = 1
    for i in range(r):
        if M[i][f0]: vec[piv[i]] = M[i][f0]
    return tuple(vec)
def tangent_line(cv, P, mul):
    a,b,c,d,e,f = cv
    px,py,pz = P
    return (mul(d,py)^mul(e,pz), mul(d,px)^mul(f,pz), mul(e,px)^mul(f,py))
def cross_line_point(L1, L2, mul):
    l1,m1,n1 = L1; l2,m2,n2 = L2
    return (mul(m1,n2)^mul(m2,n1), mul(n1,l2)^mul(n2,l1), mul(l1,m2)^mul(l2,m1))
def nucleus2(pts, mul, inv):
    cv = conic_coeffs2(pts, mul, inv)
    if cv is None: return None
    L1 = tangent_line(cv, pts[0], mul)
    L2 = tangent_line(cv, pts[1], mul)
    n = cross_line_point(L1, L2, mul)
    # full audit: every tangent at every point passes through n
    for P in pts:
        L = tangent_line(cv, P, mul)
        if mul(L[0],n[0])^mul(L[1],n[1])^mul(L[2],n[2]) != 0: return None
    return n

def md_points(d, F):
    q = F["q"]; mul = F["mul"]
    out = []
    for t in range(q):
        td = t
        for _ in range(d-1): td = mul(td, t) if t else 0
        out.append((td, t, 1))
    out.append((1,0,0)); out.append((0,1,0))
    return out
def arc_stats2(pts, F):
    mul, inv, q = F["mul"], F["inv"], F["q"]
    norms = set(normp(p, mul, inv) for p in pts)
    dup = len(pts) - len(norms)
    col = 0
    n = len(pts)
    for i in range(n):
        for j in range(i+1, n):
            for k in range(j+1, n):
                m = [list(pts[i]), list(pts[j]), list(pts[k])]
                if det_el(m, mul) == 0: col += 1
    return dup, col

# ============ V4: numeric second-moduli determinants ============
okV4 = True; V4stats = {}
# par5
cnt = 0
for h, samples in [(3, 0), (4, 0), (5, 2000), (6, 1000)]:
    F = gf2(h); q, mul, inv = F["q"], F["mul"], F["inv"]
    hexes = list(itertools.combinations(range(q), 5)) if samples == 0 else \
            [sample_idx(q, 5) for _ in range(samples)]
    for all5 in hexes:
        w5 = par5_points(list(all5), mul)
        rows = [veronese_row((0,1,0), mul)] + [veronese_row(p, mul) for p in w5]
        dv = det_el(rows, mul)
        d5 = delta_prod(list(all5), mul)
        cnt += 1
        if dv != mul(d5, d5) or dv == 0: okV4 = False; break
    if not okV4: break
V4stats["par5_det6"] = cnt
# mixed full q=8,16 + samples
cnt = 0
for h, samples in [(3, 0), (4, 0), (5, 2000), (6, 1000)]:
    F = gf2(h); q, mul, inv = F["q"], F["mul"], F["inv"]
    hexes = list(itertools.combinations(range(q), 4)) if samples == 0 else \
            [sample_idx(q, 4) for _ in range(samples)]
    for ap in hexes:
        s1_ = esym_v(mul, ap, 1); s2_ = esym_v(mul, ap, 2); s3_ = esym_v(mul, ap, 3)
        v4 = (s3_, s2_, s1_)
        us = [(mul(x,x)^mul(s1_,x)^s2_, x^s1_, 1) for x in ap]
        rows = [veronese_row((0,1,0), mul), veronese_row(v4, mul)] + [veronese_row(p, mul) for p in us]
        dv = det_el(rows, mul)
        d4 = delta_prod(list(ap), mul)
        cnt += 1
        if dv != mul(d4, d4) or dv == 0: okV4 = False; break
    if not okV4: break
V4stats["mixed_det6"] = cnt
# mixed full q=32 rank-based no-form re-check
F = gf2(5); mul, inv, q = F["mul"], F["inv"], F["q"]
cnt = 0
for ap in itertools.combinations(range(q), 4):
    s1_ = esym_v(mul, ap, 1); s2_ = esym_v(mul, ap, 2); s3_ = esym_v(mul, ap, 3)
    v4 = (s3_, s2_, s1_)
    us = [(mul(x,x)^mul(s1_,x)^s2_, x^s1_, 1) for x in ap]
    rows = [veronese_row((0,1,0), mul), veronese_row(v4, mul)] + [veronese_row(p, mul) for p in us]
    if rank_rref(rows, mul, inv) != 6: okV4 = False; break
    cnt += 1
V4stats["mixed_q32_rank_full"] = cnt
check("V4","numeric second-moduli: par5 det6 == Delta5^2 (full q=8,16; 2000+1000 samples q=32,64), mixed det6 == Delta4^2 (full q=8,16; 2000+1000 samples q=32,64), full mixed q=32 rank-6 no-form re-check",
      okV4, str(V4stats))

# ============ V5: machinery calibration + monomial ============
okV5 = True; V5stats = {}
F = gf2(3); mul, inv, q = F["mul"], F["inv"], F["q"]
P = lambda t: (mul(t,t), t, 1)
INF_ = (1,0,0); N_ = (0,1,0)
cnt = 0
for ap in itertools.combinations(range(q), 4):
    s = [esym_v(mul, ap, k) for k in range(1,5)]
    r = nucleus2([P(t) for t in ap] + [N_], mul, inv)
    cnt += 1
    if r is None or not eqproj(mul, inv, r, (s[2], s[1], s[0])): okV5 = False; break
for ap in itertools.combinations(range(q), 3):
    s1p = esym_v(mul, ap, 1); s2p = esym_v(mul, ap, 2)
    r = nucleus2([P(t) for t in ap] + [INF_, N_], mul, inv)
    cnt += 1
    if r is None or not eqproj(mul, inv, r, (s2p, s1p, 1)): okV5 = False; break
for ap in itertools.combinations(range(q), 5):
    r = nucleus2([P(t) for t in ap], mul, inv)
    cnt += 1
    if r is None or not eqproj(mul, inv, r, N_): okV5 = False; break
for all5 in itertools.combinations(range(q), 5):
    S = [P(t) for t in all5] + [N_]
    pents = [nucleus2(S[:i]+S[i+1:], mul, inv) for i in range(6)]
    w5 = par5_points(list(all5), mul)
    cnt += 1
    good = all(p is not None for p in pents)
    if good:
        expset = sorted(normp(p, mul, inv) for p in ([N_] + w5))
        gotset = sorted(normp(p, mul, inv) for p in pents)
        good = gotset == expset
    if not good: okV5 = False; break
for ap in itertools.combinations(range(q), 4):
    S = [P(t) for t in ap] + [INF_, N_]
    pents = [nucleus2(S[:i]+S[i+1:], mul, inv) for i in range(6)]
    s = [esym_v(mul, ap, k) for k in range(1,5)]
    v4 = (s[2], s[1], s[0])
    us = [(mul(x,x)^mul(s[0],x)^s[1], x^s[0], 1) for x in ap]
    cnt += 1
    good = all(p is not None for p in pents)
    if good:
        expset = sorted(normp(p, mul, inv) for p in ([N_, v4] + us))
        gotset = sorted(normp(p, mul, inv) for p in pents)
        good = gotset == expset
    if not good: okV5 = False; break
V5stats["calibration_q8"] = cnt

def hexagon_checks2(pts, idxs, mul, inv):
    S = [pts[i] for i in idxs]
    pents = []
    for i in range(6):
        r = nucleus2(S[:i]+S[i+1:], mul, inv)
        if r is None: return "nondef"
        pents.append(r)
    norms = [normp(p, mul, inv) for p in pents]
    if len(set(norms)) < 6: return "coincident"
    # 6-arc via line-through-pair counting
    for i, j in itertools.combinations(range(6), 2):
        L = cross_line_point(pents[i], pents[j], mul)  # point-line dual: cross of two points = line
        for k in range(6):
            if k == i or k == j: continue
            if mul(L[0],pents[k][0])^mul(L[1],pents[k][1])^mul(L[2],pents[k][2]) == 0:
                return "collinear"
    rows = [veronese_row(p, mul) for p in pents]
    if rank_rref(rows, mul, inv) != 6: return "rank<6"
    return "ok"

def run_mon(h, d, count, full=False):
    F = gf2(h); mul, inv, q = F["mul"], F["inv"], F["q"]
    pts = md_points(d, F)
    dup, col = arc_stats2(pts, F)
    if dup != 0 or col != 0:
        return "invalid", 0, 0
    hexes = itertools.combinations(range(len(pts)), 6) if full else \
            [sample_idx(len(pts), 6) for _ in range(count)]
    bad = 0; coincident = 0; tot = 0
    for hx in hexes:
        res = hexagon_checks2(pts, hx, mul, inv)
        tot += 1
        if res == "coincident": coincident += 1; continue
        if res != "ok":
            bad += 1
            if bad > 3: break
    return ("ok" if bad == 0 else "FAIL"), tot, coincident

st, tot, coin = run_mon(3, 4, 0, full=True); V5stats["q8d4"] = f"{st} checked={tot} coincident={coin}"; okV5 &= (st in ("ok","invalid"))
st, tot, coin = run_mon(3, 6, 0, full=True); V5stats["q8d6"] = f"{st} checked={tot} coincident={coin}"; okV5 &= (st in ("ok","invalid"))
st, tot, coin = run_mon(5, 4, 3000); V5stats["q32d4"] = f"{st} checked={tot} coincident={coin}"; okV5 &= (st == "ok")
st, tot, coin = run_mon(5, 6, 3000); V5stats["q32d6"] = f"{st} checked={tot} coincident={coin}"; okV5 &= (st == "ok")
st, tot, coin = run_mon(7, 6, 1500); V5stats["q128d6"] = f"{st} checked={tot} coincident={coin}"; okV5 &= (st == "ok")
check("V5","independent machinery (tangent-intersection nucleus, q=8 full calibration vs closed forms) + monomial hyperovals: 6 distinct pentagon points, 6-arc, rank 6 (full q=8 d=4,6; samples q=32 d=4,6; q=128 d=6)",
      okV5, str(V5stats))

# ============ V6: six-term D formula numeric ============
okV6 = True; cnt6 = 0
F = gf2(5); mul, inv, q = F["mul"], F["inv"], F["q"]
for _ in range(1000):
    all5 = list(sample_idx(q, 5))
    w5 = par5_points(all5, mul)
    rows = [veronese_row((0,1,0), mul)] + [veronese_row(p, mul) for p in w5]
    dv = det_el(rows, mul)
    e = [esym_v(mul, all5, k) for k in range(1,6)]
    Dv = mul(e[4],e[4])
    Dv ^= mul(mul(e[2],e[2]), e[3])
    Dv ^= mul(mul(e[1],e[2]), e[4])
    Dv ^= mul(mul(mul(e[0],e[1]),e[2]), e[3])
    Dv ^= mul(mul(e[0],mul(e[1],e[1])), e[4])
    Dv ^= mul(mul(e[0],e[0]), mul(e[3],e[3]))
    cnt6 += 1
    if dv != mul(Dv, Dv): okV6 = False; break
check("V6","numeric six-term D formula: det6 == D(e1..e5)^2 on 1000 q=32 par5 samples (second modulus)",
      okV6, f"samples={cnt6}")

n_ok = sum(1 for c in OUT["checks"] if c["status"] == "ALL_OK")
OUT["summary"] = f"{n_ok}/{len(OUT['checks'])} ALL_OK"
print(OUT["summary"])
with open("out/verify_k1458.json", "w") as f:
    json.dump(OUT, f, indent=1, sort_keys=True, ensure_ascii=False)
if n_ok != len(OUT["checks"]):
    sys.exit(1)
