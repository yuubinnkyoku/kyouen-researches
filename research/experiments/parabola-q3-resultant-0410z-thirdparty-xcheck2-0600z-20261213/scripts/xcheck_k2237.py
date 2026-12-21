#!/usr/bin/env python3
"""Third-party xcheck of K2237 (q=3 b-resultant elimination) - 0600z long lane.

Independent implementation written from the published K2237 item text and the
K2227 exact-accounting lemma (tri[s] = ext[-s] + [s = su]) only. No code from
the 0410z kit (parabola-q3-resultant-0410z-20261213) is used.

Checks:
  S1: E1_6 = 6*(tri[0] - (B0-a) - e0) equals the published quadratic form
      p2*b^2 + p1*b + p0   (symbolic, coefficient-wise in (a,b,k,B0,B2,e0,e1))
  S2: E2m = -2*(tri[1] - (B2-c2) - e1) equals the published monic cubic
      b^3 + q2*b^2 + q1*b + q0   (symbolic)
  S3: reduction identity  p2^2*E2m - (L*b+M) == E1_6*(p2*b + p2*q2 - p1)
      (symbolic)  with L,M as published
  S4: R_A == p2^2 * R_B  where R_A = p0*L^2 - p1*L*M + p2*M^2 and
      R_B = det(Sylvester_5(E1_6, E2m))   (symbolic, coefficient-wise)
  N1: moment candidate scan (independent reconstruction: congruence
      D | N + 2A*S^2, parity Q == S mod 2, Q in [Qmin,Qmax]) reproduces the
      published candidate lists for 9 anchors + k=115965452
  N2: per board, integer roots of R_B in [0,k] via modular scan + exact lift;
      b solved exactly from E1_6; full necessary-condition chain
      (capacity, first/second moment mod 3, direct combinatorial accounting);
      verdicts compared with published
  N3: brute cross-check: full (a,b) enumeration for k<=56; O(k) a-scan with
      exact quadratic solve for all anchors incl. k=2837612 (independent of
      the resultant path)
  N4: k=115965452: R_A integer roots in [0,k] == {(k-2)/3} (spurious p2=0
      point) and degenerate case has no integer b.

Pure Python 3 stdlib only.
"""
import sys, json, time

# ---------------------------------------------------------------- poly arithmetic
# multivariate polynomials over Q: dict monomial(tuple of exps) -> int/Fraction
from fractions import Fraction

def p_add(p, q):
    r = dict(p)
    for m, c in q.items():
        s = r.get(m, 0) + c
        if s: r[m] = s
        else: r.pop(m, None)
    return r

def p_sub(p, q):
    return p_add(p, {m: -c for m, c in q.items()})

def p_mul(p, q):
    r = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = tuple(x + y for x, y in zip(m1, m2))
            s = r.get(m, 0) + c1 * c2
            if s: r[m] = s
            else: r.pop(m, None)
    return r

def p_scale(p, c):
    if c == 0: return {}
    return {m: c * v for m, v in p.items()}

def p_pow(p, n):
    r = {(0,) * len(next(iter(p))) : 1} if p else {}
    for _ in range(n):
        r = p_mul(r, p)
    return r

def var(i, n=7):
    e = [0] * n; e[i] = 1
    return {tuple(e): 1}

def num(v, n=7):
    return {tuple([0] * n): v}

NV = 7  # vars: 0=a, 1=b, 2=k, 3=B0, 4=B2, 5=e0, 6=e1
A, B, K, B0, B2, E0, E1 = (var(i) for i in range(7))

# ---------------------------------------------------------------- symbolic model
def comb6(x):  # 6*C(x,3) = x(x-1)(x-2)
    return p_mul(p_sub(x, num(1)), p_sub(p_mul(x, x), p_mul(num(2), x)))

def tri0_6():  # 6*tri[0] = 6*(C(a,3)+C(b,3)+C(c2,3)+a*b*c2), c2=k-a-b
    c2 = p_sub(K, p_add(A, B))
    t = comb6(A)
    t = p_add(t, comb6(B))
    t = p_add(t, comb6(c2))
    t = p_add(t, p_scale(p_mul(p_mul(A, B), c2), 6))
    return t

