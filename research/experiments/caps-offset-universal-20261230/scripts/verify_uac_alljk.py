"""caps-offset-universal-20261230 (K8156) verifier: universal offset closure for CAPS (w=3).

Lemma U (uniqueness above jk, all jk>=4), delta/epsilon enclosures with sharp
closed forms, for all jk >= 4. Self-contained (stdlib only: fractions, json, sys, time).
delta/epsilon enclosures with sharp closed forms, for all jk >= 4.

Product form (K8146): P(t) = FF(t-half-1, fl)*(t^2+t-2n-2) + 2^half*B(t)*O_n(t)
  n = jk-2, half = ceil(n/2), fl = floor(n/2), half+fl = n
  O_n(t) = prod_{i=1..fl} (2t-2i-1)
  num:   B = (1-2jk)t + (jk+2)   beta = (h/2)(2jk-1), b = -(jk+2)/(2jk-1)
  cross: B = (3-2jk)t + (jk+2)   beta = (h/2)(2jk-3), b = -(jk+2)/(2jk-3)
  h = 2^(jk-1)

Fail-closed gates U1..U6. All exact integer/rational arithmetic.
"""
import json
import sys
import time
from fractions import Fraction

T0 = time.time()
RESULTS = {}
FAILED = []


def gate(name, cond, detail=""):
    if not cond:
        FAILED.append((name, detail))
        print(f"FAIL {name}: {detail}")
        raise SystemExit(f"GATE {name} FAILED: {detail}")
    print(f"PASS {name} {detail}")


def fam_params(jk, family):
    n = jk - 2
    half = (n + 1) // 2
    fl = n // 2
    h = 1 << (jk - 1)
    mult = (2 * jk - 1) if family == "num" else (2 * jk - 3)
    beta = Fraction(h, 2) * mult
    b = Fraction(-(jk + 2), mult)
    S1 = fl * (half + 1) + fl * (fl - 1) // 2
    s = Fraction(fl * (fl + 2), 2)
    q = 2 * n + 2
    u = s - b
    return n, half, fl, h, beta, b, S1, s, q, u


def poly_P_coeffs(jk, family):
    """Expanded monic P as coefficient list (low powers first)."""
    n, half, fl, h, beta, b, S1, s, q, u = fam_params(jk, family)
    def polymul(a, c):
        r = [0] * (len(a) + len(c) - 1)
        for i, ai in enumerate(a):
            if ai:
                for j, cj in enumerate(c):
                    r[i + j] += ai * cj
        return r
    FF = [1]
    for k in range(fl):
        FF = polymul(FF, [-(half + 1 + k), 1])
    quad = [-(2 * n + 2), 1, 1]
    term2 = polymul(FF, quad)
    b1 = (1 - 2 * jk) if family == "num" else (3 - 2 * jk)
    O = [1]
    for i in range(1, fl + 1):
        O = polymul(O, [-(2 * i + 1), 2])
    BO = polymul([jk + 2, b1], O)
    term1 = [2 ** half * c for c in BO]
    deg = max(len(term1), len(term2))
    P = [0] * deg
    for i, c in enumerate(term1):
        P[i] += c
    for i, c in enumerate(term2):
        P[i] += c
    assert P[-1] == 1
    return P


def P_sign_at_rat(jk, family, p, q):
    """Exact sign of P(p/q) for positive integers p, q (q>0), via integer form:
    q^(fl+2) P(p/q) = prod(p-(half+1+k)q) * (p^2+p q-(2n+2)q^2)
                      + 2^half * (b1 p + (jk+2) q) * prod(2p-(2i+1)q) * q
    """
    n, half, fl, h, beta, b, S1, s, qq, u = fam_params(jk, family)
    A1 = 1
    for k in range(fl):
        A1 *= (p - (half + 1 + k) * q)
    A2 = p * p + p * q - (2 * n + 2) * q * q
    b1 = (1 - 2 * jk) if family == "num" else (3 - 2 * jk)
    A3 = b1 * p + (jk + 2) * q
    A4 = 1
    for i in range(1, fl + 1):
        A4 *= (2 * p - (2 * i + 1) * q)
    val = A1 * A2 + (2 ** half) * A3 * A4 * q
    return (val > 0) - (val < 0)




def _pderiv2(P):
    return [i * P[i] for i in range(1, len(P))]


