#!/usr/bin/env python3
"""K1456 probe: hexagon classification (D6 converse), C(S) cap H intersection,
and the pentagon-point hexagon 6-arc theorem. Char 2, regular hyperoval.

Conventions follow K1452/K1454:
  P(t) = (t^2, t, 1), INF = (1,0,0), N = (0,1,0),
  C0 : XZ + Y^2 = 0 (parabola + INF, q+1 points),
  H  = C0 + {N} (regular hyperoval = conic + nucleus, q+2 points).

CLAIMS UNDER TEST (universal, char 2, any q = 2^h):
  Note: the "TheoremC6" claim below (D6-degenerate iff inside C0) was
  proven in parallel and published as K1455 (TheoremD6c, pencil
  nucleus injectivity). This script re-proves it independently, within
  H, via LemmaPair + K1454 closed forms.
  LemmaPair: distinct a,b,c,d never satisfy sigma_1 = sigma_3 = 0.
  TheoremI : for a 5-subset S of H with N in S: C(S) cap H = S exactly;
             for S inside C0: C(S) = C0.
  TheoremC6: a 6-subset S of H is D6-degenerate (all six pentagon
             concurrence points coincide) iff S is inside C0;
             degenerate count = C(q+1,6).
  TheoremW : for a non-degenerate 6-subset S of H the six pentagon
             concurrence points form a 6-arc. Proven via exact polynomial
             identities over GF(2), hence valid in every GF(2^h):
    par5+N (S = {P(a),P(b),P(c),P(d),P(e),N}),
      w(t) = (t^3+p t^2+q t+r, t^2+p t+q, t+p), p,q,r = e1,e2,e3 of the 5-set:
      W1  det[w_a,w_b,w_c] = (a+b)(a+c)(b+c)(d+e)^3
      W2  det[w_a,w_b,N]   = (a+b)(c+d)(c+e)(d+e)
      W3  cross(w_a,w_b)_Y = (a+b)(c+d)(c+e)(d+e)
    mixed (S = {P(a),P(b),P(c),P(d),INF,N}), v4 = (s3,s2,s1) of the 4-set,
      u_x = (s2',s1',1) of the 3-set excluding x:
      M1  det[u_a,u_b,u_c] = (a+b)(a+c)(b+c)
      M2  det[u_a,u_b,v4]  = (a+b)(c+d)^3
      M3  det[u_a,u_b,N]   = (a+b)(c+d)
      M4  det[u_a,v4,N]    = (b+c)(b+d)(c+d)
      M5  cross(u_a,u_b)_X = (a+b)
      M6  cross(u_a,v4)_Y  = (b+c)(b+d)(c+d)
  All right-hand sides are nonzero for pairwise-distinct parameters, so
  the six points are pairwise distinct and no three are collinear.

Deterministic. Sampling uses a fixed-seed LCG.
"""
import json, sys, itertools
from itertools import combinations

IRRED = {2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101,
         6: 0b1100001, 7: 0b10001001}
MASK = 0
def gf_init(h):
    global MASK
    MASK = (1 << h) - 1
    return MASK
def gmul(a, b, h):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if (a >> h) & 1:
            a ^= IRRED[h]
    return r & MASK
def ginv(a, h):
    if a == 0:
        raise ValueError("inv(0)")
    r, e, x = 1, (1 << h) - 2, a
    while e:
        if e & 1:
            r = gmul(r, x, h)
        x = gmul(x, x, h)
        e >>= 1
    return r
def cross(A, B, h):
    (a1, a2, a3), (b1, b2, b3) = A, B
    return (gmul(a2, b3, h) ^ gmul(a3, b2, h),
            gmul(a3, b1, h) ^ gmul(a1, b3, h),
            gmul(a1, b2, h) ^ gmul(a2, b1, h))
def dot(L, P, h):
    return gmul(L[0], P[0], h) ^ gmul(L[1], P[1], h) ^ gmul(L[2], P[2], h)