def tri1():  # tri[1] = C(a,2)*b + a*C(c2,2) + C(b,2)*c2
    c2 = p_sub(K, p_add(A, B))
    def C2(x):  # C(x,2) = x(x-1)/2  (keep Fractions)
        return p_scale(p_mul(x, p_sub(x, num(1))), Fraction(1, 2))
    t = p_mul(C2(A), B)
    t = p_add(t, p_mul(A, C2(c2)))
    t = p_add(t, p_mul(C2(B), c2))
    return t

def E1_6_sym():  # 6*(tri[0] - (B0 - a) - e0)
    return p_sub(p_sub(p_sub(tri0_6(), p_scale(B0, 6)), p_scale(A, -6)), p_scale(E0, 6))

def E2m_sym():  # -2*(tri[1] - (B2 - c2) - e1)
    c2 = p_sub(K, p_add(A, B))
    e2 = p_sub(p_sub(tri1(), p_sub(B2, c2)), E1)
    return p_scale(e2, -2)

def pub_E1_6():  # published form: p2*b^2 + p1*b + p0
    # p2 = 3(k-3a-2)
    p2 = p_scale(p_sub(p_sub(K, p_scale(A, 3)), num(2)), 3)
    # p1 = -9a^2 + (12k-6)a + (-3k^2+6k)
    p1 = p_add(p_add(p_scale(p_mul(A, A), -9), p_mul(p_sub(p_mul(num(12), K), num(6)), A)),
               p_add(p_scale(p_mul(K, K), -3), p_scale(K, 6)))
    # p0 = (3k-6)a^2 + (-3k^2+6k+6)a + (k^3-3k^2+2k-6B0-6e0)
    p0_a2 = p_sub(p_scale(K, 3), num(6))
    p0_a1 = p_add(p_add(p_scale(p_mul(K, K), -3), p_scale(K, 6)), num(6))
    p0_c = p_sub(p_sub(p_add(p_sub(p_pow(K, 3), p_scale(p_mul(K, K), 3)), p_scale(K, 2)),
                       p_scale(B0, 6)), p_scale(E0, 6))
    p0 = p_add(p_mul(p0_a2, p_mul(A, A)), p_add(p_mul(p0_a1, A), p0_c))
    return p2, p1, p0

def pub_E2m():
    # b^3 + q2*b^2 + q1*b + q0, q2=-(k+1), q1=-3a^2+(2k-1)a+(k+2),
    # q0=-a^3+(2k-1)a^2+(-k^2+k+2)a+(2B2-2k+2e1)
    q2 = p_scale(p_add(K, num(1)), -1)
    q1 = p_add(p_add(p_scale(p_mul(A, A), -3), p_mul(p_sub(p_scale(K, 2), num(1)), A)),
               p_add(K, num(2)))
    q0 = p_add(p_scale(p_mul(p_mul(A, A), A), -1),
           p_add(p_mul(p_sub(p_scale(K, 2), num(1)), p_mul(A, A)),
           p_add(p_mul(p_add(p_add(p_scale(p_mul(K, K), -1), K), num(2)), A),
                 p_add(p_sub(p_scale(B2, 2), p_scale(K, 2)), p_scale(E1, 2)))))
    return q2, q1, q0