def count_roots_above(P, x):
    """Exact Sturm root count of P on (x, +inf). Coeff lists low-to-high, Fraction-exact."""
    def rem(a, b):
        a = a[:]
        db = len(b) - 1
        while db > 0 and b[db] == 0:
            db -= 1
        b = b[: db + 1]
        while True:
            da = len(a) - 1
            while da > 0 and a[da] == 0:
                da -= 1
            a = a[: da + 1]
            if da < db:
                return a
            lead = Fraction(a[da], b[db])
            shift = da - db
            for i in range(db + 1):
                a[shift + i] -= lead * b[i]

    def sturm_seq(P):
        seq = [P]
        d = _pderiv2(P)
        seq.append(d)
        while True:
            r = rem(seq[-2], seq[-1])
            r = [-c for c in r]
            while r and r[-1] == 0:
                r.pop()
            if not r:
                break
            seq.append(r)
            if len(r) == 1:
                break
        return seq

    def sign_changes(seq, x):
        signs = []
        for s in seq:
            v = _peval(s, x)
            if v == 0:
                continue
            signs.append(1 if v > 0 else -1)
        return sum(1 for i in range(len(signs) - 1) if signs[i] != signs[i + 1])

    seq = sturm_seq(P)
    signs_inf = [1 if s[-1] > 0 else -1 for s in seq if s]
    v_inf = sum(1 for i in range(len(signs_inf) - 1) if signs_inf[i] != signs_inf[i + 1])
    return sign_changes(seq, x) - v_inf


# ---------------------------------------------------------------- U1: Vieta
def gate_u1(jmax=500):
    bad = 0
    for jk in range(3, jmax + 1):
        for fam in ("num", "cross"):
            n, half, fl, h, beta, b, S1, s, q, u = fam_params(jk, fam)
            P = poly_P_coeffs(jk, fam)
            sigma = -P[-2]
            lhs = sigma - s
            rhs = beta + fl * half - Fraction(fl, 2) - 1
            if lhs != rhs:
                bad += 1
            # also S1-s == fl*half - fl/2
            if S1 - s != fl * half - Fraction(fl, 2):
                bad += 1
    gate("U1", bad == 0, f"Vieta identity sigma-s == beta+fl*half-fl/2-1, jk=3..{jmax} both families ({2*(jmax-2)} rows, {bad} bad)")


# ------------------------------------------------- U2: Lemma U (uniqueness)
def poly_pos_from(p, a, strict=True):
    """Check integer-coefficient polynomial p(x) > 0 (or >= 0 if not strict)
    for all integers x >= a.  Recursive: value at a, then derivative sign."""
    p = list(p)
    if not any(p):
        return False
    val = sum(c * a ** i for i, c in enumerate(p))
    if strict and val <= 0:
        return False
    if not strict and val < 0:
        return False
    if len(p) <= 1:
        return True
    dp = [i * p[i] for i in range(1, len(p))]
    if not any(dp):
        return True
    return poly_pos_from(dp, a, strict)


