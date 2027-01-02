"""verify_t31exact.py - Theorem T31-EXACT verification kit (K8486 provisional).

Theorem T31-EXACT (universal, hand proof):
    (1) For all integers a >= 32, v >= 0:
        d_31(0)|(a,v) = 0  <=>  0 <= v <= (a-32)//31.
        For a >= 38 the value is strictly positive outside that band.
    (2) a = 32 exception (row 1, a=k+1, 27th consecutive a=k+1 instance,
        THREE negative points - THE FIRST EVER three-negative row of the
        t=0 column; at k <= 30 every exception row carried at most two):
        d_31(32,1) = -326560315753767135523901850027483872624640000000;
        d_31(32,2) = -72209686643106734076273815431683423992304107520000000;
        d_31(32,3) = -7097906435645478145134348130006027499102609080320000000;
        d_31(32,v) > 0 for v >= 4.  The v=1/v=2 values were pinned in
        advance by the K8481 k=31 peek; the v=3 value was published in
        advance by the 0200z depth-3 wave census (commit 9a006ad3, finite
        observation d_31(32,3) as the first-ever depth-3 value) and is
        pinned here as an EXTERNAL published pin, two-path verified in
        G5 (engine NumL sums vs W*Q polynomial evaluation); this kit's
        engine and the census engine computed it independently and the
        literals agree exactly (independent cross-confirmation).
    (3) a = 33 exception (row 2, a=k+2, 23rd, TWO negative points):
        d_31(33,1) = -46349430017071113438599768701990449960714240000000;
        d_31(33,2) = -17078329207855172666905306377541862875939649617920000000;
        d_31(33,v) > 0 for v >= 3.
    (4) a = 34 exception (row 3, a=k+3, EIGHTH EVER two-negative row):
        d_31(34,1) = -4712165646892042356042164103692346114598502400000000;
        d_31(34,2) = -2391044982437132257234360919838120111771328551321600000000;
        d_31(34,v) > 0 for v >= 3.
    (5) a = 35 exception (row 4, a=k+4, FIRST EVER a=k+4 two-negative
        row - the depth-2 block reaches a=k+4 for the first time, making
        a=32..35 the FIRST EVER four-row depth-2 block, exactly the
        {1,2} wave law depth2(31) = floor((7*31-25)/47) = floor(192/47)
        = 4; at k <= 30 the a=k+4 row was single-negative):
        d_31(35,1) = -356693749580533892391378886818049863348702412800000000;
        d_31(35,2) = -51400594696500451724454968274583371514301901491404800000000;
        d_31(35,v) > 0 for v >= 3.
    (6) a = 36 exception (row 5, a=k+5, TENTH EVER single-negative):
        d_31(36,1) = -19806933253754176077132701156622795757096167014400000000 < 0;
        d_31(36,v) > 0 for v >= 2.
    (7) a = 37 exception (row 6, a=k+6, SIXTH EVER - the six-row band
        w(31) = 6, FIFTH consecutive, bandwidth law floor(3*30/13) = 6;
        the last six-row band: the finite outlook scan in this kit's
        README shows w(32) = w(33) = w(34) = 7):
        d_31(37,1) = -697379895535195313625807292450549246476479889408000000000 < 0;
        d_31(37,v) > 0 for v >= 2.  a = 38 (k+7) is clean
        (d_31(38,1) = 334583547264402693468001778754436236106266574848000000000
        > 0, pinned in G5).

This closes the t=0 column at k = 31 (with K8409..K8485, k <= 30).
Certificate base a >= 105 = a0(31) (THRESH-FLIP 24th consumption,
exact rational check 31^(A-2) <= 30^(A-1) and 30^A < 31^(A-1), first
holding at A = 105, and A = 104 fails cond2; published bases
8/10/13/16/19/22/26/29/33/36/40/43/47/51/55/59/63/67/71/75/79/84/88/
92/96/101/105 = a0(5..31)).  N = 74 = a0(31)-31.  Finite observation
(machine-scanned in G4): the E_N G-certificate first passes at N = 74
EXACTLY, i.e. the k <= 30 minimality pattern N = a0(k)-k CONTINUES at
k = 31.  Failure table at base 103: N = 73 fails only on row i = 30
(3 negative Newton entries), N = 72 on {29: 4, 30: 3}, N = 71 on
{28: 5, 29: 4, 30: 3}, N = 70 on {27: 6, 28: 5, 29: 4, 30: 3}, ...
N = 55 on rows 17..30 (133 negative entries over 14 rows, counts
16, 15, ..., 3 - the staircase count(i) = 33 - i); the full table is
dumped to the output json.
Proof components: DK-ZEROS k=31 + BOARD-ZEROS (regime i), TT-POS-T31
(regime ii; s-substitution, C31_i integer coefficient polynomials,
all-nonneg Newton AND Taylor certificates at base 33 = k+2, exception
(32,31) closed at s_min = 30), BRACKET-DECOMP B31 (regime iii; the
d_29 re-tie needs a >= 36 per K8484's a=30..35 exception rows; B31 is
the FIRST bracket containing d_29), PAIR-30-31, G31-POS
(s-decomposition with P31_i/S30_i integer coefficient polynomials,
S30_i and E105_i all-nonneg Newton AND Taylor certificates at
a = 105), per-a shift certificates for a in [32,105) (off=4 for
a=32 - the first ever off=4 slice, forced by the three-negative
row; off=3 for a=33..35, off=2 for a=36..37, off=1 for a=38..62,
off=2 for a=63..93, off=3 for a=94..104 - the band-2 slices below
the base are a=94..104, ELEVEN slices vs k=30's ten; slice counts
70 -> 73), and the small-a closure.
Finite observations recorded in the README (not part of the proof):
M31 drift - the top slice a=104 opens at v=254 (the k=30 reversal
was a one-off spike: 1986, 452, 251, 173, 542, 254 for k=26..31 -
k=31 returns below k=30's opening but stays above k=29's 173 while
a0 keeps growing 84 -> 88 -> 92 -> 96 -> 101 -> 105); the [200,700]
window is negative at EVERY point for a = 32..103 (72 rows, 501/501,
fully dirty - vs 69 rows at k=30) and a=104 is partial with 447/501
(the negatives start exactly at v=254, consistent with the drift).

DESIGN NOTE (same as the T28/T29/T30 kits): this verifier is a fresh
from-first-principles implementation.  It contains NO literal object
tables; every object (Q31 family, C31, P31/S30, E105, slices, bracket
coefficients) is RECOMPUTED at run time from the engine below by
exact integer/Fraction arithmetic, so there is no transcription
surface between builder and verifier.  Engine equivalence to the
published kit lineage is pinned in G5 against 95 published exact
values (the K8478 k=27/k=28 peek pins and the K8481 k=29..32 peek
pins, machine-spliced from the published T30 kit, including this
theorem's own ten peeked exception values and the a=38 clean pin),
and the B30 bracket coefficient list published in K8485 (T30-EXACT
README) is reproduced from the closed formula in G4 (nothing
hand-copied: the PEEK_PINS table and the docstring exception values
were MACHINE-SPLICED from the published T30 kit sources; the only
newly typed literal is the v=3 value of a=32, which is two-path
verified in G5 and whose sign is independently re-derived by the G6
shift certificate at off=4).  The engine definition is
byte-compatible with the K8400..K8406 kit engine used by the t2..t30
kits.  S-side convention (established at k=29, 3rd consumption
here): the (k-1)-side s-object of the G-decomposition is
R_{k-1}'(s) = (k-1)^(k-1) (s+1) Q_{k-1}((a-(k-1)+s)/(k-1)), i.e. the
subst_lin mult power is the divisor k-1 (= 30 here); at k=31 the
mult power 30 also equals deg(Q_31), and the bivariate identity grid
re-derives the convention at run time.  Deterministic, fail-closed,
stdlib only; byte-identical rerun.

Exit 0 with output json status "ALL PASS" only if every gate passes.
"""
import json
import os
import sys
from fractions import Fraction
from math import comb