def sym_checks():
    res = {}
    t0 = time.time()
    e1_6 = E1_6_sym()
    p2, p1, p0 = pub_E1_6()
    pub_e1_6 = p_add(p_add(p_mul(p2, p_pow(B, 2)), p_mul(p1, B)), p0)
    res["S1_E1_6_form"] = (e1_6 == pub_e1_6)
    res["S1_nterms"] = len(e1_6)

    e2m = E2m_sym()
    q2, q1, q0 = pub_E2m()
    pub_e2m = p_add(p_pow(B, 3), p_add(p_mul(q2, p_pow(B, 2)), p_add(p_mul(q1, B), q0)))
    res["S2_E2m_form"] = (e2m == pub_e2m)
    res["S2_nterms"] = len(e2m)

    # S3: p2^2*E2m - (L*b+M) == E1_6*(p2*b + p2*q2 - p1)
    L = p_add(p_sub(p_add(p_pow(p1, 2), p_scale(p_mul(p0, p2), -1)),
                    p_mul(q2, p_mul(p1, p2))), p_mul(q1, p_pow(p2, 2)))
    M = p_add(p_sub(p_mul(p1, p0), p_mul(q2, p_mul(p0, p2))), p_mul(q0, p_pow(p2, 2)))
    lhs = p_sub(p_mul(p_pow(p2, 2), e2m), p_add(p_mul(L, B), M))
    # rhs = E1_6 * (p2*b + p2*q2 - p1)
    rhs = p_mul(pub_e1_6, p_add(p_add(p_mul(p2, B), p_mul(p2, q2)), p_scale(p1, -1)))
    res["S3_reduction_identity"] = (lhs == rhs)

    # S4: R_A == p2^2 * R_B   (R_B = det Sylvester_5 in b)
    def det(mat):
        n = len(mat)
        if n == 1: return mat[0][0]
        acc = {}
        for j in range(n):
            minor = [row[:j] + row[j+1:] for row in mat[1:]]
            d = det(minor)
            term = p_mul(mat[0][j], d)
            acc = p_add(acc, term) if j % 2 == 0 else p_sub(acc, term)
        return acc
    f2, f1, f0 = p2, p1, p0
    g3, g2, g1, g0 = num(1), q2, q1, q0
    Z = {}
    syl = [[f2, f1, f0, Z, Z],
           [Z, f2, f1, f0, Z],
           [Z, Z, f2, f1, f0],
           [g3, g2, g1, g0, Z],
           [Z, g3, g2, g1, g0]]
    R_B = det(syl)
    R_A = p_add(p_sub(p_mul(p0, p_pow(L, 2)), p_mul(p1, p_mul(L, M))), p_mul(p2, p_pow(M, 2)))
    res["S4_RA_eq_p2sq_RB"] = (R_A == p_mul(p_pow(p2, 2), R_B))
    res["S4_RB_nterms"] = len(R_B)
    res["S4_RA_nterms"] = len(R_A)
    res["sym_seconds"] = round(time.time() - t0, 1)
    return res

# ---------------------------------------------------------------- numeric model
def n_b(k):
    Ck3 = k * (k - 1) * (k - 2) // 6
    return (Ck3 + k - 1) // 2

def board_counts(n):
    # #{t in [-n,n] : t mod 3 == r}
    B = []
    for r in range(3):
        c = 0
        lo = -n
        # smallest t >= -n with t ≡ r mod 3
        t = lo + ((r - lo) % 3)
        if t <= n:
            c = (n - t) // 3 + 1
        B.append(c)
    return B

def qmin_qmax(n, k):
    qmin, rem = 0, k
    if rem > 0: qmin += 0; rem -= 1
    i = 1
    while rem > 0:
        take = min(2, rem); qmin += take * i * i; rem -= take; i += 1
    qmax, rem = 0, k
    i = n
    while rem > 0:
        take = min(2, rem); qmax += take * i * i; rem -= take; i -= 1
    return qmin, qmax

def moment_params(k, n):
    D = k * k - 5 * k + 8
    num_ = k * k * (k - 3) * (k - 3)
    assert num_ % 4 == 0, "k^2(k-3)^2 not divisible by 4"
    A_ = num_ // 4 - (k - 2)
    N_ = 2 * n * (n + 1) * (2 * n + 1) // 3
    Smax = (6 * n) // (k * (k - 3))
    return D, A_, N_, Smax

def moment_candidates_scan(k, n):
    D, A_, N_, Smax = moment_params(k, n)
    qmin, qmax = qmin_qmax(n, k)
    out = []
    for S in range(-Smax, Smax + 1):
        v = N_ + 2 * A_ * S * S
        if v % D: continue
        Q = v // D
        if (Q - S) % 2: continue
        if not (qmin <= Q <= qmax): continue
        out.append((S, Q))
    return out, (D, A_, N_, Smax, qmin, qmax)

