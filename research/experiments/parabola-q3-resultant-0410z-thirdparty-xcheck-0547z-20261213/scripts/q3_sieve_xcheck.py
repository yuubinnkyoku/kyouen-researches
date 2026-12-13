#!/usr/bin/env python3
"""Independent third-party verifier for K2237 (q=3 b-resultant elimination).

Written from published text only: K2227 exact-accounting lemma
(tri[s] = ext[-s] + [s = su]), K2237 kit README (polynomial forms printed
there are used as *data* for cross-checks), and published log values.
No code from the published kit (q3_resultant.py / cong_solver.py /
q3_published_scan.py) is used or consulted.

Independent algorithmic lineage vs the published kit:
  * moment candidates: plain scan over the full |S| bound with incremental
    modular arithmetic (no factorization / Tonelli-Shanks / Hensel / CRT),
    bound |S|*k*(k-3)/2 <= 3n-3 (unused-triple sum, K2226 errata),
    parity Q === S mod 2.
  * resultant: explicit Sylvester 5x5 determinant (fraction-free Bareiss)
    evaluated at integer points, exact Lagrange interpolation to
    coefficients (no polynomial-matrix elimination, no Laplace expansion).
  * integer root discovery: modular residue sets A_p = {a mod p} combined
    by a range walk over [0,k] through the two best primes, then exact
    evaluation (no Sturm chains).

Semantics: budget-1 parabola board, k points, n = (C(k,3)+k-2)/2,
board = [-n, n].  feasible>0 = counting-feasible (NOT an existence claim);
feasible=0 = unconditional kill of the moment-constrained exact-accounting
necessary conditions.
"""
import sys
from math import comb, isqrt
from fractions import Fraction

# ---------------- multivariate polynomial in (a, b): dict {(i,j): coef} ----
def mv_add(p, q):
    r = dict(p)
    for k_, v in q.items():
        r[k_] = r.get(k_, 0) + v
        if r[k_] == 0:
            del r[k_]
    return r

def mv_mul(p, q):
    r = {}
    for (i1, j1), v1 in p.items():
        for (i2, j2), v2 in q.items():
            key = (i1 + i2, j1 + j2)
            r[key] = r.get(key, 0) + v1 * v2
    return {k_: v for k_, v in r.items() if v != 0}

def mv_scale(p, c):
    return {k_: v * c for k_, v in p.items()} if c != 0 else {}

def mv_eval(p, a, b):
    return sum(v * a**i * b**j for (i, j), v in p.items())

def uv_from_mv_bcoeff(p, j):
    """coefficient of b^j as univariate poly in a (list, low-to-high)."""
    out = []
    d = 0
    for (i, jj), v in sorted(p.items()):
        if jj == j:
            while len(out) <= i:
                out.append(0)
            out[i] = v
    return out

def uv_eval(p, x):
    r = 0
    for c in reversed(p):
        r = r * x + c
    return r

def uv_mul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, cp in enumerate(p):
        if cp == 0:
            continue
        for j, cq in enumerate(q):
            r[i + j] += cp * cq
    return r

def uv_sub(p, q):
    n = max(len(p), len(q))
    p = p + [0] * (n - len(p))
    q = q + [0] * (n - len(q))
    return [x - y for x, y in zip(p, q)]

# ---------------- Bareiss fraction-free determinant -------------------------
def bareiss_det(mat):
    n = len(mat)
    M = [row[:] for row in mat]
    sign = 1
    prev = 1
    for k_ in range(n - 1):
        if M[k_][k_] == 0:
            swap = -1
            for r in range(k_ + 1, n):
                if M[r][k_] != 0:
                    swap = r
                    break
            if swap < 0:
                return 0
            M[k_], M[swap] = M[swap], M[k_]
            sign = -sign
        pivot = M[k_][k_]
        for i in range(k_ + 1, n):
            for j in range(k_ + 1, n):
                M[i][j] = (pivot * M[i][j] - M[i][k_] * M[k_][j]) // prev
            M[i][k_] = 0
        prev = pivot
    return sign * M[n - 1][n - 1]

def sylvester_det(fcoeff, gcoeff):
    """Res(f,g) via standard Sylvester matrix (high-to-low rows, f first)."""
    df, dg = len(fcoeff) - 1, len(gcoeff) - 1
    size = df + dg
    M = [[0] * size for _ in range(size)]
    for r in range(dg):
        for j, c in enumerate(fcoeff):
            M[r][r + j] = fcoeff[df - j]
    for r in range(df):
        for j, c in enumerate(gcoeff):
            M[dg + r][r + j] = gcoeff[dg - j]
    return bareiss_det(M)

