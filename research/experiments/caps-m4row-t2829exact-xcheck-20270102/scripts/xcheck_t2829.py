#!/usr/bin/env python3
"""xcheck_t2829.py - third-party cross-check for K8483 (T28-EXACT) and
K8484 (T29-EXACT), the two from-first-principles caps m4 row kits:

  research/experiments/caps-m4row-t28exact-20270102/ (K8483, commit 150eea14)
  research/experiments/caps-m4row-t29exact-20270102/ (K8484, commit 0ec5836a)

Written by a third-party lane from the PUBLISHED claims only.  The
engine below is an independent implementation (different code
structure) of the same mathematical map NumL(a,t,v) / d_k(0)|(a,v)
of the K8400..K8406 kit lineage; the polynomial objects (Q/W, the
s-substitution families P/S, the E_N certificates) are re-derived
through a DIFFERENT code path (rational value interpolation instead
of the kits' symbolic substitution), so agreement is evidence about
the mathematics, not about shared code.

Prerequisites (verified separately, recorded in the kit README):
  (a) all published kit files sha256-match their MANIFEST,
  (b) both published verifiers rerun ALL PASS with byte-identical
      output json (md5 65d6ec29989f4649f0e4e1170e4a7b4d /
      e638745d827973dc66ce5baecb6b4eff).

Layers checked here:
  A. engine grids vs the kit modules (NumL / d / band), T1 closed
     form, Q lead/degree/residue, Q-coefficient families in a with
     the published below-band mismatch counts, s-substitution
     objects (C/R/S) via rational interpolation vs the kits'
     symbolic path, bivariate s-decomposition identities, S/E
     certificate positivity (Newton AND Taylor), the E_N
     minimality scans vs the PUBLISHED output-json failure tables,
     the exponential bound, PAIR/main-chain inequalities, and
     d = M + B bracket identities with B >= 0 on the usage grid.
  B. the original peek pins (K8478 k=27 15 + k=28 15, K8481
     k=29..32 16 each = 94 originals, transcribed verbatim into
     ORIG_PINS and mechanically re-extracted from the published
     READMEs given as arguments) reproduced by this engine; both
     kits' PEEK_PINS tables contain all 94 originals value-exact,
     and each kit's single non-original pin is the documented
     (28,36,2) engine-recomputed row, which must equal this
     engine's value.
  C. the theorem literals of both READMEs: exception values, clean
     pins, positivity beyond the exception points, a0 threshold
     bases (first-A scan), B28/B29 lists vs the closed formula,
     band/band-2 slice structure, regime-(ii) first-nonempty rows.
  D. the finite core: zero-set census a in [29,92) x v in [0,150]
     (T28) / [30,96) (T29), per-a complete identities v = 0..a+1,
     sparse tall rows, the M28/M29 first-negative drift lists, the
     [200,700] window dirtiness, and >= base cleanliness.

Usage:
  python3 xcheck_t2829.py <t28_kit_dir> <t29_kit_dir> \
      <k8478_readme> <k8481_readme> [output.json]
Exit 0 iff every check passes (fail-closed).
"""
import importlib.util
import json
import re
import sys
from fractions import Fraction
from math import comb, prod

CHECKS = 0
FAILS = []


def require(cond, msg):
    global CHECKS
    CHECKS += 1
    if not cond:
        if len(FAILS) < 200:
            FAILS.append(msg)


# ---------------------------------------------------------- engine (indep.)
def NumL(a, t, v):
    """Independent implementation of the six-summand definition."""
    N = t * (v + 1)
    tv = t * v
    s1 = 4 * prod(N - j for j in range(4, a)) * prod(tv - i for i in range(4))
    s2 = 2 * (t - 1) * t * prod(N - j for j in range(4, a)) * prod(tv - i for i in range(3))
    s3 = -2 * tv * prod(N - j for j in range(1, a))
    s4 = -(t - a) * t * prod(N - j for j in range(1, a))
    s5 = -2 * prod(tv - i for i in range(a))
    s6 = -(t - 1) * t * prod(tv - i for i in range(a - 1))
    return s1 + s2 + s3 + s4 + s5 + s6


def d(k, a, v):
    return sum((-1) ** (k - j) * comb(k, j) * NumL(a, j, v)
               for j in range(k + 1))


def band(k, a):
    return (a - 1 - k) // k


def Mpart(k, a, v):
    return NumL(a, k, v) - k * NumL(a, k - 1, v)


def Wval(a, t, v):
    return prod(t * v - m for m in range(0, a - t))


# ------------------------------------------- independent polynomial objects
def polymul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, pi in enumerate(p):
        if pi:
            for j, qj in enumerate(q):
                r[i + j] += pi * qj
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def polyadd(p, q):
    n = max(len(p), len(q))
    r = [0] * n
    for i in range(n):
        r[i] = (p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0)
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def prod_lin(factors):
    """product of (b, c) meaning b*x + c, coefficients in x."""
    r = [1]
    for b, c in factors:
        r = polymul(r, [c, b])
    return r


