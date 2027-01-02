"""xcheck_t30exact.py - Theorem T30-EXACT (K8485) independent third-party
xcheck: independent rebuild from first principles.

Published kit: research/experiments/caps-m4row-t30exact-20270102
(commit cb12cd7cc4, 2027-01-02T01:46:14Z, 0145z fast lane).

This verifier was written AFTER reading the published kit's claims (README +
docstring) but with ALL machinery implemented by deliberately different
algorithms, so that a coding slip in the published kit's machinery would be
caught by disagreement:

    engine NumL        : reimplemented from the published formula with
                         math.prod (vs the kit's manual prodr loop);
    binomials          : Pascal's triangle (vs math.comb);
    Newton coefficients: divided differences (vs the kit's differencing
                         table), evaluated by Horner in the Newton basis
                         (vs the kit's comb(w, j) closed form);
    Newton -> Taylor   : explicit basis expansion (vs the kit's Stirling
                         numbers);
    NumL as a polynomial in v: evaluation at 0..a-1 + interpolation
                         (vs the kit's symbolic product of linear factors);
    substitution objects (C30, P30, S29): integer sampling at s = 0..29 +
                         interpolation (vs the kit's direct binomial
                         substitution subst_lin);
    a0(30)             : upward scan from A = 31 (proves minimality directly,
                         vs the kit's two-point check).

Embedded published data (PEEK_PINS, B29 list, a0(5..29) table, E_N failure
table) was MACHINE-EXTRACTED from the published kit files (zero hand
transcription; extraction asserted 95 pins / 27 B29 coefficients / 25 a0
rows / 17 E_N rows).

Gates (all fail-closed; exit 0 + "ALL PASS" only if every gate passes):

    X1 ENGINE    independent NumL regression: NumL(0) = 0, T1 closed form
    X2 THRESH    a0(30) = 101 by upward scan (A = 100 fails cond2);
                 published a0(5..29) table recheck with minimality
    X3 THM-GRID  theorem grid a in [31,131) x v in [0,200]: zero iff band,
                 outside sign, six exception rows - EXTENDS the published
                 G5X grid ([31,101) x [0,150]) by 30 rows past the
                 certificate base and v to 200
    X4 THM-SPARSE sparse tall rows a in {160,200,300,500,1000} x v in [0,90]
    X5 PINS      95 published peek pins (k=27..32), exact equality
    X6 BRACKET   coefficient-level binomial identity for B30 (all i),
                 B29 published list (K8484) from the closed formula,
                 d30 = M30 + B30 sampling check, B30 >= 0 in chain range
    X7 GOBJ      P30/S29 families rebuilt by sampling+interpolation,
                 validated at a in {101,102,130}, 31x30 bivariate identity
                 grid at a in [101,132), S29/E101 all-nonneg Newton AND
                 Taylor certificates at a = 101
    X8 ENSCAN    E_N scan at base 99 (N in 55..71) rebuilt independently;
                 failure table must EQUAL the published table byte-for-byte;
                 N = 71 first pass
    X9 TTPOS     C30 family rebuilt by sampling+interpolation, certificates
                 at base 32, exception (31,30) closed at s_min = 29,
                 NumL(30) sign census
    X10 MDRIFT   M30 first-negative drift a in [31,100] must equal the
                 published drift list; [200,700] window: a in [31,100)
                 fully dirty (501/501), a = 100 partial 159/501 starting
                 exactly at v = 542; M30 >= 0 on band-zero pattern for
                 a in [101,107)

Deterministic, fail-closed, stdlib only, byte-identical rerun.
"""

import json
import os
import sys
from fractions import Fraction
from math import prod