def moment_candidates_filtered(k, n, factors):
    """Filtered scan for huge Smax: step by the best small factor's solution set."""
    D, A_, N_, Smax = moment_params(k, n)
    qmin, qmax = qmin_qmax(n, k)
    # solution residue sets per SMALL factor only (huge factors are checked
    # exactly at the end via v % D == 0)
    small = [f for f in factors if f <= 10**6]
    sets = {}
    for f in small:
        Nf, Af = N_ % f, (2 * A_) % f
        ok = set()
        for r in range(f):
            if (Nf + Af * (r * r % f)) % f == 0: ok.add(r)
        sets[f] = ok
    # choose stepping factor: smallest non-full, non-empty set
    step_f = None
    for f in sorted(small):
        s = sets[f]
        if 0 < len(s) < f:
            step_f = f; break
    assert step_f is not None, "no usable filter factor"
    out = []
    for r in sorted(sets[step_f]):
        # first S >= -Smax with S % step_f == r
        start = -Smax + ((r - (-Smax)) % step_f)
        for S in range(start, Smax + 1, step_f):
            ok = True
            for f in small:
                if f == step_f: continue
                if S % f not in sets[f]: ok = False; break
            if not ok: continue
            v = N_ + 2 * A_ * S * S
            if v % D: continue
            Q = v // D
            if (Q - S) % 2: continue
            if not (qmin <= Q <= qmax): continue
            out.append((S, Q))
    return out, (D, A_, N_, Smax, qmin, qmax), sets

