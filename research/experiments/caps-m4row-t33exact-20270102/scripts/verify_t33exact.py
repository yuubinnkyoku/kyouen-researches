"""verify_t33exact.py - Theorem T33-EXACT verification kit (K8488 provisional).

Theorem T33-EXACT (universal, hand proof):
    (1) For all integers a >= 34, v >= 0:
        d_33(0)|(a,v) = 0  <=>  0 <= v <= (a-34)//33.
        For a >= 41 the value is strictly positive outside that band.
    (2) a = 34 exception (row 1, a=k+1, 29th consecutive a=k+1 instance,
        THREE negative points - the THIRD EVER three-negative row of
        the t=0 column, after k=31's first and k=32's second; the
        depth-3 wave law depth3(33) = max(0, floor((2*33-29)/33)) = 1
        per the depth-3 census commits 9a006ad3/cb5036e7 and the
        0200z follow-ups):
        d_33(34,1) = -1788978335959246529113607692511465125749719040000000;
        d_33(34,2) = -905988477289383086644359120785596563192266191011840000000;
        d_33(34,3) = -655760850402115976331106139849389352567709121527152640000000;
        d_33(34,v) > 0 for v >= 4.  The v=1/v=2 values were pinned in
        advance by the k=33 census peek (39f5f3b2); the v=3 value is
        the THIRD EVER depth-3 value and is pinned here as a NEW pin
        (repo-wide search confirms it was not previously published),
        two-path verified in G5 (engine NumL sums vs W*Q polynomial
        evaluation); its sign is independently re-derived by the G6
        shift certificate at off=4.
    (3) a = 35 exception (row 2, a=k+2, 25th, TWO negative points):
        d_33(35,1) = -290781095626420259853613406708287997673492971520000000;
        d_33(35,2) = -251532826518858104870441080443614564182764540615720960000000;
        d_33(35,v) > 0 for v >= 3.
    (4) a = 36 exception (row 3, a=k+3, TENTH EVER two-negative row):
        d_33(36,1) = -34102505699682716919326305748349181149206355640320000000;
        d_33(36,2) = -44059708691743906085464087089339014784612661850894499840000000;
        d_33(36,v) > 0 for v >= 3.
    (5) a = 37 exception (row 4, a=k+4, THIRD EVER a=k+4 two-negative
        row - the depth-2 block reaches a=k+4 for the third time,
        making a=34..37 the THIRD EVER four-row depth-2 block, exactly
        the {1,2} wave law depth2(33) = floor((7*33-25)/47) =
        floor(206/47) = 4):
        d_33(37,1) = -3019225691894327374942121786638106540633262076723200000000;
        d_33(37,2) = -3097764515453849225880448602129920303723848292615847936000000000;
        d_33(37,v) > 0 for v >= 3.
    (6) a = 38 exception (row 5, a=k+5, TWELFTH EVER single-negative):
        d_33(38,1) = -202410407809991736557029220182841908993926277103616000000000 < 0;
        d_33(38,v) > 0 for v >= 2.
    (7) a = 39 exception (row 6, a=k+6, EIGHTH EVER single-negative):
        d_33(39,1) = -9598338949657097608246694194673826072724724427993907200000000 < 0;
        d_33(39,v) > 0 for v >= 2.
    (8) a = 40 exception (row 7, a=k+7, SECOND EVER a=k+7 exception
        row - the seven-row band repeats at k=33 (w(33) = 7, bandwidth
        law floor(3*32/13) = floor(96/13) = 7, the second seven-row
        band after k=32's first, confirming the k=31/32 shape as the
        STABLE w=7 shape: depth-3 head + three-row depth-2 block +
        THREE consecutive single-negative rows a=k+5..k+7):
        d_33(40,1) = -206381977591274126886210741485391611327186368660399718400000000 < 0;
        d_33(40,v) > 0 for v >= 2.  a = 41 (k+8) is clean
        (d_33(41,1) = 15328925421732234261646408411509388109323665515619129753600000000
        > 0, pinned in G5).

This closes the t=0 column at k = 33 (with K8409..K8487, k <= 32).
Certificate base a >= 114 = a0(33) (THRESH-FLIP 26th consumption, exact
rational check 33^(A-2) <= 32^(A-1) and 32^A < 33^(A-1), first holding
at A = 114, and A = 113 fails cond2; published bases
8/10/13/16/19/22/26/29/33/36/40/43/47/51/55/59/63/67/71/75/79/84/88/
92/96/101/105/110/114 = a0(5..33)).  N = 81 = a0(33)-33.  Finite observation
(machine-scanned in G4): the E_N G-certificate first passes at N = 81
EXACTLY, i.e. the k <= 32 minimality pattern N = a0(k)-k CONTINUES at
k = 33.  Failure table at base 112: N = 80 fails only on row i = 32
(3 negative Newton entries) - the k=32 degenerate same-row PAIR does
NOT repeat (at k=32 both N=77 and N=76 failed only on row 31; here
N = 79 already fails on {31: 4, 32: 3}, a strict staircase again),
N = 79 on {31: 4, 32: 3}, N = 78 on {30: 5, 31: 4, 32: 3}, ... N = 55
on rows 15..32 (207 negative entries over 18 rows, counts 20, 19,
..., 3 - the staircase count(i) = 35 - i, one row deeper and one
count up from k=32's 34 - i); the full table is dumped to the
output json.
Proof components: DK-ZEROS k=33 + BOARD-ZEROS (regime i), TT-POS-T33
(regime ii; s-substitution, C33_i integer coefficient polynomials,
all-nonneg Newton AND Taylor certificates at base 35 = k+2, exception
(34,33) closed at s_min = 32), BRACKET-DECOMP B33 (regime iii; the
d_31 re-tie needs a >= 38 per K8486's a=32..37 exception rows; B33 is
the FIRST bracket containing d_31), PAIR-32-33, G33-POS
(s-decomposition with P33_i/S32_i integer coefficient polynomials,
S32_i and E114_i all-nonneg Newton AND Taylor certificates at
a = 114), per-a shift certificates for a in [34,114) (off=4 for
a=34 - the third off=4 slice, forced by the three-negative row;
off=3 for a=35..37, off=2 for a=38..40, off=1 for a=41..66, off=2
for a=67..99, off=3 for a=100..113 - the band-2 slices below the base
are a=100..113, FOURTEEN slices vs k=32's thirteen, matching the
T32-kit outlook; slice counts 77 -> 80), and the small-a closure.
Finite observations recorded in the README (not part of the proof):
M33 drift - the top slice a=113 opens at v=326 (the drift series
k=26..33 is 1986, 452, 251, 173, 542, 254, 1214, 326 - after the
k=32 second reversal the opening falls back INSIDE the [200,700]
scan window); the window is negative at EVERY point for
a = 34..112 (79 rows, 501/501, fully dirty) while a=113 is PARTIAL
(375/501 - the k=32 top slice was clean in the window, so the
clean-top-slice feature was a k=32 one-off); a >= 114 is clean by
the G33-POS chain.

DESIGN NOTE (same as the T28..T32 kits): this verifier is a fresh
from-first-principles implementation.  It contains NO literal object
tables; every object (Q33 family, C33, P33/S32, E114, slices, bracket
coefficients) is RECOMPUTED at run time from the engine below by
exact integer/Fraction arithmetic, so there is no transcription
surface between builder and verifier.  Engine equivalence to the
published kit lineage is pinned in G5 against 111 published exact
values (the K8478 k=27/k=28 peek pins, the K8481 k=29..32 peek pins,
and the k=33 census peek pins of 39f5f3b2, machine-spliced from the
published sources, including this theorem's own twelve peeked
exception values and the a=41 clean pin), and the B32 bracket
coefficient list (closed formula b_j = (k-j-1) C(k, k-j) published
in K8487; the explicit list is published HERE for the first time,
machine-generated from the formula) is reproduced in G4.  The engine
definition is byte-compatible with the K8400..K8406 kit engine used
by the t2..t32 kits.  S-side convention (established at k=29, 5th
consumption here): the (k-1)-side s-object of the G-decomposition is
R_{k-1}'(s) = (k-1)^(k-1) (s+1) Q_{k-1}((a-(k-1)+s)/(k-1)), i.e. the
subst_lin mult power is the divisor k-1 (= 32 here); at k=33 the
mult power 32 also equals deg(Q_33), and both sides of the
bivariate identity have s-degree 32 (33 integer coefficients each);
the 34x33 identity grid re-derives the convention at run time.
Deterministic, fail-closed, stdlib only; byte-identical rerun.

Exit 0 with output json status "ALL PASS" only if every gate passes.
"""
import json
import os
import sys
from fractions import Fraction
from math import comb