# ---- embedded published data (machine-extracted; see module docstring) ----
# PEEK_PINS: 95 pins. B29_PUB: K8484 published list. A0_PUB: a0(5..29).
# EN_PUB: published E_N failure table (base 99).
# ---- embedded published data (machine-extracted) ----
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
]
B29_PUB = [406, 7308, 71253, 475020, 2375100, 9364680, 30045015, 80120040, 180270090, 345972900, 570855285, 814366980, 1008263880, 1085822640, 1017958725, 830334960, 588153930, 360540180, 190285095, 85842900, 32776380, 10450440, 2731365, 570024, 91350, 10556, 783]
A0_PUB = {5: 8, 6: 10, 7: 13, 8: 16, 9: 19, 10: 22, 11: 26, 12: 29, 13: 33, 14: 36, 15: 40, 16: 43, 17: 47, 18: 51, 19: 55, 20: 59, 21: 63, 22: 67, 23: 71, 24: 75, 25: 79, 26: 84, 27: 88, 28: 92, 29: 96}
EN_PUB = {55: {'all_rows_pass': False, 'bad_rows': {18: 14, 19: 13, 20: 12, 21: 11, 22: 10, 23: 9, 24: 8, 25: 7, 26: 6, 27: 5, 28: 4, 29: 3}}, 56: {'all_rows_pass': False, 'bad_rows': {18: 14, 19: 13, 20: 12, 21: 11, 22: 10, 23: 9, 24: 8, 25: 7, 26: 6, 27: 5, 28: 4, 29: 3}}, 57: {'all_rows_pass': False, 'bad_rows': {19: 13, 20: 12, 21: 11, 22: 10, 23: 9, 24: 8, 25: 7, 26: 6, 27: 5, 28: 4, 29: 3}}, 58: {'all_rows_pass': False, 'bad_rows': {20: 12, 21: 11, 22: 10, 23: 9, 24: 8, 25: 7, 26: 6, 27: 5, 28: 4, 29: 3}}, 59: {'all_rows_pass': False, 'bad_rows': {20: 12, 21: 11, 22: 10, 23: 9, 24: 8, 25: 7, 26: 6, 27: 5, 28: 4, 29: 3}}, 60: {'all_rows_pass': False, 'bad_rows': {21: 11, 22: 10, 23: 9, 24: 8, 25: 7, 26: 6, 27: 5, 28: 4, 29: 3}}, 61: {'all_rows_pass': False, 'bad_rows': {22: 10, 23: 9, 24: 8, 25: 7, 26: 6, 27: 5, 28: 4, 29: 3}}, 62: {'all_rows_pass': False, 'bad_rows': {23: 9, 24: 8, 25: 7, 26: 6, 27: 5, 28: 4, 29: 3}}, 63: {'all_rows_pass': False, 'bad_rows': {23: 9, 24: 8, 25: 7, 26: 6, 27: 5, 28: 4, 29: 3}}, 64: {'all_rows_pass': False, 'bad_rows': {24: 8, 25: 7, 26: 6, 27: 5, 28: 4, 29: 3}}, 65: {'all_rows_pass': False, 'bad_rows': {25: 7, 26: 6, 27: 5, 28: 4, 29: 3}}, 66: {'all_rows_pass': False, 'bad_rows': {26: 6, 27: 5, 28: 4, 29: 3}}, 67: {'all_rows_pass': False, 'bad_rows': {27: 5, 28: 4, 29: 3}}, 68: {'all_rows_pass': False, 'bad_rows': {28: 4, 29: 3}}, 69: {'all_rows_pass': False, 'bad_rows': {29: 3}}, 70: {'all_rows_pass': False, 'bad_rows': {29: 3}}, 71: {'all_rows_pass': True, 'bad_rows': {}}}

assert len(PEEK_PINS) == 95, "pin table extraction corrupted"
assert len(B29_PUB) == 27, "B29 table extraction corrupted"
assert len(A0_PUB) == 25, "a0 table extraction corrupted"
assert sorted(EN_PUB.keys()) == list(range(55, 72)), \
    "E_N table extraction corrupted"

K = 30
A0 = 101


class KitError(Exception):
    pass