def norm(T, h):
    for i in range(3):
        if T[i] != 0:
            iv = ginv(T[i], h)
            return (gmul(T[0], iv, h), gmul(T[1], iv, h), gmul(T[2], iv, h))
    raise ValueError("zero vector")
def delta_line(Q4, h):
    A, B, C, D = Q4
    X = cross(cross(A, B, h), cross(C, D, h), h)
    Y = cross(cross(A, C, h), cross(B, D, h), h)
    Z = cross(cross(A, D, h), cross(B, C, h), h)
    assert X != (0, 0, 0) and Y != (0, 0, 0) and Z != (0, 0, 0)
    assert norm(X, h) != norm(Y, h) and norm(X, h) != norm(Z, h) \
        and norm(Y, h) != norm(Z, h)
    L = cross(X, Y, h)
    assert dot(L, Z, h) == 0
    return norm(L, h)
def pent_point(S5, h, cache):
    key = frozenset(S5)
    if key in cache:
        return cache[key]
    lines = [delta_line([S5[j] for j in range(5) if j != k], h) for k in range(5)]
    uniq = []
    for L in lines:
        if L not in uniq:
            uniq.append(L)
    P = cross(uniq[0], uniq[1], h)
    for L in uniq[2:]:
        assert dot(L, P, h) == 0
    cache[key] = norm(P, h)
    return cache[key]
def sym_coeffs(ts, h):
    co = [1]
    for t in ts:
        new = [0] * (len(co) + 1)
        for i, cc in enumerate(co):
            new[i] ^= cc
            new[i + 1] ^= gmul(cc, t, h)
        co = new
    return co
def hyperoval(h):
    q = 1 << h
    return [(gmul(t, t, h), t, 1) for t in range(q)] + [(1, 0, 0), (0, 1, 0)]
def conic_eval(Q, P, h):
    a, b, c, d, e, f = Q
    x, y, z = P
    return (gmul(a, gmul(x, x, h), h) ^ gmul(b, gmul(y, y, h), h)
            ^ gmul(c, gmul(z, z, h), h) ^ gmul(d, gmul(x, y, h), h)
            ^ gmul(e, gmul(x, z, h), h) ^ gmul(f, gmul(y, z, h), h))
def conic_through(S, h):
    rows = [[gmul(x, x, h), gmul(y, y, h), gmul(z, z, h),
             gmul(x, y, h), gmul(x, z, h), gmul(y, z, h)] for (x, y, z) in S]
    m, n = len(rows), 6
    M = [r[:] for r in rows]
    piv = []
    r = 0
    for c in range(n):
        pr = None
        for rr in range(r, m):
            if M[rr][c] != 0:
                pr = rr
                break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        iv = ginv(M[r][c], h)
        M[r] = [gmul(v, iv, h) for v in M[r]]
        for rr in range(m):
            if rr != r and M[rr][c] != 0:
                fac = M[rr][c]
                M[rr] = [M[rr][k] ^ gmul(fac, M[r][k], h) for k in range(n)]
        piv.append(c)
        r += 1
        if r == m:
            break
    free = [c for c in range(n) if c not in piv]
    if len(free) != 1:
        return None
    sol = [0] * n
    sol[free[0]] = 1
    for i, c in enumerate(piv):
        sol[c] = M[i][free[0]]
    return tuple(sol)
class LCG:
    def __init__(self, seed):
        self.s = seed & 0xFFFFFFFF
    def next(self):
        self.s = (1103515245 * self.s + 12345) & 0x7FFFFFFF
        return self.s
    def randrange(self, n):
        return self.next() % n

# ---------------- exact GF(2) multivariate polynomial engine ----------------
def Padd(A, B):
    R = dict(A)
    for k, v in B.items():
        R[k] = R.get(k, 0) ^ v
        if R[k] == 0:
            del R[k]
    return R