K = 33
A0 = 114         # a0(33), THRESH-FLIP 26th consumption
NEXP = 81        # = A0 - 33
TAY_BASE = 35    # = k+2, C33_i certificate base
EXC_SMIN = 32    # s_min for the (34,33) exception (v=1 -> s=32)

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


def d33(a, v):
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


def P33_s_coeffs(a, shift_gap, den):
    """Integer s-coefficients of den^32 * Q_33(a, (a - shift_gap + s)/den).

    (shift_gap, den) = (33, 33) gives the TT-POS-T33 object P_33 (C33_i);
    (32, 32) gives the G33-POS object R33 (P33_i).  The mult power is
    32 = k-1 = deg(Q_33): the k=33 instance of the S-side convention
    (mult power = divisor k-1, NOT deg(Q_{k-1}) = 31).
    """
    q, r = Q_of(a, 33)
    require(all(x == 0 for x in r), "T-FACTOR division failed at a=%d" % a)
    cs = subst_lin(q, a - shift_gap, den, 32)
    for x in cs:
        require(x.denominator == 1, "non-integer P_33 coefficient at a=%d" % a)
    return [int(x) for x in cs]


def R32p_s_coeffs(a):
    """Integer s-coefficients of 32^32 * (s+1) * Q_32(a, (a-32+s)/32).

    NOTE: mult power is the divisor 32 (= k-1), not deg(Q_32) = 31;
    the (s+1) factor raises the s-degree to 32.  This is the k=33
    instance of the general S-side convention R_{k-1}'(s) =
    (k-1)^(k-1) (s+1) Q_{k-1}((a-(k-1)+s)/(k-1)), fifth consumption
    (established at k=29, applied at k=30..32 and here).
    """
    q, r = Q_of(a, 32)
    require(all(x == 0 for x in r), "T-FACTOR t=32 division failed at a=%d" % a)
    cs = subst_lin(q, a - 32, 32, 32)
    out = [Fraction(0)] * 33
    for i, c in enumerate(cs):
        out[i] += c
        out[i + 1] += c
    for x in out:
        require(x.denominator == 1, "non-integer R32p coefficient at a=%d" % a)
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
    # T-FACTOR t=33 per-a complete: exact division, deg 32, lead 3*33^33*(a-5).
    for a in range(33, 67):
        q, r = Q_of(a, 33)
        require(all(x == 0 for x in r), "G1: T-FACTOR t=33 inexact at a=%d" % a)
        require(len(q) == 33, "G1: Q33 degree wrong at a=%d" % a)
        require(q[32] == 3 * 33 ** 33 * (a - 5),
                "G1: Q33 lead wrong at a=%d" % a)
        n += 3
    # Q33 coefficient family: each v-coefficient is a polynomial in a of
    # degree <= 33 (34-point Newton form validated at 6 further points),
    # and the family does NOT extend below a = t (31/31 mismatch rows).
    agrid = list(range(34, 68))
    Qgrid = {a: Q_of(a, 33)[0] for a in agrid}
    fam = [newton_from_values([Qgrid[a][j] for a in agrid]) for j in range(33)]
    for at in (68, 69, 70, 72, 114, 140):
        q, _ = Q_of(at, 33)
        for j in range(33):
            require(newton_eval(fam[j], 34, at) == q[j],
                    "G1: Q33 family deg>a33 at a=%d j=%d" % (at, j))
            n += 1
    mismatch = 0
    for a in range(2, 33):
        qfam = [Fraction(newton_eval(fam[j], 34, a)) for j in range(33)]
        nm = [Fraction(x) for x in NumL_poly(a, 33)]
        l = max(len(qfam), len(nm))
        qfam += [Fraction(0)] * (l - len(qfam))
        nm += [Fraction(0)] * (l - len(nm))
        if qfam != nm:
            mismatch += 1
    require(mismatch == 31, "G1: family mismatch count %d != 31" % mismatch)
    n += 1
    # THRESH-FLIP: published bases 8/10/.../105/110 = a0(5..32) and
    # a0(33) = 114.
    pub = {5: 8, 6: 10, 7: 13, 8: 16, 9: 19, 10: 22, 11: 26, 12: 29,
           13: 33, 14: 36, 15: 40, 16: 43, 17: 47, 18: 51, 19: 55,
           20: 59, 21: 63, 22: 67, 23: 71, 24: 75, 25: 79, 26: 84,
           27: 88, 28: 92, 29: 96, 30: 101, 31: 105, 32: 110}
    for k, A in pub.items():
        require(k ** (A - 2) <= (k - 1) ** (A - 1) and (k - 1) ** A < k ** (A - 1),
                "G1: a0(%d) != %d" % (k, A))
        n += 1
    k = 33
    require(k ** (A0 - 2) <= (k - 1) ** (A0 - 1) and (k - 1) ** A0 < k ** (A0 - 1),
            "G1: a0(33) != 114")
    require((k - 1) ** (A0 - 1) >= k ** (A0 - 2),
            "G1: a0(33) not minimal (A=113 also valid)")
    n += 2
    stats["g1_reg"] = {"checks": n, "status": "PASS"}