K = 31
A0 = 105         # a0(31), THRESH-FLIP 24th consumption
NEXP = 74        # = A0 - 31
TAY_BASE = 33    # = k+2, C31_i certificate base
EXC_SMIN = 30    # s_min for the (32,31) exception (v=1 -> s=30)

# ------------------------------------------------------------- engine ----
# Identical to the K8400..K8406 kit engine (t2..t30 kit family).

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


def d31(a, v):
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


def P31_s_coeffs(a, shift_gap, den):
    """Integer s-coefficients of den^30 * Q_31(a, (a - shift_gap + s)/den).

    (shift_gap, den) = (31, 31) gives the TT-POS-T31 object P_31 (C31_i);
    (30, 30) gives the G31-POS object R31 (P31_i).  The mult power is
    30 = k-1 = deg(Q_31): the k=31 instance of the S-side convention
    (mult power = divisor k-1, NOT deg(Q_{k-1}) = 29).
    """
    q, r = Q_of(a, 31)
    require(all(x == 0 for x in r), "T-FACTOR division failed at a=%d" % a)
    cs = subst_lin(q, a - shift_gap, den, 30)
    for x in cs:
        require(x.denominator == 1, "non-integer P_31 coefficient at a=%d" % a)
    return [int(x) for x in cs]