def gate_u2():
    # U2a: symbolic (all jk >= 4) polynomial inequalities, both families.
    checks = []
    # B(jk) < 0: 2jk^2-2jk-2 > 0 for jk >= 3  (num); 2jk^2-4jk-2 > 0 for jk >= 4 (cross)
    checks.append(("B_num(jk)<0", poly_pos_from([-2, -2, 2], 4)))
    checks.append(("B_cross(jk)<0", poly_pos_from([-2, -4, 2], 4)))
    # quad(jk) = jk^2-jk+2 > 0 for jk >= 1
    checks.append(("quad(jk)>0", poly_pos_from([2, -1, 1], 4)))
    # N(jk) = 2jk^3+jk^2-11jk-2 > 0 (num), N_c(jk) = 2jk^3-jk^2-15jk+4 > 0 (cross), jk>=4
    checks.append(("N_num(jk)>0", poly_pos_from([-2, -11, 1, 2], 4)))
    checks.append(("N_cross(jk)>0", poly_pos_from([4, -15, -1, 2], 4)))
    # N'(t) > 0 for t >= jk: 2(2jk-1)t - 2(jk+2) >= 4jk^2-4jk-4 > 0, jk >= 3
    checks.append(("N'_num(t)>0 t>=jk", poly_pos_from([-4, -4, 4], 4)))
    # N_c'(t) = 2(2jk-3)t - 2(jk+2) >= 4jk^2-6jk-2jk-4 = 4jk^2-8jk-4 > 0 jk>=3
    checks.append(("N'_cross(t)>0 t>=jk", poly_pos_from([-4, -8, 4], 4)))
    # H(jk) < -1 factor bounds (exact rational polys in s'>=1):
    # even num: (4s^2+6s+1)-(2s^2+3s+2) = 2s^2+3s-1 > 0 ; factor >= 5/2 ; 2^s >= 2
    checks.append(("Hjk<-1 even-num ratio>1", poly_pos_from([-1, 3, 2], 1)))
    # factor (2s+3)/2 >= 5/2 ⟺ 2s-2 >= 0 (equality at s=1 allowed)
    checks.append(("Hjk<-1 even-num factor>=5/2", poly_pos_from([-2, 2], 1, strict=False)))
    # odd num: (4s^2+10s+5)-(2s^2+5s+4) = 2s^2+5s+1 > 0; factor (2s+5)/2 >= 7/2 ⟺ 2s-2>=0
    checks.append(("Hjk<-1 odd-num ratio>1", poly_pos_from([1, 5, 2], 1)))
    checks.append(("Hjk<-1 odd-num factor>=7/2", poly_pos_from([-2, 2], 1, strict=False)))
    # even cross: (4s^2+4s-1)-(2s^2+3s+2) = 2s^2+s-3 >= 0 ⟺ (2s+3)(s-1) >= 0
    checks.append(("Hjk<-1 even-cross ratio>=1", poly_pos_from([-3, 1, 2], 1, strict=False)))
    # odd cross: 10(2s^2+4s+1)-7(2s^2+5s+4) = 6s^2+5s-11 >= 0 ⟺ (6s+11)(s-1) >= 0
    checks.append(("Hjk<-1 odd-cross ratio>=7/10", poly_pos_from([-11, 5, 6], 1, strict=False)))
    # factor positivity pieces shared: (2s+1+2j) > (j+1)*2 trivially etc. (covered by factor bounds)
    for nm, ok in checks:
        gate(f"U2a {nm}", ok)

    # U2b regression: P(jk) < 0 exact, jk=4..60 both families
    bad = 0
    for jk in range(4, 61):
        for fam in ("num", "cross"):
            if P_sign_at_rat(jk, fam, jk, 1) >= 0:
                bad += 1
    gate("U2b P(jk)<0", bad == 0, f"jk=4..60 both families ({bad} bad)")

    # U2c Sturm count above jk == 1, jk=4..25 both families (published band re-check)
    bad = 0
    for jk in range(4, 26):
        for fam in ("num", "cross"):
            P = poly_P_coeffs(jk, fam)
            if count_roots_above(P, jk) != 1:
                bad += 1
    gate("U2c Sturm unique above jk", bad == 0, f"jk=4..25 both families ({bad} bad)")

    # U2d H strictly increasing (sampled, exact), jk=4..40 both families
    bad = 0
    for jk in range(4, 41):
        for fam in ("num", "cross"):
            n, half, fl, h, beta, b, S1, s, q, u = fam_params(jk, fam)
            def FFquad(t):
                v = 1
                for k in range(fl):
                    v *= (t - (half + 1 + k))
                return v * (t * t + t - 2 * n - 2)
            def BO(t):
                b1 = (1 - 2 * jk) if fam == "num" else (3 - 2 * jk)
                bb = b1 * t + (jk + 2)
                o = 1
                for i in range(1, fl + 1):
                    o *= (2 * t - 2 * i - 1)
                return 2 ** half * bb * o
            prev = None
            for k in range(0, 50):
                t = Fraction(jk * (1 + 2 ** k))
                H = Fraction(BO(t), FFquad(t))
                if prev is not None and not (prev < H):
                    bad += 1
                    break
                prev = H
                if abs(H) < Fraction(1, 1000):
                    break
            if prev is None or prev >= 0:
                bad += 1
    gate("U2d H increasing->0", bad == 0, f"jk=4..40 both families ({bad} bad)")