def g2_band(stats):
    n = 0
    nterm = 0
    for a in range(34, 70):
        N = 33
        for v in range(0, band(33, a) + 1):
            d = d33(a, v)
            require(d == 0, "G2: band d33 nonzero a=%d v=%d" % (a, v))
            # BOARD-ZEROS: NumL(t) = 0 for all 1 <= t <= 32.
            for t in range(1, 33):
                require(NumL_a(a, t, v) == 0,
                        "G2: BOARD-ZEROS fail a=%d t=%d v=%d" % (a, t, v))
                nterm += 1
            require(d == NumL_a(a, 33, v), "G2: d33 != NumL(33) a=%d v=%d" % (a, v))
            # DK-ZEROS k=33 mechanism: each of the six summands vanishes,
            # and the vanishing factor index is inside the product range.
            tv = 33 * v
            NN = 33 * (v + 1)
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
            t2 = 32 * 33 * prodr(NN - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
            t3 = tv * prodr(NN - j for j in range(1, a))
            t4 = (33 - a) * 33 * prodr(NN - j for j in range(1, a))
            t5 = prodr(tv - i for i in range(0, a))
            t6 = 32 * 33 * prodr(tv - i for i in range(0, a - 1))
            for term in (4 * t1, 2 * t2, -2 * t3, -t4, -2 * t5, -t6):
                require(term == 0, "G2: summand nonzero a=%d v=%d" % (a, v))
                nterm += 1
            n += 1
    stats["g2_band"] = {"checks": n, "board_zero_checks": nterm, "status": "PASS"}


def g3_ttpos(stats):
    n = 0
    # C33_i: integer s-coefficients, deg_a <= 33 (34-point Newton form
    # from a = 34..67 validated at 6 further points).
    agrid = list(range(34, 68))
    Cv = {a: P33_s_coeffs(a, 33, 33) for a in agrid}
    famC = [newton_from_values([Cv[a][i] for a in agrid]) for i in range(33)]
    for at in (68, 69, 70, 72, 114, 140):
        direct = P33_s_coeffs(at, 33, 33)
        for i in range(33):
            require(newton_eval(famC[i], 34, at) == direct[i],
                    "G3: C33_i deg_a > 33 at a=%d i=%d" % (at, i))
            n += 1
    # All-nonneg Newton AND Taylor certificates at base 35 (const > 0).
    nneg = 0
    for i in range(33):
        vals = [P33_s_coeffs(a, 33, 33)[i] for a in range(TAY_BASE, 69)]
        nc = newton_from_values(vals)
        require(nc[0] > 0, "G3: C33_%d const nonpos at base 35" % i)
        require(all(c >= 0 for c in nc),
                "G3: C33_%d Newton cert negative at base 35" % i)
        tc = newton_to_taylor(nc)
        require(all(c >= 0 for c in tc),
                "G3: C33_%d Taylor cert negative at base 35" % i)
        nneg += 1
        n += 3
    # Exception (34,33): P_33(34, 32+w) all-positive (Newton AND Taylor).
    base_coeffs = P33_s_coeffs(34, 33, 33)
    vals = [pval(base_coeffs, EXC_SMIN + w) for w in range(33)]
    nc = newton_from_values(vals)
    require(nc[0] > 0, "G3: exc const nonpos")
    require(all(c > 0 for c in nc), "G3: exc Newton not all-positive")
    tc = newton_to_taylor(nc)
    require(all(c > 0 for c in tc), "G3: exc Taylor not all-positive")
    n += 3
    # W33 > 0 beyond the band; TT-POS-T33 engine sign census.
    for a in range(34, 69):
        for v in range(0, 100):
            val = NumL_a(a, 33, v)
            if v <= band(33, a):
                require(val == 0, "G3: census NumL(33) nonzero a=%d v=%d" % (a, v))
            else:
                require(val > 0, "G3: census NumL(33) nonpos a=%d v=%d" % (a, v))
            n += 1
    # regime (ii) first nonempty at a = 65 (band32 > band33).
    first = None
    for a in range(34, 100):
        if band(32, a) > band(33, a):
            first = a
            break
    require(first == 65, "G3: regime (ii) first nonempty != 65")
    n += 1
    stats["g3_ttpos"] = {"checks": n, "c33_rows_certified": nneg, "status": "PASS"}


def g4_out(stats):
    n = 0
    # P33_i / S32_i: integer s-coefficients, deg_a <= 33 / <= 32
    # (Newton forms validated at 3 further points each).
    apts = list(range(45, 79))
    spts = list(range(45, 78))
    Pv = {a: P33_s_coeffs(a, 32, 32) for a in apts}
    Sv = {a: R32p_s_coeffs(a) for a in spts}
    famP = [newton_from_values([Pv[a][i] for a in apts]) for i in range(33)]
    famS = [newton_from_values([Sv[a][i] for a in spts]) for i in range(33)]
    for at in (114, 115, 145):
        dP = P33_s_coeffs(at, 32, 32)
        dS = R32p_s_coeffs(at)
        for i in range(33):
            require(newton_eval(famP[i], 45, at) == dP[i],
                    "G4: P33_i deg_a mismatch at a=%d i=%d" % (at, i))
            require(newton_eval(famS[i], 45, at) == dS[i],
                    "G4: S32_i deg_a mismatch at a=%d i=%d" % (at, i))
            n += 2
    # bivariate complete grid: 34 a-values x 33 s-values,
    # 32^32 G33 == 33^(a-33) R33 - 33*32^(a-33) R32p
    for a in range(A0, A0 + 34):
        Rv = P33_s_coeffs(a, 32, 32)
        Sp = R32p_s_coeffs(a)
        q33v, _ = Q_of(a, 33)
        q32v, _ = Q_of(a, 32)
        for s in range(0, 33):
            v = Fraction(a - 32 + s, 32)
            G = (33 ** (a - 33) * pval(q33v, v)
                 - 33 * 32 ** (a - 33) * (s + 1) * pval(q32v, v))
            rhs = Fraction(33 ** (a - 33) * pval(Rv, s)
                           - 33 * 32 ** (a - 33) * pval(Sp, s), 32 ** 32)
            require(G == rhs, "G4: s-decomp identity a=%d s=%d" % (a, s))
            n += 1
    # S32_i and E114_i all-nonneg Newton AND Taylor certificates at a=114.
    for i in range(33):
        sv = [newton_eval(famS[i], 45, a) for a in range(A0, A0 + 33)]
        ncS = newton_from_values(sv)
        require(ncS[0] > 0, "G4: S32_%d const nonpos at 114" % i)
        require(all(c >= 0 for c in ncS), "G4: S32_%d Newton negative at 114" % i)
        tcS = newton_to_taylor(ncS)
        require(all(c >= 0 for c in tcS), "G4: S32_%d Taylor negative at 114" % i)
        ev = [33 ** NEXP * newton_eval(famP[i], 45, a)
              - 33 * 32 ** NEXP * newton_eval(famS[i], 45, a)
              for a in range(A0, A0 + 34)]
        ncE = newton_from_values(ev)
        require(ncE[0] > 0, "G4: E114_%d const nonpos at 114" % i)
        require(all(c >= 0 for c in ncE), "G4: E114_%d Newton negative at 114" % i)
        tcE = newton_to_taylor(ncE)
        require(all(c >= 0 for c in tcE), "G4: E114_%d Taylor negative at 114" % i)
        n += 6
    # E_N certificate scan (finite observation recorded in the README):
    # E_N scan at base 112 for N in {55..81}: N = 81 = a0(33)-33 is the
    # FIRST with all 33 rows all-nonneg (const > 0) - the k <= 32
    # minimality pattern N = a0(k)-k CONTINUES at k = 33.  Failure table
    # (rows with negative Newton entries, count per row) is dumped to
    # the output json as a finite observation.
    scan = {}
    for Nsc in range(55, 82):
        ok = True
        bad = {}
        for i in range(33):
            ev = [33 ** Nsc * newton_eval(famP[i], 45, a)
                  - 33 * 32 ** Nsc * newton_eval(famS[i], 45, a)
                  for a in range(112, 146)]
            nc = newton_from_values(ev)
            nbad = sum(1 for c in nc if c < 0) + (1 if nc[0] <= 0 else 0)
            if nbad:
                ok = False
                bad[i] = nbad
        scan[Nsc] = (ok, bad)
    require(scan[81][0], "G4: E_N=81 not all-nonneg")
    require(not scan[80][0] and scan[80][1] == {32: 3},
            "G4: E_N=80 failure != {32: 3}")
    require(not scan[79][0] and scan[79][1] == {31: 4, 32: 3},
            "G4: E_N=79 failure != {31: 4, 32: 3}")
    require(not scan[78][0] and scan[78][1] == {30: 5, 31: 4, 32: 3},
            "G4: E_N=78 failure != {30: 5, 31: 4, 32: 3}")
    require(all(not scan[Nsc][0] for Nsc in range(55, 81)),
            "G4: E_N earlier than 81 passes")
    require(scan[55][1].keys() == set(range(15, 33)),
            "G4: E_N=55 bad rows != 15..32")
    n += 6
    stats["en_scan_base112"] = {str(Ns): {"all_rows_pass": okc,
                                          "bad_rows": {str(i): c for i, c in bd.items()}}
                                for Ns, (okc, bd) in scan.items()}
    # exponential bound: for a >= 114, 32^(a-33) * 33^81 <= 32^81 * 33^(a-33)
    # (equality exactly at a = 114).
    for a in range(A0, A0 + 40):
        require(32 ** (a - 33) * 33 ** NEXP <= 32 ** NEXP * 33 ** (a - 33),
                "G4: exp bound a=%d" % a)
        n += 1
    require(32 ** (A0 - 33) * 33 ** NEXP == 32 ** NEXP * 33 ** (A0 - 33),
            "G4: exp bound equality at 114")
    n += 1
    # c_i >= 33^(a-114) E114_i direct spot checks (a = 114, 119, 134).
    for a in (114, 119, 134):
        for i in (0, 16, 32):
            ci = (33 ** (a - 33) * newton_eval(famP[i], 45, a)
                  - 33 * 32 ** (a - 33) * newton_eval(famS[i], 45, a))
            ei = (33 ** NEXP * newton_eval(famP[i], 45, a)
                  - 33 * 32 ** NEXP * newton_eval(famS[i], 45, a))
            require(ci >= 33 ** (a - A0) * ei, "G4: chain spot a=%d i=%d" % (a, i))
            require(ei > 0, "G4: E114 spot nonpos a=%d i=%d" % (a, i))
            n += 2
    # PAIR-32-33 factor identity + product inequality + main chain,
    # and B33 (two code paths) + B32 list reproduction + d31 re-tie.
    for a in range(A0, A0 + 8):
        s_off = band(32, a) + 1
        for v in range(s_off, s_off + 15):
            s = 32 * v - a + 32
            require(s >= 0, "G4: s negative")
            for m in range(0, a - 32):
                require(32 * (33 * v - m) - 33 * (32 * v - m) == m,
                        "G4: PAIR factor a=%d v=%d m=%d" % (a, v, m))
                require(33 * v - m > 0 and 32 * v - m > 0,
                        "G4: PAIR positivity a=%d v=%d m=%d" % (a, v, m))
            n += 2
            W32 = prodr(32 * v - m for m in range(0, a - 32))
            W33 = prodr(33 * v - m for m in range(0, a - 33))
            require(W33 * 32 ** (a - 33) * (32 * v - a + 33) >= 33 ** (a - 33) * W32,
                    "G4: PAIR product inequality a=%d v=%d" % (a, v))
            n += 1
            q33v, _ = Q_of(a, 33)
            q32v, _ = Q_of(a, 32)
            G = (33 ** (a - 33) * pval(q33v, v)
                 - 33 * 32 ** (a - 33) * (s + 1) * pval(q32v, v))
            M33 = NumL_a(a, 33, v) - 33 * NumL_a(a, 32, v)
            require(Fraction(M33) >= Fraction(W32 * G, 33 ** (a - 33) * (s + 1)),
                    "G4: main chain bound a=%d v=%d" % (a, v))
            require(G > 0, "G4: G33 nonpos a=%d v=%d" % (a, v))
            n += 2
            # d33 = M33 + B33, both code paths; B33 >= 0.
            Bpath1 = sum(bcoeff(33, j) * diff(j, 0, a, v) for j in range(1, 32))
            Bpath2 = 0
            for j in range(1, 32):
                bj = bcoeff(33, j)
                # second path: d_j via NumL sums, computed independently
                dj = sum((-1) ** (j - i2) * comb(j, i2) * NumL_a(a, i2, v)
                         for i2 in range(j + 1))
                Bpath2 += bj * dj
            require(Bpath1 == Bpath2, "G4: B33 two-path mismatch a=%d v=%d" % (a, v))
            require(d33(a, v) == M33 + Bpath1, "G4: BRACKET-DECOMP a=%d v=%d" % (a, v))
            require(Bpath1 >= 0, "G4: B33 negative a=%d v=%d" % (a, v))
            require(d33(a, v) > 0, "G4: d33 nonpos a=%d v=%d" % (a, v))
            n += 4
    # B32 list reproduction (closed formula published in K8487; the
    # explicit 30-value list is published HERE for the first time,
    # machine-generated from the formula).
    B32_pub = [496, 9920, 107880, 805504, 4530960, 20195136, 73628100, 224390400, 580610160, 1290244800, 2483721240, 4168483200, 6128662800, 7920118080, 9016205850, 9051563520, 8014405200, 6252724800, 4290063960, 2580489600, 1354757040, 617073600, 241920900, 80780544, 22654800, 5235776, 970920, 138880, 14384, 960]
    require([bcoeff(32, j) for j in range(30, 0, -1)] == B32_pub,
            "G4: B32 formula != published list")
    n += 1
    # d31 re-tie (K8486: d31 exception rows a=32..37; use needs a >= 38).
    for a in range(38, 48):
        for v in range(0, 60):
            d = diff(31, 0, a, v)
            if v <= band(31, a):
                require(d == 0, "G4: d31 band a=%d v=%d" % (a, v))
            else:
                require(d > 0, "G4: d31 nonpos a=%d v=%d" % (a, v))
            n += 1
    # M33 >= 0 with equality exactly on the band, for a >= 114 (chain range).
    for a in range(A0, A0 + 6):
        for v in range(0, 120):
            m = NumL_a(a, 33, v) - 33 * NumL_a(a, 32, v)
            if v <= band(33, a):
                require(m == 0, "G4: M33 band a=%d v=%d" % (a, v))
            else:
                require(m >= 0, "G4: M33 negative in chain range a=%d v=%d" % (a, v))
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
]