def require(cond, msg):
    if not cond:
        raise KitError(msg)


# ------------------------------------------------- independent engine ----

def numl(a, t, v):
    """NumL(a, t, v) - reimplemented from the published formula."""
    N = t * (v + 1)
    tv = t * v
    s = 4 * prod(N - j for j in range(4, a)) * prod(tv - i for i in range(4))
    s += 2 * (t - 1) * t * prod(N - j for j in range(4, a)) * \
        prod(tv - i for i in range(3))
    s -= 2 * tv * prod(N - j for j in range(1, a))
    s -= (t - a) * t * prod(N - j for j in range(1, a))
    s -= 2 * prod(tv - i for i in range(a))
    s -= (t - 1) * t * prod(tv - i for i in range(a - 1))
    return s


def _pascal_rows(n):
    rows = [[1]]
    for _ in range(n):
        prev = rows[-1]
        rows.append([1] + [prev[i] + prev[i + 1]
                           for i in range(len(prev) - 1)] + [1])
    return rows


BIN = _pascal_rows(33)


def dk(k, a, v):
    """d_k(0)|(a,v) via the alternating binomial sum, Pascal binomials."""
    total = 0
    for j in range(k + 1):
        term = BIN[k][j] * numl(a, j, v)
        total += term if ((k - j) % 2 == 0) else -term
    return total


def d30(a, v):
    return dk(30, a, v)


def band(k, a):
    return (a - 1 - k) // k


# ------------------------------- independent polynomial machinery ---------

def newton_coeffs(xs, ys):
    """Newton-form coefficients at xs[0], xs[1], ... via divided differences."""
    n = len(xs)
    c = [Fraction(y) for y in ys]
    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
            c[i] = (c[i] - c[i - 1]) / (xs[i] - xs[i - j])
    return c


def newton_eval(c, xs, x):
    """Horner in the Newton basis."""
    r = Fraction(0)
    for j in range(len(c) - 1, -1, -1):
        r = r * (Fraction(x) - xs[j]) + c[j]
    return r


def newton_to_taylor(c, xs):
    """Monomial coefficients of the Newton form by explicit basis expansion."""
    acc = [Fraction(0)] * len(c)
    basis = [Fraction(1)]
    for j in range(len(c)):
        for i, b in enumerate(basis):
            acc[i] += c[j] * b
        nb = [Fraction(0)] * (len(basis) + 1)
        for i, b in enumerate(basis):
            nb[i + 1] += b
            nb[i] -= b * xs[j]
        basis = nb
    while acc and acc[-1] == 0:
        acc.pop()
    return acc or [Fraction(0)]


def pmul(p, q):
    r = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, pi in enumerate(p):
        if pi:
            for j, qj in enumerate(q):
                r[i + j] += pi * qj
    return r


def pval(p, x):
    r = Fraction(0)
    x = Fraction(x)
    for c in reversed(p):
        r = r * x + c
    return r


def numl_poly(a, t):
    """NumL(a, t, .) as monomial coefficients in v, by evaluation at
    v = 0..a-1 (degree <= a-1) and divided-difference interpolation.
    Independent of the kit's symbolic factor-product construction."""
    xs = list(range(a))
    ys = [numl(a, t, v) for v in xs]
    return newton_to_taylor(newton_coeffs(xs, ys), xs)


def w_poly(a, t):
    r = [Fraction(1)]
    for m in range(a - t):
        r = pmul(r, [Fraction(-m), Fraction(t)])
    return r


def q_of(a, t):
    """(quotient, remainder) of NumL(a,t,.) / W(a,t,.) as v-polynomials."""
    num = numl_poly(a, t)
    den = w_poly(a, t)
    num = list(num)
    q = [Fraction(0)] * max(1, len(num) - len(den) + 1)
    while True:
        while num and num[-1] == 0:
            num.pop()
        if len(num) < len(den):
            break
        sh = len(num) - len(den)
        c = num[-1] / den[-1]
        q[sh] = c
        for i in range(len(den)):
            num[sh + i] -= c * den[i]
        num.pop()
    while q and q[-1] == 0:
        q.pop()
    return (q or [Fraction(0)]), (num or [Fraction(0)])