def my_Numl_poly(a, t):
    """NumL(a,t,v) as a v-polynomial (independent symbolic expansion)."""
    pr_N4 = prod_lin([(t, t - j) for j in range(4, a)])
    pr_N1 = prod_lin([(t, t - j) for j in range(1, a)])
    pr_tv4 = prod_lin([(t, -i) for i in range(0, 4)])
    pr_tv3 = prod_lin([(t, -i) for i in range(0, 3)])
    pr_tva = prod_lin([(t, -i) for i in range(0, a)])
    pr_tvm = prod_lin([(t, -i) for i in range(0, a - 1)])
    out = [0]
    out = polyadd(out, [4 * c for c in polymul(pr_N4, pr_tv4)])
    out = polyadd(out, [2 * (t - 1) * t * c for c in polymul(pr_N4, pr_tv3)])
    out = polyadd(out, [-2 * c for c in polymul([0, t], pr_N1)])
    out = polyadd(out, [-(t - a) * t * c for c in pr_N1])
    out = polyadd(out, [-2 * c for c in pr_tva])
    out = polyadd(out, [-(t - 1) * t * c for c in pr_tvm])
    return out


def my_W_poly(a, t):
    return prod_lin([(t, -m) for m in range(0, a - t)])


def my_divmod(num, den):
    """Exact long division (independent code)."""
    num = [Fraction(x) for x in num]
    den = [Fraction(x) for x in den]
    q = [Fraction(0)] * max(1, len(num) - len(den) + 1)
    r = num[:]
    for i in range(len(num) - len(den), -1, -1):
        c = r[i + len(den) - 1] / den[-1]
        q[i] = c
        for j in range(len(den)):
            r[i + j] -= c * den[j]
    while len(q) > 1 and q[-1] == 0:
        q.pop()
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return q, r


def my_Q(a, t):
    return my_divmod(my_Numl_poly(a, t), my_W_poly(a, t))


def polyval_rat(p, x):
    r = Fraction(0)
    for c in reversed(p):
        r = r * x + Fraction(c)
    return r


def interp_newton(xs, ys):
    """Divided-difference Newton coefficients (independent path):
    returns the FIRST ROW f[x0..xj] of the table."""
    n = len(xs)
    dd = [Fraction(y) for y in ys]
    first = [dd[0]]
    for j in range(1, n):
        for i in range(n - j):
            dd[i] = Fraction(dd[i + 1] - dd[i], xs[i + j] - xs[i])
        first.append(dd[0])
    return first


def newton_evalF(dd, xs, x):
    """Evaluate the divided-difference Newton form at x."""
    r = Fraction(0)
    for j in range(len(dd), 0, -1):
        r = r * (x - xs[j - 1]) + dd[j - 1]
    return r


def newton_to_coeffs(dd, xs):
    """Standard coefficients from the Newton form (Horner accumulation)."""
    poly = [Fraction(dd[-1])]
    for j in range(len(dd) - 2, -1, -1):
        poly = polymulF(poly, [Fraction(-xs[j]), Fraction(1)])
        poly[0] += Fraction(dd[j])
    return poly


def polymulF(p, q):
    r = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, pi in enumerate(p):
        if pi:
            for j, qj in enumerate(q):
                r[i + j] += pi * Fraction(qj)
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def s_coeffs_by_values(a, t, shift_gap, den, mult_pow, extra_s1=False):
    """Integer s-coefficients of den^mult_pow [* (s+1)] * Q_t(a,
    (a-shift_gap+s)/den), derived by rational value interpolation
    (a different path from the kits' symbolic substitution).

    P-side objects use mult_pow = deg(Q_t) = t-1; the S-side object
    uses the published S-SIDE CONVENTION mult_pow = t (= k-1), NOT
    deg(Q) - the T29 kit's recorded lesson.
    """
    q, r = my_Q(a, t)
    require(all(x == 0 for x in r),
            "T-FACTOR inexact a=%d t=%d" % (a, t))
    deg = len(q) - 1
    npts = deg + 2 if extra_s1 else deg + 1
    xs = list(range(npts))
    ys = []
    for s in xs:
        vv = Fraction(a - shift_gap + s, den)
        val = Fraction(den) ** mult_pow * polyval_rat(q, vv)
        if extra_s1:
            val *= (s + 1)
        ys.append(val)
    dd = interp_newton(xs, ys)
    cs = newton_to_coeffs(dd, xs)
    for x in cs:
        require(x.denominator == 1,
                "non-integer s-coeff a=%d t=%d" % (a, t))
    return [int(x) for x in cs]


def fwd_newton(vals):
    """Raw forward-difference table head (the kits' newton_from_values
    convention: nc[0] = value at base)."""
    tab = list(vals)
    out = [tab[0]]
    n = len(vals)
    for j in range(1, n):
        for i in range(n - j):
            tab[i] = tab[i + 1] - tab[i]
        out.append(tab[0])
    return out


def newton_taylor(nc):
    """Taylor coefficients (in w) of sum_j nc[j]*C(w,j) - independent
    implementation via accumulating binomial polynomials."""
    poly = [Fraction(0)]
    acc = [Fraction(1)]
    for j, c in enumerate(nc):
        if c != 0:
            poly = polyaddF(poly, [Fraction(c) * x for x in acc])
        acc = polymulF(acc, [Fraction(-j), Fraction(1)])
        acc = [x / (j + 1) for x in acc]
    return poly


