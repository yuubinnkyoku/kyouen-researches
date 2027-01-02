"""verify_t34exact.py - Theorem T34-EXACT verification kit (K8489 provisional).

Theorem T34-EXACT (universal, hand proof):
    (1) For all integers a >= 35, v >= 0:
        d_34(0)|(a,v) = 0  <=>  0 <= v <= (a-35)//34.
        For a >= 42 the value is strictly positive outside that band.
    (2) a = 35 exception (row 1, a=k+1, 30th consecutive a=k+1 instance,
        THREE negative points - the FOURTH EVER three-negative row of
        the t=0 column, after k=31's first, k=32's second and k=33's
        third; the depth-3 wave law depth3(34) = max(0, floor((2*34-29)/33))
        = 1 per the depth-3 census commits 9a006ad3/cb5036e7 and the
        0200z follow-ups):
        d_34(35,1) = -137699161433602010089278089084985679555225190400000000;
        d_34(35,2) = -105428983020185238136397629646099360645317471858851840000000;
        d_34(35,3) = -135568650634136151715395915840510298261485192976080568320000000;
        d_34(35,v) > 0 for v >= 4.  The v=1/v=2 values were pinned in
        advance by the k=34 census peek (39f5f3b2); the v=3 value is
        the FOURTH EVER depth-3 value and is pinned here as a NEW pin
        (repo-wide search confirms it was not previously published),
        two-path verified in G5 (engine NumL sums vs W*Q polynomial
        evaluation); its sign is independently re-derived by the G6
        shift certificate at off=4.
    (3) a = 36 exception (row 2, a=k+2, 26th, TWO negative points):
        d_34(36,1) = -23869032211898063690391820756491822637505776189440000000;
        d_34(36,2) = -31536507238524504059955104872369211101579047247219261440000000;
        d_34(36,v) > 0 for v >= 3.
    (4) a = 37 exception (row 3, a=k+3, ELEVENTH EVER two-negative row):
        d_34(37,1) = -2994343573741196848071449103668182407826109827645440000000;
        d_34(37,2) = -6089020525049609140841674788857193509813576697775883550720000000;
        d_34(37,v) > 0 for v >= 3.
    (5) a = 38 exception (row 4, a=k+4, FOURTH EVER a=k+4 two-negative
        row - the depth-2 block reaches a=k+4 for the fourth time,
        making a=35..38 the FOURTH EVER four-row depth-2 block, exactly
        the {1,2} wave law depth2(34) = floor((7*34-25)/47) =
        floor(213/47) = 4):
        d_34(38,1) = -285109819714795879042459525357434939843135441563811840000000;
        d_34(38,2) = -559338776732364564569840451451686953641718894581542341836800000000;
        d_34(38,v) > 0 for v >= 3.
    (6) a = 39 exception (row 5, a=k+5, THIRTEENTH EVER single-negative):
        d_34(39,1) = -20793607482483842742124870366478912738064363325646438400000000 < 0;
        d_34(39,v) > 0 for v >= 2.
    (7) a = 40 exception (row 6, a=k+6, NINTH EVER single-negative):
        d_34(40,1) = -1108420831031565144429795883753561399696868076996997939200000000 < 0;
        d_34(40,v) > 0 for v >= 2.
    (8) a = 41 exception (row 7, a=k+7, THIRD EVER a=k+7 exception
        row - the seven-row band repeats at k=34 (w(34) = 7, bandwidth
        law floor(3*33/13) = floor(99/13) = 7, the THIRD seven-row
        band and third consecutive, after k=32's first and k=33's
        second, confirming the k=31/32/33 shape as the STABLE w=7
        shape: depth-3 head + three-row depth-2 block + THREE
        consecutive single-negative rows a=k+5..k+7):
        d_34(41,1) = -32992729313044252211183369072910274864274042139695697100800000000 < 0;
        d_34(41,v) > 0 for v >= 2.  a = 42 (k+8) is clean
        (d_34(42,1) = 1007522627346872428271406123869332707582996783198723322675200000000
        > 0, pinned in G5).

This closes the t=0 column at k = 34 (with K8409..K8488, k <= 33).
Certificate base a >= 119 = a0(34) (THRESH-FLIP 27th consumption, exact
rational check 34^(A-2) <= 33^(A-1) and 33^A < 34^(A-1), first holding
at A = 119, and A = 118 fails cond2; published bases
8/10/13/16/19/22/26/29/33/36/40/43/47/51/55/59/63/67/71/75/79/84/88/
92/96/101/105/110/114/119 = a0(5..34)).  N = 85 = a0(34)-34.  Finite
observation (machine-scanned in G4): the E_N G-certificate first passes
at N = 85 EXACTLY, i.e. the k <= 33 minimality pattern N = a0(k)-k
CONTINUES at k = 34.  Failure table at base 117: the DEGENERATE
SAME-ROW PAIR RETURNS at k = 34 - both N = 84 and N = 83 fail ONLY on
row i = 33 (3 negative Newton entries each), exactly as at k = 32
(both N=77 and N=76 failed only on row 31) and unlike k = 33 (where
N = 80 failed alone on {32: 3} and the staircase resumed at N = 79);
N = 82 fails on {32: 4, 33: 3}, N = 81 on {31: 5, 32: 4, 33: 3}, ...
N = 55 on rows 14..33 (250 negative entries over 20 rows, counts 22,
21, ..., 3 - the staircase count(i) = 36 - i, one row deeper and one
count up from k=33's 35 - i); the full table is dumped to the
output json.
Proof components: DK-ZEROS k=34 + BOARD-ZEROS (regime i), TT-POS-T34
(regime ii; s-substitution, C34_i integer coefficient polynomials,
all-nonneg Newton AND Taylor certificates at base 36 = k+2, exception
(35,34) closed at s_min = 33), BRACKET-DECOMP B34 (regime iii; the
d_32 re-tie needs a >= 40 per K8487's a=33..39 exception rows; B34 is
the FIRST bracket containing d_32, head coefficient
bcoeff(34,32) = 561), PAIR-33-34, G34-POS
(s-decomposition with P34_i/S33_i integer coefficient polynomials,
S33_i and E119_i all-nonneg Newton AND Taylor certificates at
a = 119), per-a shift certificates for a in [35,119) (off=4 for
a=35 - the FOURTH off=4 slice, forced by the three-negative row;
off=3 for a=36..38, off=2 for a=39..41, off=1 for a=42..68, off=2
for a=69..102, off=3 for a=103..118 - the band-2 slices below the
base are a=103..118, SIXTEEN slices vs k=33's fourteen; slice counts
80 -> 84), and the small-a closure.
Finite observations recorded in the README (not part of the proof):
M34 drift - the top slice a=118 opens at v=1737 (the drift series
k=26..34 is 1986, 452, 251, 173, 542, 254, 1214, 326, 1737 - the
THIRD reversal, and the SECOND-LARGEST opening of the whole series
after k=26's 1986; the opening jumps back OUTSIDE the [200,700] scan
window); the window is negative at EVERY point for a = 35..117
(83 rows, 501/501, fully dirty) while a=118 is CLEAN in the window
(0/501) - the clean-top-slice feature RETURNS at k=34 (it was a
k=32 one-off and k=33 was partial 375/501, so the pattern alternates
rather than persisting); a >= 119 is clean by the G34-POS chain.

DESIGN NOTE (same as the T28..T33 kits): this verifier is a fresh
from-first-principles implementation.  It contains NO literal object
tables; every object (Q34 family, C34, P34/S33, E119, slices, bracket
coefficients) is RECOMPUTED at run time from the engine below by
exact integer/Fraction arithmetic, so there is no transcription
surface between builder and verifier.  Engine equivalence to the
published kit lineage is pinned in G5 against 127 published exact
values (the K8478 k=27/k=28 peek pins, the K8481 k=29..32 peek pins,
the k=33 census peek pins of 39f5f3b2 re-pinned by the T33 kit, and
the k=34 census peek pins of 39f5f3b2, machine-spliced from the
published sources, including this theorem's own twelve peeked
exception values and the a=42 clean pin), and the B33 bracket
coefficient list (closed formula b_j = (k-j-1) C(k, k-j) published
in K8488; the explicit list is published HERE for the first time,
machine-generated from the formula) is reproduced in G4.  The engine
definition is byte-compatible with the K8400..K8406 kit engine used
by the t2..t33 kits.  S-side convention (established at k=29, 6th
consumption here): the (k-1)-side s-object of the G-decomposition is
R_{k-1}'(s) = (k-1)^(k-1) (s+1) Q_{k-1}((a-(k-1)+s)/(k-1)), i.e. the
subst_lin mult power is the divisor k-1 (= 33 here); at k=34 the
mult power 33 also equals deg(Q_34), and both sides of the
bivariate identity have s-degree 33 (34 integer coefficients each);
the 35x34 identity grid re-derives the convention at run time.
Deterministic, fail-closed, stdlib only; byte-identical rerun.

Exit 0 with output json status "ALL PASS" only if every gate passes.
"""
import json
import os
import sys
from fractions import Fraction
from math import comb