def subst_object(q, shift, div, mult_pow, extra_s1=False):
    """Integer s-coefficients of div^mult_pow * q((shift+s)/div), optionally
    times (s+1), derived by integer sampling at s = 0..deg and interpolation
    (independent of the kit's direct binomial substitution)."""
    deg = len(q) - 1 + (1 if extra_s1 else 0)
    xs = list(range(deg + 1))
    ys = []
    for s in xs:
        val = Fraction(div) ** mult_pow * pval(q, Fraction(shift + s, div))
        if extra_s1:
            val *= (s + 1)
        require(val.denominator == 1,
                "non-integer sample shift=%d div=%d s=%d" % (shift, div, s))
        ys.append(int(val))
    coeffs = newton_to_taylor(newton_coeffs(xs, ys), xs)
    for c in coeffs:
        require(c.denominator == 1, "non-integer subst coefficient")
    return [int(c) for c in coeffs]


def c30(a):
    """C30_i: s-coefficients of 30^29 * Q30(a, (a-30+s)/30)."""
    q, r = q_of(a, 30)
    require(all(x == 0 for x in r), "T-FACTOR t=30 inexact at a=%d" % a)
    return subst_object(q, a - 30, 30, 29)


def p30(a):
    """P30_i: s-coefficients of 29^29 * Q30(a, (a-29+s)/29)."""
    q, r = q_of(a, 30)
    require(all(x == 0 for x in r), "T-FACTOR t=30 inexact at a=%d" % a)
    return subst_object(q, a - 29, 29, 29)


def s29(a):
    """S29_i: s-coefficients of 29^29 * (s+1) * Q29(a, (a-29+s)/29)."""
    q, r = q_of(a, 29)
    require(all(x == 0 for x in r), "T-FACTOR t=29 inexact at a=%d" % a)
    return subst_object(q, a - 29, 29, 29, extra_s1=True)


def bcoeff(k, j):
    return (k - j - 1) * BIN[k][k - j]


def m30(a, v):
    return numl(a, 30, v) - 30 * numl(a, 29, v)


# ------------------------------------------------------------------ gates --

def x1_engine(stats):
    n = 0
    for a in range(6, 30):
        for v in range(0, 25):
            require(numl(a, 0, v) == 0, "X1: NumL(0) nonzero a=%d v=%d" % (a, v))
            n += 1
    for a in range(6, 30):
        for v in range(0, 35):
            t1v = 3 * (a - 5)
            for i in range(0, a - 1):
                t1v *= (v - i)
            require(numl(a, 1, v) == t1v, "X1: T1 form a=%d v=%d" % (a, v))
            n += 1
    # engine internal cross-path: product form vs polynomial form
    for (a, t) in ((12, 7), (20, 13), (31, 30), (45, 29)):
        poly = numl_poly(a, t)
        for v in range(0, 12):
            require(pval(poly, v) == numl(a, t, v),
                    "X1: poly/product mismatch a=%d t=%d v=%d" % (a, t, v))
            n += 1
    stats["x1_engine"] = {"checks": n, "status": "PASS"}