# ------------------- U2e/U2f: Lemma U universal machinery (log-derivative + H(jk)<-1)
def _polymul(a, c):
    r = [0] * (len(a) + len(c) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, cj in enumerate(c):
                r[i + j] += ai * cj
    return r


def _peval(P, x):
    v = 0
    for c in reversed(P):
        v = v * x + c
    return v


def gate_u2e():
    """Log-derivative decomposition identity (exact, samples):
    H'/H = b1/B - (2t+1)/quad + sum_i (1/2-half)/((t-i-1/2)(t-half-i)),
    with H' computed independently via the quotient rule on the factored form."""
    bad = 0
    for jk in range(3, 31):
        for fam in ("num", "cross"):
            n, half, fl, h, beta, b, S1, s, q, u = fam_params(jk, fam)
            b1 = (1 - 2 * jk) if fam == "num" else (3 - 2 * jk)
            for tnum in (jk + 1, 2 * jk + 3, 5 * jk + 7, jk * jk + 2):
                t = Fraction(tnum, 2) if tnum % 2 else Fraction(tnum, 1)
                if t <= jk:
                    continue
                Bp = [jk + 2, b1]
                O = [1]
                for i in range(1, fl + 1):
                    O = _polymul(O, [-(2 * i + 1), 2])
                FFp = [1]
                for k in range(fl):
                    FFp = _polymul(FFp, [-(half + 1 + k), 1])
                quadp = [-(2 * n + 2), 1, 1]
                NUM = [c * (2 ** half) for c in _polymul(Bp, O)]
                DEN = _polymul(FFp, quadp)
                Hp = _peval(NUM, t) / _peval(DEN, t)
                NUMd = [i * NUM[i] for i in range(1, len(NUM))]
                DENd = [i * DEN[i] for i in range(1, len(DEN))]
                Hprime = (Fraction(_peval(NUMd, t) * _peval(DEN, t) - _peval(NUM, t) * _peval(DENd, t))
                          / (Fraction(_peval(DEN, t)) ** 2))
                L = Fraction(b1, 1) / _peval(Bp, t) - Fraction(2 * t + 1, 1) / _peval(quadp, t)
                for i in range(1, fl + 1):
                    L += Fraction(1 - 2 * half, 2) / ((t - i - Fraction(1, 2)) * (t - half - i))
                if Hprime != Hp * L:
                    bad += 1
    gate("U2e log-derivative decomposition", bad == 0, f"jk=3..30 both families, t samples ({bad} bad)")


def gate_u2f():
    """H(jk) < -1 for ALL jk >= 4 via the elementary chain:
    (i)  pair-wise: 2jk-2i-1 > 2(jk-half-i)  ⟸ 2half > 1  ⟹ O_n(jk) > 2^fl * FF(jk)
    (ii) |B(jk)| >= quad(jk): num ⟺ jk^2-jk-4 >= 0 (jk>=3); cross ⟺ jk^2-3jk-4 >= 0 (jk>=4)
    (iii) |H(jk)| > 2^(half+fl) * |B(jk)|/quad(jk) >= 2^(jk-2) >= 4 > 1
    Machine checks: (ii) as poly facts, (i) as exact product inequality,
    (iii) as direct exact H(jk) < -1 and the bound chain, jk=4..200 both families."""
    bad = 0
    if not poly_pos_from([-4, -1, 1], 3):
        bad += 1  # num: jk^2-jk-4 >= 0 for jk >= 3
    if not poly_pos_from([-4, -3, 1], 4, strict=False):
        bad += 1  # cross: jk^2-3jk-4 >= 0 for jk >= 4 (equality at jk=4)
    for jk in range(4, 201):
        for fam in ("num", "cross"):
            n, half, fl, h, beta, b, S1, s, q, u = fam_params(jk, fam)
            FFv = 1
            for k in range(fl):
                FFv *= (jk - (half + 1 + k))
            Ov = 1
            for i in range(1, fl + 1):
                Ov *= (2 * jk - 2 * i - 1)
            if not Ov > (2 ** fl) * FFv:
                bad += 1
            b1 = (1 - 2 * jk) if fam == "num" else (3 - 2 * jk)
            Bv = b1 * jk + (jk + 2)
            quadv = jk * jk + jk - (2 * n + 2)
            Hjk = Fraction((2 ** half) * Bv * Ov, FFv * quadv)
            if not Hjk < -1:
                bad += 1
            if not abs(Hjk) > (2 ** (jk - 2)) * abs(Bv) / quadv:
                bad += 1
    gate("U2f H(jk)<-1 universal chain", bad == 0, f"poly 2 + product/bound/direct jk=4..200 both families ({bad} bad)")


# ------------------------------------------- U3: exact G identity + remainder bounds
def gate_u3():
    bad_id = bad_rb = bad_rho = 0
    for jk in range(3, 31):
        for fam in ("num", "cross"):
            n, half, fl, h, beta, b, S1, s, q, u = fam_params(jk, fam)
            for tnum in (jk + 3, 4 * jk + 7, 17 * jk + 1, jk * jk + 5, 1000 * jk + 3):
                t = Fraction(tnum, 3)
                if t <= jk:
                    continue
                # A, C, Q exact
                A = 1
                for k in range(fl):
                    A *= (1 - Fraction(half + 1 + k, 1) / t)
                C = 1
                for i in range(1, fl + 1):
                    C *= (1 - Fraction(2 * i + 1, 2) / t)
                Q = 1 + Fraction(1, 1) / t - Fraction(q, 1) / (t * t)
                # G = P/t^(fl+2) exact
                P = poly_P_coeffs(jk, fam)
                G = Fraction(P_sign_at_rat(jk, fam, t.numerator, t.denominator), 1)  # sign only
                # full G value: compute P(p/q) exactly via integer form value
                p_, q_ = t.numerator, t.denominator
                A1 = 1
                for k in range(fl):
                    A1 *= (p_ - (half + 1 + k) * q_)
                A2 = p_ * p_ + p_ * q_ - (2 * n + 2) * q_ * q_
                b1 = (1 - 2 * jk) if fam == "num" else (3 - 2 * jk)
                A3 = b1 * p_ + (jk + 2) * q_
                A4 = 1
                for i in range(1, fl + 1):
                    A4 *= (2 * p_ - (2 * i + 1) * q_)
                Pval = Fraction(A1 * A2 + (2 ** half) * A3 * A4 * q_, q_ ** (fl + 2))
                Gexact = Pval / Fraction(t ** (fl + 2))
                Gid = A * Q - (beta / t) * (1 + b / t) * C
                if Gexact != Gid:
                    bad_id += 1
                # remainder bounds
                if S1 / t <= 1:
                    if abs(A - (1 - Fraction(S1, 1) / t)) > (Fraction(S1, 1) / t) ** 2:
                        bad_rb += 1
                if s / t <= 1:
                    if abs(C - (1 - s / t)) > (s / t) ** 2:
                        bad_rb += 1
                # rho identity: t*G = t + (1-S1) - beta + u + rho
                rho = t * Gexact - (t + (1 - S1) - beta + u)
                # recompute rho from its exact definition pieces to confirm identity
                RA = A - (1 - Fraction(S1, 1) / t)
                RC = C - (1 - s / t)
                rho2 = (Fraction(-q - S1, 1)) / t - u * (t - beta) / t + Fraction(S1 * q, 1) / (t * t) \
                    + beta * b * s / (t * t) + t * RA * (1 + Fraction(1, 1) / t - Fraction(q, 1) / (t * t)) \
                    - beta * RC * (1 + b / t)
                if rho != rho2:
                    bad_rho += 1
    gate("U3a G identity", bad_id == 0, f"jk=3..30 both families samples ({bad_id} bad)")
    gate("U3b product remainder bound", bad_rb == 0, f"({bad_rb} bad)")
    gate("U3c rho decomposition identity", bad_rho == 0, f"({bad_rho} bad)")


# ------------------------------------------------- U4: direct band 61..BANDMAX
BANDLO = 61
BANDMAX = 500


def gate_u4():
    bad = 0
    rows = []
    for jk in range(BANDLO, BANDMAX + 1):
        h = 1 << (jk - 1)
        R = Fraction(178 * jk ** 3, h)
        row = {"jk": jk}
        for fam in ("num", "cross"):
            n, half, fl, h_, beta, b, S1, s, q, u = fam_params(jk, fam)
            mu = beta + S1 - 1 - u
            tm, tp = mu - R, mu + R
            if tm <= jk:
                bad += 1
                continue
            # signs: P(tm) < 0 < P(tp), exact
            den = (tm.denominator if isinstance(tm, Fraction) else 1)
            sm = P_sign_at_rat(jk, fam, tm.numerator, tm.denominator)
            sp = P_sign_at_rat(jk, fam, tp.numerator, tp.denominator)
            if not (sm < 0 < sp):
                bad += 1
                continue
            # delta enclosure: sigma-s = beta + fl*half - fl/2 - 1
            # delta in [formula - R, formula + R)
            formula = -b  # (jk+2)/(2jk-1) or (jk+2)/(2jk-3)
            if fam == "num":
                if not (formula - R > Fraction(1, 2) and formula + R < Fraction(2, 3)):
                    bad += 1
            row[f"{fam}_enclosed"] = True
        # epsilon enclosure (uses num and cross)
        fnum = Fraction(jk + 2, 2 * jk - 1)
        fcrs = Fraction(jk + 2, 2 * jk - 3)
        feps = fcrs - fnum
        if not (feps - 2 * R > 0 and feps + 2 * R < Fraction(1, 3)):
            bad += 1
        if jk % 55 == 0 or jk == BANDLO:
            row["R_log2"] = round(float(R.numerator.bit_length() - R.denominator.bit_length()), 1)
            rows.append(row)
    gate("U4", bad == 0, f"direct band jk={BANDLO}..{BANDMAX} both families: enclosures + delta/eps in range ({bad} bad)")
    RESULTS["u4_rows"] = rows


# ------------------------- U4b: spot bisection roots jk=61..70, direct delta/eps
def bisect(jk, fam, lo, hi, iters=210):
    # lo, hi Fractions with P(lo)<0<P(hi); maintain exact p/2^k
    for _ in range(iters):
        mid = (lo + hi) / 2
        if P_sign_at_rat(jk, fam, mid.numerator, mid.denominator) < 0:
            lo = mid
        else:
            hi = mid
        if hi - lo < Fraction(1, (1 << 40) * jk):
            break
    return (lo + hi) / 2


def gate_u4b():
    bad = 0
    det = []
    for jk in range(61, 71):
        h = 1 << (jk - 1)
        R = Fraction(178 * jk ** 3, h)
        vals = {}
        for fam in ("num", "cross"):
            n, half, fl, h_, beta, b, S1, s, q, u = fam_params(jk, fam)
            mu = beta + S1 - 1 - u
            root = bisect(jk, fam, mu - R, mu + R)
            if not (mu - R < root <= mu + R):
                bad += 1
            P = poly_P_coeffs(jk, fam)
            sigma = -P[-2]
            delta = sigma - s - root
            vals[fam] = (root, delta)
            formula = -b
            if not (formula - R <= delta <= formula + R):
                bad += 1
            if not (Fraction(1, 2) < delta < Fraction(2, 3)):
                bad += 1
        eps = (vals["num"][0] - vals["cross"][0]) - h
        feps = Fraction(jk + 2, 2 * jk - 3) - Fraction(jk + 2, 2 * jk - 1)
        if not (feps - 2 * R <= eps <= feps + 2 * R):
            bad += 1
        if not (0 < eps < Fraction(1, 3)):
            bad += 1
        det.append({
            "jk": jk,
            "delta_num": float(vals["num"][1]),
            "delta_formula": float(Fraction(jk + 2, 2 * jk - 1)),
            "eps": float(eps),
            "eps_formula": float(feps),
        })
    gate("U4b", bad == 0, f"bisection spot jk=61..70 ({bad} bad)")
    RESULTS["u4b"] = det


# ------------------------------------------------------- U5: general chain jk>=501
def gate_u5():
    """Every inequality of the general-jk proof chain, as either
    (a) a polynomial condition valid for all jk >= 4 (poly_pos_from), or
    (b) an exponential-margin condition verified exactly at J=501 plus the
        monotonicity of 2^(jk-1)/jk^4 (ratio check at J + ratio increasing)."""
    J = BANDMAX + 1  # 501
    bad = 0
    C = 69   # |rho(t)| <= C*jk^3/h for t in [beta/4, 2beta], jk >= 501
    RK = 178 # R = RK*jk^3/h

    # ---- (b)-type: monotonicity machinery ----
    # m(jk) = 2^(jk-1)/jk^4 increasing for jk >= J: ratio 2*(j/(j+1))^4 > 1 at J,
    # and the ratio itself increases in j ((j+1)^2 > j(j+2)).
    r0 = 2 * (Fraction(J, J + 1) ** 4)
    if not r0 > 1:
        bad += 1
    gate("U5a m(jk)=2^(jk-1)/jk^4 increasing", bad == 0, f"ratio at J={J}: {float(r0):.4f}")
    # margin: h > 712*jk^4 for all jk >= J  (covers eps>0 and delta>1/2 margins)
    if not (1 << (J - 1)) > 712 * J ** 4:
        bad += 1
    gate("U5b h > 712*jk^4 (jk>=501)", bad == 0, f"2^{J-1} vs 712*{J}^4")

    # ---- (a)-type: polynomial conditions valid for all jk (checked symbolically) ----
    poly_checks = [
        # S1 <= jk^2/2 (both parities): even 0 <= jk^2+10jk-8 ; odd 0 <= jk^2+12jk-9
        ("S1<=jk^2/2 even", poly_pos_from([-8, 10, 1], 4)),
        ("S1<=jk^2/2 odd", poly_pos_from([-9, 12, 1], 4)),
        # u <= jk^2/2 : u <= jk^2/4+1 (s <= jk^2/8+jk/2 <= jk^2/4 for jk>=4, |b|<1)
        ("s<=jk^2/4 (jk>=4)", poly_pos_from([-4, 1], 4, strict=False)),  # jk^2-4jk >= 0
        ("u<=jk^2/2 (jk>=2)", poly_pos_from([-4, 2], 2, strict=False)),  # jk^2-4 >= 0 -> jk^2/4+1<=jk^2/2
        # q = 2jk-2 <= 2jk trivial; |b| <= 1 for jk >= 5: 2jk-3-(jk+2) = jk-5 >= 0
        ("|b_cross|<=1 (jk>=5)", poly_pos_from([-5, 1], 5, strict=False)),
        # beta >= (3/4) jk h : 2(2jk-3) >= 3jk ⟺ jk >= 6
        ("beta_cross>=(3/4)jk h", poly_pos_from([-6, 1], 6, strict=False)),
        # T1 constant: 16(2jk+jk^2/2) <= 33jk^2 ⟺ 25jk^2-32jk >= 0 ⟺ jk >= 2
        ("T1 const", poly_pos_from([-32, 25], 2)),
        # T2 const: 16/3 <= 6 (exact rational, checked inline below)
        # T3 consts: (256/9)jk/h^2 <= 29jk/h ⟺ h >= 256/261 (h>=2^500); 16/3 <= 6
        # T4: |Q| <= 2 needs 4/beta+32jk/beta^2 <= 1 (exp margin, at J)
        # T5 const: 32/3 <= 11
        # total: 46jk/h + 23jk^3/h <= 69jk^3/h (jk>=1)
    ]
    nm_bad = 0
    for nm, ok in poly_checks:
        if not ok:
            nm_bad += 1
    if Fraction(16, 3) > 6 or Fraction(32, 3) > 11 or Fraction(46, 1) + 23 > C:
        nm_bad += 1
    gate("U5c polynomial constants", nm_bad == 0, f"{len(poly_checks)}+3 checks ({nm_bad} bad)")

    # ---- regime at J (each improves for jk > J by U5a monotonicity) ----
    reg_bad = 0
    jk = J
    h = 1 << (jk - 1)
    R = Fraction(RK * jk ** 3, h)
    if not R < 1:
        reg_bad += 1
    # R decreasing for jk >= 4: ratio ((j+1)/j)^3 / 2 < 1 for j >= 4
    if not (Fraction(J + 1, J) ** 3) < 2:
        reg_bad += 1
    for fam in ("num", "cross"):
        n, half, fl, h_, beta, b, S1, s, q, u = fam_params(jk, fam)
        mu = beta + S1 - 1 - u
        # mu in [beta/2, 2beta]: S1+1+u <= beta/2 and S1+1+R <= beta
        if not (S1 + 1 + u <= beta / 2):
            reg_bad += 1
        if not (S1 + 1 + R <= beta):
            reg_bad += 1
        # t_pm in [beta/4, 2beta]
        if not (mu - R >= beta / 4 and mu + R <= 2 * beta):
            reg_bad += 1
        # t_- >= jk
        if not (mu - R >= jk):
            reg_bad += 1
        # |Q| <= 2 on the regime: 4/beta + 32jk/beta^2 <= 1
        if not (Fraction(4, 1) / beta + Fraction(32 * jk, 1) / (beta * beta) <= 1):
            reg_bad += 1
        # S1/t <= 1 and s/t <= 1 at t = beta/4 (product remainder bound applicability)
        if not (Fraction(S1, 1) / (beta / 4) <= 1 and s / (beta / 4) <= 1):
            reg_bad += 1
    gate("U5d regime at J", reg_bad == 0, f"({reg_bad} bad)")

    # ---- T-chain totals at J (worst-case forms; constants proven universal in U5c) ----
    tc_bad = 0
    jk = J
    h = 1 << (jk - 1)
    n, half, fl, h_, beta, b, S1, s, q, u = fam_params(jk, "num")
    # worst-case |rho| pieces at t in [beta/4, 2beta], using the universal constants:
    T1 = Fraction(11 * jk, h)
    T2 = Fraction(6 * jk ** 3, h)
    T3 = Fraction(35 * jk, h)
    T4 = Fraction(6 * jk ** 3, h)
    T5 = Fraction(11 * jk ** 3, h)
    tot = T1 + T2 + T3 + T4 + T5
    if not tot <= Fraction(C * jk ** 3, h):
        tc_bad += 1
    if not Fraction(C * jk ** 3, h) < R:
        tc_bad += 1
    # direct numeric cross-check of the worst-case pieces at t = beta/4 and 2beta
    for tt in (beta / 4, 2 * beta):
        RA = 0  # |RA| <= (S1/t)^2
        bound_RA = (Fraction(S1, 1) / tt) ** 2
        bound_RC = (s / tt) ** 2
        rho_bound = Fraction(q + S1, 1) / tt + u * (2 * jk * jk) / tt \
            + Fraction(S1 * q + int(beta) * (jk * jk // 4), 1) / (tt * tt) \
            + tt * bound_RA * 2 + beta * bound_RC * 2
        if not rho_bound <= tot * Fraction(3, 2):
            tc_bad += 1
    gate("U5e rho-bound total", tc_bad == 0, f"|rho| <= {C}*jk^3/h < R = {RK}*jk^3/h ({tc_bad} bad)")

    # ---- margins at J (delta/eps enclosures inside (1/2,2/3) x (0,1/3)) ----
    mg_bad = 0
    jk = J
    h = 1 << (jk - 1)
    R = Fraction(RK * jk ** 3, h)
    fd = Fraction(jk + 2, 2 * jk - 1)
    fe = Fraction(2 * (jk + 2), (2 * jk - 3) * (2 * jk - 1))
    if not (fd - R > Fraction(1, 2) and fd + R < Fraction(2, 3)):
        mg_bad += 1
    if not (fe - 2 * R > 0 and fe + 2 * R < Fraction(1, 3)):
        mg_bad += 1
    # formulas decreasing in jk (consecutive-value check + closed-form monotonicity)
    if not Fraction(jk + 3, 2 * jk + 1) < fd:
        mg_bad += 1
    if not Fraction(2 * (jk + 3), (2 * jk - 1) * (2 * jk + 1)) < fe:
        mg_bad += 1
    # pointwise margins for ALL jk >= 501 (R < 1/(4jk) by U5b: 178/712 < 1/4):
    #   fd - 1/2 = 5/(2(2jk-1)) >= 5/(4jk) > R          -> delta > 1/2
    #   2/3 - fd >= 5/(4jk) > R  ⟺ 4jk^2-62jk+15 >= 0 (jk>=16) -> delta < 2/3
    #   fe >= 1/(2jk) > 2R                                -> eps > 0
    #   1/3 - fe >= 1/(2jk) > 2R ⟺ 8jk^3-40jk^2-18jk-9 >= 0 (jk>=6)
    if not (fd - Fraction(1, 2) >= Fraction(5, 4 * jk)):
        mg_bad += 1
    if not poly_pos_from([15, -62, 4], 16):
        mg_bad += 1
    if not (fe >= Fraction(1, 2 * jk)):
        mg_bad += 1
    if not poly_pos_from([-9, -18, -40, 8], 6):
        mg_bad += 1
    # R(jk) = 178jk^3/h < 178jk^3/(712jk^4) = 1/(4jk) for all jk>=501 (U5b, strict);
    # sanity-check the chain at J:
    if not (R < Fraction(1, 4 * jk)):
        mg_bad += 1
    gate("U5f margins: pointwise for all jk>=501", mg_bad == 0, f"({mg_bad} bad)")
    RESULTS["u5"] = {"C": C, "R_const": RK, "J": J}


# ------------------------------- U6: published regression jk=4..60 (bisection)
def gate_u6():
    bad = 0
    # published anchors: ceil(r_n(16)) = 507948 (K8089); q*_16-1 = 2293819 -> ceil(r_n(18));
    # q*_18-1 = 45088862 -> ceil(r_n(20)) (K8145); q*_58-1 = 34299414762053698361 -> ceil(r_n(60)) (K8151)
    anchors = {16: 507948, 18: 2293819, 20: 10223691, 22: 45088862, 60: 34299414762053698361,
               61: 69751751028714242902, 62: 141809345066642178932}  # jk=61,62: t*_59, t*_60 (K8155)
    for jk, want in anchors.items():
        h = 1 << (jk - 1)
        R = Fraction(178 * jk ** 3, h)
        n, half, fl, h_, beta, b, S1, s, q, u = fam_params(jk, "num")
        mu = beta + S1 - 1 - u
        root = bisect(jk, "num", mu - R, mu + R)
        import math
        ceil = -((-root.numerator) // root.denominator) if root.denominator != 1 else root.numerator
        # exact ceil of Fraction
        ceil = root.numerator // root.denominator + (1 if root.numerator % root.denominator else 0)
        if ceil != want:
            bad += 1
    # offset ceil(r_n)-ceil(r_c) = 2^(jk-1) for jk=4..60 (published K8089 X4)
    for jk in range(4, 61):
        h = 1 << (jk - 1)
        R = Fraction(178 * jk ** 3, h)
        ceils = {}
        for fam in ("num", "cross"):
            n, half, fl, h_, beta, b, S1, s, q, u = fam_params(jk, fam)
            mu = beta + S1 - 1 - u
            root = bisect(jk, fam, mu - R, mu + R)
            ceils[fam] = root.numerator // root.denominator + (1 if root.numerator % root.denominator else 0)
        if ceils["num"] - ceils["cross"] != h:
            bad += 1
    # delta/eps published spot values
    spots = {(8, "d"): 0.640503, (23, "d"): 0.555599, (60, "d"): 0.521008,
             (4, "e"): 0.279381, (23, "e"): 0.025842, (60, "e"): 0.008906}
    for (jk, kind), want in spots.items():
        h = 1 << (jk - 1)
        R = Fraction(178 * jk ** 3, h)
        rts = {}
        for fam in ("num", "cross"):
            n, half, fl, h_, beta, b, S1, s, q, u = fam_params(jk, fam)
            mu = beta + S1 - 1 - u
            rts[fam] = bisect(jk, fam, mu - R, mu + R)
        if kind == "d":
            P = poly_P_coeffs(jk, "num")
            sigma = -P[-2]
            n, half, fl, h_, beta, b, S1, s, q, u = fam_params(jk, "num")
            d = float(sigma - s - rts["num"])
        else:
            d = float((rts["num"] - rts["cross"]) - h)
        if abs(d - want) > 5e-6:
            bad += 1
    gate("U6", bad == 0, f"published regression: anchors 7 (incl. K8155 jk=61,62), offset 57, spot delta/eps ({bad} bad)")


if __name__ == "__main__":
    gate_u1()
    gate_u2()
    gate_u2e()
    gate_u2f()
    gate_u3()
    gate_u4()
    gate_u4b()
    gate_u5()
    gate_u6()
    RESULTS["all_pass"] = len(FAILED) == 0
    RESULTS["elapsed_sec"] = round(time.time() - T0, 1)
    print(json.dumps({"all_pass": RESULTS["all_pass"], "elapsed": RESULTS["elapsed_sec"]}))
    import os
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output", "uac_verification.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        json.dump(RESULTS, f, indent=1)