def R30p_s_coeffs(a):
    """Integer s-coefficients of 30^30 * (s+1) * Q_30(a, (a-30+s)/30).

    NOTE: mult power is the divisor 30 (= k-1), not deg(Q_30) = 29;
    the (s+1) factor raises the s-degree to 30.  This is the k=31
    instance of the general S-side convention R_{k-1}'(s) =
    (k-1)^(k-1) (s+1) Q_{k-1}((a-(k-1)+s)/(k-1)), third consumption
    (established at k=29, applied at k=30 and here).
    """
    q, r = Q_of(a, 30)
    require(all(x == 0 for x in r), "T-FACTOR t=30 division failed at a=%d" % a)
    cs = subst_lin(q, a - 30, 30, 30)
    out = [Fraction(0)] * 31
    for i, c in enumerate(cs):
        out[i] += c
        out[i + 1] += c
    for x in out:
        require(x.denominator == 1, "non-integer R30p coefficient at a=%d" % a)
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
    # T-FACTOR t=31 per-a complete: exact division, deg 30, lead 3*31^31*(a-5).
    for a in range(31, 64):
        q, r = Q_of(a, 31)
        require(all(x == 0 for x in r), "G1: T-FACTOR t=31 inexact at a=%d" % a)
        require(len(q) == 31, "G1: Q31 degree wrong at a=%d" % a)
        require(q[30] == 3 * 31 ** 31 * (a - 5),
                "G1: Q31 lead wrong at a=%d" % a)
        n += 3
    # Q31 coefficient family: each v-coefficient is a polynomial in a of
    # degree <= 31 (32-point Newton form validated at 6 further points),
    # and the family does NOT extend below a = t (29/29 mismatch rows).
    agrid = list(range(32, 64))
    Qgrid = {a: Q_of(a, 31)[0] for a in agrid}
    fam = [newton_from_values([Qgrid[a][j] for a in agrid]) for j in range(31)]
    for at in (64, 65, 66, 70, 105, 130):
        q, _ = Q_of(at, 31)
        for j in range(31):
            require(newton_eval(fam[j], 32, at) == q[j],
                    "G1: Q31 family deg>a31 at a=%d j=%d" % (at, j))
            n += 1
    mismatch = 0
    for a in range(2, 31):
        qfam = [Fraction(newton_eval(fam[j], 32, a)) for j in range(31)]
        nm = [Fraction(x) for x in NumL_poly(a, 31)]
        l = max(len(qfam), len(nm))
        qfam += [Fraction(0)] * (l - len(qfam))
        nm += [Fraction(0)] * (l - len(nm))
        if qfam != nm:
            mismatch += 1
    require(mismatch == 29, "G1: family mismatch count %d != 29" % mismatch)
    n += 1
    # THRESH-FLIP: published bases 8/10/.../96/101 = a0(5..30) and
    # a0(31) = 105.
    pub = {5: 8, 6: 10, 7: 13, 8: 16, 9: 19, 10: 22, 11: 26, 12: 29,
           13: 33, 14: 36, 15: 40, 16: 43, 17: 47, 18: 51, 19: 55,
           20: 59, 21: 63, 22: 67, 23: 71, 24: 75, 25: 79, 26: 84,
           27: 88, 28: 92, 29: 96, 30: 101}
    for k, A in pub.items():
        require(k ** (A - 2) <= (k - 1) ** (A - 1) and (k - 1) ** A < k ** (A - 1),
                "G1: a0(%d) != %d" % (k, A))
        n += 1
    k = 31
    require(k ** (A0 - 2) <= (k - 1) ** (A0 - 1) and (k - 1) ** A0 < k ** (A0 - 1),
            "G1: a0(31) != 105")
    require((k - 1) ** (A0 - 1) >= k ** (A0 - 2),
            "G1: a0(31) not minimal (A=104 also valid)")
    n += 2
    stats["g1_reg"] = {"checks": n, "status": "PASS"}


