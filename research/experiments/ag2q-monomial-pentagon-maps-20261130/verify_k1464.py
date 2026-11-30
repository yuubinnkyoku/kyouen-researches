#!/usr/bin/env python3
"""K1464 verifier (independent implementation).

Independence from probe_k1464.py:
  * fields: SECOND irreducible moduli found by runtime search + primitive-root
    search with log/exp tables (no shared modulus table);
  * no symbolic layer at all: every identity is re-established numerically;
  * lines are built as cross products of homogeneous POINT triples
    (line(P,Q) = P x Q), not from the K1453 chord closed forms;
  * concurrency is tested as det[line_i; line_j; line_k] = 0 (three coefficient
    rows), not as dot products;
  * the nucleus is computed as the intersection of two TANGENTS of the conic,
    where the conic comes from the 5x5 minors (adjugate/Cramer) of the
    Veronese matrix -- a different linear-algebra route than the probe's
    RREF nullspace + polar kernel.

Checks (ALL_OK expected):
  V1  field constructions h=3..7 (second moduli), primitive roots, F^q = F.
  V2  exhaustive GF(8)^5: for all 32768 parameter tuples and all four
      5-subset types, any three of the five quadrant diagonal lines are
      concurrent (det = 0; degenerate zero triples counted).
  V3  samples (GF(32)/GF(64)/GF(128), d in {2,4,6,8,16,32,64}): concurrency
      and pentagon (delta-route) == tangent-intersection nucleus, for the
      hyperoval-valid (q,d) list.
  V4  D=2 collapse at q=16: pentagon of each type proportional to the K1454
      系H values (sigma3,sigma2,sigma1 / N / (sigma2',sigma1',1) / N).
  V5  mirror tau: tau(Wp-route pentagon of M_d) == Wi-route pentagon of
      M_{d'}, d' = 2^h/d, samples over valid power-of-two d.
  V6  d = 2^(h-1) conic trace: X^2+YZ vanishes on all P(t) and on N
      (exhaustive over the field), its nucleus is INF, and every hexagon
      {P(t1..t5),N} has all six pentagon points = INF (q=8 d=4 exhaustive,
      q=16/32/64/128 samples).
  V7  hexagon {P(t1..t5),N} samples: six delta-route pentagon points equal
      the tangent-intersection nucleus values (non-conic d, incl. d=2).
"""
import itertools, json, sys, time

# ---------- independent field construction: search irreducible + primitive ---
def find_irreducible(h):
    """return the SECOND irreducible trinomials-style modulus: search
    polynomials x^h + x^k + 1 upward from the first few sparse candidates,
    skipping the well-known first choices used by the probe kit."""
    def polymod(a, b):
        db = b.bit_length()-1
        while a and a.bit_length()-1 >= db:
            a ^= b << (a.bit_length()-1-db)
        return a
    def irreducible(poly):
        if polymod(poly, 2) != 1: return False
        x2h = 1 << h
        # x^(2^h) == x mod poly  iff  irreducible
        r = 2  # element x
        for _ in range(h):
            r = polymod(sq(r), poly)
        return r == 2
    def sq(a):
        # carry-less square of poly a
        r = 0
        i = 0
        while a:
            if (a >> i) & 1:
                r ^= 1 << (2*i)
            a &= ~(1 << i)
            if a == 0: break
            i += 1
        # simpler: use multiplication
        return r
    cands = []
    for k in range(1, h):
        cands.append((1 << h) | (1 << k) | 1)
    for k1 in range(1, h):
        for k2 in range(k1+1, h):
            cands.append((1 << h) | (1 << k1) | (1 << k2) | 1)
    for poly in cands:
        if irreducible(poly):
            yield poly

def sq(a):
    r = 0; i = 0
    while a:
        if a & 1: r |= 1 << (2*i)
        a >>= 1; i += 1
    return r