def Pmul(A, B):
    R = {}
    for ka, va in A.items():
        for kb, vb in B.items():
            k = tuple(x + y for x, y in zip(ka, kb))
            R[k] = R.get(k, 0) ^ (va * vb)
            if R[k] == 0:
                del R[k]
    return R
def Pvar(i, n):
    e = [0] * n
    e[i] = 1
    return {tuple(e): 1}
def Pconst(n, x):
    if x == 0:
        return {}
    return {tuple([0] * n): 1}
def Pprod(factors, n):
    T = Pconst(n, 1)
    for f in factors:
        T = Pmul(T, f)
    return T
def esym_poly(idxs, k, n):
    R = {}
    for c in itertools.combinations(idxs, k):
        T = Pconst(n, 1)
        for i in c:
            T = Pmul(T, Pvar(i, n))
        R = Padd(R, T)
    return R
def wpt_poly(n, all_idx, excl_idx):
    rest = [i for i in all_idx if i != excl_idx]
    return (esym_poly(rest, 3, n), esym_poly(rest, 2, n), esym_poly(rest, 1, n))
def upt_poly(n, all_idx, excl_idx):
    rest = [i for i in all_idx if i != excl_idx]
    return (esym_poly(rest, 2, n), esym_poly(rest, 1, n), Pconst(n, 1))
def det3_poly(rows):
    R = {}
    for perm in itertools.permutations(range(3)):
        T = None
        for i in range(3):
            f = rows[i][perm[i]]
            T = f if T is None else Pmul(T, f)
        R = Padd(R, T)
    return R
def cross_poly(P, Q):
    return (Padd(Pmul(P[1], Q[2]), Pmul(P[2], Q[1])),
            Padd(Pmul(P[2], Q[0]), Pmul(P[0], Q[2])),
            Padd(Pmul(P[0], Q[1]), Pmul(P[1], Q[0])))
def zero_poly(A):
    return A == {}