def polyaddF(p, q):
    n = max(len(p), len(q))
    r = [Fraction(0)] * n
    for i in range(n):
        r[i] = Fraction(p[i] if i < len(p) else 0) \
            + Fraction(q[i] if i < len(q) else 0)
    return r


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


# ------------------------------------------------------------- pin sources
# 94 ORIGINAL peek pins transcribed verbatim from the ORIGINAL
# publications: the K8478 README k=27 peek (15 pins: a=28..34 x {1,2}
# + a=35 v=1) and k=28 peek (15 pins: a=29..35 x {1,2} + a=36 v=1 -
# d_28(36,2) was NOT part of the published k=28 peek), and the K8481
# README k=29..32 peeks (16 pins each).  (k, a, v, value)
ORIG_PINS = [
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


def parse_readme_pins(path, allowed_k):
    """Mechanically extract d_k(a,v) = value pins from a peek README,
    keeping only the given k values (the READMEs also carry theorem
    exception literals of other k that are not peek pins)."""
    pins = []
    pat = re.compile(r"d_(\d+)\((\d+),(\d+)\)\s*=\s*(-?\d+)")
    with open(path) as f:
        for line in f:
            m = pat.search(line)
            if m and int(m.group(1)) in allowed_k:
                pins.append((int(m.group(1)), int(m.group(2)),
                             int(m.group(3)), int(m.group(4))))
    return pins


def main():
    if len(sys.argv) < 5:
        print(__doc__)
        sys.exit(2)
    t28dir = sys.argv[1].rstrip("/")
    t29dir = sys.argv[2].rstrip("/")
    t28 = load("kit28", t28dir + "/scripts/verify_t28exact.py")
    t29 = load("kit29", t29dir + "/scripts/verify_t29exact.py")
    readme_pins = (parse_readme_pins(sys.argv[3], {27, 28})
                   + parse_readme_pins(sys.argv[4], {29, 30, 31, 32}))

    # ---------------- Layer B (pins anchor everything)
    require(len(readme_pins) == 94,
            "README pin extraction count %d != 94" % len(readme_pins))
    bykey = {}
    for (k, a, v, val) in readme_pins:
        key = (k, a, v)
        require(key not in bykey or bykey[key] == val,
                "README pin inconsistent k=%d a=%d v=%d" % key)
        bykey[key] = val
    require(len(bykey) == 94, "README unique pins %d != 94" % len(bykey))
    for (k, a, v, val) in ORIG_PINS:
        require(bykey.get((k, a, v)) == val,
                "ORIG_PINS transcription vs README k=%d a=%d v=%d" % (k, a, v))
    require(len(ORIG_PINS) == 94, "ORIG_PINS count %d" % len(ORIG_PINS))
    for (k, a, v, val) in ORIG_PINS:
        require(d(k, a, v) == val,
                "engine vs original pin k=%d a=%d v=%d" % (k, a, v))
    # kits' PEEK_PINS: all 94 originals value-exact; the single extra
    # kit pin must be the documented engine-recomputed (28,36,2).
    extra_val = d(28, 36, 2)
    for name, mod in (("t28", t28), ("t29", t29)):
        require(len(mod.PEEK_PINS) == 95,
                "%s PEEK_PINS count %d" % (name, len(mod.PEEK_PINS)))
        kmap = {(k, a, v): val for (k, a, v, val) in mod.PEEK_PINS}
        for (k, a, v, val) in ORIG_PINS:
            require(kmap.get((k, a, v)) == val,
                    "%s kit pin vs original k=%d a=%d v=%d" % (name, k, a, v))
        extras = [(k, a, v, val) for (k, a, v, val) in mod.PEEK_PINS
                  if (k, a, v) not in bykey]
        require(len(extras) == 1 and extras[0][:3] == (28, 36, 2)
                and extras[0][3] == extra_val,
                "%s kit extra pin %s" % (name, extras))

    # ---------------- Layer A: engine grids vs kit modules
    for a in range(2, 60):
        for t in range(0, min(a + 3, 40)):
            for v in range(0, 6):
                require(NumL(a, t, v) == t28.NumL_a(a, t, v),
                        "NumL mismatch a=%d t=%d v=%d" % (a, t, v))
    for a in range(60, 130, 7):
        for t in (0, 13, 27, 28, 29, a - 1, a, a + 1):
            for v in (0, 1, 2, 5, 40):
                require(NumL(a, t, v) == t28.NumL_a(a, t, v),
                        "NumL mismatch a=%d t=%d v=%d" % (a, t, v))
                require(NumL(a, t, v) == t29.NumL_a(a, t, v),
                        "NumL mismatch (29) a=%d t=%d v=%d" % (a, t, v))
    # T1 closed form (published): NumL(a,1,v) = 3(a-5) prod_{i=0}^{a-2}(v-i)
    for a in range(6, 30):
        for v in range(0, 35):
            t1v = 3 * (a - 5)
            for i in range(0, a - 1):
                t1v *= (v - i)
            require(NumL(a, 1, v) == t1v, "T1 form a=%d v=%d" % (a, v))
    for a in range(6, 30):
        for v in range(0, 25):
            require(NumL(a, 0, v) == 0, "NumL(0) a=%d v=%d" % (a, v))
    for a in range(29, 100):
        require(band(28, a) == t28.band(28, a), "band28(%d)" % a)
        require(band(29, a) == t29.band(29, a), "band29(%d)" % a)
    for a in range(29, 92):
        for v in range(0, min(a + 2, 40)):
            require(d(28, a, v) == t28.d28(a, v),
                    "d28 mismatch a=%d v=%d" % (a, v))
    for a in range(30, 96):
        for v in range(0, min(a + 2, 40)):
            require(d(29, a, v) == t29.d29(a, v),
                    "d29 mismatch a=%d v=%d" % (a, v))
    for a in (92, 100, 150, 200, 500):
        for v in range(0, 30):
            require(d(28, a, v) == t28.d28(a, v),
                    "d28 tall a=%d v=%d" % (a, v))
            require(d(29, a, v) == t29.d29(a, v),
                    "d29 tall a=%d v=%d" % (a, v))

    # ---- Q/W division, degree, lead, residue vs kits
    for a in list(range(28, 48)) + [55, 70, 91, 92]:
        mq, mr = my_Q(a, 28)
        kq, kr = t28.Q_of(a, 28)
        require([Fraction(x) for x in kq] == mq, "Q28 coeff a=%d" % a)
        require([Fraction(x) for x in kr] == mr, "R28 resid a=%d" % a)
        require(len(mq) == 28, "Q28 deg a=%d" % a)
        require(mq[27] == 3 * 28 ** 28 * (a - 5), "Q28 lead a=%d" % a)
    for a in list(range(29, 49)) + [60, 88, 95, 96]:
        mq, mr = my_Q(a, 29)
        kq, kr = t29.Q_of(a, 29)
        require([Fraction(x) for x in kq] == mq, "Q29 coeff a=%d" % a)
        require([Fraction(x) for x in kr] == mr, "R29 resid a=%d" % a)
        require(len(mq) == 29, "Q29 deg a=%d" % a)
        require(mq[28] == 3 * 29 ** 29 * (a - 5), "Q29 lead a=%d" % a)
    # NumL_poly dual derivation: symbolic expansion vs value interpolation
    for (a, t) in ((8, 5), (10, 7), (12, 4), (15, 9)):
        sym = [Fraction(x) for x in my_Numl_poly(a, t)]
        vals = [NumL(a, t, v) for v in range(0, a + 1)]
        dd = interp_newton(list(range(len(vals))), vals)
        ip = newton_to_coeffs(dd, list(range(len(vals))))
        require(sym == ip, "NumL_poly dual path a=%d t=%d" % (a, t))
    # Q-coefficient families in a (Newton interpolation from my values)
    for (tt, ncoef, fam_lo, fam_hi, ext_pts, mm_target) in (
            (28, 28, 29, 57, (58, 59, 60, 70, 92, 120), 26),
            (29, 29, 30, 59, (60, 61, 62, 70, 96, 130), 27)):
        agrid = list(range(fam_lo, fam_hi + 1))
        Qgrid = {a: my_Q(a, tt)[0] for a in agrid}
        fams = [interp_newton(agrid, [Qgrid[a][j] for a in agrid])
                for j in range(ncoef)]
        for at in ext_pts:
            q, _ = my_Q(at, tt)
            for j in range(ncoef):
                require(newton_evalF(fams[j], agrid, at) == q[j],
                        "Q%d family a=%d j=%d" % (tt, at, j))
        mm = 0
        for a in range(2, tt):
            qfam = [newton_evalF(fams[j], agrid, a) for j in range(ncoef)]
            nm = [Fraction(x) for x in my_Numl_poly(a, tt)]
            l = max(len(qfam), len(nm))
            qfam += [Fraction(0)] * (l - len(qfam))
            nm += [Fraction(0)] * (l - len(nm))
            if qfam != nm:
                mm += 1
        require(mm == mm_target,
                "Q%d family mismatch count %d != %d" % (tt, mm, mm_target))

    # ---- s-substitution objects: my rational-value path vs kit symbolic
    for a in (29, 40, 55, 91):
        require(s_coeffs_by_values(a, 28, 28, 28, 27)
                == t28.P28_s_coeffs(a, 28, 28), "C28 object a=%d" % a)
        require(s_coeffs_by_values(a, 28, 27, 27, 27)
                == t28.P28_s_coeffs(a, 27, 27), "R28 object a=%d" % a)
        require(s_coeffs_by_values(a, 27, 27, 27, 27, extra_s1=True)
                == t28.R27p_s_coeffs(a), "S27 object a=%d" % a)
    for a in (30, 45, 95):
        require(s_coeffs_by_values(a, 29, 29, 29, 28)
                == t29.P29_s_coeffs(a, 29, 29), "C29 object a=%d" % a)
        require(s_coeffs_by_values(a, 29, 28, 28, 28)
                == t29.P29_s_coeffs(a, 28, 28), "R29 object a=%d" % a)
        require(s_coeffs_by_values(a, 28, 28, 28, 28, extra_s1=True)
                == t29.R28p_s_coeffs(a), "S28 object a=%d" % a)
    # bivariate s-decomposition identities (sample)
    for a in (92, 100):
        Rv = s_coeffs_by_values(a, 28, 27, 27, 27)
        Sp = s_coeffs_by_values(a, 27, 27, 27, 27, extra_s1=True)
        q28v, _ = my_Q(a, 28)
        q27v, _ = my_Q(a, 27)
        for s in range(0, 28):
            v = Fraction(a - 27 + s, 27)
            G = (28 ** (a - 28) * polyval_rat(q28v, v)
                 - 28 * 27 ** (a - 28) * (s + 1) * polyval_rat(q27v, v))
            rhs = Fraction(28 ** (a - 28) * polyval_rat(Rv, s)
                           - 28 * 27 ** (a - 28) * polyval_rat(Sp, s),
                           27 ** 27)
            require(G == rhs, "s-decomp identity a=%d s=%d" % (a, s))
    for a in (96, 104):
        Rv = s_coeffs_by_values(a, 29, 28, 28, 28)
        Sp = s_coeffs_by_values(a, 28, 28, 28, 28, extra_s1=True)
        q29v, _ = my_Q(a, 29)
        q28v, _ = my_Q(a, 28)
        for s in range(0, 29):
            v = Fraction(a - 28 + s, 28)
            G = (29 ** (a - 29) * polyval_rat(q29v, v)
                 - 29 * 28 ** (a - 29) * (s + 1) * polyval_rat(q28v, v))
            rhs = Fraction(29 ** (a - 29) * polyval_rat(Rv, s)
                           - 29 * 28 ** (a - 29) * polyval_rat(Sp, s),
                           28 ** 28)
            require(G == rhs, "s-decomp identity (29) a=%d s=%d" % (a, s))

    # ---- E_N minimality scan replication + certificates vs published
    for (name, k, base, nexp, nrow, scan_a, nrange, pubjson, kitdir,
         jsonname) in (
            ("t28", 28, 90, 64, 28, range(90, 119), range(55, 65),
             "en_scan_base90", t28dir, "t28_verification.json"),
            ("t29", 29, 94, 67, 29, range(94, 124), range(55, 69),
             "en_scan_base94", t29dir, "t29_verification.json")):
        a0 = base + 2
        a_all = list(range(min(scan_a), max(max(scan_a), a0 + nrow + 1) + 1))
        Ptab = {}
        Stab = {}
        for a in a_all:
            Ptab[a] = s_coeffs_by_values(a, k, k - 1, k - 1, k - 1)
            Stab[a] = s_coeffs_by_values(a, k - 1, k - 1, k - 1, k - 1,
                                         extra_s1=True)
        # E_N scan with the published counting convention
        scan = {}
        for Nsc in nrange:
            ok = True
            bad = {}
            for i in range(nrow):
                ev = [k ** Nsc * Ptab[a][i] - k * (k - 1) ** Nsc * Stab[a][i]
                      for a in scan_a]
                nc = fwd_newton(ev)
                nbad = sum(1 for c in nc if c < 0) + (1 if nc[0] <= 0 else 0)
                if nbad:
                    ok = False
                    bad[i] = nbad
            scan[Nsc] = (ok, bad)
        require(scan[nexp][0], "%s E_N=%d not all-nonneg" % (name, nexp))
        require(all(not scan[Nsc][0] for Nsc in nrange if Nsc < nexp),
                "%s E_N earlier than %d passes" % (name, nexp))
        with open("%s/output/%s" % (kitdir, jsonname)) as f:
            pub = json.load(f)[pubjson]
        require(set(pub.keys()) == set(str(x) for x in nrange),
                "%s published E_N scan key set" % name)
        for Nsc in nrange:
            pbad = {int(i): c for i, c in
                    pub[str(Nsc)]["bad_rows"].items()}
            require(pub[str(Nsc)]["all_rows_pass"] == scan[Nsc][0],
                    "%s E_N=%d pass flag vs published" % (name, Nsc))
            require(pbad == scan[Nsc][1],
                    "%s E_N=%d failure table vs published: %s vs %s"
                    % (name, Nsc, pbad, scan[Nsc][1]))
        # S and E certificates at the base (Newton AND Taylor)
        for i in range(nrow):
            sv = [Stab[a][i] for a in range(a0, a0 + nrow)]
            ncS = fwd_newton(sv)
            require(ncS[0] > 0, "%s S_%d const nonpos at %d" % (name, i, a0))
            require(all(c >= 0 for c in ncS),
                    "%s S_%d Newton negative at %d" % (name, i, a0))
            tcS = newton_taylor(ncS)
            require(all(c >= 0 for c in tcS),
                    "%s S_%d Taylor negative at %d" % (name, i, a0))
            ev = [k ** nexp * Ptab[a][i] - k * (k - 1) ** nexp * Stab[a][i]
                  for a in range(a0, a0 + nrow + 1)]
            ncE = fwd_newton(ev)
            require(ncE[0] > 0, "%s E_%d const nonpos at %d" % (name, i, a0))
            require(all(c >= 0 for c in ncE),
                    "%s E_%d Newton negative at %d" % (name, i, a0))
            tcE = newton_taylor(ncE)
            require(all(c >= 0 for c in tcE),
                    "%s E_%d Taylor negative at %d" % (name, i, a0))
        # exponential bound (published form), equality at the base
        for a in range(a0, a0 + 40):
            require((k - 1) ** (a - k) * k ** nexp
                    <= (k - 1) ** nexp * k ** (a - k),
                    "%s exp bound a=%d" % (name, a))
        require((k - 1) ** (a0 - k) * k ** nexp
                == (k - 1) ** nexp * k ** (a0 - k),
                "%s exp bound equality at %d" % (name, a0))

    # ---- PAIR / main chain / bracket identity on the usage grid
    for a in range(92, 100):
        s_off = band(27, a) + 1
        for v in range(s_off, s_off + 15):
            s = 27 * v - a + 27
            require(s >= 0, "s negative a=%d v=%d" % (a, v))
            W27 = Wval(a, 27, v)
            W28 = Wval(a, 28, v)
            require(W28 * 27 ** (a - 28) * (27 * v - a + 28)
                    >= 28 ** (a - 28) * W27,
                    "PAIR product inequality a=%d v=%d" % (a, v))
            q28v, _ = my_Q(a, 28)
            q27v, _ = my_Q(a, 27)
            G = (28 ** (a - 28) * polyval_rat(q28v, v)
                 - 28 * 27 ** (a - 28) * (s + 1) * polyval_rat(q27v, v))
            require(G > 0, "G28 nonpos a=%d v=%d" % (a, v))
            Mv = Mpart(28, a, v)
            require(Fraction(Mv) >= Fraction(W27 * G,
                                              27 ** (a - 28) * (s + 1)),
                    "main chain bound a=%d v=%d" % (a, v))
            B1 = sum((28 - j - 1) * comb(28, 28 - j) * d(j, a, v)
                     for j in range(1, 27))
            require(d(28, a, v) == Mv + B1,
                    "bracket identity a=%d v=%d" % (a, v))
            require(B1 >= 0, "bracket negative a=%d v=%d" % (a, v))
    for a in range(96, 104):
        s_off = band(28, a) + 1
        for v in range(s_off, s_off + 15):
            s = 28 * v - a + 28
            require(s >= 0, "s negative (29) a=%d v=%d" % (a, v))
            W28 = Wval(a, 28, v)
            W29 = Wval(a, 29, v)
            require(W29 * 28 ** (a - 29) * (28 * v - a + 29)
                    >= 29 ** (a - 29) * W28,
                    "PAIR product inequality (29) a=%d v=%d" % (a, v))
            q29v, _ = my_Q(a, 29)
            q28v, _ = my_Q(a, 28)
            G = (29 ** (a - 29) * polyval_rat(q29v, v)
                 - 29 * 28 ** (a - 29) * (s + 1) * polyval_rat(q28v, v))
            require(G > 0, "G29 nonpos a=%d v=%d" % (a, v))
            Mv = Mpart(29, a, v)
            require(Fraction(Mv) >= Fraction(W28 * G,
                                              28 ** (a - 29) * (s + 1)),
                    "main chain bound (29) a=%d v=%d" % (a, v))
            B1 = sum((29 - j - 1) * comb(29, 29 - j) * d(j, a, v)
                     for j in range(1, 28))
            require(d(29, a, v) == Mv + B1,
                    "bracket identity (29) a=%d v=%d" % (a, v))
            require(B1 >= 0, "bracket negative (29) a=%d v=%d" % (a, v))

    # ---------------- Layer C: theorem literals
    t28_exc = [
        (29, 1, -989715255943223900667146872635260928000000),
        (29, 2, -62738712745994630493734100411591400882176000000),
        (30, 1, -112337494905528904031121776302387888128000000),
        (30, 2, -11253115461010153832064732390612583235715072000000),
        (31, 1, -8992230869242037574480280688182268264448000000),
        (31, 2, -988468260957146014580226478845499979253940224000000),
        (32, 1, -518704255705474598865107769325433703628800000000),
        (33, 1, -20024506226224839047311374050416452540825600000000),
        (34, 1, -270806510691496645817292680067174165066547200000000),
    ]
    for (a, v, val) in t28_exc:
        require(d(28, a, v) == val, "T28 exc literal a=%d v=%d" % (a, v))
    require(d(28, 35, 1) == 30362752595259416780934301127946007396063641600000000,
            "T28 a=35 v=1 clean pin")
    require(d(28, 35, 2) == 2048956623955313949314317219088542911903144265069363200000000,
            "T28 a=35 v=2 clean pin")
    for a, w in ((29, 3), (30, 3), (31, 3), (32, 2), (33, 2), (34, 2)):
        for v in range(w, w + 25):
            require(d(28, a, v) > 0, "T28 exc positivity a=%d v=%d" % (a, v))
    t29_exc = [
        (30, 1, -66471814936585234253389397351272022016000000),
        (30, 2, -6396904327942207521654172629132212098301952000000),
        (31, 1, -8152744426003545975014340202748838936576000000),
        (31, 2, -1265438612788481923547698655986914163660161024000000),
        (32, 1, -709411572016303257369025213150695109165056000000),
        (32, 2, -133234608367292114085153353731650869751208476672000000),
        (33, 1, -45069457008370072789396498610257528017125376000000),
        (34, 1, -1994050077257728700387147518215057979106918400000000),
        (35, 1, -42976439839212829380266790943470080264188723200000000),
    ]
    for (a, v, val) in t29_exc:
        require(d(29, a, v) == val, "T29 exc literal a=%d v=%d" % (a, v))
    require(d(29, 36, 1) == 1990187449783565163688207291458369283268227891200000000,
            "T29 a=36 v=1 clean pin")
    for a, w in ((30, 3), (31, 3), (32, 3), (33, 2), (34, 2), (35, 2)):
        for v in range(w, w + 25):
            require(d(29, a, v) > 0, "T29 exc positivity a=%d v=%d" % (a, v))

    # a0 thresholds: first A holding both published inequalities
    def a0_first(k):
        A = 3
        while True:
            if (k ** (A - 2) <= (k - 1) ** (A - 1)
                    and (k - 1) ** A < k ** (A - 1)):
                return A
            A += 1
    pub_bases = {5: 8, 6: 10, 7: 13, 8: 16, 9: 19, 10: 22, 11: 26,
                 12: 29, 13: 33, 14: 36, 15: 40, 16: 43, 17: 47,
                 18: 51, 19: 55, 20: 59, 21: 63, 22: 67, 23: 71,
                 24: 75, 25: 79, 26: 84, 27: 88, 28: 92, 29: 96}
    for k, base in pub_bases.items():
        require(a0_first(k) == base, "a0(%d)=%d want %d"
                % (k, a0_first(k), base))
    require(a0_first(30) == 101, "a0(30)=%d want 101" % a0_first(30))

    # B28/B29 published lists vs closed formula b_j=(k-j-1)C(k,k-j)
    B28 = [378, 6552, 61425, 393120, 1883700, 7104240, 21756735,
           55255200, 118107990, 214741800, 334639305, 449305920,
           521515800, 524190240, 456326325, 343586880, 223092870,
           124324200, 59053995, 23680800, 7911540, 2162160, 470925,
           78624, 9450, 728]
    for idx, val in enumerate(B28):
        j = 26 - idx
        require((28 - j - 1) * comb(28, 28 - j) == val, "B28 j=%d" % j)
        require(t28.bcoeff(28, j) == val, "kit bcoeff B28 j=%d" % j)
    B29 = [406, 7308, 71253, 475020, 2375100, 9364680, 30045015,
           80120040, 180270090, 345972900, 570855285, 814366980,
           1008263880, 1085822640, 1017958725, 830334960, 588153930,
           360540180, 190285095, 85842900, 32776380, 10450440,
           2731365, 570024, 91350, 10556, 783]
    for idx, val in enumerate(B29):
        j = 27 - idx
        require((29 - j - 1) * comb(29, 29 - j) == val, "B29 j=%d" % j)
        require(t29.bcoeff(29, j) == val, "kit bcoeff B29 j=%d" % j)

    # band structure / band-2 slices / regime-(ii) first nonempty
    for a in range(35, 92):
        require(band(28, a) == (0 if a <= 56 else (1 if a <= 84 else 2)),
                "T28 band a=%d" % a)
    require(sum(1 for a in range(29, 92) if band(28, a) == 2) == 7,
            "T28 band-2 count")
    for a in range(36, 96):
        require(band(29, a) == (0 if a <= 58 else (1 if a <= 87 else 2)),
                "T29 band a=%d" % a)
    require(sum(1 for a in range(30, 96) if band(29, a) == 2) == 8,
            "T29 band-2 count")
    require(band(27, 55) == 1 and band(28, 55) == 0, "T28 regime ii 55")
    for a in range(29, 55):
        require(band(27, a) <= band(28, a), "T28 regime ii a=%d" % a)
    require(band(28, 57) == 1 and band(29, 57) == 0, "T29 regime ii 57")
    for a in range(30, 57):
        require(band(28, a) <= band(29, a), "T29 regime ii a=%d" % a)

    # ---------------- Layer D: finite core re-verification
    for a in range(29, 92):
        for v in range(0, 151):
            dv = d(28, a, v)
            if v <= band(28, a):
                require(dv == 0, "T28 census band a=%d v=%d" % (a, v))
            elif a in (29, 30, 31) and v in (1, 2):
                require(dv < 0, "T28 census exc a=%d v=%d" % (a, v))
            elif a in (32, 33, 34) and v == 1:
                require(dv < 0, "T28 census exc a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T28 census outside a=%d v=%d" % (a, v))
    for a in range(35, 92):
        for v in range(0, a + 2):
            dv = d(28, a, v)
            if v <= band(28, a):
                require(dv == 0, "T28 ident band a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T28 ident outside a=%d v=%d" % (a, v))
    for a in range(30, 96):
        for v in range(0, 151):
            dv = d(29, a, v)
            if v <= band(29, a):
                require(dv == 0, "T29 census band a=%d v=%d" % (a, v))
            elif a in (30, 31, 32) and v in (1, 2):
                require(dv < 0, "T29 census exc a=%d v=%d" % (a, v))
            elif a in (33, 34, 35) and v == 1:
                require(dv < 0, "T29 census exc a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T29 census outside a=%d v=%d" % (a, v))
    for a in range(36, 96):
        for v in range(0, a + 2):
            dv = d(29, a, v)
            if v <= band(29, a):
                require(dv == 0, "T29 ident band a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T29 ident outside a=%d v=%d" % (a, v))
    for a in (92, 100, 150):
        for v in range(0, 60):
            dv = d(28, a, v)
            if v <= band(28, a):
                require(dv == 0, "T28 tall band a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T28 tall outside a=%d v=%d" % (a, v))
    for a in (96, 104, 150):
        for v in range(0, 60):
            dv = d(29, a, v)
            if v <= band(29, a):
                require(dv == 0, "T29 tall band a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T29 tall outside a=%d v=%d" % (a, v))

    # M28 / M29 first-negative drift lists
    exp28 = {}
    for a in range(29, 46):
        exp28[a] = 1
    for a in range(46, 56):
        exp28[a] = 2
    for a in range(56, 63):
        exp28[a] = 3
    for a in range(63, 68):
        exp28[a] = 4
    for a in range(68, 71):
        exp28[a] = 5
    for a in range(71, 74):
        exp28[a] = 6
    exp28[74] = exp28[75] = 7
    for a, val in zip(range(76, 92), (8, 9, 10, 10, 11, 13, 14, 16,
                                      19, 22, 26, 32, 41, 58, 95, 251)):
        exp28[a] = val
    for a, want in exp28.items():
        first = None
        for v in range(0, want + 2):
            if Mpart(28, a, v) < 0:
                first = v
                break
        require(first == want, "M28 drift a=%d got %s want %d"
                % (a, first, want))
    exp29 = {}
    for a in range(30, 47):
        exp29[a] = 1
    for a in range(47, 59):
        exp29[a] = 2
    for a in range(59, 66):
        exp29[a] = 3
    for a in range(66, 71):
        exp29[a] = 4
    for a in range(71, 74):
        exp29[a] = 5
    for a in range(74, 77):
        exp29[a] = 6
    for a in range(77, 79):
        exp29[a] = 7
    for a in range(79, 81):
        exp29[a] = 8
    for a, val in zip(range(81, 96), (9, 10, 11, 12, 13, 15, 16, 19,
                                      22, 26, 31, 40, 54, 83, 173)):
        exp29[a] = val
    for a, want in exp29.items():
        first = None
        for v in range(0, want + 2):
            if Mpart(29, a, v) < 0:
                first = v
                break
        require(first == want, "M29 drift a=%d got %s want %d"
                % (a, first, want))
    # [200,700] window dirtiness
    for a in range(80, 91):
        dirty = sum(1 for v in range(200, 701) if Mpart(28, a, v) < 0)
        require(dirty == 501, "M28 window a=%d dirty %d/501" % (a, dirty))
    dirty = sum(1 for v in range(200, 701) if Mpart(28, 91, v) < 0)
    require(dirty == 450, "M28 window a=91 dirty %d/501" % dirty)
    for a in range(60, 96):
        dirty = sum(1 for v in range(200, 701) if Mpart(29, a, v) < 0)
        require(dirty == 501, "M29 window a=%d dirty %d/501" % (a, dirty))
    # cleanliness at/above the base (M zero exactly on the band)
    for a in (92, 100, 150):
        for v in range(0, 151):
            mv = Mpart(28, a, v)
            if v <= band(28, a):
                require(mv == 0, "M28 band a=%d v=%d" % (a, v))
            else:
                require(mv > 0, "M28 clean a=%d v=%d" % (a, v))
    for a in (96, 104, 150):
        for v in range(0, 151):
            mv = Mpart(29, a, v)
            if v <= band(29, a):
                require(mv == 0, "M29 band a=%d v=%d" % (a, v))
            else:
                require(mv > 0, "M29 clean a=%d v=%d" % (a, v))

    report = {
        "xcheck_kit": "caps-m4row-t2829exact-xcheck-20270102",
        "published_kits": [
            "caps-m4row-t28exact-20270102 (K8483, commit 150eea14)",
            "caps-m4row-t29exact-20270102 (K8484, commit 0ec5836a)"],
        "layers": {
            "A_engine_objects": "independent engine + rational value "
                                "interpolation vs kit symbolic path",
            "B_original_pins": 94,
            "C_theorem_literals": "exceptions, clean pins, a0 bases, "
                                  "B-lists, bands, regime-ii",
            "D_finite_core": "census [29,92)/[30,96) x [0,150], per-a "
                             "identities, drift, windows, cleanliness",
        },
        "total_checks": CHECKS,
        "failures": FAILS[:100],
        "all_pass": not FAILS,
    }
    out = sys.argv[5] if len(sys.argv) > 5 else None
    if out:
        with open(out, "w") as f:
            json.dump(report, f, indent=1, sort_keys=True)
    print(json.dumps({k: report[k] for k in report if k != "layers"},
                     indent=1, sort_keys=True))
    sys.exit(0 if not FAILS else 1)


if __name__ == "__main__":
    main()