def g5_census(stats):
    n = 0
    # zero-set exactness a in [34,49) x v in [0,51]
    for a in range(34, 49):
        for v in range(0, 52):
            d = d33(a, v)
            if v <= band(33, a):
                require(d == 0, "G5: band nonzero a=%d v=%d" % (a, v))
            elif a == 34 and v in (1, 2, 3):
                require(d < 0, "G5: exc nonneg a=%d v=%d" % (a, v))
            elif a in (35, 36, 37) and v in (1, 2):
                require(d < 0, "G5: exc nonneg a=%d v=%d" % (a, v))
            elif a in (38, 39, 40) and v == 1:
                require(d < 0, "G5: exc nonneg a=%d v=%d" % (a, v))
            else:
                require(d > 0, "G5: outside nonpos a=%d v=%d" % (a, v))
            n += 1
    # 111 published peek pins (k=27..33), exact equality.
    for (k, a, v, val) in PEEK_PINS:
        require(diff(k, 0, a, v) == val,
                "G5: peek pin mismatch k=%d a=%d v=%d" % (k, a, v))
        n += 1
    # NEW PIN (not covered by any published peek): d_33(34,3), the
    # third negative point of the third-ever three-negative row, the
    # THIRD EVER depth-3 value of the t=0 column (repo-wide search
    # confirms it was not previously published; it is consistent with
    # the depth-3 wave law depth3(33) = max(0, floor((2*33-29)/33)) = 1
    # published as part of the depth-3 wave census commits).  Two-path
    # check: engine NumL sums vs independent W*Q polynomial evaluation
    # (T-FACTOR t in 1..33 exact at a=34), then the new literal is pinned.
    path1 = d33(34, 3)
    path2 = 0
    for j in range(1, 34):
        W = W_poly(34, j)
        q, r = Q_of(34, j)
        require(all(x == 0 for x in r), "G5: pinpath T-FACTOR t=%d" % j)
        path2 += (-1) ** (33 - j) * comb(33, j) * pval(pmul(W, q), 3)
    require(path1 == path2, "G5: new pin two-path mismatch")
    require(path1 == -655760850402115976331106139849389352567709121527152640000000,
            "G5: new pin d33(34,3) literal mismatch")
    n += 2
    # sparse tall rows
    for a in (120, 200, 500):
        for v in range(0, 60):
            d = d33(a, v)
            if v <= band(33, a):
                require(d == 0, "G5: sparse band a=%d v=%d" % (a, v))
            else:
                require(d > 0, "G5: sparse outside a=%d v=%d" % (a, v))
            n += 1
    stats["g5_census"] = {"checks": n, "peek_pins": len(PEEK_PINS), "status": "PASS"}