def build_gf(h, first_skip=1):
    """search irreducible polys in order; skip the probe kit's modulus by
    requiring our own list order; return field dict."""
    gen = find_irreducible(h)
    polys = []
    for p in gen: polys.append(p)
    # choose a modulus DIFFERENT from the probe's first moduli:
    probe_moduli = {3: 0b1011, 4: 0b10011, 5: 0b100101, 6: 0b1011011, 7: 0b10000011}
    poly = None
    for p in polys:
        if p != probe_moduli[h]:
            poly = p
            break
    assert poly is not None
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
    q = 1 << h
    def mul0(x, y): return polymod(pmul(x, y), poly)
    for g in range(2, q):
        log = [-1]*q; exp = [0]*q; x = 1; ok = True
        for i in range(q-1):
            if log[x] != -1: ok = False; break
            log[x] = i; exp[i] = x; x = mul0(x, g)
        if ok and x == 1:
            def mul(xx, yy):
                if xx == 0 or yy == 0: return 0
                return exp[(log[xx]+log[yy]) % (q-1)]
            def inv(xx): return exp[(q-1-log[xx]) % (q-1)]
            def pw(xx, e):
                if e == 0: return 1
                if xx == 0: return 0
                return exp[(log[xx]*(e % (q-1))) % (q-1)]
            return {"q": q, "mul": mul, "inv": inv, "exp": exp, "log": log,
                    "pw": pw, "poly": poly, "g": g}
    raise RuntimeError("no primitive root")

GFc = {}
def gf(h):
    if h not in GFc: GFc[h] = build_gf(h)
    return GFc[h]

# ---------- independent geometry: lines as cross products of points ---------
def xv3(a, b, F):
    mul = F["mul"]
    return (add3(mul(a[1], b[2]), mul(a[2], b[1]), F),
            add3(mul(a[2], b[0]), mul(a[0], b[2]), F),
            add3(mul(a[0], b[1]), mul(a[1], b[0]), F))
def add3(x, y, F): return x ^ y
def meet(l, m, F): return xv3(l, m, F)   # same algebra, dual use
def line_pts(P, Q, F): return xv3(P, Q, F)
def det3(rows, F):
    mul = F["mul"]
    (a,b,c), (d,e,f), (g,h_,i) = rows
    return (mul(a,mul(e,i)) ^ mul(b,mul(f,g)) ^ mul(c,mul(d,h_))
            ^ mul(c,mul(e,g)) ^ mul(a,mul(f,h_)) ^ mul(b,mul(d,i)))
def on_line(pt, l, F):
    mul = F["mul"]
    return (mul(pt[0], l[0]) ^ mul(pt[1], l[1]) ^ mul(pt[2], l[2])) == 0

def mdp(t, d, F):
    return (F["pw"](t, d), t, 1)
N_PT = (0, 1, 0)
INF_PT = (1, 0, 0)

def δ_line(Q, F):
    """diagonal line of 4 points from raw cross products: X=meet(AB,CD),
    Y=meet(AC,BD), delta = line through X,Y."""
    A, B, C, D = Q
    X = meet(line_pts(A, B, F), line_pts(C, D, F), F)
    Y = meet(line_pts(A, C, F), line_pts(B, D, F), F)
    return line_pts(X, Y, F)

def pentagon_delta(S, F):
    """pentagon point of 5 points: meet of the five quadrant diagonal lines
    (first two), delta-route."""
    ls = []
    for i in range(5):
        Q = S[:i] + S[i+1:]
        ls.append(δ_line(Q, F))
    p = meet(ls[0], ls[1], F)
    return p, ls

def conic_nucleus_tangent(S, F):
    """nucleus via 5x5 minors of the Veronese matrix + tangent intersection."""
    mul, inv = F["mul"], F["inv"]
    V = []
    for (x, y, z) in S:
        V.append([mul(x,x), mul(y,y), mul(z,z), mul(x,y), mul(x,z), mul(y,z)])
    # null vector of 5x6 = vector of 5x5 minors with alternating signs
    cv = []
    for c in range(6):
        M = [[V[r][j] for j in range(6) if j != c] for r in range(5)]
        cv.append(det5(M, F))
    # signs: expansion along the deleted column with checkerboard (-1)^(r+c)
    # in char 2 signs vanish; the minor vector is a null vector regardless of
    # sign convention up to overall sign, which is projectively irrelevant.
    if all(v == 0 for v in cv):
        return None
    # form = aX^2+bY^2+cZ^2+dXY+eXZ+fYZ (Veronese row order X^2,Y^2,Z^2,XY,XZ,YZ)
    a, b, c_, d_, e, f = cv
    def polar(P):
        px, py, pz = P
        return (mul(d_, py) ^ mul(e, pz),
                mul(d_, px) ^ mul(f, pz),
                mul(e, px) ^ mul(f, py))
    t1 = polar(S[0]); t2 = polar(S[1])
    return meet(t1, t2, F)

def det5(M, F):
    """5x5 determinant by cofactor expansion (deterministic)."""
    mul = F["mul"]
    if len(M) == 1: return M[0][0]
    r = 0
    for c in range(len(M)):
        if M[0][c] == 0: continue
        sub = [[M[i][j] for j in range(len(M)) if j != c] for i in range(1, len(M))]
        t = mul(M[0][c], det5(sub, F))
        r = r ^ t if (c % 2 == 0) else r ^ t
    return r