def x2_thresh(stats):
    n = 0
    # a0(30) by upward scan: first A with cond1 and cond2.
    found = None
    for A in range(31, 220):
        c1 = 30 ** (A - 2) <= 29 ** (A - 1)
        c2 = 29 ** A < 30 ** (A - 1)
        if c1 and c2:
            found = A
            break
    require(found == 101, "X2: a0(30) scan found %r != 101" % found)
    n += 1
    require(not (29 ** 100 < 30 ** 99), "X2: A=100 passes cond2")
    n += 1
    # published a0(5..29) with minimality (A-1 must fail at least one cond)
    for k, A in sorted(A0_PUB.items()):
        c1 = k ** (A - 2) <= (k - 1) ** (A - 1)
        c2 = (k - 1) ** A < k ** (A - 1)
        require(c1 and c2, "X2: a0(%d) != %d" % (k, A))
        p1 = k ** (A - 3) <= (k - 1) ** (A - 2)
        p2 = (k - 1) ** (A - 1) < k ** (A - 2)
        require(not (p1 and p2), "X2: a0(%d) not minimal at %d" % (k, A))
        n += 2
    stats["x2_thresh"] = {"a0_30": found, "checks": n, "status": "PASS"}


def _thm_check(a, v, d):
    """Common theorem assertion for one grid point."""
    if v <= band(30, a):
        require(d == 0, "X: band nonzero a=%d v=%d" % (a, v))
    elif a in (31, 32, 33) and v in (1, 2):
        require(d < 0, "X: exc nonneg a=%d v=%d" % (a, v))
    elif a in (34, 35, 36) and v == 1:
        require(d < 0, "X: exc nonneg a=%d v=%d" % (a, v))
    else:
        require(d > 0, "X: outside nonpos a=%d v=%d" % (a, v))


def x3_thm_grid(stats):
    n = 0
    for a in range(31, 131):
        for v in range(0, 201):
            _thm_check(a, v, d30(a, v))
            n += 1
    stats["x3_thm_grid"] = {"checks": n, "status": "PASS"}


def x4_thm_sparse(stats):
    n = 0
    for a in (160, 200, 300, 500, 1000):
        for v in range(0, 91):
            d = d30(a, v)
            if v <= band(30, a):
                require(d == 0, "X4: band nonzero a=%d v=%d" % (a, v))
            else:
                require(d > 0, "X4: outside nonpos a=%d v=%d" % (a, v))
            n += 1
    stats["x4_thm_sparse"] = {"checks": n, "status": "PASS"}


def x5_pins(stats):
    n = 0
    for (k, a, v, val) in PEEK_PINS:
        require(dk(k, a, v) == val, "X5: pin mismatch k=%d a=%d v=%d" % (k, a, v))
        n += 1
    # the ten exception values of this theorem + a=37 clean pin are a
    # subset of the pins; assert them explicitly as the theorem statement.
    pins = {(k, a, v): val for (k, a, v, val) in PEEK_PINS}
    for (a, v) in ((31, 1), (31, 2), (32, 1), (32, 2), (33, 1), (33, 2),
                   (34, 1), (35, 1), (36, 1)):
        require(pins[(30, a, v)] < 0, "X5: exc pin nonneg a=%d" % a)
        require(d30(a, v) == pins[(30, a, v)], "X5: exc value a=%d v=%d" % (a, v))
        n += 2
    require(pins[(30, 37, 1)] > 0 and d30(37, 1) == pins[(30, 37, 1)],
            "X5: a=37 clean pin")
    n += 2
    stats["x5_pins"] = {"checks": n, "pins": len(PEEK_PINS), "status": "PASS"}


def x6_bracket(stats):
    n = 0
    # coefficient-level identity: for each i in 1..28,
    #   sum_j b_j C(j,i) (-1)^(j-i) = (-1)^(30-i) C(30,i)
    for i in range(1, 29):
        acc = 0
        for j in range(i, 29):
            term = bcoeff(30, j) * BIN[j][i]
            acc += term if ((j - i) % 2 == 0) else -term
        tgt = BIN[30][i] if ((30 - i) % 2 == 0) else -BIN[30][i]
        require(acc == tgt, "X6: bracket identity i=%d" % i)
        n += 1
    # B29 published list (K8484) from the closed formula
    require([bcoeff(29, j) for j in range(27, 0, -1)] == B29_PUB,
            "X6: B29 formula != published list")
    n += 1
    # sampling: d30 = M30 + B30; B30 >= 0 in the chain range (a >= 101)
    for a in (40, 60, 101, 105, 130):
        for v in range(band(30, a) + 1, band(30, a) + 21):
            B = 0
            for j in range(1, 29):
                B += bcoeff(30, j) * dk(j, a, v)
            require(d30(a, v) == m30(a, v) + B,
                    "X6: decomp mismatch a=%d v=%d" % (a, v))
            if a >= 101:
                require(B >= 0, "X6: B30 negative a=%d v=%d" % (a, v))
            n += 2
    stats["x6_bracket"] = {"checks": n, "status": "PASS"}