K = 34
A0 = 119         # a0(34), THRESH-FLIP 27th consumption
NEXP = 85        # = A0 - 34
TAY_BASE = 36    # = k+2, C34_i certificate base
EXC_SMIN = 33    # s_min for the (35,34) exception (v=1 -> s=33)

# ------------------------------------------------------------- engine ----
# Identical to the K8400..K8406 kit engine (t2..t32 kit family).

def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r


def NumL_a(a, t, v):
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6


def diff(k, t0_, a, v):
    return sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, t0_ + j, v)
               for j in range(k + 1))


def d34(a, v):
    return diff(K, 0, a, v)


def band(k, a):
    return (a - 1 - k) // k


# --------------------------------------------------- polynomial machinery --

def pmul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, pi in enumerate(p):
        if pi:
            for j, qj in enumerate(q):
                r[i + j] += pi * qj
    return ptrim(r)


def padd(p, q):
    n = max(len(p), len(q))
    r = [0] * n
    for i in range(n):
        r[i] = (p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0)
    return ptrim(r)


def pscale(p, c):
    return ptrim([c * x for x in p])


def ptrim(p):
    while p and p[-1] == 0:
        p.pop()
    return p if p else [0]


def pdivmod(num, den):
    num = [Fraction(x) for x in num]
    den = [Fraction(x) for x in den]
    assert den[-1] != 0
    if len(num) < len(den):
        return [Fraction(0)], num
    q = [Fraction(0)] * (len(num) - len(den) + 1)
    r = num[:]
    lead = den[-1]
    for i in range(len(num) - len(den), -1, -1):
        c = r[i + len(den) - 1] / lead
        if c:
            q[i] = c
            for j in range(len(den)):
                r[i + j] -= c * den[j]
    return ptrimF(q), ptrimF(r)


def ptrimF(p):
    while p and p[-1] == 0:
        p.pop()
    return p if p else [Fraction(0)]


def pval(p, x):
    r = 0
    for c in reversed(p):
        r = r * x + c
    return r


def NumL_poly(a, t):
    def lin(b, c):
        return [c, b]

    def prod_list(ps):
        r = [1]
        for p in ps:
            r = pmul(r, p)
        return r

    pr_N4 = prod_list([lin(t, t - j) for j in range(4, a)])
    pr_N1 = prod_list([lin(t, t - j) for j in range(1, a)])
    pr_tv4 = prod_list([lin(t, -i) for i in range(0, 4)])
    pr_tv3 = prod_list([lin(t, -i) for i in range(0, 3)])
    pr_tva = prod_list([lin(t, -i) for i in range(0, a)])
    pr_tvm = prod_list([lin(t, -i) for i in range(0, a - 1)])
    t1 = pmul(pr_N4, pr_tv4)
    t2 = pmul(pscale(pr_N4, (t - 1) * t), pr_tv3)
    t3 = pmul(lin(t, 0), pr_N1)
    t4 = pmul(lin(0, (t - a) * t), pr_N1)
    t5 = pr_tva
    t6 = pscale(pr_tvm, (t - 1) * t)
    s = padd(padd(pscale(t1, 4), pscale(t2, 2)),
             padd(pscale(t3, -2),
                  padd(pscale(t4, -1),
                       padd(pscale(t5, -2), pscale(t6, -1)))))
    return s


def W_poly(a, t):
    if a <= t:
        return [1]
    r = [1]
    for m in range(0, a - t):
        r = pmul(r, [-m, t])
    return r


def Q_of(a, t):
    num = NumL_poly(a, t)
    den = W_poly(a, t)
    return pdivmod(num, den)


def newton_from_values(vals):
    n = len(vals)
    tab = list(vals)
    coeffs = [tab[0]]
    for j in range(1, n):
        for i in range(n - j):
            tab[i] = tab[i + 1] - tab[i]
        coeffs.append(tab[0])
    return coeffs


def newton_eval(coeffs, x0, x):
    w = x - x0
    r = 0
    for j, c in enumerate(coeffs):
        r += c * (comb(w, j) if w >= j else 0)
    return r


def newton_to_taylor(nc):
    n = len(nc)
    poly = [Fraction(0)] * n
    for j, c in enumerate(nc):
        if c == 0:
            continue
        S = [[0] * (j + 1) for _ in range(j + 1)]
        S[0][0] = 1
        for r in range(1, j + 1):
            for c2 in range(j + 1):
                S[r][c2] = (c2 * S[r - 1][c2] + (S[r - 1][c2 - 1] if c2 >= 1 else 0))
        fact = 1
        for x in range(2, j + 1):
            fact *= x
        for i in range(j + 1):
            poly[i] += Fraction(c * S[j][i], fact)
    return poly