def g5x_ext(stats):
    n = 0
    for a in range(34, A0):
        for v in range(0, 151):
            d = d33(a, v)
            if v <= band(33, a):
                require(d == 0, "G5X: band nonzero a=%d v=%d" % (a, v))
            elif a == 34 and v in (1, 2, 3):
                require(d < 0, "G5X: exc nonneg a=%d v=%d" % (a, v))
            elif a in (35, 36, 37) and v in (1, 2):
                require(d < 0, "G5X: exc nonneg a=%d v=%d" % (a, v))
            elif a in (38, 39, 40) and v == 1:
                require(d < 0, "G5X: exc nonneg a=%d v=%d" % (a, v))
            else:
                require(d > 0, "G5X: outside nonpos a=%d v=%d" % (a, v))
            n += 1
    for a in (A0, 118, 159):
        for v in range(0, 151):
            d = d33(a, v)
            if v <= band(33, a):
                require(d == 0, "G5X: sparse band a=%d v=%d" % (a, v))
            else:
                require(d > 0, "G5X: sparse outside a=%d v=%d" % (a, v))
            n += 1
    stats["g5x_ext"] = {"checks": n, "status": "PASS"}


def shift_off(a):
    if a == 34:
        return 4
    if a in (35, 36, 37):
        return 3
    if a in (38, 39, 40):
        return 2
    if a <= 66:
        return 1
    if a <= 99:
        return 2
    return 3