def x7_gobj(stats):
    n = 0
    apts = list(range(42, 73))
    spts = list(range(42, 72))
    Pv = {a: p30(a) for a in apts}
    Sv = {a: s29(a) for a in spts}
    famP = [newton_coeffs(apts, [Pv[a][i] for a in apts]) for i in range(30)]
    famS = [newton_coeffs(spts, [Sv[a][i] for a in spts]) for i in range(30)]
    # family validation at independent points
    for at in (101, 102, 130):
        dp = p30(at)
        ds = s29(at)
        for i in range(30):
            require(newton_eval(famP[i], apts, at) == dp[i],
                    "X7: P30_i deg_a mismatch at a=%d i=%d" % (at, i))
            require(newton_eval(famS[i], spts, at) == ds[i],
                    "X7: S29_i deg_a mismatch at a=%d i=%d" % (at, i))
            n += 2
    # bivariate identity grid: 29^29 G30 == 30^(a-30) R30 - 30*29^(a-30) R29p
    for a in range(A0, A0 + 31):
        Rv = p30(a)
        Sp = s29(a)
        q30v, _ = q_of(a, 30)
        q29v, _ = q_of(a, 29)
        for s in range(0, 30):
            v = Fraction(a - 29 + s, 29)
            G = (30 ** (a - 30) * pval(q30v, v)
                 - 30 * 29 ** (a - 30) * (s + 1) * pval(q29v, v))
            rhs = Fraction(30 ** (a - 30) * pval(Rv, s)
                           - 30 * 29 ** (a - 30) * pval(Sp, s), 29 ** 29)
            require(G == rhs, "X7: s-decomp identity a=%d s=%d" % (a, s))
            n += 1
    # S29_i and E101_i all-nonneg Newton AND Taylor certificates at a = 101
    for i in range(30):
        # NOTE (semantics recorded): the published kit's "Taylor certificate
        # at a = 101" is the expansion in the SHIFTED variable u = a - 101
        # (its newton_from_values/newton_to_taylor pair treats the sample
        # points as 0, 1, 2, ...).  We reproduce exactly that semantics.
        sv = [newton_eval(famS[i], spts, a) for a in range(A0, A0 + 30)]
        ncS = newton_coeffs(list(range(30)), sv)
        require(ncS[0] > 0, "X7: S29_%d const nonpos at 101" % i)
        require(all(c >= 0 for c in ncS), "X7: S29_%d Newton negative" % i)
        require(all(c >= 0 for c in newton_to_taylor(ncS, list(range(30)))),
                "X7: S29_%d Taylor negative" % i)
        ev = [30 ** 71 * newton_eval(famP[i], apts, a)
              - 30 * 29 ** 71 * newton_eval(famS[i], spts, a)
              for a in range(A0, A0 + 31)]
        ncE = newton_coeffs(list(range(31)), ev)
        require(ncE[0] > 0, "X7: E101_%d const nonpos" % i)
        require(all(c >= 0 for c in ncE), "X7: E101_%d Newton negative" % i)
        require(all(c >= 0 for c in newton_to_taylor(ncE, list(range(31)))),
                "X7: E101_%d Taylor negative" % i)
        n += 6
    stats["x7_gobj"] = {"checks": n, "status": "PASS"}
    return famP, famS, apts, spts