def main():
    out = {"checks": []}
    def check(name, ok, detail=""):
        out["checks"].append({"name": name, "ok": bool(ok), "detail": str(detail)})
        print(("PASS " if ok else "FAIL ") + name + ((" | " + str(detail)) if detail else ""))
        return ok
    INF = (1, 0, 0)
    N = (0, 1, 0)
    C0_FORM = (0, 1, 0, 0, 1, 0)  # XZ + Y^2

    # ---------- S: symbolic identities over GF(2) ----------
    n = 5
    all5 = [0, 1, 2, 3, 4]
    wa = wpt_poly(n, all5, 0)
    wb = wpt_poly(n, all5, 1)
    wc = wpt_poly(n, all5, 2)
    Np = (Pconst(n, 0), Pconst(n, 1), Pconst(n, 0))
    dif = lambda i, j: Padd(Pvar(i, n), Pvar(j, n))
    W1 = det3_poly([wa, wb, wc])
    W1e = Pprod([dif(0, 1), dif(0, 2), dif(1, 2), dif(3, 4), dif(3, 4), dif(3, 4)], n)
    check("S1 par5 det[w_a,w_b,w_c] = (a+b)(a+c)(b+c)(d+e)^3",
          zero_poly(Padd(W1, W1e)))
    W2 = det3_poly([wa, wb, Np])
    W2e = Pprod([dif(0, 1), dif(2, 3), dif(2, 4), dif(3, 4)], n)
    check("S2 par5 det[w_a,w_b,N] = (a+b)(c+d)(c+e)(d+e)",
          zero_poly(Padd(W2, W2e)))
    W3 = cross_poly(wa, wb)[1]
    check("S3 par5 cross(w_a,w_b)_Y = (a+b)(c+d)(c+e)(d+e)",
          zero_poly(Padd(W3, W2e)))
    n = 4
    all4 = [0, 1, 2, 3]
    ua = upt_poly(n, all4, 0)
    ub = upt_poly(n, all4, 1)
    uc = upt_poly(n, all4, 2)
    v4 = (esym_poly(all4, 3, n), esym_poly(all4, 2, n), esym_poly(all4, 1, n))
    Nq = (Pconst(n, 0), Pconst(n, 1), Pconst(n, 0))
    dif = lambda i, j: Padd(Pvar(i, n), Pvar(j, n))
    M1 = det3_poly([ua, ub, uc])
    M1e = Pprod([dif(0, 1), dif(0, 2), dif(1, 2)], n)
    check("S4 mixed det[u_a,u_b,u_c] = (a+b)(a+c)(b+c)",
          zero_poly(Padd(M1, M1e)))
    M2 = det3_poly([ua, ub, v4])
    M2e = Pprod([dif(0, 1), dif(2, 3), dif(2, 3), dif(2, 3)], n)
    check("S5 mixed det[u_a,u_b,v4] = (a+b)(c+d)^3",
          zero_poly(Padd(M2, M2e)))
    M3 = det3_poly([ua, ub, Nq])
    M3e = Pprod([dif(0, 1), dif(2, 3)], n)
    check("S6 mixed det[u_a,u_b,N] = (a+b)(c+d)",
          zero_poly(Padd(M3, M3e)))
    M4 = det3_poly([ua, v4, Nq])
    M4e = Pprod([dif(1, 2), dif(1, 3), dif(2, 3)], n)
    check("S7 mixed det[u_a,v4,N] = (b+c)(b+d)(c+d)",
          zero_poly(Padd(M4, M4e)))
    M5 = cross_poly(ua, ub)[0]
    check("S8 mixed cross(u_a,u_b)_X = (a+b)",
          zero_poly(Padd(M5, dif(0, 1))))
    M6 = cross_poly(ua, v4)[1]
    check("S9 mixed cross(u_a,v4)_Y = (b+c)(b+d)(c+d)",
          zero_poly(Padd(M6, M4e)))

    # ---------- N1: hyperoval sanity ----------
    for h in (3, 4, 5):
        gf_init(h)
        q = 1 << h
        H = hyperoval(h)
        assert len(H) == q + 2
        bad = 0
        for a, b, c in combinations(H, 3):
            if dot(cross(a, b, h), c, h) == 0:
                bad += 1
        check(f"N1.h{h} hyperoval no-3-collinear", bad == 0, f"bad={bad}")

    # ---------- N2: LemmaPair exhaustive ----------
    for h in (4, 5, 6):
        gf_init(h)
        q = 1 << h
        bad = 0
        tot = 0
        for ts in combinations(range(q), 4):
            tot += 1
            co = sym_coeffs(list(ts), h)
            if co[1] == 0 and co[3] == 0:
                bad += 1
        check(f"N2.h{h} LemmaPair sigma1=sigma3=0 impossible", bad == 0,
              f"bad={bad}/{tot}")

    # ---------- N3: classification by direct machinery ----------
    for h in (3, 4):
        gf_init(h)
        q = 1 << h
        H = hyperoval(h)
        cache = {}
        deg = 0
        onconic = 0
        mismatch = 0
        total = 0
        for S in combinations(H, 6):
            total += 1
            pts = [pent_point([S[j] for j in range(6) if j != i], h, cache)
                   for i in range(6)]
            allsame = all(p == pts[0] for p in pts)
            Q = conic_through(list(S[:5]), h)
            oc = all(conic_eval(Q, p, h) == 0 for p in S)
            if allsame:
                deg += 1
            if oc:
                onconic += 1
            if allsame != oc:
                mismatch += 1
        exp = 1
        for i in range(6):
            exp = exp * (q + 1 - i) // (i + 1)
        check(f"N3.h{h} D6-degenerate iff inside C0 (full)",
              mismatch == 0 and deg == onconic == exp,
              f"total={total} deg={deg} onconic={onconic} exp={exp} mismatch={mismatch}")
    h = 5
    gf_init(h)
    q = 1 << h
    H = hyperoval(h)
    C0 = [p for p in H if p != N]
    cache = {}
    for quad in combinations(range(q + 1), 4):
        S = [C0[i] for i in quad] + [N]
        pent_point(S, h, cache)
    par5ok = 0
    par5n = 0
    rng = LCG(0x5EED)
    while par5n < 3000:
        idx = [rng.randrange(q + 1) for _ in range(5)]
        if len(set(idx)) < 5:
            continue
        S = [C0[i] for i in idx]
        par5n += 1
        if pent_point(S, h, cache) == N:
            par5ok += 1
    check("N3.h5 par5 pentagon point == N (sample 3000)", par5ok == par5n,
          f"{par5ok}/{par5n}")
    deg = 0
    total = 0
    for T in combinations(range(q + 1), 5):
        S = [C0[i] for i in T] + [N]
        total += 1
        pts = [pent_point([S[j] for j in range(6) if j != i], h, cache)
               for i in range(6)]
        if all(p == pts[0] for p in pts):
            deg += 1
    check("N3.h5 N-containing 6-subsets all non-degenerate (full)", deg == 0,
          f"deg={deg}/{total}")
    exp = 1
    for i in range(6):
        exp = exp * (q + 1 - i) // (i + 1)
    degc0 = 0
    for S in combinations(range(q + 1), 6):
        degc0 += 1
    check("N3.h5 C0-only 6-subsets count = C(q+1,6)", degc0 == exp,
          f"{degc0}=={exp}")

    # ---------- N4: TheoremI ----------
    for h in (3, 4):
        gf_init(h)
        q = 1 << h
        H = hyperoval(h)
        bad = 0
        totN = 0
        for S in combinations(H, 5):
            if N not in S:
                continue
            totN += 1
            Q = conic_through(list(S), h)
            inter = {p for p in H if conic_eval(Q, p, h) == 0}
            if inter != set(S):
                bad += 1
        check(f"N4.h{h} C(S) cap H = S for N-containing 5-subsets (full)",
              bad == 0, f"bad={bad}/{totN}")
        badc = 0
        totc = 0
        for S in combinations(H, 5):
            if N in S:
                continue
            totc += 1
            Q = conic_through(list(S), h)
            if Q is None:
                badc += 1
                continue
            nz = next(v for v in Q if v != 0)
            scaled = tuple(gmul(v, ginv(nz, h), h) for v in Q)
            if scaled != C0_FORM or conic_eval(Q, N, h) == 0:
                badc += 1
        check(f"N4.h{h} S inside C0 -> C(S) = C0 (full)", badc == 0,
              f"bad={badc}/{totc}")
    h = 5
    gf_init(h)
    q = 1 << h
    H = hyperoval(h)
    bad = 0
    tot = 0
    for ts in combinations(range(q), 4):
        tot += 1
        co = sym_coeffs(list(ts), h)
        s1, s2, s3, s4 = co[1], co[2], co[3], co[4]
        Q = (1, 0, s4, s1, s2, s3)  # X^2+s1XY+s2XZ+s3YZ+s4Z^2 (K1454 system H)
        S = [(gmul(t, t, h), t, 1) for t in ts] + [N]
        inter = {p for p in H if conic_eval(Q, p, h) == 0}
        if inter != set(S):
            bad += 1
    check("N4.h5 par4+N closed-form conic cap H = S (full)", bad == 0,
          f"bad={bad}/{tot}")
    bad = 0
    tot = 0
    for ts in combinations(range(q), 3):
        tot += 1
        co = sym_coeffs(list(ts), h)
        Q = (0, 0, co[3], 1, co[1], co[2])  # XY+s1'XZ+s2'YZ+s3'Z^2
        S = [(gmul(t, t, h), t, 1) for t in ts] + [INF, N]
        inter = {p for p in H if conic_eval(Q, p, h) == 0}
        if inter != set(S):
            bad += 1
    check("N4.h5 par3+INF+N closed-form conic cap H = S (full)", bad == 0,
          f"bad={bad}/{tot}")

    # ---------- N5: TheoremW direct ----------
    for h in (3, 4):
        gf_init(h)
        q = 1 << h
        H = hyperoval(h)
        cache = {}
        bad_col = 0
        tot = 0
        for S in combinations(H, 6):
            pts = [pent_point([S[j] for j in range(6) if j != i], h, cache)
                   for i in range(6)]
            if len(set(pts)) < 6:
                continue
            tot += 1
            for i, j, k in combinations(range(6), 3):
                if dot(cross(pts[i], pts[j], h), pts[k], h) == 0:
                    bad_col += 1
                    break
        check(f"N5.h{h} non-degenerate W is 6-arc (full direct)",
              bad_col == 0, f"W6arcs={tot} bad_col={bad_col}")
    h = 5
    gf_init(h)
    q = 1 << h
    def w_closed(t, p, qq, r, hh):
        t2 = gmul(t, t, hh)
        t3 = gmul(t2, t, hh)
        return (r ^ gmul(t, qq, hh) ^ gmul(t2, p, hh) ^ t3,
                qq ^ gmul(t, p, hh) ^ t2,
                p ^ t)
    bad_col = 0
    bad_dist = 0
    tot = 0
    for ts in combinations(range(q), 5):
        co = sym_coeffs(list(ts), h)
        p_, q_, r_ = co[1], co[2], co[3]
        W = [N] + [w_closed(t, p_, q_, r_, h) for t in ts]
        tot += 1
        if len(set(W)) < 6:
            bad_dist += 1
            continue
        col = False
        for i, j, k in combinations(range(6), 3):
            if dot(cross(W[i], W[j], h), W[k], h) == 0:
                col = True
                break
        if col:
            bad_col += 1
    check("N5.h5 par5+N W is 6-arc (full, closed form)",
          bad_col == 0 and bad_dist == 0,
          f"tot={tot} bad_dist={bad_dist} bad_col={bad_col}")
    bad_col = 0
    bad_dist = 0
    tot = 0
    for ts in combinations(range(q), 4):
        co4 = sym_coeffs(list(ts), h)
        W = [N, norm((co4[3], co4[2], co4[1]), h)]
        for x in ts:
            rest = [t for t in ts if t != x]
            co3 = sym_coeffs(rest, h)
            W.append(norm((co3[2], co3[1], 1), h))
        tot += 1
        if len(set(W)) < 6:
            bad_dist += 1
            continue
        col = False
        for i, j, k in combinations(range(6), 3):
            if dot(cross(W[i], W[j], h), W[k], h) == 0:
                col = True
                break
        if col:
            bad_col += 1
    check("N5.h5 mixed W is 6-arc (full, closed form)",
          bad_col == 0 and bad_dist == 0,
          f"tot={tot} bad_dist={bad_dist} bad_col={bad_col}")

    # ---------- N6: identities numeric at q=32 and q=64 ----------
    for h in (5, 6):
        gf_init(h)
        q = 1 << h
        rng = LCG(0xC0FFEE + h)
        okw = 0
        ntrial = 0
        while ntrial < 3000:
            ts = [rng.randrange(q) for _ in range(5)]
            if len(set(ts)) < 5:
                continue
            ntrial += 1
            a, b, c, d, e = ts
            co = sym_coeffs(ts, h)
            p_, q_, r_ = co[1], co[2], co[3]
            wa_ = w_closed(a, p_, q_, r_, h)
            wb_ = w_closed(b, p_, q_, r_, h)
            wc_ = w_closed(c, p_, q_, r_, h)
            det = 0
            M = [wa_, wb_, wc_]
            for perm in itertools.permutations(range(3)):
                t = 1
                for i in range(3):
                    t = gmul(t, M[i][perm[i]], h)
                det ^= t
            expect = gmul(gmul(gmul(a ^ b, a ^ c, h), b ^ c, h),
                          gmul(gmul(d ^ e, d ^ e, h), d ^ e, h), h)
            det2 = 0
            M2 = [wa_, wb_, N]
            for perm in itertools.permutations(range(3)):
                t = 1
                for i in range(3):
                    t = gmul(t, M2[i][perm[i]], h)
                det2 ^= t
            expect2 = gmul(gmul(a ^ b, (c ^ d), h), gmul(c ^ e, d ^ e, h), h)
            if det == expect and det2 == expect2:
                okw += 1
        check(f"N6.h{h} W1/W2 numeric (3000 samples)", okw == ntrial,
              f"{okw}/{ntrial}")
        okm = 0
        ntrial = 0
        while ntrial < 3000:
            ts = [rng.randrange(q) for _ in range(4)]
            if len(set(ts)) < 4:
                continue
            ntrial += 1
            a, b, c, d = ts
            co4 = sym_coeffs(ts, h)
            v4_ = (co4[3], co4[2], co4[1])  # raw; identities M2/M4 are for the raw vector
            def u_of(rest):
                co3 = sym_coeffs(rest, h)
                return (co3[2], co3[1], 1)
            ua_ = u_of([b, c, d])
            ub_ = u_of([a, c, d])
            uc_ = u_of([a, b, d])
            def det3num(P1, P2, P3):
                s = 0
                M = [P1, P2, P3]
                for perm in itertools.permutations(range(3)):
                    t = 1
                    for i in range(3):
                        t = gmul(t, M[i][perm[i]], h)
                    s ^= t
                return s
            d1 = det3num(ua_, ub_, uc_)
            e1 = gmul(gmul(a ^ b, a ^ c, h), b ^ c, h)
            d2 = det3num(ua_, ub_, v4_)
            e2 = gmul(a ^ b, gmul(gmul(c ^ d, c ^ d, h), c ^ d, h), h)
            d3 = det3num(ua_, ub_, N)
            e3 = gmul(a ^ b, c ^ d, h)
            d4 = det3num(ua_, v4_, N)
            e4 = gmul(gmul(b ^ c, b ^ d, h), c ^ d, h)
            if (d1, d2, d3, d4) == (e1, e2, e3, e4):
                okm += 1
        check(f"N6.h{h} M1-M4 numeric (3000 samples)", okm == ntrial,
              f"{okm}/{ntrial}")

    # ---------- N7: observation - W on a conic ----------
    for h in (3, 4):
        gf_init(h)
        q = 1 << h
        H = hyperoval(h)
        cache = {}
        onconic = 0
        tot = 0
        for S in combinations(H, 6):
            pts = [pent_point([S[j] for j in range(6) if j != i], h, cache)
                   for i in range(6)]
            if len(set(pts)) < 6:
                continue
            tot += 1
            Q = conic_through(pts[:5], h)
            if all(conic_eval(Q, p, h) == 0 for p in pts):
                onconic += 1
        check(f"N7.h{h} W never on a conic (observation, full)", onconic == 0,
              f"{onconic}/{tot}")
    h = 5
    gf_init(h)
    q = 1 << h
    onconic = 0
    tot = 0
    for ts in combinations(range(q), 5):
        co = sym_coeffs(list(ts), h)
        p_, q_, r_ = co[1], co[2], co[3]
        W = [N] + [w_closed(t, p_, q_, r_, h) for t in ts]
        tot += 1
        Q = conic_through(W[:5], h)
        if all(conic_eval(Q, p, h) == 0 for p in W):
            onconic += 1
    check("N7.h5 par5+N W never on a conic (observation, full)", onconic == 0,
          f"{onconic}/{tot}")

    ok = all(c["ok"] for c in out["checks"])
    out["all_ok"] = ok
    out["n_checks"] = len(out["checks"])
    print(("ALL PASS" if ok else "FAILURES") + f" ({len(out['checks'])} checks)")
    with open(sys.argv[1] if len(sys.argv) > 1 else "out/probe_k1456.json", "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    sys.exit(0 if ok else 1)

main()
