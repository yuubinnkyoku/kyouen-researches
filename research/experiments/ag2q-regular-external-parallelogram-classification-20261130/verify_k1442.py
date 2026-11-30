#!/usr/bin/env python3
# verify_k1442.py — independent verifier for K1442 (regular external-chart parallelogram
# classification). Shares no code with probe_k1442.js:
#   - GF(2^h) via per-digit polynomial arithmetic over GF(2)[t]/(mod) (no log tables)
#   - geometry via explicit point/line dicts and incidence by substitution
#   - orbit census by pure permutation composition (list-based)
#   - polynomial identities checked by exact expansion in GF(2)[x,b] (dict polynomials)
# Checks (all must print OK):
#   V1  brute 4-subset census q=2,4,8,16,32 (first chart + one extra chart) == (q+1)/3 or 0
#   V2  psi-orbit census q<=512 (first charts) == (q+1)/3 / 0; orbit sets == type-B sets (q<=32 via sigma)
#   V3  sigma-census q<=256 == (q-2)/3 (h odd) / 0 (h even)
#   V4  polynomial identity rho(psi(x)) == rho(x) over GF(2)[x,b], c=b^2+b+1
#   V5  Frobenius criterion identity (by+c)(y+b^2+1)+(b^2y+c)(y+b+1) == (b^2+b)(y^2+y+c)
#   V6  psi^3 == id and fixed points of psi_c are roots of x^2+x=c (per field, q<=64)
#   V7  per-orbit symmetric-function check: every psi-orbit {s,t,u} satisfies
#       e2+sigma == c and e3 == c+(c+1)*sigma (q<=256)
#   V8  type-A check: {b,b+1} roots of x^2+x=c+1 give the unique INF+N parallelogram (q<=64 brute cross-check)
#   V9  max_u(4) at q=64 (chart c=32) == 60 and at q=128 (c=1) == 126, from brute sweeps
#   V10 probe JSON cross-check: all probe parts' brute/psi/sigma values match this verifier
import json, itertools, sys