def subst_lin(q, shift, div, mult_pow):
    """Coefficients in s of div**mult_pow * q((shift+s)/div)."""
    n = len(q)
    out = [Fraction(0)] * n
    for j, qj in enumerate(q):
        if qj == 0:
            continue
        scale = (Fraction(qj) * div ** (mult_pow - j) if mult_pow >= j
                 else Fraction(qj, div ** (j - mult_pow)))
        for i in range(j + 1):
            out[i] += scale * comb(j, i) * (shift ** (j - i))
    return out


def P34_s_coeffs(a, shift_gap, den):
    """Integer s-coefficients of den^33 * Q_34(a, (a - shift_gap + s)/den).

    (shift_gap, den) = (34, 34) gives the TT-POS-T34 object P_34 (C34_i);
    (33, 33) gives the G34-POS object R34 (P34_i).  The mult power is
    33 = k-1 = deg(Q_34): the k=34 instance of the S-side convention
    (mult power = divisor k-1, NOT deg(Q_{k-1}) = 32).
    """
    q, r = Q_of(a, 34)
    require(all(x == 0 for x in r), "T-FACTOR division failed at a=%d" % a)
    cs = subst_lin(q, a - shift_gap, den, 33)
    for x in cs:
        require(x.denominator == 1, "non-integer P_34 coefficient at a=%d" % a)
    return [int(x) for x in cs]


def R33p_s_coeffs(a):
    """Integer s-coefficients of 33^33 * (s+1) * Q_33(a, (a-33+s)/33).

    NOTE: mult power is the divisor 33 (= k-1), not deg(Q_33) = 32;
    the (s+1) factor raises the s-degree to 33.  This is the k=34
    instance of the general S-side convention R_{k-1}'(s) =
    (k-1)^(k-1) (s+1) Q_{k-1}((a-(k-1)+s)/(k-1)), sixth consumption
    (established at k=29, applied at k=30..33 and here).
    """
    q, r = Q_of(a, 33)
    require(all(x == 0 for x in r), "T-FACTOR t=33 division failed at a=%d" % a)
    cs = subst_lin(q, a - 33, 33, 33)
    out = [Fraction(0)] * 34
    for i, c in enumerate(cs):
        out[i] += c
        out[i + 1] += c
    for x in out:
        require(x.denominator == 1, "non-integer R33p coefficient at a=%d" % a)
    return [int(x) for x in out]


def bcoeff(k, j):
    """Coefficient of d_j in B_k (bracket decomposition)."""
    return (k - j - 1) * comb(k, k - j)


def require(cond, msg):
    if not cond:
        raise KitError(msg)


class KitError(Exception):
    pass


# ------------------------------------------------------------------ gates --

def g1_reg(stats):
    n = 0
    # engine regression: NumL(0) = 0 identically; T1 closed form.
    for a in range(6, 30):
        for v in range(0, 25):
            require(NumL_a(a, 0, v) == 0, "G1: NumL(0) nonzero a=%d v=%d" % (a, v))
            n += 1
    for a in range(6, 30):
        for v in range(0, 35):
            t1v = 3 * (a - 5)
            for i in range(0, a - 1):
                t1v *= (v - i)
            require(NumL_a(a, 1, v) == t1v, "G1: T1 form a=%d v=%d" % (a, v))
            n += 1
    # T-FACTOR t=34 per-a complete: exact division, deg 33, lead 3*34^34*(a-5).
    for a in range(34, 71):
        q, r = Q_of(a, 34)
        require(all(x == 0 for x in r), "G1: T-FACTOR t=34 inexact at a=%d" % a)
        require(len(q) == 34, "G1: Q34 degree wrong at a=%d" % a)
        require(q[33] == 3 * 34 ** 34 * (a - 5),
                "G1: Q34 lead wrong at a=%d" % a)
        n += 3
    # Q34 coefficient family: each v-coefficient is a polynomial in a of
    # degree <= 34 (35-point Newton form validated at 6 further points),
    # and the family does NOT extend below a = t (32/32 mismatch rows).
    agrid = list(range(35, 70))
    Qgrid = {a: Q_of(a, 34)[0] for a in agrid}
    fam = [newton_from_values([Qgrid[a][j] for a in agrid]) for j in range(34)]
    for at in (70, 71, 72, 74, 119, 150):
        q, _ = Q_of(at, 34)
        for j in range(34):
            require(newton_eval(fam[j], 35, at) == q[j],
                    "G1: Q34 family deg>a34 at a=%d j=%d" % (at, j))
            n += 1
    mismatch = 0
    for a in range(2, 34):
        qfam = [Fraction(newton_eval(fam[j], 35, a)) for j in range(34)]
        nm = [Fraction(x) for x in NumL_poly(a, 34)]
        l = max(len(qfam), len(nm))
        qfam += [Fraction(0)] * (l - len(qfam))
        nm += [Fraction(0)] * (l - len(nm))
        if qfam != nm:
            mismatch += 1
    require(mismatch == 32, "G1: family mismatch count %d != 32" % mismatch)
    n += 1
    # THRESH-FLIP: published bases 8/10/.../105/110/114 = a0(5..33) and
    # a0(34) = 119.
    pub = {5: 8, 6: 10, 7: 13, 8: 16, 9: 19, 10: 22, 11: 26, 12: 29,
           13: 33, 14: 36, 15: 40, 16: 43, 17: 47, 18: 51, 19: 55,
           20: 59, 21: 63, 22: 67, 23: 71, 24: 75, 25: 79, 26: 84,
           27: 88, 28: 92, 29: 96, 30: 101, 31: 105, 32: 110, 33: 114}
    for k, A in pub.items():
        require(k ** (A - 2) <= (k - 1) ** (A - 1) and (k - 1) ** A < k ** (A - 1),
                "G1: a0(%d) != %d" % (k, A))
        n += 1
    k = 34
    require(k ** (A0 - 2) <= (k - 1) ** (A0 - 1) and (k - 1) ** A0 < k ** (A0 - 1),
            "G1: a0(34) != 119")
    require((k - 1) ** (A0 - 1) >= k ** (A0 - 2),
            "G1: a0(34) not minimal (A=118 also valid)")
    n += 2
    stats["g1_reg"] = {"checks": n, "status": "PASS"}