def x8_enscan(stats, famP, famS, apts, spts):
    n = 0
    scan = {}
    for Nsc in range(55, 72):
        ok = True
        bad = {}
        for i in range(30):
            ev = [30 ** Nsc * newton_eval(famP[i], apts, a)
                  - 30 * 29 ** Nsc * newton_eval(famS[i], spts, a)
                  for a in range(99, 130)]
            nc = newton_coeffs(list(range(31)), ev)
            nbad = sum(1 for c in nc if c < 0) + (1 if nc[0] <= 0 else 0)
            if nbad:
                ok = False
                bad[i] = nbad
        scan[Nsc] = (ok, bad)
    require(scan[71][0], "X8: E_N=71 not all-nonneg")
    require(all(not scan[Nsc][0] for Nsc in range(55, 71)),
            "X8: E_N earlier than 71 passes")
    n += 2
    # exact comparison with the published failure table
    for Nsc in range(55, 72):
        pub = EN_PUB[Nsc]
        require(pub["all_rows_pass"] == scan[Nsc][0],
                "X8: pass flag mismatch N=%d" % Nsc)
        pub_bad = {int(i): c for i, c in pub["bad_rows"].items()}
        require(pub_bad == scan[Nsc][1],
                "X8: failure table mismatch N=%d" % Nsc)
        n += 2
    stats["x8_enscan"] = {"checks": n, "first_pass": 71, "status": "PASS"}
    stats["en_scan_table_rebuilt"] = {
        str(Ns): {"all_rows_pass": okc, "bad_rows": {str(i): c for i, c in bd.items()}}
        for Ns, (okc, bd) in scan.items()}


def x9_ttpos(stats):
    n = 0
    agrid = list(range(31, 62))
    Cv = {a: c30(a) for a in agrid}
    famC = [newton_coeffs(agrid, [Cv[a][i] for a in agrid]) for i in range(30)]
    for at in (62, 63, 64, 70, 101, 130):
        dc = c30(at)
        for i in range(30):
            require(newton_eval(famC[i], agrid, at) == dc[i],
                    "X9: C30_i deg_a mismatch at a=%d i=%d" % (at, i))
            n += 1
    # all-nonneg Newton AND Taylor certificates at base 32 (const > 0)
    for i in range(30):
        vals = [c30(a)[i] for a in range(32, 63)]
        xs = list(range(31))
        nc = newton_coeffs(xs, vals)
        require(nc[0] > 0, "X9: C30_%d const nonpos at base 32" % i)
        require(all(c >= 0 for c in nc), "X9: C30_%d Newton negative" % i)
        require(all(c >= 0 for c in newton_to_taylor(nc, xs)),
                "X9: C30_%d Taylor negative" % i)
        n += 3
    # exception (31, 30): P_30(31, 29+w) all-positive (Newton AND Taylor)
    bc = c30(31)
    xs = list(range(30))
    vals = [pval(bc, 29 + w) for w in xs]
    nc = newton_coeffs(xs, vals)
    require(nc[0] > 0, "X9: exc const nonpos")
    require(all(c > 0 for c in nc), "X9: exc Newton not all-positive")
    require(all(c > 0 for c in newton_to_taylor(nc, xs)),
            "X9: exc Taylor not all-positive")
    n += 3
    # NumL(30) sign census
    for a in range(31, 66):
        for v in range(0, 100):
            val = numl(a, 30, v)
            if v <= band(30, a):
                require(val == 0, "X9: census NumL(30) nonzero a=%d v=%d" % (a, v))
            else:
                require(val > 0, "X9: census NumL(30) nonpos a=%d v=%d" % (a, v))
            n += 1
    # regime (ii) first nonempty at a = 59
    first = None
    for a in range(31, 80):
        if band(29, a) > band(30, a):
            first = a
            break
    require(first == 59, "X9: regime (ii) first nonempty != 59")
    n += 1
    stats["x9_ttpos"] = {"checks": n, "status": "PASS"}