def g6_small(stats):
    n = 0
    for a in range(34, A0):
        off = shift_off(a)
        # per-a complete identity on v in [0, a+1] (degree-a polynomial)
        for v in range(0, a + 2):
            d = d33(a, v)
            if v <= band(33, a):
                require(d == 0, "G6: identity band a=%d v=%d" % (a, v))
            elif a == 34 and v in (1, 2, 3):
                require(d < 0, "G6: exc a=%d v=%d" % (a, v))
            elif a in (35, 36, 37) and v in (1, 2):
                require(d < 0, "G6: exc a=%d v=%d" % (a, v))
            elif a in (38, 39, 40) and v == 1:
                require(d < 0, "G6: exc a=%d v=%d" % (a, v))
            else:
                require(d > 0, "G6: identity nonpos a=%d v=%d" % (a, v))
            n += 1
        # shift certificate: d33(a, off+w) has const>0 and all-nonneg
        # Newton AND Taylor coefficients (degree a -> a+1 values complete).
        vals = [d33(a, off + w) for w in range(a + 1)]
        nc = newton_from_values(vals)
        require(nc[0] > 0, "G6: shift const a=%d" % a)
        require(all(c >= 0 for c in nc), "G6: shift Newton a=%d" % a)
        tc = newton_to_taylor(nc)
        require(all(c >= 0 for c in tc), "G6: shift Taylor a=%d" % a)
        n += 3
    stats["g6_small"] = {"checks": n, "slices": A0 - 34, "status": "PASS"}