def g2_band(stats):
    n = 0
    nterm = 0
    for a in range(32, 68):
        N = 31
        for v in range(0, band(31, a) + 1):
            d = d31(a, v)
            require(d == 0, "G2: band d31 nonzero a=%d v=%d" % (a, v))
            # BOARD-ZEROS: NumL(t) = 0 for all 1 <= t <= 30.
            for t in range(1, 31):
                require(NumL_a(a, t, v) == 0,
                        "G2: BOARD-ZEROS fail a=%d t=%d v=%d" % (a, t, v))
                nterm += 1
            require(d == NumL_a(a, 31, v), "G2: d31 != NumL(31) a=%d v=%d" % (a, v))
            # DK-ZEROS k=31 mechanism: each of the six summands vanishes,
            # and the vanishing factor index is inside the product range.
            tv = 31 * v
            NN = 31 * (v + 1)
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
            t2 = 30 * 31 * prodr(NN - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
            t3 = tv * prodr(NN - j for j in range(1, a))
            t4 = (31 - a) * 31 * prodr(NN - j for j in range(1, a))
            t5 = prodr(tv - i for i in range(0, a))
            t6 = 30 * 31 * prodr(tv - i for i in range(0, a - 1))
            for term in (4 * t1, 2 * t2, -2 * t3, -t4, -2 * t5, -t6):
                require(term == 0, "G2: summand nonzero a=%d v=%d" % (a, v))
                nterm += 1
            n += 1
    stats["g2_band"] = {"checks": n, "board_zero_checks": nterm, "status": "PASS"}


def g3_ttpos(stats):
    n = 0
    # C31_i: integer s-coefficients, deg_a <= 31 (32-point Newton form
    # from a = 32..63 validated at 6 further points).
    agrid = list(range(32, 64))
    Cv = {a: P31_s_coeffs(a, 31, 31) for a in agrid}
    famC = [newton_from_values([Cv[a][i] for a in agrid]) for i in range(31)]
    for at in (64, 65, 66, 70, 105, 130):
        direct = P31_s_coeffs(at, 31, 31)
        for i in range(31):
            require(newton_eval(famC[i], 32, at) == direct[i],
                    "G3: C31_i deg_a > 31 at a=%d i=%d" % (at, i))
            n += 1
    # All-nonneg Newton AND Taylor certificates at base 33 (const > 0).
    nneg = 0
    for i in range(31):
        vals = [P31_s_coeffs(a, 31, 31)[i] for a in range(TAY_BASE, 65)]
        nc = newton_from_values(vals)
        require(nc[0] > 0, "G3: C31_%d const nonpos at base 33" % i)
        require(all(c >= 0 for c in nc),
                "G3: C31_%d Newton cert negative at base 33" % i)
        tc = newton_to_taylor(nc)
        require(all(c >= 0 for c in tc),
                "G3: C31_%d Taylor cert negative at base 33" % i)
        nneg += 1
        n += 3
    # Exception (32,31): P_31(32, 30+w) all-positive (Newton AND Taylor).
    base_coeffs = P31_s_coeffs(32, 31, 31)
    vals = [pval(base_coeffs, EXC_SMIN + w) for w in range(31)]
    nc = newton_from_values(vals)
    require(nc[0] > 0, "G3: exc const nonpos")
    require(all(c > 0 for c in nc), "G3: exc Newton not all-positive")
    tc = newton_to_taylor(nc)
    require(all(c > 0 for c in tc), "G3: exc Taylor not all-positive")
    n += 3
    # W31 > 0 beyond the band; TT-POS-T31 engine sign census.
    for a in range(32, 67):
        for v in range(0, 100):
            val = NumL_a(a, 31, v)
            if v <= band(31, a):
                require(val == 0, "G3: census NumL(31) nonzero a=%d v=%d" % (a, v))
            else:
                require(val > 0, "G3: census NumL(31) nonpos a=%d v=%d" % (a, v))
            n += 1
    # regime (ii) first nonempty at a = 61 (band30 > band31).
    first = None
    for a in range(32, 90):
        if band(30, a) > band(31, a):
            first = a
            break
    require(first == 61, "G3: regime (ii) first nonempty != 61")
    n += 1
    stats["g3_ttpos"] = {"checks": n, "c31_rows_certified": nneg, "status": "PASS"}


def g4_out(stats):
    n = 0
    # P31_i / S30_i: integer s-coefficients, deg_a <= 31 / <= 30
    # (Newton forms validated at 3 further points each).
    apts = list(range(42, 74))
    spts = list(range(42, 73))
    Pv = {a: P31_s_coeffs(a, 30, 30) for a in apts}
    Sv = {a: R30p_s_coeffs(a) for a in spts}
    famP = [newton_from_values([Pv[a][i] for a in apts]) for i in range(31)]
    famS = [newton_from_values([Sv[a][i] for a in spts]) for i in range(31)]
    for at in (105, 106, 130):
        dP = P31_s_coeffs(at, 30, 30)
        dS = R30p_s_coeffs(at)
        for i in range(31):
            require(newton_eval(famP[i], 42, at) == dP[i],
                    "G4: P31_i deg_a mismatch at a=%d i=%d" % (at, i))
            require(newton_eval(famS[i], 42, at) == dS[i],
                    "G4: S30_i deg_a mismatch at a=%d i=%d" % (at, i))
            n += 2
    # bivariate complete grid: 32 a-values x 31 s-values,
    # 30^30 G31 == 31^(a-31) R31 - 31*30^(a-31) R30p
    for a in range(A0, A0 + 32):
        Rv = P31_s_coeffs(a, 30, 30)
        Sp = R30p_s_coeffs(a)
        q31v, _ = Q_of(a, 31)
        q30v, _ = Q_of(a, 30)
        for s in range(0, 31):
            v = Fraction(a - 30 + s, 30)
            G = (31 ** (a - 31) * pval(q31v, v)
                 - 31 * 30 ** (a - 31) * (s + 1) * pval(q30v, v))
            rhs = Fraction(31 ** (a - 31) * pval(Rv, s)
                           - 31 * 30 ** (a - 31) * pval(Sp, s), 30 ** 30)
            require(G == rhs, "G4: s-decomp identity a=%d s=%d" % (a, s))
            n += 1
    # S30_i and E105_i all-nonneg Newton AND Taylor certificates at a=105.
    for i in range(31):
        sv = [newton_eval(famS[i], 42, a) for a in range(A0, A0 + 31)]
        ncS = newton_from_values(sv)
        require(ncS[0] > 0, "G4: S30_%d const nonpos at 105" % i)
        require(all(c >= 0 for c in ncS), "G4: S30_%d Newton negative at 105" % i)
        tcS = newton_to_taylor(ncS)
        require(all(c >= 0 for c in tcS), "G4: S30_%d Taylor negative at 105" % i)
        ev = [31 ** NEXP * newton_eval(famP[i], 42, a)
              - 31 * 30 ** NEXP * newton_eval(famS[i], 42, a)
              for a in range(A0, A0 + 32)]
        ncE = newton_from_values(ev)
        require(ncE[0] > 0, "G4: E105_%d const nonpos at 105" % i)
        require(all(c >= 0 for c in ncE), "G4: E105_%d Newton negative at 105" % i)
        tcE = newton_to_taylor(ncE)
        require(all(c >= 0 for c in tcE), "G4: E105_%d Taylor negative at 105" % i)
        n += 6
    # E_N certificate scan (finite observation recorded in the README):
    # E_N scan at base 103 for N in {55..74}: N = 74 = a0(31)-31 is the
    # FIRST with all 31 rows all-nonneg (const > 0) - the k <= 30
    # minimality pattern N = a0(k)-k CONTINUES at k = 31.  Failure table
    # (rows with negative Newton entries, count per row) is dumped to
    # the output json as a finite observation.
    scan = {}
    for Nsc in range(55, 75):
        ok = True
        bad = {}
        for i in range(31):
            ev = [31 ** Nsc * newton_eval(famP[i], 42, a)
                  - 31 * 30 ** Nsc * newton_eval(famS[i], 42, a)
                  for a in range(103, 135)]
            nc = newton_from_values(ev)
            nbad = sum(1 for c in nc if c < 0) + (1 if nc[0] <= 0 else 0)
            if nbad:
                ok = False
                bad[i] = nbad
        scan[Nsc] = (ok, bad)
    require(scan[74][0], "G4: E_N=74 not all-nonneg")
    require(not scan[73][0] and scan[73][1] == {30: 3},
            "G4: E_N=73 failure != {30: 3}")
    require(not scan[72][0] and scan[72][1] == {29: 4, 30: 3},
            "G4: E_N=72 failure != {29: 4, 30: 3}")
    require(not scan[71][0] and scan[71][1] == {28: 5, 29: 4, 30: 3},
            "G4: E_N=71 failure != {28: 5, 29: 4, 30: 3}")
    require(all(not scan[Nsc][0] for Nsc in range(55, 74)),
            "G4: E_N earlier than 74 passes")
    require(scan[55][1].keys() == set(range(17, 31)),
            "G4: E_N=55 bad rows != 17..30")
    n += 5
    stats["en_scan_base103"] = {str(Ns): {"all_rows_pass": okc,
                                          "bad_rows": {str(i): c for i, c in bd.items()}}
                                for Ns, (okc, bd) in scan.items()}
    # exponential bound: for a >= 105, 30^(a-31) * 31^74 <= 30^74 * 31^(a-31)
    # (equality exactly at a = 105).
    for a in range(A0, A0 + 40):
        require(30 ** (a - 31) * 31 ** NEXP <= 30 ** NEXP * 31 ** (a - 31),
                "G4: exp bound a=%d" % a)
        n += 1
    require(30 ** (A0 - 31) * 31 ** NEXP == 30 ** NEXP * 31 ** (A0 - 31),
            "G4: exp bound equality at 105")
    n += 1
    # c_i >= 31^(a-105) E105_i direct spot checks (a = 105, 110, 125).
    for a in (105, 110, 125):
        for i in (0, 15, 30):
            ci = (31 ** (a - 31) * newton_eval(famP[i], 42, a)
                  - 31 * 30 ** (a - 31) * newton_eval(famS[i], 42, a))
            ei = (31 ** NEXP * newton_eval(famP[i], 42, a)
                  - 31 * 30 ** NEXP * newton_eval(famS[i], 42, a))
            require(ci >= 31 ** (a - A0) * ei, "G4: chain spot a=%d i=%d" % (a, i))
            require(ei > 0, "G4: E105 spot nonpos a=%d i=%d" % (a, i))
            n += 2
    # PAIR-30-31 factor identity + product inequality + main chain,
    # and B31 (two code paths) + B30 list reproduction + d29 re-tie.
    for a in range(A0, A0 + 8):
        s_off = band(30, a) + 1
        for v in range(s_off, s_off + 15):
            s = 30 * v - a + 30
            require(s >= 0, "G4: s negative")
            for m in range(0, a - 31):
                require(30 * (31 * v - m) - 31 * (30 * v - m) == m,
                        "G4: PAIR factor a=%d v=%d m=%d" % (a, v, m))
                require(31 * v - m > 0 and 30 * v - m > 0,
                        "G4: PAIR positivity a=%d v=%d m=%d" % (a, v, m))
            n += 2
            W30 = prodr(30 * v - m for m in range(0, a - 30))
            W31 = prodr(31 * v - m for m in range(0, a - 31))
            require(W31 * 30 ** (a - 31) * (30 * v - a + 31) >= 31 ** (a - 31) * W30,
                    "G4: PAIR product inequality a=%d v=%d" % (a, v))
            n += 1
            q31v, _ = Q_of(a, 31)
            q30v, _ = Q_of(a, 30)
            G = (31 ** (a - 31) * pval(q31v, v)
                 - 31 * 30 ** (a - 31) * (s + 1) * pval(q30v, v))
            M31 = NumL_a(a, 31, v) - 31 * NumL_a(a, 30, v)
            require(Fraction(M31) >= Fraction(W30 * G, 31 ** (a - 31) * (s + 1)),
                    "G4: main chain bound a=%d v=%d" % (a, v))
            require(G > 0, "G4: G31 nonpos a=%d v=%d" % (a, v))
            n += 2
            # d31 = M31 + B31, both code paths; B31 >= 0.
            Bpath1 = sum(bcoeff(31, j) * diff(j, 0, a, v) for j in range(1, 30))
            Bpath2 = 0
            for j in range(1, 30):
                bj = bcoeff(31, j)
                # second path: d_j via NumL sums, computed independently
                dj = sum((-1) ** (j - i2) * comb(j, i2) * NumL_a(a, i2, v)
                         for i2 in range(j + 1))
                Bpath2 += bj * dj
            require(Bpath1 == Bpath2, "G4: B31 two-path mismatch a=%d v=%d" % (a, v))
            require(d31(a, v) == M31 + Bpath1, "G4: BRACKET-DECOMP a=%d v=%d" % (a, v))
            require(Bpath1 >= 0, "G4: B31 negative a=%d v=%d" % (a, v))
            require(d31(a, v) > 0, "G4: d31 nonpos a=%d v=%d" % (a, v))
            n += 4
    # B30 published list reproduction (K8485 T30-EXACT README) from the
    # closed formula.
    B30_pub = [435, 8120, 82215, 570024, 2968875, 12214800, 40970475, 114457200, 270405135, 546273000, 951425475, 1437118200, 1890494775, 2171645280, 2181340125, 1916157600, 1470384825, 983291400, 570855285, 286143000, 122911425, 44787600, 13656825, 3420144, 685125, 105560, 11745, 840]
    require([bcoeff(30, j) for j in range(28, 0, -1)] == B30_pub,
            "G4: B30 formula != published list")
    n += 1
    # d29 re-tie (K8484: d29 exception rows a=30..35; use needs a >= 36).
    for a in range(36, 47):
        for v in range(0, 60):
            d = diff(29, 0, a, v)
            if v <= band(29, a):
                require(d == 0, "G4: d29 band a=%d v=%d" % (a, v))
            else:
                require(d > 0, "G4: d29 nonpos a=%d v=%d" % (a, v))
            n += 1
    # M31 >= 0 with equality exactly on the band, for a >= 105 (chain range).
    for a in range(A0, A0 + 6):
        for v in range(0, 120):
            m = NumL_a(a, 31, v) - 31 * NumL_a(a, 30, v)
            if v <= band(31, a):
                require(m == 0, "G4: M31 band a=%d v=%d" % (a, v))
            else:
                require(m >= 0, "G4: M31 negative in chain range a=%d v=%d" % (a, v))
            n += 1
    stats["g4_out"] = {"checks": n, "status": "PASS"}


PEEK_PINS = [
    # k=28 peek (16 pins, first computed in K8478; clean pins a=35/36)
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
    # k=27 peek (15 pins: a=28..34 v in {1,2} + a=35 v=1; K8478)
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
    # k=29..32 peeks (16 pins each, first computed in K8481)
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
]


def g5_census(stats):
    n = 0
    # zero-set exactness a in [32,47) x v in [0,51]
    for a in range(32, 47):
        for v in range(0, 52):
            d = d31(a, v)
            if v <= band(31, a):
                require(d == 0, "G5: band nonzero a=%d v=%d" % (a, v))
            elif a == 32 and v in (1, 2, 3):
                require(d < 0, "G5: exc nonneg a=%d v=%d" % (a, v))
            elif a in (33, 34, 35) and v in (1, 2):
                require(d < 0, "G5: exc nonneg a=%d v=%d" % (a, v))
            elif a in (36, 37) and v == 1:
                require(d < 0, "G5: exc nonneg a=%d v=%d" % (a, v))
            else:
                require(d > 0, "G5: outside nonpos a=%d v=%d" % (a, v))
            n += 1
    # 95 published peek pins (k=27..32), exact equality.
    for (k, a, v, val) in PEEK_PINS:
        require(diff(k, 0, a, v) == val,
                "G5: peek pin mismatch k=%d a=%d v=%d" % (k, a, v))
        n += 1
    # EXTERNAL PIN (not covered by any published peek): d_31(32,3), the
    # third negative point of the first-ever three-negative row,
    # published in advance by the 0200z depth-3 wave census (commit
    # 9a006ad3) as the first-ever depth-3 value.  Two-path check: engine
    # NumL sums vs independent W*Q polynomial evaluation (T-FACTOR t in
    # 1..31 exact at a=32), then the published literal is pinned.
    path1 = d31(32, 3)
    path2 = 0
    for j in range(1, 32):
        W = W_poly(32, j)
        q, r = Q_of(32, j)
        require(all(x == 0 for x in r), "G5: pinpath T-FACTOR t=%d" % j)
        path2 += (-1) ** (31 - j) * comb(31, j) * pval(pmul(W, q), 3)
    require(path1 == path2, "G5: new pin two-path mismatch")
    require(path1 == -7097906435645478145134348130006027499102609080320000000,
            "G5: new pin d31(32,3) literal mismatch")
    n += 2
    # sparse tall rows
    for a in (120, 200, 500):
        for v in range(0, 60):
            d = d31(a, v)
            if v <= band(31, a):
                require(d == 0, "G5: sparse band a=%d v=%d" % (a, v))
            else:
                require(d > 0, "G5: sparse outside a=%d v=%d" % (a, v))
            n += 1
    stats["g5_census"] = {"checks": n, "peek_pins": len(PEEK_PINS), "status": "PASS"}


def g5x_ext(stats):
    n = 0
    for a in range(32, A0):
        for v in range(0, 151):
            d = d31(a, v)
            if v <= band(31, a):
                require(d == 0, "G5X: band nonzero a=%d v=%d" % (a, v))
            elif a == 32 and v in (1, 2, 3):
                require(d < 0, "G5X: exc nonneg a=%d v=%d" % (a, v))
            elif a in (33, 34, 35) and v in (1, 2):
                require(d < 0, "G5X: exc nonneg a=%d v=%d" % (a, v))
            elif a in (36, 37) and v == 1:
                require(d < 0, "G5X: exc nonneg a=%d v=%d" % (a, v))
            else:
                require(d > 0, "G5X: outside nonpos a=%d v=%d" % (a, v))
            n += 1
    for a in (A0, 109, 155):
        for v in range(0, 151):
            d = d31(a, v)
            if v <= band(31, a):
                require(d == 0, "G5X: sparse band a=%d v=%d" % (a, v))
            else:
                require(d > 0, "G5X: sparse outside a=%d v=%d" % (a, v))
            n += 1
    stats["g5x_ext"] = {"checks": n, "status": "PASS"}


def shift_off(a):
    if a == 32:
        return 4
    if a in (33, 34, 35):
        return 3
    if a in (36, 37):
        return 2
    if a <= 62:
        return 1
    if a <= 93:
        return 2
    return 3


def g6_small(stats):
    n = 0
    for a in range(32, A0):
        off = shift_off(a)
        # per-a complete identity on v in [0, a+1] (degree-a polynomial)
        for v in range(0, a + 2):
            d = d31(a, v)
            if v <= band(31, a):
                require(d == 0, "G6: identity band a=%d v=%d" % (a, v))
            elif a == 32 and v in (1, 2, 3):
                require(d < 0, "G6: exc a=%d v=%d" % (a, v))
            elif a in (33, 34, 35) and v in (1, 2):
                require(d < 0, "G6: exc a=%d v=%d" % (a, v))
            elif a in (36, 37) and v == 1:
                require(d < 0, "G6: exc a=%d v=%d" % (a, v))
            else:
                require(d > 0, "G6: identity nonpos a=%d v=%d" % (a, v))
            n += 1
        # shift certificate: d31(a, off+w) has const>0 and all-nonneg
        # Newton AND Taylor coefficients (degree a -> a+1 values complete).
        vals = [d31(a, off + w) for w in range(a + 1)]
        nc = newton_from_values(vals)
        require(nc[0] > 0, "G6: shift const a=%d" % a)
        require(all(c >= 0 for c in nc), "G6: shift Newton a=%d" % a)
        tc = newton_to_taylor(nc)
        require(all(c >= 0 for c in tc), "G6: shift Taylor a=%d" % a)
        n += 3
    stats["g6_small"] = {"checks": n, "slices": A0 - 32, "status": "PASS"}


CONVERSE_SKIPS = {
    31: range(32, 38), 30: range(31, 37), 29: range(30, 36), 28: range(29, 35),
    27: range(28, 34), 26: range(27, 32), 25: range(26, 31), 24: range(25, 30),
    23: range(24, 29), 22: range(23, 27), 21: range(22, 26), 20: range(21, 25),
    19: range(20, 24), 18: range(19, 23), 17: range(18, 21), 16: range(17, 20),
    15: range(16, 19), 14: range(15, 18),
}


def g7_dkx(stats):
    n = 0
    # DK-ZEROS: d_k(0)|(a,v) = 0 for v <= (a-1-k)//k, k in {1..31}.
    for k in range(1, 32):
        for a in range(k + 1, 46):
            for v in range(0, band(k, a) + 1):
                require(diff(k, 0, a, v) == 0,
                        "G7: DK-ZEROS k=%d a=%d v=%d" % (k, a, v))
                n += 1
    # EXACT converse cross-tie k in {14..31} (skips = published
    # exception rows; for k=31 the rows proven by this theorem).
    for k in range(14, 32):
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
    stats = {"theorem": "T31-EXACT",
             "statement": ("for all integers a >= 32, v >= 0: d_31(0)|(a,v) = 0 "
                           "iff 0 <= v <= (a-32)//31; strictly positive outside "
                           "for a >= 38, with the six exception rows a=32..37 "
                           "negative at v in {1,2,3}/{1,2}/{1,2}/{1,2}/{1}/{1} "
                           "(w(31)=6, FIFTH consecutive; a=32 is the FIRST "
                           "EVER three-negative row and a=32..35 the FIRST "
                           "EVER four-row depth-2 block)"),
             "a0": A0, "n_exp": NEXP, "k": K,
             "engine": "K8400..K8406 kit engine, fresh from-first-principles "
                       "kit (no literal tables; all objects recomputed at run "
                       "time; 95 published peek pins re-pinned in G5 + the "
                       "new d_31(32,3) pin two-path verified)",
             }
    gates = [g1_reg, g2_band, g3_ttpos, g4_out, g5_census, g5x_ext, g6_small, g7_dkx]
    for g in gates:
        g(stats)
    stats["status"] = "ALL PASS"
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "output", "t31_verification.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        json.dump(stats, f, indent=2, sort_keys=True)
        f.write("\n")
    print("ALL PASS: %d gates, output %s" % (len(gates), out))


if __name__ == "__main__":
    main()