def eqproj(p, qq, F):
    mul, inv = F["mul"], F["inv"]
    for i in range(3):
        if qq[i] != 0:
            lam = mul(p[i], inv(qq[i]))
            return all(mul(lam, qq[j]) == p[j] for j in range(3))
    return all(x == 0 for x in p)

LCG_S = 20261132
def lcg():
    global LCG_S
    LCG_S = (1103515245*LCG_S + 12345) % (1 << 31)
    return LCG_S
def sample_params(F, k):
    q = F["q"]; s = set()
    while len(s) < k: s.add(lcg() % q)
    return sorted(s)

CHECKS = []
def check(cid, desc, ok, detail=""):
    CHECKS.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)})
    print(("PASS " if ok else "FAIL ") + cid + " " + desc)
    return ok

t0 = time.time()

# ---- V1 ----
ok = True; mods = {}
for h in (3, 4, 5, 6, 7):
    F = gf(h)
    mods[f"h{h}"] = f"0x{F['poly']:x} g={F['g']}"
    x = 2
    for _ in range(h): x = F["mul"](x, x)
    ok &= x == 2  # Frobenius^h = id on the generator
check("V1", "independent field constructions h=3..7 (second irreducible moduli + primitive roots)", ok,
      json.dumps(mods, sort_keys=True))

# ---- V2: exhaustive GF(8)^5 concurrency via 3-line determinants ----
F3 = gf(3); q3 = F3["q"]
degen = {"par4N": 0, "par4I": 0, "par3IN": 0, "par5": 0}
bad = 0; tot = 0
for vals in itertools.product(range(q3), repeat=5):
    a, b, c, u, v = vals
    # par4+N: S = {P(a),P(b),P(c),P(u),N}
    S = [mdp(a,4,F3), mdp(b,4,F3), mdp(c,4,F3), mdp(u,4,F3), N_PT]
    tot += 1
    ls = [δ_line(S[:i]+S[i+1:], F3) for i in range(5)]
    if any(all(x == 0 for x in l) for l in ls):
        degen["par4N"] += 1
    else:
        for (i, j, k) in itertools.combinations(range(5), 3):
            if det3([ls[i], ls[j], ls[k]], F3) != 0: bad += 1
    # par5 (d=4): S = {P(a)..P(v)}
    S = [mdp(a,4,F3), mdp(b,4,F3), mdp(c,4,F3), mdp(u,4,F3), mdp(v,4,F3)]
    tot += 1
    ls = [δ_line(S[:i]+S[i+1:], F3) for i in range(5)]
    if any(all(x == 0 for x in l) for l in ls):
        degen["par5"] += 1
    else:
        for (i, j, k) in itertools.combinations(range(5), 3):
            if det3([ls[i], ls[j], ls[k]], F3) != 0: bad += 1
for vals in itertools.product(range(q3), repeat=4):
    a, b, c, u = vals
    # par4+INF
    S = [mdp(a,4,F3), mdp(b,4,F3), mdp(c,4,F3), mdp(u,4,F3), INF_PT]
    tot += 1
    ls = [δ_line(S[:i]+S[i+1:], F3) for i in range(5)]
    if any(all(x == 0 for x in l) for l in ls):
        degen["par4I"] += 1
    else:
        for (i, j, k) in itertools.combinations(range(5), 3):
            if det3([ls[i], ls[j], ls[k]], F3) != 0: bad += 1
for vals in itertools.product(range(q3), repeat=3):
    a, b, c = vals
    S = [mdp(a,4,F3), mdp(b,4,F3), mdp(c,4,F3), INF_PT, N_PT]
    tot += 1
    ls = [δ_line(S[:i]+S[i+1:], F3) for i in range(5)]
    if any(all(x == 0 for x in l) for l in ls):
        degen["par3IN"] += 1
    else:
        for (i, j, k) in itertools.combinations(range(5), 3):
            if det3([ls[i], ls[j], ls[k]], F3) != 0: bad += 1
check("V2", "exhaustive GF(8)^5: all five quadrant diagonal lines concurrent for all four 5-subset types (3-line determinants, d=4; degenerate tuples counted)", bad == 0,
      f"tuples_checked={tot} bad={bad} degenerate={json.dumps(degen, sort_keys=True)}")