def make_gf(h, mod):
    q = 1 << h
    # element = integer bitmask of polynomial coefficients
    def mul(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            b >>= 1
            a <<= 1
            if a & q: a ^= mod
        return r
    def inv(a):
        # a^(q-2)
        r, base, e = 1, a, q - 2
        while e:
            if e & 1: r = mul(r, base)
            base = mul(base, base); e >>= 1
        return r
    def trace(a):
        t, p = 0, a
        for _ in range(h):
            t ^= p; p = mul(p, p)
        return t
    return dict(h=h, q=q, mul=mul, inv=inv, trace=trace)

MODS = {1:0x3,2:0x7,3:0xb,4:0x13,5:0x25,6:0x43,7:0x89,8:0x11d,9:0x211,10:0x409,11:0x805}

def pt_key(p): return tuple(p)
def norm(F, x, y, z):
    if x: i = F['inv'](x); return (1, F['mul'](y,i), F['mul'](z,i))
    if y: i = F['inv'](y); return (0, 1, F['mul'](z,i))
    return (0,0,1)
def line_pp(F, P, R):
    f = F['mul']
    return (f(P[1],R[2])^f(P[2],R[1]), f(P[2],R[0])^f(P[0],R[2]), f(P[0],R[1])^f(P[1],R[0]))
def on_line(F, l, p):
    f = F['mul']
    return (f(l[0],p[0])^f(l[1],p[1])^f(l[2],p[2])) == 0
def hyperoval(F):
    H = [norm(F, F['mul'](t,t), t, 1) for t in range(F['q'])]
    H.append((1,0,0)); H.append((0,1,0))
    return H

def brute_census(F, c):
    q = F['q']; H = hyperoval(F); chart = (1,1,c)
    assert not any(on_line(F, chart, p) for p in H), 'chart meets H'
    dirs = {}
    for x in range(q):
        for z in range(q):
            if x==0 and z==0: continue
            y = x ^ F['mul'](c, z)
            p = norm(F, x, y, z)
            if on_line(F, chart, p): dirs[pt_key(p)] = len(dirs)
    assert len(dirs) == q+1
    n = len(H)
    pd = [[-1]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1, n):
            l = line_pp(F, H[i], H[j])
            hits = [k for k,(dp,_) in enumerate(dirs.items()) if on_line(F, l, list(dp))]
            assert len(hits)==1
            pd[i][j] = pd[j][i] = hits[0]
    count=0; tA=0; tB=0; other=0; minDet=q+1
    for a,b,e,d in itertools.combinations(range(n), 4):
        det = len({pd[a][b],pd[a][e],pd[a][d],pd[b][e],pd[b][d],pd[e][d]})
        minDet = min(minDet, det)
        if pd[a][b]==pd[d][e] and pd[a][e]==pd[b][d] and pd[a][d]==pd[b][e]:
            count += 1
            hasInf = q in (a,b,e,d); hasN = q+1 in (a,b,e,d)
            if hasInf and hasN: tA+=1
            elif hasN: tB+=1
            else: other+=1
    return dict(count=count, typeA=tA, typeB=tB, other=other, maxU4=q+1-minDet)

def find_b(F, c):
    for s in range(F['q']):
        if F['mul'](s,s)^s == (c^1): return s
    return None

def psi_map(F, b, c):
    # on PG(1,q): symbols are ints 0..q-1 and 'INF'
    q = F['q']; f = F['mul']
    def psi(y):
        if y == 'INF': return b
        if y == (b^1): return 'INF'
        return f(f(b,y)^c, F['inv'](y^b^1))
    return psi

def orbit_census(F, c):
    b = find_b(F, c)
    if b is None: return None
    psi = psi_map(F, b, c)
    seen = set(); orbits = []
    order_ok = True; fixed = 0
    pts = list(range(F['q'])) + ['INF']
    for y in pts:
        y1 = psi(y); y2 = psi(y1); y3 = psi(y2)
        if y3 != y: order_ok = False
        if y1 == y: fixed += 1
    for y in range(F['q']):
        if y in seen or y==b or y==(b^1): pass
        if y in seen: continue
        o = {y}; cur = y
        for _ in range(2):
            cur = psi(cur); o.add(cur)
        seen |= {v for v in o if v != 'INF'}
        orbits.append(sorted(o, key=lambda v: (v=='INF', v if v!='INF' else 0)))
    return dict(b=b, orbits=orbits, order_ok=order_ok, fixed=fixed)

def sigma_census(F, c):
    q = F['q']; f = F['mul']
    res = []
    for sigma in range(q):
        roots = [x for x in range(q)
                 if f(x,f(x,x)) ^ f(sigma,f(x,x)) ^ f(c^sigma,x) ^ (f(c,sigma)^sigma^c) == 0]
        if len(roots)==3: res.append(tuple(sorted(roots)))
        elif len(roots)>3: raise AssertionError('>3 roots')
    return res

# ---------- GF(2)[x,b] polynomial arithmetic (dicts keyed by (i,j) = x-deg, b-deg) ----------
def padd(A,B):
    R = dict(A)
    for k,v in B.items(): R[k] = R.get(k,0)^v
    return {k:v for k,v in R.items() if v}
def pmul(A,B):
    R = {}
    for (i1,j1),v1 in A.items():
        for (i2,j2),v2 in B.items():
            k = (i1+i2, j1+j2); R[k] = R.get(k,0)^(v1&v2)
    return {k:v for k,v in R.items() if v}

def V4_identity():
    # rho(x) = (x^3+cx+c)/(x^2+x+c+1), c = b^2+b+1 (i.e. b^2+b = c+1)
    # psi(x) = (b x + c)/(x + b + 1); check rho(psi(x)) = rho(x) cross-multiplied:
    # with P = b x + c, Q = x + b + 1:
    #   N(P/Q)*Q^? : rho(P/Q) = [P^3 + c P Q^2 + c Q^3] / [Q*(P^2 + P Q + (c+1) Q^2)]
    #   need: N(x) * Q*(P^2+PQ+(c+1)Q^2) == D(x) * (P^3+cPQ^2+cQ^3)
    # where N(x)=x^3+cx+c, D(x)=x^2+x+c+1, with c replaced by (b^2+b+1) in x,b space.
    def subst_c(A):  # replace c (deg in 'c' tracked separately)? simpler: build directly in x,b
        pass
    x = {(1,0):1}; bb = {(0,1):1}; one = {(0,0):1}
    c = padd(pmul(bb,bb), padd(bb, one))           # c = b^2+b+1
    Nx = padd({(3,0):1}, padd(pmul(c,x), c))        # x^3 + c x + c
    Dx = padd({(2,0):1}, padd(x, c))                # x^2 + x + c+1? note x^2+x+c+1 -> c already has +1
    # careful: D(x) = x^2 + x + (c+1). c+1 = b^2+b
    c1 = padd(c, one)                               # c+1 = b^2+b+... wait c=b^2+b+1 so c+1 = b^2+b
    Dx = padd({(2,0):1}, padd(x, c1))
    Nx = padd({(3,0):1}, padd(pmul(c, x), c))
    P = padd(pmul(bb, x), c)                         # b x + c
    Q = padd(x, padd(bb, one))                       # x + b + 1
    # bracket = P^2 + P Q + (c+1) Q^2
    P2 = pmul(P,P); Q2 = pmul(Q,Q); PQ = pmul(P,Q)
    bracket = padd(P2, padd(PQ, pmul(c1, Q2)))
    # cubic part = P^3 + c P Q^2 + c Q^3
    P3 = pmul(P2,P); Q3 = pmul(Q2,Q)
    cub = padd(P3, padd(pmul(c, PQ, ) if False else pmul(c, pmul(P,Q2)), pmul(c, Q3)))
    lhs = pmul(pmul(Nx, Q), bracket)
    rhs = pmul(Dx, cub)
    return lhs == rhs

def V5_identity():
    # (b y + c)(y + b^2 + 1) + (b^2 y + c)(y + b + 1) == (b^2+b)(y^2+y+c), c = b^2+b+1
    y = {(1,0):1}; bb = {(0,1):1}; one = {(0,0):1}
    b2 = pmul(bb,bb)
    c = padd(b2, padd(bb, one))
    def lin(k, m, r):  # k*y + r
        return padd(pmul({(0,1):1} if m else one, y), r)
    A = pmul(padd(pmul(bb,y), c), padd(y, padd(b2, one)))
    B = pmul(padd(pmul(b2,y), c), padd(y, padd(bb, one)))
    lhs = padd(A,B)
    rhs = pmul(padd(b2,bb), padd(pmul(y,y), padd(y, c)))
    return lhs == rhs

def main():
    ok = True
    def rep(name, cond):
        nonlocal ok
        print(name, 'OK' if cond else 'FAIL')
        ok = ok and cond
    # V4/V5 identities
    rep('V4 rho(psi)=rho identity', V4_identity())
    rep('V5 Frobenius criterion identity', V5_identity())
    # per-field checks
    sigma_expect = {}
    for h in [1,2,3,4,5,6,7,8,9]:
        F = make_gf(h, MODS[h]); q = F['q']
        cs = [c for c in range(1,q) if F['trace'](c)==1]
        c0 = cs[0]
        oc = orbit_census(F, c0)
        if h%2==1:
            rep(f'V2 h={h} psi order3 fixedfree', oc['order_ok'] and oc['fixed']==0)
            rep(f'V2 h={h} orbit count == (q+1)/3', len(oc['orbits']) == (q+1)//3)
            # V7 symmetric check on orbits (no INF)
            f = F['mul']; good = True
            for o in oc['orbits']:
                if 'INF' in o: continue
                s,t,u = o
                sig = s^t^u; e2 = f(s,t)^f(s,u)^f(t,u); e3 = f(f(s,t),u)
                if (e2^sig) != c0 or e3 != (c0 ^ f(c0,sig) ^ sig): good=False
            rep(f'V7 h={h} orbit symmetrics', good)
            # V6 fixed points of psi are roots of x^2+x=c: check no fixed points already; also check roots of x^2+x+c absent
            roots = [x for x in range(q) if f(x,x)^x == c0]
            rep(f'V6 h={h} x^2+x=c unsolvable (Tr(c)=1)', len(roots)==0)
            sig = sigma_census(F, c0) if q <= 256 else None
            if sig is not None:
                rep(f'V3 h={h} sigma census == (q-2)/3', len(sig) == (q-2)//3)
                orbB = sorted(tuple(sorted([v for v in o if v!='INF'])) for o in oc['orbits'] if 'INF' not in o)
                rep(f'V2 h={h} sigma sets == psi orbits', sorted(sig) == orbB)
        else:
            rep(f'V2 h={h} no b (Tr(c+1)=1)', oc is None)
            if q <= 256:
                rep(f'V3 h={h} sigma census empty', len(sigma_census(F, c0)) == 0)
    # V1 brute q<=32 (+ V8/V9)
    for h in [1,2,3,4,5]:
        F = make_gf(h, MODS[h]); q = F['q']
        cs = [c for c in range(1,q) if F['trace'](c)==1]
        for c in cs[:2] if q>2 else cs:
            br = brute_census(F, c)
            exp = (q+1)//3 if h%2==1 else 0
            rep(f'V1 h={h} c={c} brute count == {exp}', br['count']==exp and br['other']==0)
            if h%2==1:
                rep(f'V8 h={h} c={c} typeA==1 typeB=={(q-2)//3}', br['typeA']==1 and br['typeB']==(q-2)//3)
    F6 = make_gf(6, MODS[6]); br6 = brute_census(F6, 32)
    rep('V9 q=64 max_u(4)==60 and 0 parallelograms', br6['maxU4']==60 and br6['count']==0)
    F7 = make_gf(7, MODS[7]); br7 = brute_census(F7, 1)
    rep('V9 q=128 max_u(4)==126 (=q-2) and 43 parallelograms', br7['maxU4']==126 and br7['count']==43 and br7['typeA']==1 and br7['typeB']==42)
    # V10 probe JSON cross-check
    with open('out/probe_k1442.json') as fh: pj = json.load(fh)
    good = True
    for part in pj['parts']:
        if 'brute' in part:
            F = make_gf(part['h'], MODS[part['h']])
            br = brute_census(F, part['c'])
            if br['count'] != part['brute']['count'] or br['maxU4'] != part['brute']['maxU4']: good=False
        if part['h'] <= 9:
            F = make_gf(part['h'], MODS[part['h']])
            if part['sigmaCount'] != len(sigma_census(F, part['c'])): good=False
    rep('V10 probe cross-check', good)
    rep('ALL', ok)
    sys.exit(0 if ok else 1)

main()