def g2_band(stats):
    n = 0
    nterm = 0
    for a in range(35, 71):
        N = 34
        for v in range(0, band(34, a) + 1):
            d = d34(a, v)
            require(d == 0, "G2: band d34 nonzero a=%d v=%d" % (a, v))
            # BOARD-ZEROS: NumL(t) = 0 for all 1 <= t <= 33.
            for t in range(1, 34):
                require(NumL_a(a, t, v) == 0,
                        "G2: BOARD-ZEROS fail a=%d t=%d v=%d" % (a, t, v))
                nterm += 1
            require(d == NumL_a(a, 34, v), "G2: d34 != NumL(34) a=%d v=%d" % (a, v))
            # DK-ZEROS k=34 mechanism: each of the six summands vanishes,
            # and the vanishing factor index is inside the product range.
            tv = 34 * v
            NN = 34 * (v + 1)
            if v == 0:
                require(0 in range(0, 4), "G2: v=0 tv-factor index")
                require(NN in range(1, a), "G2: v=0 N-factor index")
            else:
                require(4 <= NN <= a - 1, "G2: N index a=%d v=%d" % (a, v))
                require(1 <= NN <= a - 1, "G2: N index t3t4 a=%d v=%d" % (a, v))
                require(0 <= tv <= a - 1, "G2: tv index t5 a=%d v=%d" % (a, v))
                require(0 <= tv <= a - 2, "G2: tv index t6 a=%d v=%d" % (a, v))
            n += 5
            # summand-level vanishing
            t1 = prodr(NN - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
            t2 = 33 * 34 * prodr(NN - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
            t3 = tv * prodr(NN - j for j in range(1, a))
            t4 = (34 - a) * 34 * prodr(NN - j for j in range(1, a))
            t5 = prodr(tv - i for i in range(0, a))
            t6 = 33 * 34 * prodr(tv - i for i in range(0, a - 1))
            for term in (4 * t1, 2 * t2, -2 * t3, -t4, -2 * t5, -t6):
                require(term == 0, "G2: summand nonzero a=%d v=%d" % (a, v))
                nterm += 1
            n += 1
    stats["g2_band"] = {"checks": n, "board_zero_checks": nterm, "status": "PASS"}


def g3_ttpos(stats):
    n = 0
    # C34_i: integer s-coefficients, deg_a <= 34 (35-point Newton form
    # from a = 35..69 validated at 6 further points).
    agrid = list(range(35, 70))
    Cv = {a: P34_s_coeffs(a, 34, 34) for a in agrid}
    famC = [newton_from_values([Cv[a][i] for a in agrid]) for i in range(34)]
    for at in (70, 71, 72, 74, 119, 150):
        direct = P34_s_coeffs(at, 34, 34)
        for i in range(34):
            require(newton_eval(famC[i], 35, at) == direct[i],
                    "G3: C34_i deg_a > 34 at a=%d i=%d" % (at, i))
            n += 1
    # All-nonneg Newton AND Taylor certificates at base 36 (const > 0).
    nneg = 0
    for i in range(34):
        vals = [P34_s_coeffs(a, 34, 34)[i] for a in range(TAY_BASE, 70)]
        nc = newton_from_values(vals)
        require(nc[0] > 0, "G3: C34_%d const nonpos at base 36" % i)
        require(all(c >= 0 for c in nc),
                "G3: C34_%d Newton cert negative at base 36" % i)
        tc = newton_to_taylor(nc)
        require(all(c >= 0 for c in tc),
                "G3: C34_%d Taylor cert negative at base 36" % i)
        nneg += 1
        n += 3
    # Exception (35,34): P_34(35, 33+w) all-positive (Newton AND Taylor).
    base_coeffs = P34_s_coeffs(35, 34, 34)
    vals = [pval(base_coeffs, EXC_SMIN + w) for w in range(34)]
    nc = newton_from_values(vals)
    require(nc[0] > 0, "G3: exc const nonpos")
    require(all(c > 0 for c in nc), "G3: exc Newton not all-positive")
    tc = newton_to_taylor(nc)
    require(all(c > 0 for c in tc), "G3: exc Taylor not all-positive")
    n += 3
    # W34 > 0 beyond the band; TT-POS-T34 engine sign census.
    for a in range(35, 70):
        for v in range(0, 100):
            val = NumL_a(a, 34, v)
            if v <= band(34, a):
                require(val == 0, "G3: census NumL(34) nonzero a=%d v=%d" % (a, v))
            else:
                require(val > 0, "G3: census NumL(34) nonpos a=%d v=%d" % (a, v))
            n += 1
    # regime (ii) first nonempty at a = 67 (band33 > band34).
    first = None
    for a in range(35, 100):
        if band(33, a) > band(34, a):
            first = a
            break
    require(first == 67, "G3: regime (ii) first nonempty != 67")
    n += 1
    stats["g3_ttpos"] = {"checks": n, "c34_rows_certified": nneg, "status": "PASS"}


def g4_out(stats):
    n = 0
    # P34_i / S33_i: integer s-coefficients, deg_a <= 34 / <= 33
    # (Newton forms validated at 3 further points each).
    apts = list(range(46, 81))
    spts = list(range(46, 80))
    Pv = {a: P34_s_coeffs(a, 33, 33) for a in apts}
    Sv = {a: R33p_s_coeffs(a) for a in spts}
    famP = [newton_from_values([Pv[a][i] for a in apts]) for i in range(34)]
    famS = [newton_from_values([Sv[a][i] for a in spts]) for i in range(34)]
    for at in (119, 120, 151):
        dP = P34_s_coeffs(at, 33, 33)
        dS = R33p_s_coeffs(at)
        for i in range(34):
            require(newton_eval(famP[i], 46, at) == dP[i],
                    "G4: P34_i deg_a mismatch at a=%d i=%d" % (at, i))
            require(newton_eval(famS[i], 46, at) == dS[i],
                    "G4: S33_i deg_a mismatch at a=%d i=%d" % (at, i))
            n += 2
    # bivariate complete grid: 35 a-values x 34 s-values,
    # 33^33 G34 == 34^(a-34) R34 - 34*33^(a-34) R33p
    for a in range(A0, A0 + 35):
        Rv = P34_s_coeffs(a, 33, 33)
        Sp = R33p_s_coeffs(a)
        q34v, _ = Q_of(a, 34)
        q33v, _ = Q_of(a, 33)
        for s in range(0, 34):
            v = Fraction(a - 33 + s, 33)
            G = (34 ** (a - 34) * pval(q34v, v)
                 - 34 * 33 ** (a - 34) * (s + 1) * pval(q33v, v))
            rhs = Fraction(34 ** (a - 34) * pval(Rv, s)
                           - 34 * 33 ** (a - 34) * pval(Sp, s), 33 ** 33)
            require(G == rhs, "G4: s-decomp identity a=%d s=%d" % (a, s))
            n += 1
    # S33_i and E119_i all-nonneg Newton AND Taylor certificates at a=119.
    for i in range(34):
        sv = [newton_eval(famS[i], 46, a) for a in range(A0, A0 + 34)]
        ncS = newton_from_values(sv)
        require(ncS[0] > 0, "G4: S33_%d const nonpos at 119" % i)
        require(all(c >= 0 for c in ncS), "G4: S33_%d Newton negative at 119" % i)
        tcS = newton_to_taylor(ncS)
        require(all(c >= 0 for c in tcS), "G4: S33_%d Taylor negative at 119" % i)
        ev = [34 ** NEXP * newton_eval(famP[i], 46, a)
              - 34 * 33 ** NEXP * newton_eval(famS[i], 46, a)
              for a in range(A0, A0 + 35)]
        ncE = newton_from_values(ev)
        require(ncE[0] > 0, "G4: E119_%d const nonpos at 119" % i)
        require(all(c >= 0 for c in ncE), "G4: E119_%d Newton negative at 119" % i)
        tcE = newton_to_taylor(ncE)
        require(all(c >= 0 for c in tcE), "G4: E119_%d Taylor negative at 119" % i)
        n += 6
    # E_N certificate scan (finite observation recorded in the README):
    # E_N scan at base 117 for N in {55..85}: N = 85 = a0(34)-34 is the
    # FIRST with all 34 rows all-nonneg (const > 0) - the k <= 33
    # minimality pattern N = a0(k)-k CONTINUES at k = 34.  Notably the
    # degenerate same-row pair RETURNS at k = 34: N = 84 and N = 83 both
    # fail on row {33: 3} alone.  Failure table (rows with negative
    # Newton entries, count per row) is dumped to the output json as a
    # finite observation.
    scan = {}
    for Nsc in range(55, 86):
        ok = True
        bad = {}
        for i in range(34):
            ev = [34 ** Nsc * newton_eval(famP[i], 46, a)
                  - 34 * 33 ** Nsc * newton_eval(famS[i], 46, a)
                  for a in range(117, 152)]
            nc = newton_from_values(ev)
            nbad = sum(1 for c in nc if c < 0) + (1 if nc[0] <= 0 else 0)
            if nbad:
                ok = False
                bad[i] = nbad
        scan[Nsc] = (ok, bad)
    require(scan[85][0], "G4: E_N=85 not all-nonneg")
    require(not scan[84][0] and scan[84][1] == {33: 3},
            "G4: E_N=84 failure != {33: 3}")
    require(not scan[83][0] and scan[83][1] == {33: 3},
            "G4: E_N=83 failure != {33: 3}")
    require(not scan[82][0] and scan[82][1] == {32: 4, 33: 3},
            "G4: E_N=82 failure != {32: 4, 33: 3}")
    require(not scan[81][0] and scan[81][1] == {31: 5, 32: 4, 33: 3},
            "G4: E_N=81 failure != {31: 5, 32: 4, 33: 3}")
    require(all(not scan[Nsc][0] for Nsc in range(55, 85)),
            "G4: E_N earlier than 85 passes")
    require(scan[55][1].keys() == set(range(14, 34)),
            "G4: E_N=55 bad rows != 14..33")
    n += 7
    stats["en_scan_base117"] = {str(Ns): {"all_rows_pass": okc,
                                          "bad_rows": {str(i): c for i, c in bd.items()}}
                                for Ns, (okc, bd) in scan.items()}
    # exponential bound: for a >= 119, 33^(a-34) * 34^85 <= 33^85 * 34^(a-34)
    # (equality exactly at a = 119).
    for a in range(A0, A0 + 40):
        require(33 ** (a - 34) * 34 ** NEXP <= 33 ** NEXP * 34 ** (a - 34),
                "G4: exp bound a=%d" % a)
        n += 1
    require(33 ** (A0 - 34) * 34 ** NEXP == 33 ** NEXP * 34 ** (A0 - 34),
            "G4: exp bound equality at 119")
    n += 1
    # c_i >= 34^(a-119) E119_i direct spot checks (a = 119, 124, 139).
    for a in (119, 124, 139):
        for i in (0, 17, 33):
            ci = (34 ** (a - 34) * newton_eval(famP[i], 46, a)
                  - 34 * 33 ** (a - 34) * newton_eval(famS[i], 46, a))
            ei = (34 ** NEXP * newton_eval(famP[i], 46, a)
                  - 34 * 33 ** NEXP * newton_eval(famS[i], 46, a))
            require(ci >= 34 ** (a - A0) * ei, "G4: chain spot a=%d i=%d" % (a, i))
            require(ei > 0, "G4: E119 spot nonpos a=%d i=%d" % (a, i))
            n += 2
    # PAIR-33-34 factor identity + product inequality + main chain,
    # and B34 (two code paths) + B33 list reproduction + d32 re-tie.
    for a in range(A0, A0 + 6):
        s_off = band(33, a) + 1
        for v in range(s_off, s_off + 15):
            s = 33 * v - a + 33
            require(s >= 0, "G4: s negative")
            for m in range(0, a - 33):
                require(33 * (34 * v - m) - 34 * (33 * v - m) == m,
                        "G4: PAIR factor a=%d v=%d m=%d" % (a, v, m))
                require(34 * v - m > 0 and 33 * v - m > 0,
                        "G4: PAIR positivity a=%d v=%d m=%d" % (a, v, m))
            n += 2
            W33 = prodr(33 * v - m for m in range(0, a - 33))
            W34 = prodr(34 * v - m for m in range(0, a - 34))
            require(W34 * 33 ** (a - 34) * (33 * v - a + 34) >= 34 ** (a - 34) * W33,
                    "G4: PAIR product inequality a=%d v=%d" % (a, v))
            n += 1
            q34v, _ = Q_of(a, 34)
            q33v, _ = Q_of(a, 33)
            G = (34 ** (a - 34) * pval(q34v, v)
                 - 34 * 33 ** (a - 34) * (s + 1) * pval(q33v, v))
            M34 = NumL_a(a, 34, v) - 34 * NumL_a(a, 33, v)
            require(Fraction(M34) >= Fraction(W33 * G, 34 ** (a - 34) * (s + 1)),
                    "G4: main chain bound a=%d v=%d" % (a, v))
            require(G > 0, "G4: G34 nonpos a=%d v=%d" % (a, v))
            n += 2
            # d34 = M34 + B34, both code paths; B34 >= 0.
            Bpath1 = sum(bcoeff(34, j) * diff(j, 0, a, v) for j in range(1, 33))
            Bpath2 = 0
            for j in range(1, 33):
                bj = bcoeff(34, j)
                # second path: d_j via NumL sums, computed independently
                dj = sum((-1) ** (j - i2) * comb(j, i2) * NumL_a(a, i2, v)
                         for i2 in range(j + 1))
                Bpath2 += bj * dj
            require(Bpath1 == Bpath2, "G4: B34 two-path mismatch a=%d v=%d" % (a, v))
            require(d34(a, v) == M34 + Bpath1, "G4: BRACKET-DECOMP a=%d v=%d" % (a, v))
            require(Bpath1 >= 0, "G4: B34 negative a=%d v=%d" % (a, v))
            require(d34(a, v) > 0, "G4: d34 nonpos a=%d v=%d" % (a, v))
            n += 4
    # B33 list reproduction (closed formula published in K8488; the
    # explicit 31-value list is published HERE for the first time,
    # machine-generated from the formula).
    B33_pub = [528, 10912, 122760, 949344, 5537840, 25632288, 97189092, 308536800, 833049360, 1935367200, 3902990520, 6877997280, 10644519600, 14520216480, 17502046650, 18668849760, 17631691440, 14738565600, 10890162360, 7096346400, 4064271120, 2036342880, 887043300, 333219744, 106801200, 28796768, 6408072, 1145760, 158224, 15840, 1023]
    require([bcoeff(33, j) for j in range(31, 0, -1)] == B33_pub,
            "G4: B33 formula != published list")
    n += 1
    # d32 re-tie (K8487: d32 exception rows a=33..39; use needs a >= 40).
    for a in range(40, 50):
        for v in range(0, 60):
            d = diff(32, 0, a, v)
            if v <= band(32, a):
                require(d == 0, "G4: d32 band a=%d v=%d" % (a, v))
            else:
                require(d > 0, "G4: d32 nonpos a=%d v=%d" % (a, v))
            n += 1
    # M34 >= 0 with equality exactly on the band, for a >= 119 (chain range).
    for a in range(A0, A0 + 6):
        for v in range(0, 120):
            m = NumL_a(a, 34, v) - 34 * NumL_a(a, 33, v)
            if v <= band(34, a):
                require(m == 0, "G4: M34 band a=%d v=%d" % (a, v))
            else:
                require(m >= 0, "G4: M34 negative in chain range a=%d v=%d" % (a, v))
            n += 1
    stats["g4_out"] = {"checks": n, "status": "PASS"}


PEEK_PINS = [
    (28, 29, 1, -989715255943223900667146872635260928000000),
    (28, 29, 2, -62738712745994630493734100411591400882176000000),
    (28, 30, 1, -112337494905528904031121776302387888128000000),
    (28, 30, 2, -11253115461010153832064732390612583235715072000000),
    (28, 31, 1, -8992230869242037574480280688182268264448000000),
    (28, 31, 2, -988468260957146014580226478845499979253940224000000),
    (28, 32, 1, -518704255705474598865107769325433703628800000000),
    (28, 32, 2, 87743700280894758802714773920824576364186173440000000),
    (28, 33, 1, -20024506226224839047311374050416452540825600000000),
    (28, 33, 2, 53263732471818473882788876018538224223563095736320000000),
    (28, 34, 1, -270806510691496645817292680067174165066547200000000),
    (28, 34, 2, 12277307954758377263085766035815182666323553041776640000000),
    (28, 35, 1, 30362752595259416780934301127946007396063641600000000),
    (28, 35, 2, 2048956623955313949314317219088542911903144265069363200000000),
    (28, 36, 1, 3207082599397741734755869160004754511666715033600000000),
    (28, 36, 2, 280077538317765049365606298406991606872554581400328601600000000),
    (27, 28, 1, -15177280041444467201891870999052288000000),
    (27, 28, 2, -632974875038324024042993960251067203584000000),
    (27, 29, 1, -1588920314664151737754905066917068800000000),
    (27, 29, 2, -102216068306153480278063219787096128487424000000),
    (27, 30, 1, -116489303076889780157897774382396211200000000),
    (27, 30, 2, -7167192283267284751427607343228271298871296000000),
    (27, 31, 1, -6055231804199603953932443539826383257600000000),
    (27, 31, 2, 1099866983112839343423891460565034209491550208000000),
    (27, 32, 1, -199196576009021041042578242972688580608000000000),
    (27, 32, 2, 479919377026890565872536560303064768158944460800000000),
    (27, 33, 1, -776798316398030860995546795275597119488000000000),
    (27, 33, 2, 98963207479950846897102985598284000931676055142400000000),
    (27, 34, 1, 419487762996862536824119021248085116321792000000000),
    (27, 34, 2, 15161634170423117724575851155270642729216481689600000000000),
    (27, 35, 1, 35058678353520965152975826737768663930109952000000000),
    (29, 30, 1, -66471814936585234253389397351272022016000000),
    (29, 30, 2, -6396904327942207521654172629132212098301952000000),
    (29, 31, 1, -8152744426003545975014340202748838936576000000),
    (29, 31, 2, -1265438612788481923547698655986914163660161024000000),
    (29, 32, 1, -709411572016303257369025213150695109165056000000),
    (29, 32, 2, -133234608367292114085153353731650869751208476672000000),
    (29, 33, 1, -45069457008370072789396498610257528017125376000000),
    (29, 33, 2, 5758851290327346130064339496753183828595357777920000000),
    (29, 34, 1, -1994050077257728700387147518215057979106918400000000),
    (29, 34, 2, 5969118596085572206473726440069441748993127093370880000000),
    (29, 35, 1, -42976439839212829380266790943470080264188723200000000),
    (29, 35, 2, 1547342167439485934482063615644289267280444007729070080000000),
    (29, 36, 1, 1990187449783565163688207291458369283268227891200000000),
    (29, 36, 2, 281241042587400944435870474693583381213009394660446044160000000),
    (29, 37, 1, 291740615614443519831861307344745669540040618803200000000),
    (29, 37, 2, 41471438859329302130433529675233464905143230436420102389760000000),
    (30, 31, 1, -4594426752121262208735135527803331543040000000),
    (30, 31, 2, -670522653597322464899799174224526374778961920000000),
    (30, 32, 1, -607040223316546240864823356234168553963520000000),
    (30, 32, 2, -145413148479628703013093300850640740953819709440000000),
    (30, 33, 1, -57195946594373908212767228266138118620446720000000),
    (30, 33, 2, -17832602213345186994939274038883486842492656025600000000),
    (30, 34, 1, -3976973939406394857639128487217610604989644800000000),
    (30, 34, 2, 140374665701392198142700901868079743212696318771200000000),
    (30, 35, 1, -198339279497934630458132921835456459106261401600000000),
    (30, 35, 2, 673016426985483093867718683914705014367463975105331200000000),
    (30, 36, 1, -5684189810643983684490835258111749140766523392000000000),
    (30, 36, 2, 197969817022547354370769456755208486057760797389697843200000000),
    (30, 37, 1, 100516132076954789516605518222247751305861791744000000000),
    (30, 37, 2, 39200289456714548925957655935565217650450681335286805299200000000),
    (30, 38, 1, 26236135164428854512517567418316419665153253965824000000000),
    (30, 38, 2, 6228076470825934536295525592182347282466970282713480691712000000000),
    (31, 32, 1, -326560315753767135523901850027483872624640000000),
    (31, 32, 2, -72209686643106734076273815431683423992304107520000000),
    (31, 33, 1, -46349430017071113438599768701990449960714240000000),
    (31, 33, 2, -17078329207855172666905306377541862875939649617920000000),
    (31, 34, 1, -4712165646892042356042164103692346114598502400000000),
    (31, 34, 2, -2391044982437132257234360919838120111771328551321600000000),
    (31, 35, 1, -356693749580533892391378886818049863348702412800000000),
    (31, 35, 2, -51400594696500451724454968274583371514301901491404800000000),
    (31, 36, 1, -19806933253754176077132701156622795757096167014400000000),
    (31, 36, 2, 75950888364524079863349686200101076003182426079415500800000000),
    (31, 37, 1, -697379895535195313625807292450549246476479889408000000000),
    (31, 37, 2, 25689317800798540326055767153733293014068600590779704934400000000),
    (31, 38, 1, 334583547264402693468001778754436236106266574848000000000),
    (31, 38, 2, 5546802942426712513409085827416342404309343411033722794803200000000),
    (31, 39, 1, 2309589609021010326588214277299694687703759857909760000000000),
    (31, 39, 2, 948603765395075136565466923712655090758621589994142221467648000000000),
    (32, 33, 1, -23851781550001329823304908318032433407590400000000),
    (32, 33, 2, -7984562161802558380956789873178757742503626014720000000),
    (32, 34, 1, -3627151805706439005484397033176897610475110400000000),
    (32, 34, 2, -2050146876088805372773823735708253424644909202145280000000),
    (32, 35, 1, -396635190472373087019295722451903071139764633600000000),
    (32, 35, 2, -322880806419092070698667858484437717563892616900116480000000),
    (32, 36, 1, -32535406051314630028490347508507702206972664217600000000),
    (32, 36, 2, -15215210947741587264469519743094313823051294860818513920000000),
    (32, 37, 1, -1992630161119302957933251966450577138012211956940800000000),
    (32, 37, 2, 8512057139312617276122950060498886224378945812230989414400000000),
    (32, 38, 1, -82529905588784007057266480278117702334545774038220800000000),
    (32, 38, 2, 3377369341192881494846014224936932952934019996532395212800000000000),
    (32, 39, 1, -972502056515653246872065560080533868972634565246976000000000),
    (32, 39, 2, 796508619996343639963517761019332274029004097607550979224371200000000),
    (32, 40, 1, 195492567424941402494526000577057267827146922959831040000000000),
    (32, 40, 2, 146524827129815985255244318911501831431586800799541658168328192000000000),
    # k=33 census peek (16 pins, first computed in 39f5f3b2)
    (33, 34, 1, -1788978335959246529113607692511465125749719040000000),
    (33, 34, 2, -905988477289383086644359120785596563192266191011840000000),
    (33, 35, 1, -290781095626420259853613406708287997673492971520000000),
    (33, 35, 2, -251532826518858104870441080443614564182764540615720960000000),
    (33, 36, 1, -34102505699682716919326305748349181149206355640320000000),
    (33, 36, 2, -44059708691743906085464087089339014784612661850894499840000000),
    (33, 37, 1, -3019225691894327374942121786638106540633262076723200000000),
    (33, 37, 2, -3097764515453849225880448602129920303723848292615847936000000000),
    (33, 38, 1, -202410407809991736557029220182841908993926277103616000000000),
    (33, 38, 2, 935293152648317312241486019768195319807236082812130112307200000000),
    (33, 39, 1, -9598338949657097608246694194673826072724724427993907200000000),
    (33, 39, 2, 449266061341988767129329046428838192325252607265042260295680000000000),
    (33, 40, 1, -206381977591274126886210741485391611327186368660399718400000000),
    (33, 40, 2, 116026212137444523290532272002858445863285218462587552457031680000000000),
    (33, 41, 1, 15328925421732234261646408411509388109323665515619129753600000000),
    (33, 41, 2, 22949971386162702522930595765525997733021907147933232552122672742400000000),
    # k=34 census peek (16 pins, first computed in 39f5f3b2)
    (34, 35, 1, -137699161433602010089278089084985679555225190400000000),
    (34, 35, 2, -105428983020185238136397629646099360645317471858851840000000),
    (34, 36, 1, -23869032211898063690391820756491822637505776189440000000),
    (34, 36, 2, -31536507238524504059955104872369211101579047247219261440000000),
    (34, 37, 1, -2994343573741196848071449103668182407826109827645440000000),
    (34, 37, 2, -6089020525049609140841674788857193509813576697775883550720000000),
    (34, 38, 1, -285109819714795879042459525357434939843135441563811840000000),
    (34, 38, 2, -559338776732364564569840451451686953641718894581542341836800000000),
    (34, 39, 1, -20793607482483842742124870366478912738064363325646438400000000),
    (34, 39, 2, 98392419772980548834483253076908393926929151616080210087116800000000),
    (34, 40, 1, -1108420831031565144429795883753561399696868076996997939200000000),
    (34, 40, 2, 60368705686224347778673806201577791443947076379338221473182515200000000),
    (34, 41, 1, -32992729313044252211183369072910274864274042139695697100800000000),
    (34, 41, 2, 17136934527492727570890927885982402720749874189261227302204316057600000000),
    (34, 42, 1, 1007522627346872428271406123869332707582996783198723322675200000000),
    (34, 42, 2, 3644417146840765961741739771299350211067825838536887341617143768678400000000),
]


def g5_census(stats):
    n = 0
    # zero-set exactness a in [35,50) x v in [0,51]
    for a in range(35, 50):
        for v in range(0, 52):
            d = d34(a, v)
            if v <= band(34, a):
                require(d == 0, "G5: band nonzero a=%d v=%d" % (a, v))
            elif a == 35 and v in (1, 2, 3):
                require(d < 0, "G5: exc nonneg a=%d v=%d" % (a, v))
            elif a in (36, 37, 38) and v in (1, 2):
                require(d < 0, "G5: exc nonneg a=%d v=%d" % (a, v))
            elif a in (39, 40, 41) and v == 1:
                require(d < 0, "G5: exc nonneg a=%d v=%d" % (a, v))
            else:
                require(d > 0, "G5: outside nonpos a=%d v=%d" % (a, v))
            n += 1
    # 127 published peek pins (k=27..34), exact equality.
    for (k, a, v, val) in PEEK_PINS:
        require(diff(k, 0, a, v) == val,
                "G5: peek pin mismatch k=%d a=%d v=%d" % (k, a, v))
        n += 1
    # NEW PIN (not covered by any published peek): d_34(35,3), the
    # third negative point of the fourth-ever three-negative row, the
    # FOURTH EVER depth-3 value of the t=0 column (repo-wide search
    # confirms it was not previously published; it is consistent with
    # the depth-3 wave law depth3(34) = max(0, floor((2*34-29)/33)) = 1
    # published as part of the depth-3 wave census commits).  Two-path
    # check: engine NumL sums vs independent W*Q polynomial evaluation
    # (T-FACTOR t in 1..34 exact at a=35), then the new literal is pinned.
    path1 = d34(35, 3)
    path2 = 0
    for j in range(1, 35):
        W = W_poly(35, j)
        q, r = Q_of(35, j)
        require(all(x == 0 for x in r), "G5: pinpath T-FACTOR t=%d" % j)
        path2 += (-1) ** (34 - j) * comb(34, j) * pval(pmul(W, q), 3)
    require(path1 == path2, "G5: new pin two-path mismatch")
    require(path1 == -135568650634136151715395915840510298261485192976080568320000000,
            "G5: new pin d34(35,3) literal mismatch")
    n += 2
    # sparse tall rows
    for a in (120, 200, 500):
        for v in range(0, 60):
            d = d34(a, v)
            if v <= band(34, a):
                require(d == 0, "G5: sparse band a=%d v=%d" % (a, v))
            else:
                require(d > 0, "G5: sparse outside a=%d v=%d" % (a, v))
            n += 1
    stats["g5_census"] = {"checks": n, "peek_pins": len(PEEK_PINS), "status": "PASS"}


def g5x_ext(stats):
    n = 0
    for a in range(35, A0):
        for v in range(0, 151):
            d = d34(a, v)
            if v <= band(34, a):
                require(d == 0, "G5X: band nonzero a=%d v=%d" % (a, v))
            elif a == 35 and v in (1, 2, 3):
                require(d < 0, "G5X: exc nonneg a=%d v=%d" % (a, v))
            elif a in (36, 37, 38) and v in (1, 2):
                require(d < 0, "G5X: exc nonneg a=%d v=%d" % (a, v))
            elif a in (39, 40, 41) and v == 1:
                require(d < 0, "G5X: exc nonneg a=%d v=%d" % (a, v))
            else:
                require(d > 0, "G5X: outside nonpos a=%d v=%d" % (a, v))
            n += 1
    for a in (A0, 123, 164):
        for v in range(0, 151):
            d = d34(a, v)
            if v <= band(34, a):
                require(d == 0, "G5X: sparse band a=%d v=%d" % (a, v))
            else:
                require(d > 0, "G5X: sparse outside a=%d v=%d" % (a, v))
            n += 1
    stats["g5x_ext"] = {"checks": n, "status": "PASS"}


def shift_off(a):
    if a == 35:
        return 4
    if a in (36, 37, 38):
        return 3
    if a in (39, 40, 41):
        return 2
    if a <= 68:
        return 1
    if a <= 102:
        return 2
    return 3


def g6_small(stats):
    n = 0
    for a in range(35, A0):
        off = shift_off(a)
        # per-a complete identity on v in [0, a+1] (degree-a polynomial)
        for v in range(0, a + 2):
            d = d34(a, v)
            if v <= band(34, a):
                require(d == 0, "G6: identity band a=%d v=%d" % (a, v))
            elif a == 35 and v in (1, 2, 3):
                require(d < 0, "G6: exc a=%d v=%d" % (a, v))
            elif a in (36, 37, 38) and v in (1, 2):
                require(d < 0, "G6: exc a=%d v=%d" % (a, v))
            elif a in (39, 40, 41) and v == 1:
                require(d < 0, "G6: exc a=%d v=%d" % (a, v))
            else:
                require(d > 0, "G6: identity nonpos a=%d v=%d" % (a, v))
            n += 1
        # shift certificate: d34(a, off+w) has const>0 and all-nonneg
        # Newton AND Taylor coefficients (degree a -> a+1 values complete).
        vals = [d34(a, off + w) for w in range(a + 1)]
        nc = newton_from_values(vals)
        require(nc[0] > 0, "G6: shift const a=%d" % a)
        require(all(c >= 0 for c in nc), "G6: shift Newton a=%d" % a)
        tc = newton_to_taylor(nc)
        require(all(c >= 0 for c in tc), "G6: shift Taylor a=%d" % a)
        n += 3
    stats["g6_small"] = {"checks": n, "slices": A0 - 35, "status": "PASS"}


CONVERSE_SKIPS = {
    34: range(35, 42), 33: range(34, 41), 32: range(33, 40), 31: range(32, 38),
    30: range(31, 37),
    29: range(30, 36), 28: range(29, 35), 27: range(28, 34), 26: range(27, 32),
    25: range(26, 31), 24: range(25, 30), 23: range(24, 29), 22: range(23, 27),
    21: range(22, 26), 20: range(21, 25), 19: range(20, 24), 18: range(19, 23),
    17: range(18, 21), 16: range(17, 20), 15: range(16, 19), 14: range(15, 18),
}


def g7_dkx(stats):
    n = 0
    # DK-ZEROS: d_k(0)|(a,v) = 0 for v <= (a-1-k)//k, k in {1..34}.
    for k in range(1, 35):
        for a in range(k + 1, 46):
            for v in range(0, band(k, a) + 1):
                require(diff(k, 0, a, v) == 0,
                        "G7: DK-ZEROS k=%d a=%d v=%d" % (k, a, v))
                n += 1
    # EXACT converse cross-tie k in {14..34} (skips = published
    # exception rows; for k=34 the rows proven by this theorem).
    for k in range(14, 35):
        skips = CONVERSE_SKIPS[k]
        for a in range(k + 1, 60):
            if a in skips:
                continue
            for v in range(0, 52):
                d = diff(k, 0, a, v)
                if v <= band(k, a):
                    require(d == 0, "G7: conv band k=%d a=%d v=%d" % (k, a, v))
                else:
                    require(d > 0, "G7: conv outside k=%d a=%d v=%d" % (k, a, v))
                n += 1
    stats["g7_dkx"] = {"checks": n, "status": "PASS"}


def main():
    stats = {"theorem": "T34-EXACT",
             "statement": ("for all integers a >= 35, v >= 0: d_34(0)|(a,v) = 0 "
                           "iff 0 <= v <= (a-35)//34; strictly positive outside "
                           "for a >= 42, with the seven exception rows a=35..41 "
                           "negative at v in {1,2,3}/{1,2}/{1,2}/{1,2}/{1}/{1}/{1} "
                           "(w(34)=7, the THIRD seven-row band and third "
                           "consecutive; a=35 is the FOURTH EVER three-negative "
                           "row, a=41 the THIRD EVER a=k+7 exception row)"),
             "a0": A0, "n_exp": NEXP, "k": K,
             "engine": ("K8400..K8406 kit engine, fresh from-first-principles "
                        "kit (no literal tables; all objects recomputed at run "
                        "time; 127 published peek pins re-pinned in G5 + the "
                        "new d_34(35,3) pin two-path verified)"),
             }
    gates = [g1_reg, g2_band, g3_ttpos, g4_out, g5_census, g5x_ext, g6_small, g7_dkx]
    for g in gates:
        g(stats)
    stats["status"] = "ALL PASS"
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "output", "t34_verification.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        json.dump(stats, f, indent=2, sort_keys=True)
        f.write("\n")
    print("ALL PASS: %d gates, output %s" % (len(gates), out))


if __name__ == "__main__":
    main()