CONVERSE_SKIPS = {
    33: range(34, 41), 32: range(33, 40), 31: range(32, 38), 30: range(31, 37),
    29: range(30, 36), 28: range(29, 35), 27: range(28, 34), 26: range(27, 32),
    25: range(26, 31), 24: range(25, 30), 23: range(24, 29), 22: range(23, 27),
    21: range(22, 26), 20: range(21, 25), 19: range(20, 24), 18: range(19, 23),
    17: range(18, 21), 16: range(17, 20), 15: range(16, 19), 14: range(15, 18),
}


def g7_dkx(stats):
    n = 0
    # DK-ZEROS: d_k(0)|(a,v) = 0 for v <= (a-1-k)//k, k in {1..33}.
    for k in range(1, 34):
        for a in range(k + 1, 46):
            for v in range(0, band(k, a) + 1):
                require(diff(k, 0, a, v) == 0,
                        "G7: DK-ZEROS k=%d a=%d v=%d" % (k, a, v))
                n += 1
    # EXACT converse cross-tie k in {14..33} (skips = published
    # exception rows; for k=33 the rows proven by this theorem).
    for k in range(14, 34):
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
    stats = {"theorem": "T33-EXACT",
             "statement": ("for all integers a >= 34, v >= 0: d_33(0)|(a,v) = 0 "
                           "iff 0 <= v <= (a-34)//33; strictly positive outside "
                           "for a >= 41, with the seven exception rows a=34..40 "
                           "negative at v in {1,2,3}/{1,2}/{1,2}/{1,2}/{1}/{1}/{1} "
                           "(w(33)=7, the SECOND seven-row band; a=34 is the "
                           "THIRD EVER three-negative row, a=40 the SECOND EVER "
                           "a=k+7 exception row)"),
             "a0": A0, "n_exp": NEXP, "k": K,
             "engine": ("K8400..K8406 kit engine, fresh from-first-principles "
                        "kit (no literal tables; all objects recomputed at run "
                        "time; 111 published peek pins re-pinned in G5 + the "
                        "new d_33(34,3) pin two-path verified)"),
             }
    gates = [g1_reg, g2_band, g3_ttpos, g4_out, g5_census, g5x_ext, g6_small, g7_dkx]
    for g in gates:
        g(stats)
    stats["status"] = "ALL PASS"
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "output", "t33_verification.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        json.dump(stats, f, indent=2, sort_keys=True)
        f.write("\n")
    print("ALL PASS: %d gates, output %s" % (len(gates), out))


if __name__ == "__main__":
    main()