def su_of(S, k):
    return (S * k * (k - 3) // 2) % 3

# ------------------------------------------------------------ numeric R_B / R_A
def poly_mul(x, y):
    r = [0] * (len(x) + len(y) - 1)
    for i, a in enumerate(x):
        if a:
            for j, b in enumerate(y):
                r[i + j] += a * b
    return r

def poly_add(x, y):
    n = max(len(x), len(y))
    r = [0] * n
    for i in range(n):
        r[i] = (x[i] if i < len(x) else 0) + (y[i] if i < len(y) else 0)
    return r

def poly_sub(x, y):
    n = max(len(x), len(y))
    r = [0] * n
    for i in range(n):
        r[i] = (x[i] if i < len(x) else 0) - (y[i] if i < len(y) else 0)
    return r

def poly_scale(x, c):
    return [c * v for v in x]

def poly_trim(x):
    while x and x[-1] == 0: x.pop()
    return x

def poly_pow(x, n):
    r = [1]
    for _ in range(n): r = poly_mul(r, x)
    return r

def board_polys(k, B0v, B2v, e0v, e1v):
    # coefficients in a, ascending
    p2 = [3 * k - 6, -9]
    p1 = [-3 * k * k + 6 * k, 12 * k - 6, -9]
    p0 = [k**3 - 3 * k * k + 2 * k - 6 * B0v - 6 * e0v, -3 * k * k + 6 * k + 6, 3 * k - 6]
    q2 = [-(k + 1)]
    q1 = [k + 2, 2 * k - 1, -3]
    q0 = [2 * B2v - 2 * k + 2 * e1v, -k * k + k + 2, 2 * k - 1, -1]
    return p2, p1, p0, q2, q1, q0

def det_num(mat):
    n = len(mat)
    if n == 1: return mat[0][0]
    acc = [0]
    for j in range(n):
        minor = [row[:j] + row[j + 1:] for row in mat[1:]]
        d = det_num(minor)
        term = poly_mul(mat[0][j], d)
        acc = poly_add(acc, term) if j % 2 == 0 else poly_sub(acc, term)
    return acc

def RB_RA(k, B0v, B2v, e0v, e1v):
    p2, p1, p0, q2, q1, q0 = board_polys(k, B0v, B2v, e0v, e1v)
    Z = []
    syl = [[p2, p1, p0, Z, Z],
           [Z, p2, p1, p0, Z],
           [Z, Z, p2, p1, p0],
           [[1], q2, q1, q0, Z],
           [Z, [1], q2, q1, q0]]
    RB = poly_trim(det_num(syl))
    L = poly_add(poly_sub(poly_add(poly_pow(p1, 2), poly_scale(poly_mul(p0, p2), -1)),
                          poly_mul(q2, poly_mul(p1, p2))), poly_mul(q1, poly_pow(p2, 2)))
    M = poly_add(poly_sub(poly_mul(p1, p0), poly_mul(q2, poly_mul(p0, p2))), poly_mul(q0, poly_pow(p2, 2)))
    RA = poly_add(poly_sub(poly_mul(p0, poly_pow(L, 2)), poly_mul(p1, poly_mul(L, M))), poly_mul(p2, poly_pow(M, 2)))
    RA = poly_trim(RA)
    return RB, RA, (p2, p1, p0, q2, q1, q0)

def int_roots_modscan(P, k, primes):
    """All integer roots in [0,k] of polynomial P (ascending coeffs) via mod-p scans."""
    roots = []
    for p in primes:
        c = [x % p for x in P]
        while c and c[-1] == 0: c.pop()
        if not c:
            return None  # identically 0 mod p; cannot use this prime
        rset = []
        for a in range(p):
            v = 0
            for co in reversed(c):
                v = (v * a + co) % p
            if v == 0: rset.append(a)
        cand = set()
        for r in rset:
            a = r
            while a <= k:
                cand.add(a); a += p
        # exact check
        ex = []
        for a in sorted(cand):
            v = 0
            for co in reversed(P):
                v = v * a + co
            if v == 0: ex.append(a)
        roots.append((p, sorted(ex)))
    return roots

def tri_counts(a, b, c2):
    from math import comb
    tri0 = comb(a, 3) + comb(b, 3) + comb(c2, 3) + a * b * c2
    tri1 = comb(a, 2) * b + a * comb(c2, 2) + comb(b, 2) * c2
    tri2 = comb(a, 2) * c2 + a * comb(b, 2) + comb(c2, 2) * b
    return tri0, tri1, tri2

def feasible(a, b, k, B, S, Q, su):
    c2 = k - a - b
    if a < 0 or b < 0 or c2 < 0: return False
    if a > B[0] or b > B[1] or c2 > B[2]: return False
    if (b + 2 * c2 - S) % 3: return False
    if (b + c2 - Q) % 3: return False
    t0, t1, t2 = tri_counts(a, b, c2)
    ext = [B[0] - a, B[1] - b, B[2] - c2]
    if t0 != ext[0] + (1 if su == 0 else 0): return False
    if t1 != ext[2] + (1 if su == 1 else 0): return False
    if t2 != ext[1] + (1 if su == 2 else 0): return False
    return True

def solve_b_for_a(a, polys):
    """All integer b with E1_6(a,b)=0 (exact)."""
    p2, p1, p0, q2, q1, q0 = polys
    def ev(pl, x):
        v = 0
        for co in reversed(pl): v = v * x + co
        return v
    P2, P1, P0 = ev(p2, a), ev(p1, a), ev(p0, a)
    out = []
    if P2 == 0:
        if P1 == 0:
            return None  # E1_6(a,.) identically zero: every b (caller handles)
        # linear: P1*b + P0 = 0  ->  b = -P0/P1
        if P0 % P1 == 0:
            out.append((-P0) // P1)
        return out
    disc = P1 * P1 - 4 * P2 * P0
    if disc < 0: return []
    r = math_isqrt(disc)
    if r * r != disc: return []
    for num_ in (-P1 - r, -P1 + r):
        den = 2 * P2
        if num_ % den == 0:
            out.append(num_ // den)
    return sorted(set(out))

def math_isqrt(x):
    import math
    return math.isqrt(x)

def E2m_eval(a, b, polys):
    """E2m(a,b) = b^3 + q2*b^2 + q1(a)*b + q0(a)."""
    p2, p1, p0, q2, q1, q0 = polys
    q2v = q2[0]
    def ev(pl, x):
        v = 0
        for co in reversed(pl): v = v * x + co
        return v
    return b**3 + q2v * b * b + ev(q1, a) * b + ev(q0, a)

# ---------------------------------------------------------------- pipeline
def run_board(k, cand_list, expected, mode, log):
    n = n_b(k)
    B = board_counts(n)
    results = {"k": k, "n": n, "B": B}
    log.append(f"# board k={k} n={n} B={B}")
    assert expected["n"] == n, f"k={k}: n mismatch {n} vs {expected['n']}"
    assert expected["B"] == B, f"k={k}: B mismatch {B} vs {expected['B']}"
    cands = cand_list
    got_cands = sorted(cands)
    exp_cands = sorted(expected["cands"])
    results["cands_match"] = got_cands == exp_cands
    log.append(f"# moment S-candidates: {got_cands}  match={results['cands_match']}")
    total_feas = 0
    per_S = []
    for (S, Q) in cands:
        su = su_of(S, k)
        e0v = 1 if su == 0 else 0
        e1v = 1 if su == 1 else 0
        RB, RA, polys = RB_RA(k, B[0], B[2], e0v, e1v)
        # numeric identity assert R_A == p2^2 * R_B
        p2 = polys[0]
        assert poly_trim(poly_sub(RA, poly_mul(poly_pow(p2, 2), RB))) == [], \
               f"k={k} S={S}: R_A != p2^2*R_B"
        feas = []
        if mode == "roots":
            primes = expected.get("primes", [1000003, 1000033])
            scans = int_roots_modscan(RB, k, primes)
            allroots = []
            for (p, ex) in scans:
                allroots.extend(ex)
            allroots = sorted(set(allroots))
            log.append(f"  -- S={S} Q%3={Q%3} su={su}  RB roots in [0,k] = {allroots}")
            for a in allroots:
                bs = solve_b_for_a(a, polys)
                if bs is None:
                    bs = []
                for b in bs:
                    if E2m_eval(a, b, polys) == 0 and feasible(a, b, k, B, S, Q, su):
                        feas.append((a, b, k - a - b))
        elif mode == "kscan":
            # independent O(k) a-scan: solve E1_6(a,b)=0 exactly for every a
            p2, p1, p0, q2, q1, q0 = polys
            q2v = q2[0]
            for a in range(0, k + 1):
                bs = solve_b_for_a(a, polys)
                if bs is None:
                    continue
                for b in bs:
                    if not (0 <= b <= k): continue
                    if E2m_eval(a, b, polys) == 0 and feasible(a, b, k, B, S, Q, su):
                        feas.append((a, b, k - a - b))
        elif mode == "brute":
            for a in range(0, min(k, B[0]) + 1):
                for b in range(0, min(k - a, B[1]) + 1):
                    if feasible(a, b, k, B, S, Q, su):
                        feas.append((a, b, k - a - b))
        total_feas += len(feas)
        per_S.append((S, Q, su, len(feas), feas[:3]))
        log.append(f"     feasible distributions: {len(feas)} e.g. {feas[:2]}")
    results["total_feasible"] = total_feas
    results["per_S"] = per_S
    exp_feas = expected["feas"]
    ok = (total_feas == exp_feas)
    results["feas_match"] = ok
    verdict = "SURVIVES" if total_feas > 0 else "KILLED"
    results["verdict"] = verdict
    results["verdict_match"] = (verdict == expected["verdict"])
    log.append(f"RESULT: k={k}: {verdict} (feasible={total_feas}, expected {exp_feas} {expected['verdict']}) match={ok and results['verdict_match']}")
    return results

def main():
    t0 = time.time()
    out = {}
    log = []
    print("== symbolic identity checks (parametric, coefficient-wise) ==", flush=True)
    sym = sym_checks()
    print(json.dumps(sym, indent=1), flush=True)
    out["symbolic"] = sym
    log.append("# symbolic: " + json.dumps(sym))

    anchors = [
        dict(k=4, n=3, B=[3, 2, 2],
             cands=[(-3, 23), (-2, 18), (-1, 15), (0, 14), (1, 15), (2, 18), (3, 23)],
             feas=7, verdict="SURVIVES", modes=["brute", "kscan", "roots"]),
        dict(k=12, n=115, B=[77, 77, 77], cands=[(0, 22330)], feas=0, verdict="KILLED",
             modes=["brute", "kscan", "roots"]),
        dict(k=16, n=287, B=[191, 192, 192], cands=[(0, 172200)], feas=1, verdict="SURVIVES",
             modes=["brute", "kscan", "roots"]),
        dict(k=19, n=493, B=[329, 329, 329], cands=[(-3, 586373), (3, 586373)], feas=2,
             verdict="SURVIVES", modes=["brute", "kscan", "roots"]),
        dict(k=28, n=1651, B=[1101, 1101, 1101], cands=[(-1, 9211801), (1, 9211801)], feas=0,
             verdict="KILLED", modes=["brute", "kscan", "roots"]),
        dict(k=56, n=13887, B=[9259, 9258, 9258], cands=[(-16, 1247311816), (16, 1247311816)],
             feas=0, verdict="KILLED", modes=["brute", "kscan", "roots"]),
        dict(k=22576, n=958742622687, B=[639161748459, 639161748458, 639161748458],
             cands=[(-10694, 2305934877611682169995410286), (10694, 2305934877611682169995410286)],
             feas=0, verdict="KILLED", modes=["kscan", "roots"]),
        dict(k=25884, n=1444982522483, B=[963321681655, 963321681656, 963321681656],
             cands=[(-10910, 6005478718063578222361487214), (10910, 6005478718063578222361487214)],
             feas=0, verdict="KILLED", modes=["kscan", "roots"]),
        dict(k=2837612, n=1904045538129526515,
             B=[1269363692086351011, 1269363692086351010, 1269363692086351010],
             cands=[(-259722, 1143050638765222780971131227092775580747254),
                    (259722, 1143050638765222780971131227092775580747254)],
             feas=0, verdict="KILLED", modes=["roots"]),
    ]
    print("== anchor moment-candidate scans (independent full scan) ==", flush=True)
    for a_ in anchors:
        cands, params = moment_candidates_scan(a_["k"], a_["n"])
        got = sorted(cands)
        exp = sorted(a_["cands"])
        a_["cands_match_scan"] = (got == exp)
        print(f"k={a_['k']}: scan cands match = {a_['cands_match_scan']} ({len(got)} cands)", flush=True)
        if not a_["cands_match_scan"]:
            print("  got:", got, "\n  exp:", exp, flush=True)
        # su check
        a_["scan_cands"] = got

    print("== per-board pipelines ==", flush=True)
    board_results = []
    for a_ in anchors:
        for mode in a_["modes"]:
            r = run_board(a_["k"], a_["scan_cands"], a_, mode, log)
            r["mode"] = mode
            board_results.append(r)
            print(f"k={a_['k']} mode={mode}: feas={r['total_feasible']} verdict={r['verdict']} "
                  f"cands_match={r['cands_match']} feas_match={r['feas_match']}", flush=True)
    out["anchors"] = board_results

    print("== big board k=115965452 ==", flush=True)
    k = 115965452
    n = n_b(k)
    exp_n = 129958478442598773954675
    B = board_counts(n)
    exp_B = [86638985628399182636451, 86638985628399182636450, 86638985628399182636450]
    print(f"n={n} (exp match {n == exp_n})  B match {B == exp_B}", flush=True)
    assert n == exp_n and B == exp_B
    # factor D and verify
    D = k * k - 5 * k + 8
    fac = [4, 11, 7001, 43656053933]
    prod = 1
    for f in fac: prod *= f
    print(f"D={D} factorization check: {prod == D}", flush=True)
    assert prod == D
    # primality of the large factor (deterministic MR for < 3.3e14)
    def is_prime(m):
        if m < 2: return False
        for sp in [2, 3, 5, 7, 11, 13, 17]:
            if m % sp == 0: return m == sp
        d = m - 1; r = 0
        while d % 2 == 0: d //= 2; r += 1
        for a_ in [2, 3, 5, 7, 11, 13, 17]:
            x = pow(a_, d, m)
            if x in (m - 1, 1): continue
            for _ in range(r - 1):
                x = x * x % m
                if x == m - 1: break
            else:
                return False
        return True
    print(f"p3=43656053933 prime: {is_prime(43656053933)}", flush=True)
    assert is_prime(43656053933)
    t1 = time.time()
    cands, params, sets = moment_candidates_filtered(k, n, [11, 7001, 43656053933])
    print(f"filtered moment scan: {time.time()-t1:.1f}s -> {cands}", flush=True)
    exp_cands = sorted([(-10614118, 217618272811422009401577228183261292196169365559805574),
                        (10614118, 217618272811422009401577228183261292196169365559805574)])
    big_match = sorted(cands) == exp_cands
    print(f"big board moment cands match: {big_match}", flush=True)
    out["big_cands_match"] = big_match
    log.append(f"# big board k={k}: filtered scan sets={ {f: sorted(s) for f, s in sets.items()} }")
    log.append(f"# big board moment candidates: {cands} match={big_match}")

    big = run_board(k, cands, dict(k=k, n=exp_n, B=exp_B, cands=exp_cands, feas=0,
                                   verdict="KILLED"), "roots", log)
    out["big"] = big
    print(f"big board: feas={big['total_feasible']} verdict={big['verdict']} "
          f"match={big['feas_match'] and big['verdict_match']}", flush=True)

    # N4: R_A roots of the big board == {(k-2)/3} spurious
    print("== N4: R_A integer roots of big board ==", flush=True)
    kmod = k % 3
    a0 = (k - 2) // 3 if kmod == 2 else None
    print(f"k mod 3 = {kmod}, a0=(k-2)/3 = {a0}", flush=True)
    ra_roots_all = []
    for (S, Q) in cands:
        su = su_of(S, k)
        e0v = 1 if su == 0 else 0
        e1v = 1 if su == 1 else 0
        RB, RA, polys = RB_RA(k, B[0], B[2], e0v, e1v)
        scans = int_roots_modscan(RA, k, [1000003, 1000033])
        roots = sorted(set(x for _, ex in scans for x in ex))
        ra_roots_all.append((S, roots))
        print(f"S={S}: R_A roots in [0,k] = {roots}", flush=True)
        # degenerate check at a0
        if a0 is not None:
            bs = solve_b_for_a(a0, polys)
            ok_deg = []
            if bs is not None:
                for b in bs:
                    if E2m_eval(a0, b, polys) == 0:
                        ok_deg.append(b)
            print(f"  degenerate p2=0 point a0={a0}: integer b with E1=0: {bs}; passing E2: {ok_deg}", flush=True)
            out[f"degenerate_S{S}"] = dict(bs=bs, ok=ok_deg)
    out["RA_roots"] = ra_roots_all
    exp_ra = [[38655150], [38655150]]
    out["RA_roots_match"] = ([r for _, r in ra_roots_all] == exp_ra)
    print(f"R_A roots match published [[38655150],[38655150]]: {out['RA_roots_match']}", flush=True)

    # summary
    all_ok = (sym["S1_E1_6_form"] and sym["S2_E2m_form"] and sym["S3_reduction_identity"]
              and sym["S4_RA_eq_p2sq_RB"])
    for a_ in anchors:
        all_ok = all_ok and a_["cands_match_scan"]
    for r in board_results:
        all_ok = all_ok and r["cands_match"] and r["feas_match"] and r["verdict_match"]
    all_ok = all_ok and big_match and big["feas_match"] and big["verdict_match"]
    all_ok = all_ok and out["RA_roots_match"]
    out["ALL_OK"] = all_ok
    out["wall_s"] = round(time.time() - t0, 1)
    print(f"\n==== ALL_OK = {all_ok} (wall {out['wall_s']}s) ====", flush=True)
    with open(__file__.replace(".py", "_summary.json"), "w") as f:
        json.dump(out, f, indent=1, default=str)
    with open(__file__.replace(".py", "_run.log"), "w") as f:
        f.write("\n".join(log) + "\n")

if __name__ == "__main__":
    main()