DRIFT_PUB = [1] * 18 + [2] * 12 + [3] * 7 + [4] * 6 + [5] * 3 + [6] * 3 + \
    [7] * 2 + [8] * 2 + [9] * 2 + [10, 11, 12, 13, 15, 17, 19, 22, 26,
                             31, 38, 51, 74, 131, 542]


def x10_mdrift(stats):
    n = 0
    # first-negative drift, a in [31, 100]
    drift = []
    for a in range(31, 101):
        first = None
        for v in range(0, 710):
            if m30(a, v) < 0:
                first = v
                break
        require(first is not None, "X10: no negative found a=%d" % a)
        drift.append(first)
        n += 1
    require(drift == DRIFT_PUB,
            "X10: drift mismatch: %r" % (drift,))
    n += 1
    # [200,700] window: a in [31,100) fully dirty (501/501), a=100 partial
    # with 159 negatives starting exactly at 542.
    for a in range(31, 100):
        neg = sum(1 for v in range(200, 701) if m30(a, v) < 0)
        require(neg == 501, "X10: window not fully dirty a=%d (%d)" % (a, neg))
        n += 1
    neg100 = [v for v in range(200, 701) if m30(100, v) < 0]
    require(len(neg100) == 159, "X10: a=100 window count %d != 159" % len(neg100))
    require(neg100[0] == 542 and neg100 == list(range(542, 701)),
            "X10: a=100 window not the v>=542 tail")
    n += 2
    # M30 >= 0 with equality exactly on the band, a in [101,107)
    for a in range(101, 107):
        for v in range(0, 120):
            m = m30(a, v)
            if v <= band(30, a):
                require(m == 0, "X10: M30 band a=%d v=%d" % (a, v))
            else:
                require(m >= 0, "X10: M30 negative a=%d v=%d" % (a, v))
            n += 1
    stats["x10_mdrift"] = {"checks": n, "drift": drift, "status": "PASS"}


def main():
    out_path = None
    if len(sys.argv) == 3 and sys.argv[1] == "--out":
        out_path = sys.argv[2]
    stats = {
        "theorem": "T30-EXACT",
        "xcheck_of": "caps-m4row-t30exact-20270102 (K8485, commit cb12cd7cc4)",
        "statement": ("for all integers a >= 31, v >= 0: d_30(0)|(a,v) = 0 "
                      "iff 0 <= v <= (a-31)//30; strictly positive outside "
                      "for a >= 37, with the six exception rows a=31..36 "
                      "negative at v in {1,2}/{1} (w(30)=6, FOURTH "
                      "consecutive)"),
        "method": ("independent rebuild: math.prod engine, Pascal binomials, "
                   "divided-difference Newton forms with Horner evaluation, "
                   "basis-expansion Newton->Taylor, evaluation+interpolation "
                   "polynomials and substitution objects, upward a0 scan; "
                   "embedded published data machine-extracted"),
    }
    gates = [x1_engine, x2_thresh, x3_thm_grid, x4_thm_sparse, x5_pins,
             x6_bracket]
    for g in gates:
        g(stats)
    famP, famS, apts, spts = x7_gobj(stats)
    x8_enscan(stats, famP, famS, apts, spts)
    for g in (x9_ttpos, x10_mdrift):
        g(stats)
    stats["status"] = "ALL PASS"
    txt = json.dumps(stats, indent=2, sort_keys=True) + "\n"
    if out_path:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w") as f:
            f.write(txt)
    else:
        base = os.path.join(os.path.dirname(os.path.dirname(
            os.path.abspath(__file__))), "output")
        os.makedirs(base, exist_ok=True)
        with open(os.path.join(base, "t30_xcheck_verification.json"), "w") as f:
            f.write(txt)
    print("ALL PASS: 10 gates")


if __name__ == "__main__":
    main()