# ---------------- board / combinatorics (direct) ----------------------------
def n_b(k):
    return (comb(k, 3) + k - 2) // 2

def B_counts(n):
    """residue counts mod 3 of board points -n..n (closed form)."""
    return [2 * (n // 3) + 1,
            (n + 2) // 3 + (n + 1) // 3,
            (n + 1) // 3 + (n + 2) // 3]

def B_counts_brute(n):
    B = [0, 0, 0]
    for t in range(-n, n + 1):
        B[t % 3] += 1
    return B

def tri_counts(c0, c1, c2):
    t0 = comb(c0, 3) + comb(c1, 3) + comb(c2, 3) + c0 * c1 * c2
    t1 = comb(c0, 2) * c1 + comb(c1, 2) * c2 + comb(c2, 2) * c0
    t2 = comb(c0, 2) * c2 + comb(c1, 2) * c0 + comb(c2, 2) * c1
    return t0, t1, t2

def full_identity_ok(c0, c1, k, B, su):
    c2 = k - c0 - c1
    t0, t1, t2 = tri_counts(c0, c1, c2)
    return (t0 == B[0] - c0 + (1 if su == 0 else 0)
            and t1 == B[2] - c2 + (1 if su == 1 else 0)
            and t2 == B[1] - c1 + (1 if su == 2 else 0))

# ---------------- symbolic F6 = 6*E1, G6 = 6*E2 ------------------------------
def build_FG(k, B0, B2, su):
    """F6 = 6*E1, G6 = 6*E2 as multivariate polys in (a,b); c2 = k-a-b.
    E1: tri[0] - (B0 - c0) - [su=0] = 0
    E2: tri[1] - (B2 - c2) - [su=1] = 0
    """
    ONE = {(0, 0): 1}
    A = {(1, 0): 1}
    Bv = {(0, 1): 1}
    c2 = mv_add(mv_add({(0, 0): k} if k else {}, mv_scale(A, -1)), mv_scale(Bv, -1))
    def c3_of(x):  # x^3 - 3x^2 + 2x  (= 6*C(x,3))
        return mv_add(mv_add(mv_mul(mv_mul(x, x), x), mv_scale(mv_mul(x, x), -3)), mv_scale(x, 2))
    def c2_of(x):  # x^2 - x  (= 2*C(x,2))
        return mv_add(mv_mul(x, x), mv_scale(x, -1))
    s6tri0 = c3_of(A)
    s6tri0 = mv_add(s6tri0, c3_of(Bv))
    s6tri0 = mv_add(s6tri0, c3_of(c2))
    s6tri0 = mv_add(s6tri0, mv_scale(mv_mul(mv_mul(A, Bv), c2), 6))
    F6 = mv_add(mv_add(s6tri0, mv_scale(A, 6)),
                mv_scale(ONE, -6 * B0 - 6 * (1 if su == 0 else 0)))
    s6tri1 = mv_scale(mv_mul(c2_of(A), Bv), 3)
    s6tri1 = mv_add(s6tri1, mv_scale(mv_mul(c2_of(Bv), c2), 3))
    s6tri1 = mv_add(s6tri1, mv_scale(mv_mul(c2_of(c2), A), 3))
    G6 = mv_add(mv_add(s6tri1, mv_scale(c2, 6)),
                mv_scale(ONE, -6 * B2 - 6 * (1 if su == 1 else 0)))
    return F6, G6

def fg_coeffs(k, B0, B2, su):
    F6, G6 = build_FG(k, B0, B2, su)
    assert uv_from_mv_bcoeff(F6, 3) == [], "F6 b^3 term did not cancel"
    f = [uv_from_mv_bcoeff(F6, j) or [0] for j in range(3)]
    g = [uv_from_mv_bcoeff(G6, j) or [0] for j in range(4)]
    assert g[3] == [-3], f"G6 b^3 coefficient {g[3]} != [-3]"
    return f, g

# ---------------- moment candidates (full scan) -----------------------------
def moment_candidates_scan(k, n):
    """all S in range with D | (N + 2A S^2), before parity filter."""
    D = k * k - 5 * k + 8
    A = k * k * (k - 3) * (k - 3) // 4 - (k - 2)
    N = 2 * n * (n + 1) * (2 * n + 1) // 3
    kk = k * (k - 3)
    Sbound = (6 * n - 6) // kk  # |S|*k(k-3)/2 <= 3n-3
    twoA_mod = (2 * A) % D
    N_mod = N % D
    raw = []
    sq = 0
    for S in range(0, Sbound + 1):
        if S == 0:
            sq = 0
        else:
            sq = (S * S) % D
        if (twoA_mod * sq + N_mod) % D == 0:
            Q = (N + 2 * A * S * S) // D
            raw.append((S, Q))
    return raw, D, A, N, Sbound

def moment_candidates(k, n):
    raw, D, A, N, Sbound = moment_candidates_scan(k, n)
    cands = []
    dropped = []
    for S, Q in raw:
        if Q % 2 != S % 2:
            dropped.append((S, Q))
            continue
        if S != 0:
            cands.append((-S, Q))
        cands.append((S, Q))
    return cands, dropped, D, A, N, Sbound

# ---------------- R_B interpolation ----------------------------------------
def interp_poly(points, values, verify_pts):
    np_ = len(points)
    coeffs = [Fraction(0)] * np_
    for i in range(np_):
        xi, yi = points[i], Fraction(values[i])
        term = [Fraction(1)]
        for j in range(np_):
            if j == i:
                continue
            xj = points[j]
            new = [Fraction(0)] * (len(term) + 1)
            for d, c in enumerate(term):
                new[d + 1] += c / (xi - xj)
                new[d] -= c * xj / (xi - xj)
            term = new
        for d, c in enumerate(term):
            coeffs[d] += yi * c
    for c in coeffs:
        assert c.denominator == 1, "non-integer interpolation"
    out = [int(c) for c in coeffs]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    for xv, yv in verify_pts:
        assert uv_eval(out, xv) == yv, "interpolation verify failed"
    return out

def RB_eval(f, g, a):
    fv = [uv_eval(c, a) for c in f]
    gv = [uv_eval(c, a) for c in g]
    return sylvester_det(fv, gv)

def RB_poly(f, g):
    pts = list(range(16))
    vals = [RB_eval(f, g, a) for a in pts]
    vp = [(30, RB_eval(f, g, 30)), (97, RB_eval(f, g, 97))]
    return interp_poly(pts, vals, vp)

# ---------------- integer roots of R_B in [0,k] via modular walk -------------
def primes_list():
    return [p for p in range(101, 400)
            if all(p % q for q in range(2, int(isqrt(p)) + 1))]

def integer_roots(RB, k):
    assert any(c != 0 for c in RB), "R_B identically zero"
    sets = []
    for p in primes_list():
        Ap = [x for x in range(p) if uv_eval(RB, x) % p == 0]
        if not Ap:
            return [], ("EMPTY", p)
        sets.append((p, Ap))
    sets.sort(key=lambda t: len(t[1]) / t[0])
    (p1, A1), (p2, A2) = sets[0], sets[1]
    A2set = set(A2)
    roots = []
    for r in A1:
        for a in range(r, k + 1, p1):
            if a % p2 in A2set and uv_eval(RB, a) == 0:
                roots.append(a)
    return sorted(set(roots)), (p1, len(A1), p2, len(A2))

# ---------------- full chain check ------------------------------------------
def solve_b_integer(fv, k, a, gv):
    """all integer b with F(a,b)=0 (F quadratic in b, degenerate cases).
    fv = [f0, f1, f2] coefficient list of b, low-to-high."""
    f0, f1, f2 = fv
    bs = []
    if f2 == 0 and f1 == 0 and f0 == 0:
        for b in range(0, k - a + 1):  # F identically zero at a: solve G=0
            if sum(co * b**j for j, co in enumerate(gv)) == 0:
                bs.append(b)
        return sorted(set(bs))
    if f2 == 0:
        if f1 != 0 and (-f0) % f1 == 0:
            bs.append((-f0) // f1)
        return sorted(set(bs))
    disc = f1 * f1 - 4 * f2 * f0
    if disc < 0:
        return bs
    s = isqrt(disc)
    if s * s != disc:
        return bs
    for num in (-f1 + s, -f1 - s):
        if num % (2 * f2) == 0:
            bs.append(num // (2 * f2))
    # disc=0 double root must be counted once (published kit bug #2, reproduced
    # and fixed independently here)
    return sorted(set(bs))

def check_root(k, B, S, Q, su, f, g, a):
    out = []
    fv = [uv_eval(c, a) for c in f]
    gv = [uv_eval(c, a) for c in g]
    c2c = (S - Q) % 3
    c1c = (2 * Q - S) % 3
    c0c = (k - c1c - c2c) % 3
    if a % 3 != c0c:
        return out
    for b in solve_b_integer(fv, k, a, gv):
        if b < 0 or b > k - a:
            continue
        c2 = k - a - b
        if b % 3 != c1c or c2 % 3 != c2c:
            continue
        if not (a <= B[0] and b <= B[1] and c2 <= B[2]):
            continue
        if (b + 2 * c2 - S) % 3 != 0 or (b + c2 - Q) % 3 != 0:
            continue
        if sum(co * b**j for j, co in enumerate(gv)) != 0:
            continue
        if not full_identity_ok(a, b, k, B, su):
            continue
        out.append((a, b, c2))
    return out

# ---------------- driver -----------------------------------------------------
def run_board(k, brute=False):
    n = n_b(k)
    B = B_counts(n)
    if n <= 500:
        assert B == B_counts_brute(n), "B count mismatch"
    cands, dropped, D, A, N, Sbound = moment_candidates(k, n)
    print(f"# q3_sieve_xcheck: k={k} n_b={n} (budget-1)")
    print(f"# board residue counts mod 3: {B}")
    print(f"# moment S-candidates (scan |S|<={Sbound}, parity Q==S mod 2): {cands}")
    if dropped:
        print(f"#   [dropped by parity: {dropped}]")
    total = 0
    for (S, Q) in cands:
        su = (S * (k * (k - 3) // 2)) % 3
        f, g = fg_coeffs(k, B[0], B[2], su)
        RB = RB_poly(f, g)
        roots, info = integer_roots(RB, k)
        feas = []
        for a in roots:
            feas.extend(check_root(k, B, S, Q, su, f, g, a))
        tag = f"EMPTY(mod {info[1]})" if info[0] == "EMPTY" else str(roots)
        print(f"  -- S={S:+d} Q%3={Q % 3} su={su}: R_B deg={len(RB) - 1} "
              f"integer roots={tag} (walk {info}) "
              f"feasible distributions: {len(feas)}"
              + (f" e.g. c={feas[0]}" if feas else ""))
        total += len(feas)
    if brute:
        bcount = 0
        for (S, Q) in cands:
            su = (S * (k * (k - 3) // 2)) % 3
            c2c = (S - Q) % 3
            c1c = (2 * Q - S) % 3
            c0c = (k - c1c - c2c) % 3
            for c0 in range(c0c, min(k, B[0]) + 1, 3):
                for c1 in range(c1c, k - c0 + 1, 3):
                    c2 = k - c0 - c1
                    if c2 % 3 != c2c or c2 < 0 or c2 > B[2] or c1 > B[1]:
                        continue
                    if (c1 + 2 * c2 - S) % 3 or (c1 + c2 - Q) % 3:
                        continue
                    if full_identity_ok(c0, c1, k, B, su):
                        bcount += 1
        print(f"  brute: {bcount} feasible; pipeline: {total}; agreement: {bcount == total}")
        assert bcount == total, "brute/pipeline mismatch"
    verdict = ("SURVIVES q=3 (counting-feasible, NOT an existence claim)" if total
              else "KILLED at q=3 (moment-constrained exact accounting; independent sieve xcheck)")
    print(f"RESULT: k={k} n={n}: {verdict} [{total} feasible]")
    return cands, total

def published_forms(k, B, su):
    """K2237 README polynomial forms, transcribed as data."""
    def p2_(a): return 3 * (k - 3 * a - 2)
    def p1_(a): return -9 * a * a + (12 * k - 6) * a + (-3 * k * k + 6 * k)
    def p0_(a): return ((3 * k - 6) * a * a + (-3 * k * k + 6 * k + 6) * a
                        + (k**3 - 3 * k * k + 2 * k - 6 * B[0] - 6 * (1 if su == 0 else 0)))
    def q2_(a): return -(k + 1)
    def q1_(a): return -3 * a * a + (2 * k - 1) * a + (k + 2)
    def q0_(a): return (-a**3 + (2 * k - 1) * a * a + (-k * k + k + 2) * a
                        + (2 * B[2] - 2 * k + 2 * (1 if su == 1 else 0)))
    return p2_, p1_, p0_, q2_, q1_, q0_

def selftest():
    print("== selftest 1: my symbolic F6/G6 vs published forms vs direct counting ==")
    ok = True
    import random
    random.seed(20261213)
    for k in [4, 12, 16, 19, 28, 56, 193, 22576]:
        n = n_b(k)
        B = B_counts(n)
        for su in [0, 1, 2]:
            f, g = fg_coeffs(k, B[0], B[2], su)
            p2_, p1_, p0_, q2_, q1_, q0_ = published_forms(k, B, su)
            for _ in range(30):
                a = random.randrange(0, k + 1)
                b = random.randrange(0, k + 1)
                c2 = k - a - b
                if c2 < 0:
                    continue
                Fv = sum(uv_eval(f[j], a) * b**j for j in range(3))
                Gv = sum(uv_eval(g[j], a) * b**j for j in range(4))
                pubF = p2_(a) * b * b + p1_(a) * b + p0_(a)
                pubGm = b**3 + q2_(a) * b * b + q1_(a) * b + q0_(a)
                t0, t1, t2 = tri_counts(a, b, c2)
                dE1 = t0 - (B[0] - a) - (1 if su == 0 else 0)
                dE2 = t1 - (B[2] - c2) - (1 if su == 1 else 0)
                if not (Fv == pubF == 6 * dE1):
                    print(f"FAIL F k={k} su={su} a={a} b={b}: mine={Fv} pub={pubF} direct={6 * dE1}")
                    ok = False
                if not (Gv == -3 * pubGm == 6 * dE2):
                    print(f"FAIL G k={k} su={su} a={a} b={b}: mine={Gv} pub={-3 * pubGm} direct={6 * dE2}")
                    ok = False
    print("  triple check (independent derivation / published forms / direct combinatorics):",
          "ALL MATCH" if ok else "MISMATCH")
    print("== selftest 2: R_A = p2^2 * R_B identity (Bareiss + interpolation) ==")
    for k, S, Q in [(12, 0, 22330), (19, 3, 586373), (56, 16, 1247311816)]:
        n = n_b(k)
        B = B_counts(n)
        su = (S * (k * (k - 3) // 2)) % 3
        f, g = fg_coeffs(k, B[0], B[2], su)
        RB = RB_poly(f, g)
        p2_, p1_, p0_, q2_, q1_, q0_ = published_forms(k, B, su)
        def L_(a):
            return (p1_(a)**2 - p0_(a) * p2_(a) - q2_(a) * p1_(a) * p2_(a)
                    + q1_(a) * p2_(a)**2)
        def M_(a):
            return (p1_(a) * p0_(a) - q2_(a) * p0_(a) * p2_(a) + q0_(a) * p2_(a)**2)
        def RA_num(a):
            return p0_(a) * L_(a)**2 - p1_(a) * L_(a) * M_(a) + p2_(a) * M_(a)**2
        pts = list(range(14))
        vals = [RA_num(a) for a in pts]
        RA = interp_poly(pts, vals, [(40, RA_num(40)), (91, RA_num(91))])
        p2poly = [3 * (k - 2), -9]
        rhs = uv_mul(uv_mul(p2poly, p2poly), RB)
        for div, name in [(9, "+"), (-9, "-")]:
            if all(c % div == 0 for c in rhs):
                cand = [c // div for c in rhs]
                if cand == RA:
                    print(f"  k={k} S={S}: R_A == {name}p2^2 * R_B_mine/9 "
                          f"(G6=-3*E2m scaling) OK")
                    break
        else:
            print(f"  k={k} S={S}: R_A relation NOT REPRODUCED")
            ok = False
    print("== selftest 3: Bareiss determinant vs known resultants ==")
    # Res(x-1, x-2) = -1 ; Res(x^2-1, x-3) = (9-1)=8
    assert sylvester_det([-1, 1], [-2, 1]) == -1
    assert sylvester_det([-1, 0, 1], [-3, 1]) == 8
    print("  OK")
    return ok

if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or args[0] == "selftest":
        sys.exit(0 if selftest() else 1)
    if args[0] == "anchors":
        for k in [4, 12, 16, 19, 28, 56]:
            run_board(k, brute=True)
            print("=" * 70)
        for k in [22576, 25884, 2837612]:
            run_board(k)
            print("=" * 70)
    else:
        k = int(args[0])
        run_board(k, brute=(len(args) > 1 and args[1] == "brute"))