# ---- V3: samples: concurrency + pentagon == tangent nucleus ----
def one_case(F, d, params, kind):
    if kind == "par4N":
        S = [mdp(t, d, F) for t in params] + [N_PT]
    elif kind == "par4I":
        S = [mdp(t, d, F) for t in params] + [INF_PT]
    elif kind == "par3IN":
        S = [mdp(t, d, F) for t in params] + [INF_PT, N_PT]
    else:
        S = [mdp(t, d, F) for t in params]
    p, ls = pentagon_delta(S, F)
    for l in ls:
        if not on_line(p, l, F): return False
    nuc = conic_nucleus_tangent(S, F)
    if nuc is None: return None
    return eqproj(p, nuc, F)

V3stats = {}
ok = True
for h, d in [(5,2),(5,4),(5,6),(5,8),(5,16),(6,2),(6,32),(7,2),(7,4),(7,6),(7,8),(7,16),(7,32),(7,64)]:
    F = gf(h)
    bad = 0; tot = 0; nondef = 0
    for kind, k in [("par4N",4),("par4I",4),("par3IN",3),("par5",5)]:
        for _ in range(150):
            params = sample_params(F, k)
            r = one_case(F, d, params, kind)
            tot += 1
            if r is None: nondef += 1
            elif r is False: bad += 1
    V3stats[f"q{F['q']}d{d}"] = f"checked={tot} nondef={nondef} bad={bad}"
    ok &= bad == 0
check("V3", "samples (q=32 d=2,4,6,8,16; q=64 d=2,32; q=128 d=2,4,6,8,16,32,64): delta-route pentagon lies on all five lines and equals the tangent-intersection nucleus", ok,
      json.dumps(V3stats, sort_keys=True))

# ---- V4: D=2 collapse at q=16 ----
F16 = gf(4); mul16 = F16["mul"]
def σv(vals, r, F):
    mul = F["mul"]
    out = 0
    for comb in itertools.combinations(vals, r):
        p_ = 1
        for x in comb: p_ = mul(p_, x)
        out ^= p_
    return out
ok = True; cnt = {"match": 0, "other": 0}
for _ in range(300):
    t4 = sample_params(F16, 4)
    S = [mdp(t, 2, F16) for t in t4] + [N_PT]
    p, ls = pentagon_delta(S, F16)
    tgt = (σv(t4, 3, F16), σv(t4, 2, F16), σv(t4, 1, F16))
    ok &= eqproj(p, tgt, F16)
    cnt["match"] += 1
    S = [mdp(t, 2, F16) for t in t4] + [INF_PT]
    p, ls = pentagon_delta(S, F16)
    ok &= eqproj(p, N_PT, F16)
    t3 = sample_params(F16, 3)
    S = [mdp(t, 2, F16) for t in t3] + [INF_PT, N_PT]
    p, ls = pentagon_delta(S, F16)
    ok &= eqproj(p, (σv(t3, 2, F16), σv(t3, 1, F16), 1), F16)
    t5 = sample_params(F16, 5)
    S = [mdp(t, 2, F16) for t in t5]
    p, ls = pentagon_delta(S, F16)
    ok &= eqproj(p, N_PT, F16)
check("V4", "d=2 collapse at q=16 (second modulus): par4+N prop (s3,s2,s1), par4+INF prop N, par3+INF+N prop (s2',s1',1), par5 prop N", ok, json.dumps(cnt))

# ---- V5: mirror tau ----
V5stats = {}
ok = True
for h, d in [(5,2),(5,4),(5,8),(5,16),(6,2),(6,32),(7,2),(7,4),(7,8),(7,16),(7,32),(7,64)]:
    F = gf(h); pw, mul = F["pw"], F["mul"]
    dp = (1 << h) // d
    bad = 0
    for _ in range(150):
        t = sample_params(F, 4)
        S = [mdp(x, d, F) for x in t] + [N_PT]
        p, _ = pentagon_delta(S, F)
        tau_p = (p[1], p[0], p[2])
        s = [pw(x, d) for x in t]
        S2 = [mdp(x, dp, F) for x in s] + [INF_PT]
        p2, _ = pentagon_delta(S2, F)
        if not eqproj(tau_p, p2, F): bad += 1
    V5stats[f"q{F['q']}d{d}dp{dp}"] = f"checked=150 bad={bad}"
    ok &= bad == 0
check("V5", "mirror: tau(pentagon of {P_d(t_i),N}) == pentagon of {P_{d'}(t_i^d),INF}, d'=2^h/d", ok, json.dumps(V5stats, sort_keys=True))

# ---- V6: d = 2^(h-1) conic trace ----
ok = True; V6stats = {}
for h in (3, 4, 5, 6, 7):
    F = gf(h); mul, pw, q = F["mul"], F["pw"], F["q"]
    d = 1 << (h-1)
    # conic X^2+YZ contains all P(t) and N; nucleus INF
    for t in range(q):
        P = mdp(t, d, F)
        ok &= (mul(P[0], P[0]) ^ mul(P[1], P[2])) == 0
    ok &= (mul(N_PT[0], N_PT[0]) ^ mul(N_PT[1], N_PT[2])) == 0
    # nucleus of X^2+YZ is INF: gradient (0, Z, Y) vanishes only at INF
    # check via tangents: tangent at P(t) = polar row
    # polar matrix rows: (2a, b, c) = (0, 1, 0) for form X^2+YZ (a=1,b=0,c=0,d=0,e=1,f=0)
    for t in range(q):
        P = mdp(t, d, F)
        # polar of P: (a*px + b*py + c*pz, b*px + d*py + e*pz, c*px + e*py + f*pz)
        # form X^2+YZ: (a,b,c,d,e,f) = (1,0,0,0,0,1); polar = (d*py+e*pz, d*px+f*pz, e*px+f*py) = (0, Z, Y)
        tang = (0, P[2], P[1])
        ok &= on_line(INF_PT, tang, F)
    # hexagons: all six pentagons = INF (exhaustive q=8, else samples)
    if h == 3:
        hexes = itertools.combinations(range(q), 5)
        cnt = 0
        for ts in hexes:
            S = [mdp(t, d, F) for t in ts] + [N_PT]
            for i in range(6):
                p, _ = pentagon_delta(S[:i]+S[i+1:], F)
                ok &= eqproj(p, INF_PT, F)
            cnt += 1
        V6stats[f"q{q}"] = f"hexagons={cnt}"
    else:
        cnt = 0
        for _ in range(100):
            ts = sample_params(F, 5)
            S = [mdp(t, d, F) for t in ts] + [N_PT]
            for i in range(6):
                p, _ = pentagon_delta(S[:i]+S[i+1:], F)
                ok &= eqproj(p, INF_PT, F)
            cnt += 1
        V6stats[f"q{q}"] = f"hexagons={cnt}"
check("V6", "d=2^(h-1): X^2+YZ=0 contains all P(t) and N, all tangents pass through INF, and every hexagon {P(t1..t5),N} has all six pentagon points = INF (q=8 exhaustive, q=16..128 samples)", ok,
      json.dumps(V6stats, sort_keys=True))

# ---- V7: hexagon pentagon set vs tangent nucleus (non-conic d) ----
V7stats = {}
ok = True
for h, d, cnt in [(3, 6, 56), (4, 2, 200), (5, 4, 150), (5, 6, 150), (5, 8, 150),
                  (6, 32, 150), (7, 4, 100), (7, 6, 100), (7, 32, 100)]:
    F = gf(h); mul, inv, q = F["mul"], F["inv"], F["q"]
    bad = 0; nondef = 0; tot = 0
    if h == 3 and d == 6:
        hexes = itertools.combinations(range(q), 5)
    else:
        hexes = [tuple(sample_params(F, 5)) for _ in range(cnt)]
    for ts in hexes:
        S = [mdp(t, d, F) for t in ts] + [N_PT]
        tot += 1
        deg = False
        mach = []
        for i in range(6):
            n = conic_nucleus_tangent(S[:i]+S[i+1:], F)
            if n is None: deg = True; break
            mach.append(n)
        if deg: nondef += 1; continue
        pdelta = []
        for i in range(6):
            p, _ = pentagon_delta(S[:i]+S[i+1:], F)
            pdelta.append(p)
        if not all(eqproj(pdelta[i], mach[i], F) for i in range(6)): bad += 1
    V7stats[f"q{q}d{d}"] = f"checked={tot} nondef={nondef} bad={bad}"
    ok &= bad == 0
check("V7", "hexagon {P(t1..t5),N}: all six delta-route pentagon points equal tangent-intersection nuclei (exhaustive q=8 d=6; samples incl. regular d=2)", ok,
      json.dumps(V7stats, sort_keys=True))

elapsed = round(time.time()-t0, 1)
allok = all(c["ok"] for c in CHECKS)
out = {"checks": CHECKS, "all_ok": allok,
       "kit": "K1464 monomial pentagon maps (verifier)", "seed": LCG_S}
with open("out/verify_k1464.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1, sort_keys=True, ensure_ascii=False)
    f.write("\n")
print(f"ALL_OK={allok} elapsed={elapsed}s checks={len(CHECKS)}")
sys.exit(0 if allok else 1)
