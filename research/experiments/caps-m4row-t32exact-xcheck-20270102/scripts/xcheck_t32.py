#!/usr/bin/env python3
"""xcheck_t32.py - third-party cross-check for K8487 (T32-EXACT), the
caps m4 row kit:

  research/experiments/caps-m4row-t32exact-20270102/ (K8487, commit
  91cf02b0, published 2027-01-02T02:40Z by the 0300z fast lane)

Third-party xcheck from the PUBLISHED claims only, following the
published T28/T29/T30/T31 xcheck kits (caps-m4row-t2829exact-xcheck-
20270102 commit 43d3a117, caps-m4row-t30exact-xcheck-20270102 commit
72d95669, caps-m4row-t31exact-xcheck-20270102 commit e9bfe05a).  The
independent engine (NumL/d/band/M/W, rational value interpolation for
the s-substitution objects, divided-difference Newton machinery) is
CONSUMED from the published T28/T29 xcheck kit script; this script
adds the k = 32 layer on top:

  A. engine grids vs the kit module, T-FACTOR Q32 (deg 31, lead
     3*32^32*(a-5)), the Q32 coefficient family (33-point Newton form,
     30/30 below-band mismatch), s-substitution objects C32/R32/S31p
     via rational value interpolation vs the kit's symbolic path,
     the C32_i family + base-34 certificates, the (33,32) s_min=31
     exception object, the NumL(32) sign census, the bivariate
     s-decomposition identity, the E_N minimality scan vs the
     PUBLISHED output-json failure table (N = 78 = a0(32)-32 first
     all-nonneg pass), S31/E110 certificates (Newton AND Taylor),
     the exponential bound, c_i chain spots, PAIR/main-chain/bracket
     identities, B32 two paths, B31 reproduction, d30 re-tie.
  B. the kit's PEEK_PINS (95) vs the 94 original peek pins (consumed
     double anchor) plus (28,36,2), ALL 95 pins re-pinned against the
     engine, and the EXTERNAL depth-3 pin d_32(33,3) (published in
     advance by the 0200z depth-3 wave census, commit 9a006ad3)
     two-path verified.
  C. theorem literals: the seven exception rows a=33..39 (12 literals
     + the depth-3 pin; the FIRST EVER seven-row band w(32)=7 with a
     THREE-row single-negative tail a=37..39), clean a=40 pin,
     positivity windows, a0(5..30) + a0(31)=105 + a0(32)=110 + watch
     a0(33)=114 / a0(34)=119 / a0(35)=123 / a0(36)=128, B32 vs the
     closed formula, w/depth2/depth3 staircase (w=7 first ever,
     depth2 wave law floor((7k-25)/47) for k=11..32 with the k=5..10
     failure range, depth3=1 for k in {31,32}), band structure,
     THIRTEEN band-2 slices a=97..109, regime-ii at 63, shift_off,
     and the T33 outlook (w(33)=7 same shape, a0(33)=114, NEXP 81,
     FOURTEEN band-2 slices a=100..113, regime-ii at 65).
  D. finite core: census [33,110) x [0,150], 77 per-a complete
     identities + 77 shift certificates (Newton AND Taylor), M32
     first-negative drift (77 rows, a=109 opening at v=1214 the
     SECOND reversal), [200,700] window (76 fully-dirty rows + a=109
     the FIRST top slice clean in the window), tall/sparse rows, base
     cleanliness, DK-ZEROS k in {1..32}, exact converse k in {14..32}
     with the kit's skip table independently re-derived.

Prerequisites (verified in-session, recorded in the kit README):
  (a) all published kit files sha256-match their MANIFEST,
  (b) the published verifier reruns ALL PASS with byte-identical
      output json (md5 f9f4792066765f9f03bb3edb8690cf8d).

Usage:
  python3 xcheck_t32.py <t32_kit_dir> <t2829_xcheck_script> [out.json]
Exit 0 iff every check passes (fail-closed).
"""
import importlib.util
import json
import sys
from fractions import Fraction
from math import comb

CHECKS = 0
FAILS = []


def require(cond, msg):
    global CHECKS
    CHECKS += 1
    if not cond:
        if len(FAILS) < 200:
            FAILS.append(msg)


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    t32dir = sys.argv[1].rstrip("/")
    eng = load("x2829engine", sys.argv[2])
    t32 = load("kit32", t32dir + "/scripts/verify_t32exact.py")

    NumL = eng.NumL
    d = eng.d
    band = eng.band
    Mpart = eng.Mpart
    Wval = eng.Wval
    my_Q = eng.my_Q
    my_W_poly = eng.my_W_poly
    polymul = eng.polymul
    polyval_rat = eng.polyval_rat
    s_cv = eng.s_coeffs_by_values
    fwd_newton = eng.fwd_newton
    newton_taylor = eng.newton_taylor
    interp_newton = eng.interp_newton
    newton_evalF = eng.newton_evalF
    ORIG_PINS = eng.ORIG_PINS

    K, A0, NEXP, NROW = 32, 110, 78, 32

    # ---------------- Layer B: pins anchor (consumed double anchor)
    extra_val = d(28, 36, 2)
    require(len(ORIG_PINS) == 94, "consumed ORIG_PINS count %d" % len(ORIG_PINS))
    require(len(t32.PEEK_PINS) == 95,
            "t32 PEEK_PINS count %d" % len(t32.PEEK_PINS))
    orig_keys = {(k, a, v) for (k, a, v, _) in ORIG_PINS}
    kmap = {(k, a, v): val for (k, a, v, val) in t32.PEEK_PINS}
    for (k, a, v, val) in ORIG_PINS:
        require(kmap.get((k, a, v)) == val,
                "t32 kit pin vs original k=%d a=%d v=%d" % (k, a, v))
    extras = [(k, a, v, val) for (k, a, v, val) in t32.PEEK_PINS
              if (k, a, v) not in orig_keys]
    require(len(extras) == 1 and extras[0][:3] == (28, 36, 2)
            and extras[0][3] == extra_val,
            "t32 kit extra pin %s" % (extras,))
    # ALL 95 kit pins re-pinned against the independent engine
    for (k, a, v, val) in t32.PEEK_PINS:
        require(d(k, a, v) == val,
                "t32 kit pin vs engine k=%d a=%d v=%d" % (k, a, v))
    # EXTERNAL depth-3 pin d_32(33,3): not covered by any peek; the
    # published literal (0200z depth-3 wave census, commit 9a006ad3)
    # two-path verified: engine NumL sums vs W*Q polynomial evaluation.
    require((32, 33, 3) not in kmap, "d32(33,3) unexpectedly pinned")
    pin32_33_3 = -2764126910985497578258609206432854302777866127933440000000
    path1 = d(32, 33, 3)
    path2 = 0
    for j in range(1, 33):
        W = my_W_poly(33, j)
        q, r = my_Q(33, j)
        require(all(x == 0 for x in r), "pinpath T-FACTOR t=%d" % j)
        path2 += (-1) ** (32 - j) * comb(32, j) * polyval_rat(polymul(W, q), 3)
    require(path1 == path2, "depth-3 pin two-path mismatch")
    require(path1 == pin32_33_3, "depth-3 pin literal mismatch")

    # ---------------- Layer A: engine grids vs kit module
    for a in range(2, 60):
        for t in range(0, min(a + 3, 40)):
            for v in range(0, 6):
                require(NumL(a, t, v) == t32.NumL_a(a, t, v),
                        "NumL mismatch a=%d t=%d v=%d" % (a, t, v))
    for a in range(60, 140, 7):
        for t in (0, 15, 30, 31, 32, a - 1, a, a + 1):
            for v in (0, 1, 2, 5, 40):
                require(NumL(a, t, v) == t32.NumL_a(a, t, v),
                        "NumL mismatch a=%d t=%d v=%d" % (a, t, v))
    for a in range(33, 111):
        require(band(32, a) == t32.band(32, a), "band32(%d)" % a)
        for v in range(0, min(a + 2, 40)):
            require(d(32, a, v) == t32.d32(a, v),
                    "d32 mismatch a=%d v=%d" % (a, v))
    for a in (110, 120, 150, 200, 500):
        for v in range(0, 30):
            require(d(32, a, v) == t32.d32(a, v),
                    "d32 tall a=%d v=%d" % (a, v))

    # ---- Q32 division, degree, lead, residue vs kit
    for a in list(range(32, 53)) + [60, 90, 109, 110]:
        mq, mr = my_Q(a, 32)
        kq, kr = t32.Q_of(a, 32)
        require([Fraction(x) for x in kq] == mq, "Q32 coeff a=%d" % a)
        require([Fraction(x) for x in kr] == mr, "R32 resid a=%d" % a)
        require(all(x == 0 for x in mr), "Q32 inexact a=%d" % a)
        require(len(mq) == 32, "Q32 deg a=%d" % a)
        require(mq[31] == 3 * 32 ** 32 * (a - 5), "Q32 lead a=%d" % a)

    # ---- Q32 coefficient family in a (independent Newton machinery)
    agrid = list(range(33, 66))
    Qgrid = {a: my_Q(a, 32)[0] for a in agrid}
    fams = [interp_newton(agrid, [Qgrid[a][j] for a in agrid])
            for j in range(32)]
    for at in (66, 67, 68, 70, 110, 140):
        q, _ = my_Q(at, 32)
        for j in range(32):
            require(newton_evalF(fams[j], agrid, at) == q[j],
                    "Q32 family a=%d j=%d" % (at, j))
    mm = 0
    for a in range(2, 32):
        qfam = [newton_evalF(fams[j], agrid, a) for j in range(32)]
        nm = [Fraction(x) for x in eng.my_Numl_poly(a, 32)]
        l = max(len(qfam), len(nm))
        qfam = qfam + [Fraction(0)] * (l - len(qfam))
        nm = nm + [Fraction(0)] * (l - len(nm))
        if qfam != nm:
            mm += 1
    require(mm == 30, "Q32 family mismatch count %d != 30" % mm)

    # ---- s-substitution objects: my rational-value path vs kit symbolic
    for a in (33, 45, 70, 109):
        require(s_cv(a, 32, 32, 32, 31) == t32.P32_s_coeffs(a, 32, 32),
                "C32 object a=%d" % a)
        require(s_cv(a, 32, 31, 31, 31) == t32.P32_s_coeffs(a, 31, 31),
                "R32 object a=%d" % a)
        require(s_cv(a, 31, 31, 31, 31, extra_s1=True)
                == t32.R31p_s_coeffs(a), "S31p object a=%d" % a)

    # ---- C32_i family (deg_a <= 32) + base-34 certificates (G3 mirror)
    agridC = list(range(33, 66))
    Cv = {a: s_cv(a, 32, 32, 32, 31) for a in agridC}
    famC = [interp_newton(agridC, [Cv[a][i] for a in agridC])
            for i in range(32)]
    for at in (66, 67, 68, 70, 110, 140):
        direct = s_cv(at, 32, 32, 32, 31)
        for i in range(32):
            require(newton_evalF(famC[i], agridC, at) == direct[i],
                    "C32_i family a=%d i=%d" % (at, i))
    for i in range(32):
        vals = [newton_evalF(famC[i], agridC, a) for a in range(34, 67)]
        nc = fwd_newton(vals)
        require(nc[0] > 0, "C32_%d const nonpos at base 34" % i)
        require(all(c >= 0 for c in nc),
                "C32_%d Newton negative at base 34" % i)
        tc = newton_taylor(nc)
        require(all(c >= 0 for c in tc),
                "C32_%d Taylor negative at base 34" % i)
    # exception (33,32): P_32(33, 31+w) all-positive (Newton AND Taylor)
    base_coeffs = Cv[33]
    vals = [polyval_rat(base_coeffs, 31 + w) for w in range(32)]
    nc = fwd_newton(vals)
    require(nc[0] > 0, "exc(33,32) const nonpos")
    require(all(c > 0 for c in nc), "exc(33,32) Newton not all-positive")
    tc = newton_taylor(nc)
    require(all(c > 0 for c in tc), "exc(33,32) Taylor not all-positive")

    # ---- NumL(32) sign census (TT-POS-T32, G3 mirror)
    for a in range(33, 68):
        for v in range(0, 100):
            val = NumL(a, 32, v)
            if v <= band(32, a):
                require(val == 0, "NumL32 census band a=%d v=%d" % (a, v))
            else:
                require(val > 0, "NumL32 census nonpos a=%d v=%d" % (a, v))

    # ---- bivariate s-decomposition identity (sample of the 33x32 grid)
    for a in (110, 115, 130, 142):
        Rv = s_cv(a, 32, 31, 31, 31)
        Sp = s_cv(a, 31, 31, 31, 31, extra_s1=True)
        q32v, _ = my_Q(a, 32)
        q31v, _ = my_Q(a, 31)
        for s in range(0, 32):
            v = Fraction(a - 31 + s, 31)
            G = (32 ** (a - 32) * polyval_rat(q32v, v)
                 - 32 * 31 ** (a - 32) * (s + 1) * polyval_rat(q31v, v))
            rhs = Fraction(32 ** (a - 32) * polyval_rat(Rv, s)
                           - 32 * 31 ** (a - 32) * polyval_rat(Sp, s),
                           31 ** 31)
            require(G == rhs, "s-decomp identity a=%d s=%d" % (a, s))

    # ---- E_N minimality scan replication + certificates vs published
    scan_a = range(108, 141)
    nrange = range(55, 79)
    a_all = list(range(108, A0 + NROW + 2))
    Ptab = {}
    Stab = {}
    for a in a_all:
        Ptab[a] = s_cv(a, 32, 31, 31, 31)
        Stab[a] = s_cv(a, 31, 31, 31, 31, extra_s1=True)
    scan = {}
    for Nsc in nrange:
        ok = True
        bad = {}
        for i in range(NROW):
            ev = [32 ** Nsc * Ptab[a][i] - 32 * 31 ** Nsc * Stab[a][i]
                  for a in scan_a]
            nc = fwd_newton(ev)
            nbad = sum(1 for c in nc if c < 0) + (1 if nc[0] <= 0 else 0)
            if nbad:
                ok = False
                bad[i] = nbad
        scan[Nsc] = (ok, bad)
    require(scan[NEXP][0], "E_N=%d not all-nonneg" % NEXP)
    require(all(not scan[Nsc][0] for Nsc in nrange if Nsc < NEXP),
            "E_N earlier than %d passes" % NEXP)
    require(scan[77][1] == {31: 3}, "E_N=77 failure != {31: 3}")
    require(scan[76][1] == {31: 3}, "E_N=76 failure != {31: 3}")
    require(scan[75][1] == {30: 4, 31: 3}, "E_N=75 failure table")
    require(scan[74][1] == {29: 5, 30: 4, 31: 3}, "E_N=74 failure table")
    require(set(scan[55][1].keys()) == set(range(16, 32)),
            "E_N=55 bad rows != 16..31")
    require(sum(scan[55][1].values()) == 168, "E_N=55 total negatives")
    with open(t32dir + "/output/t32_verification.json") as f:
        pub = json.load(f)["en_scan_base108"]
    require(set(pub.keys()) == set(str(x) for x in nrange),
            "published E_N scan key set")
    for Nsc in nrange:
        pbad = {int(i): c for i, c in pub[str(Nsc)]["bad_rows"].items()}
        require(pub[str(Nsc)]["all_rows_pass"] == scan[Nsc][0],
                "E_N=%d pass flag vs published" % Nsc)
        require(pbad == scan[Nsc][1],
                "E_N=%d failure table vs published: %s vs %s"
                % (Nsc, pbad, scan[Nsc][1]))
    # S31 and E110 certificates at the base (Newton AND Taylor)
    for i in range(NROW):
        sv = [Stab[a][i] for a in range(A0, A0 + NROW)]
        ncS = fwd_newton(sv)
        require(ncS[0] > 0, "S31_%d const nonpos at %d" % (i, A0))
        require(all(c >= 0 for c in ncS),
                "S31_%d Newton negative at %d" % (i, A0))
        tcS = newton_taylor(ncS)
        require(all(c >= 0 for c in tcS),
                "S31_%d Taylor negative at %d" % (i, A0))
        ev = [32 ** NEXP * Ptab[a][i] - 32 * 31 ** NEXP * Stab[a][i]
              for a in range(A0, A0 + NROW + 1)]
        ncE = fwd_newton(ev)
        require(ncE[0] > 0, "E110_%d const nonpos at %d" % (i, A0))
        require(all(c >= 0 for c in ncE),
                "E110_%d Newton negative at %d" % (i, A0))
        tcE = newton_taylor(ncE)
        require(all(c >= 0 for c in tcE),
                "E110_%d Taylor negative at %d" % (i, A0))
    # exponential bound (published form), equality at the base
    for a in range(A0, A0 + 40):
        require(31 ** (a - 32) * 32 ** NEXP <= 31 ** NEXP * 32 ** (a - 32),
                "exp bound a=%d" % a)
    require(31 ** (A0 - 32) * 32 ** NEXP == 31 ** NEXP * 32 ** (A0 - 32),
            "exp bound equality at %d" % A0)
    # c_i >= 32^(a-110) E110_i direct spot checks
    for a in (110, 115, 130):
        for i in (0, 15, 31):
            ci = (32 ** (a - 32) * Ptab[a][i]
                  - 32 * 31 ** (a - 32) * Stab[a][i])
            ei = (32 ** NEXP * Ptab[a][i]
                  - 32 * 31 ** NEXP * Stab[a][i])
            require(ci >= 32 ** (a - A0) * ei,
                    "chain spot a=%d i=%d" % (a, i))
            require(ei > 0, "E110 spot nonpos a=%d i=%d" % (a, i))

    # ---- PAIR / main chain / bracket identity on the usage grid
    for a in range(A0, A0 + 8):
        s_off = band(31, a) + 1
        for v in range(s_off, s_off + 15):
            s = 31 * v - a + 31
            require(s >= 0, "s negative a=%d v=%d" % (a, v))
            for m in (0, 1, (a - 33) // 2, a - 33):
                require(31 * (32 * v - m) - 32 * (31 * v - m) == m,
                        "PAIR factor a=%d v=%d m=%d" % (a, v, m))
                require(32 * v - m > 0 and 31 * v - m > 0,
                        "PAIR positivity a=%d v=%d m=%d" % (a, v, m))
            W31 = Wval(a, 31, v)
            W32 = Wval(a, 32, v)
            require(W32 * 31 ** (a - 32) * (31 * v - a + 32)
                    >= 32 ** (a - 32) * W31,
                    "PAIR product inequality a=%d v=%d" % (a, v))
            q32v, _ = my_Q(a, 32)
            q31v, _ = my_Q(a, 31)
            G = (32 ** (a - 32) * polyval_rat(q32v, v)
                 - 32 * 31 ** (a - 32) * (s + 1) * polyval_rat(q31v, v))
            require(G > 0, "G32 nonpos a=%d v=%d" % (a, v))
            Mv = Mpart(32, a, v)
            require(Fraction(Mv) >= Fraction(W31 * G,
                                            32 ** (a - 32) * (s + 1)),
                    "main chain bound a=%d v=%d" % (a, v))
            B1 = sum((32 - j - 1) * comb(32, 32 - j) * d(j, a, v)
                     for j in range(1, 31))
            require(d(32, a, v) == Mv + B1,
                    "bracket identity a=%d v=%d" % (a, v))
            require(B1 >= 0, "bracket negative a=%d v=%d" % (a, v))
            require(d(32, a, v) > 0, "d32 nonpos a=%d v=%d" % (a, v))
    # B32 closed formula vs kit bcoeff (both k=32 and the B31 list)
    for j in range(1, 31):
        require((32 - j - 1) * comb(32, 32 - j) == t32.bcoeff(32, j),
                "kit bcoeff B32 j=%d" % j)
    B31_pub = [465, 8990, 94395, 679644, 3681405, 15777450, 55221075,
               161280600, 399169485, 846723150, 1552325775, 2475036900,
               3447372825, 4207562730, 4508102925, 4242920400,
               3506302275, 2540169450, 1608773985, 887043300,
               423361575, 173551950, 60480225, 17670744, 4247775,
               818090, 121365, 13020, 899]
    require([t32.bcoeff(31, j) for j in range(29, 0, -1)] == B31_pub,
            "kit bcoeff B31 list reproduction")
    for j, val in ((30, 496), (29, 9920), (2, 14384), (1, 960)):
        require((32 - j - 1) * comb(32, 32 - j) == val, "B32 literal j=%d" % j)
    # d30 re-tie (use needs a >= 37)
    for a in range(37, 48):
        for v in range(0, 60):
            dv = d(30, a, v)
            if v <= band(30, a):
                require(dv == 0, "d30 band a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "d30 nonpos a=%d v=%d" % (a, v))
    # M32 >= 0 with equality exactly on the band (chain range)
    for a in range(A0, A0 + 6):
        for v in range(0, 120):
            m = Mpart(32, a, v)
            if v <= band(32, a):
                require(m == 0, "M32 band a=%d v=%d" % (a, v))
            else:
                require(m >= 0, "M32 negative in chain range a=%d v=%d"
                        % (a, v))

    # ---------------- Layer C: theorem literals
    t32_exc = [
        (33, 1, -23851781550001329823304908318032433407590400000000),
        (33, 2, -7984562161802558380956789873178757742503626014720000000),
        (34, 1, -3627151805706439005484397033176897610475110400000000),
        (34, 2, -2050146876088805372773823735708253424644909202145280000000),
        (35, 1, -396635190472373087019295722451903071139764633600000000),
        (35, 2, -322880806419092070698667858484437717563892616900116480000000),
        (36, 1, -32535406051314630028490347508507702206972664217600000000),
        (36, 2, -15215210947741587264469519743094313823051294860818513920000000),
        (37, 1, -1992630161119302957933251966450577138012211956940800000000),
        (38, 1, -82529905588784007057266480278117702334545774038220800000000),
        (39, 1, -972502056515653246872065560080533868972634565246976000000000),
    ]
    for (a, v, val) in t32_exc:
        require(d(32, a, v) == val, "T32 exc literal a=%d v=%d" % (a, v))
        require(kmap.get((32, a, v)) == val,
                "T32 exc vs kit pin a=%d v=%d" % (a, v))
    require(d(32, 33, 3) == pin32_33_3, "T32 depth-3 exc literal a=33 v=3")
    require(d(32, 40, 1)
            == 195492567424941402494526000577057267827146922959831040000000000,
            "T32 a=40 v=1 clean pin")
    for a, w in ((33, 4), (34, 3), (35, 3), (36, 3), (37, 2), (38, 2),
                 (39, 2)):
        for v in range(w, w + 25):
            require(d(32, a, v) > 0, "T32 exc positivity a=%d v=%d" % (a, v))

    # a0 thresholds (published closed-form check), incl. watch items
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
                 24: 75, 25: 79, 26: 84, 27: 88, 28: 92, 29: 96,
                 30: 101}
    for k, base in pub_bases.items():
        require(a0_first(k) == base, "a0(%d)=%d want %d"
                % (k, a0_first(k), base))
    require(a0_first(31) == 105, "a0(31)=%d want 105" % a0_first(31))
    require(a0_first(32) == 110, "a0(32)=%d want 110" % a0_first(32))
    require(a0_first(33) == 114, "a0(33)=%d want 114 (watch item)"
            % a0_first(33))
    require(a0_first(34) == 119, "a0(34)=%d want 119 (watch item)"
            % a0_first(34))
    require(a0_first(35) == 123, "a0(35)=%d want 123 (watch item)"
            % a0_first(35))
    require(a0_first(36) == 128, "a0(36)=%d want 128 (watch item)"
            % a0_first(36))
    require(NEXP == a0_first(32) - 32, "NEXP != a0(32)-32")

    # w/depth2/depth3 staircase (independent scan vs published claims)
    def exc_rows(k):
        rows = []
        for a in range(k + 1, k + 13):
            neg = [v for v in range(1, 11) if d(k, a, v) < 0]
            if neg:
                rows.append((a, neg))
        return rows
    for k in range(5, 33):
        rows = exc_rows(k)
        w = len(rows)
        d2 = sum(1 for a, n in rows if len(n) >= 2)
        d3 = sum(1 for a, n in rows if len(n) >= 3)
        if 27 <= k <= 31:
            require(w == 6, "w(%d)=%d want 6 (five-row era tail)"
                    % (k, w))
        if k == 32:
            require(w == 7, "w(%d)=%d want 7 (FIRST EVER)" % (k, w))
        if 11 <= k <= 32:
            require(d2 == (7 * k - 25) // 47,
                    "depth2(%d)=%d want wave law %d"
                    % (k, d2, (7 * k - 25) // 47))
        elif 5 <= k <= 10:
            require(d2 == 1, "depth2(%d)=%d want 1 (law failure range)"
                    % (k, d2))
        if k <= 30:
            require(d3 == 0, "depth3(%d)=%d want 0" % (k, d3))
        elif k in (31, 32):
            require(d3 == 1, "depth3(%d)=%d want 1" % (k, d3))
    rows32 = exc_rows(32)
    require(rows32 == [(33, [1, 2, 3]), (34, [1, 2]), (35, [1, 2]),
                       (36, [1, 2]), (37, [1]), (38, [1]), (39, [1])],
            "T32 exception rows exact profile")
    require(len(rows32) == 7
            and sum(1 for a, n in rows32 if len(n) >= 2) == 4
            and sum(1 for a, n in rows32 if len(n) >= 3) == 1,
            "T32 w=7 depth2=4 depth3=1")
    # T33 outlook confirmation (published in the T32 kit README as a
    # finite outlook scan run by the publishing lane; re-observed here)
    rows33 = exc_rows(33)
    require(rows33 == [(34, [1, 2, 3]), (35, [1, 2]), (36, [1, 2]),
                       (37, [1, 2]), (38, [1]), (39, [1]), (40, [1])],
            "T33 outlook shape w=7 same interior")
    require(len(rows33) == 7, "T33 outlook w(33)=7")
    require(d(33, 34, 3) < 0, "T33 outlook d(33,34,3) not negative")
    require(d(33, 41, 1) > 0 and d(33, 42, 1) > 0,
            "T33 outlook clean at k+8")
    require(81 == a0_first(33) - 33, "T33 outlook NEXP 81 != a0(33)-33")

    # band structure / band-2 slices / regime-(ii) / shift_off
    for a in range(33, 142):
        require(band(32, a) == (a - 33) // 32, "T32 band a=%d" % a)
    require({a for a in range(33, 110) if band(32, a) == 2}
            == set(range(97, 110)),
            "T32 band-2 slices != a=97..109 (THIRTEEN)")
    first = None
    for a in range(33, 90):
        if band(31, a) > band(32, a):
            first = a
            break
    require(first == 63, "T32 regime ii first nonempty != 63")
    for a in range(33, 63):
        require(band(31, a) <= band(32, a), "T32 regime ii a=%d" % a)
    # T33 outlook band structure (published in the T32 kit README)
    for a in range(34, 143):
        require(band(33, a) == (a - 34) // 33, "T33 band a=%d" % a)
    require({a for a in range(34, 114) if band(33, a) == 2}
            == set(range(100, 114)),
            "T33 outlook band-2 slices != a=100..113 (FOURTEEN)")
    first33 = None
    for a in range(34, 90):
        if band(32, a) > band(33, a):
            first33 = a
            break
    require(first33 == 65, "T33 outlook regime ii first nonempty != 65")
    # kit shift_off vs independently derived first-clean offset
    for a in range(33, 110):
        lastneg = 0
        for v in range(1, 11):
            if d(32, a, v) < 0:
                lastneg = v
        off_mine = max(band(32, a) + 1, lastneg + 1)
        require(t32.shift_off(a) == off_mine,
                "shift_off a=%d kit=%d mine=%d"
                % (a, t32.shift_off(a), off_mine))

    # ---------------- Layer D: finite core re-verification
    for a in range(33, 110):
        for v in range(0, 151):
            dv = d(32, a, v)
            if v <= band(32, a):
                require(dv == 0, "T32 census band a=%d v=%d" % (a, v))
            elif a == 33 and v in (1, 2, 3):
                require(dv < 0, "T32 census exc a=%d v=%d" % (a, v))
            elif a in (34, 35, 36) and v in (1, 2):
                require(dv < 0, "T32 census exc a=%d v=%d" % (a, v))
            elif a in (37, 38, 39) and v == 1:
                require(dv < 0, "T32 census exc a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T32 census outside a=%d v=%d" % (a, v))
    for a in range(33, 110):
        for v in range(0, a + 2):
            dv = d(32, a, v)
            if v <= band(32, a):
                require(dv == 0, "T32 ident band a=%d v=%d" % (a, v))
            elif a == 33 and v in (1, 2, 3):
                require(dv < 0, "T32 ident exc a=%d v=%d" % (a, v))
            elif a in (34, 35, 36) and v in (1, 2):
                require(dv < 0, "T32 ident exc a=%d v=%d" % (a, v))
            elif a in (37, 38, 39) and v == 1:
                require(dv < 0, "T32 ident exc a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T32 ident outside a=%d v=%d" % (a, v))
        # shift certificate (Newton AND Taylor, a+1 values complete)
        off = t32.shift_off(a)
        vals = [d(32, a, off + w) for w in range(a + 1)]
        nc = fwd_newton(vals)
        require(nc[0] > 0, "T32 shift const a=%d" % a)
        require(all(c >= 0 for c in nc), "T32 shift Newton a=%d" % a)
        tc = newton_taylor(nc)
        require(all(c >= 0 for c in tc), "T32 shift Taylor a=%d" % a)
    # tall / sparse rows
    for a in (120, 200, 500):
        for v in range(0, 60):
            dv = d(32, a, v)
            if v <= band(32, a):
                require(dv == 0, "T32 sparse band a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T32 sparse outside a=%d v=%d" % (a, v))
    for a in (110, 114, 155):
        for v in range(0, 151):
            dv = d(32, a, v)
            if v <= band(32, a):
                require(dv == 0, "T32 sparse2 band a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T32 sparse2 outside a=%d v=%d" % (a, v))
    for a in (115, 150):
        for v in range(0, 61):
            dv = d(32, a, v)
            if v <= band(32, a):
                require(dv == 0, "T32 tall band a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T32 tall outside a=%d v=%d" % (a, v))

    # M32 first-negative drift list (77 rows, a=33..109)
    exp32 = {}
    for a in range(33, 53):
        exp32[a] = 1
    for a in range(53, 66):
        exp32[a] = 2
    for a in range(66, 74):
        exp32[a] = 3
    for a in range(74, 79):
        exp32[a] = 4
    for a in range(79, 84):
        exp32[a] = 5
    for a in range(84, 87):
        exp32[a] = 6
    for a in range(87, 89):
        exp32[a] = 7
    for a in range(89, 91):
        exp32[a] = 8
    for a in range(91, 93):
        exp32[a] = 9
    for a, val in zip(range(93, 110), (10, 11, 12, 13, 14, 15, 17,
                                       19, 22, 25, 29, 36, 45, 60,
                                       88, 166, 1214)):
        exp32[a] = val
    require(len(exp32) == 77, "M32 drift rows %d" % len(exp32))
    for a, want in exp32.items():
        firstv = None
        for v in range(0, want + 2):
            if Mpart(32, a, v) < 0:
                firstv = v
                break
        require(firstv == want, "M32 drift a=%d got %s want %d"
                % (a, firstv, want))
    # [200,700] window: fully dirty a=33..108, a=109 CLEAN 0/501
    for a in range(33, 109):
        dirty = sum(1 for v in range(200, 701) if Mpart(32, a, v) < 0)
        require(dirty == 501, "M32 window a=%d dirty %d/501" % (a, dirty))
    dirty = sum(1 for v in range(200, 701) if Mpart(32, 109, v) < 0)
    require(dirty == 0, "M32 window a=109 dirty %d/501 (want 0 CLEAN)"
            % dirty)
    require(all(Mpart(32, 109, v) >= 0 for v in range(200, 701)),
            "M32 window a=109 negative inside")
    require(Mpart(32, 109, 1214) < 0, "M32 window a=109 opens at 1214")
    # cleanliness at/above the base (M zero exactly on the band)
    for a in (110, 114, 150):
        for v in range(0, 151):
            mv = Mpart(32, a, v)
            if v <= band(32, a):
                require(mv == 0, "M32 band a=%d v=%d" % (a, v))
            else:
                require(mv > 0, "M32 clean a=%d v=%d" % (a, v))

    # DK-ZEROS k in {1..32} + exact converse k in {14..32} (G7 mirror)
    for k in range(1, 33):
        for a in range(k + 1, 46):
            for v in range(0, band(k, a) + 1):
                require(d(k, a, v) == 0,
                        "DK-ZEROS k=%d a=%d v=%d" % (k, a, v))
    for k in range(14, 33):
        skips_mine = {a for a in range(k + 1, k + 13)
                      if any(d(k, a, v) < 0 for v in range(1, 11))}
        require(skips_mine == set(t32.CONVERSE_SKIPS[k]),
                "converse skips k=%d mine=%s kit=%s"
                % (k, sorted(skips_mine), sorted(t32.CONVERSE_SKIPS[k])))
        for a in range(k + 1, 60):
            if a in skips_mine:
                continue
            for v in range(0, 52):
                dv = d(k, a, v)
                if v <= band(k, a):
                    require(dv == 0, "conv band k=%d a=%d v=%d" % (k, a, v))
                else:
                    require(dv > 0, "conv outside k=%d a=%d v=%d"
                            % (k, a, v))

    engine_fails = list(eng.FAILS)
    report = {
        "xcheck_kit": "caps-m4row-t32exact-xcheck-20270102",
        "published_kit":
            "caps-m4row-t32exact-20270102 (K8487, commit 91cf02b0)",
        "engine_consumed_from":
            "caps-m4row-t2829exact-xcheck-20270102 (commit 43d3a117)",
        "layers": {
            "A_engine_objects": "independent engine (consumed) + "
                                "rational value interpolation vs kit "
                                "symbolic path; C32 family + base-34 "
                                "certs; E_N scan vs published json",
            "B_original_pins": 95,
            "C_theorem_literals": "exceptions + depth-3 pin, clean pin, "
                                   "a0 bases (incl. a0(33)=114 / "
                                   "a0(34)=119 / a0(35)=123 / a0(36)=128 "
                                   "watch items), B32/B31, w/depth2/"
                                   "depth3 staircase (w(32)=7 FIRST EVER), "
                                   "bands, regime-ii, shift_off, T33 "
                                   "outlook (w(33)=7, FOURTEEN slices, "
                                   "regime-ii at 65)",
            "D_finite_core": "census [33,110) x [0,150], 77 per-a "
                             "identities + 77 shift certs, drift 77 "
                             "rows (a=109 opens 1214), window (a=109 "
                             "FIRST clean top slice), cleanliness, "
                             "DK-ZEROS + converse",
        },
        "total_checks": CHECKS,
        "failures": (FAILS + engine_fails)[:100],
        "all_pass": not FAILS and not engine_fails,
    }
    out = sys.argv[3] if len(sys.argv) > 3 else None
    if out:
        with open(out, "w") as f:
            json.dump(report, f, indent=1, sort_keys=True)
    print(json.dumps({k: report[k] for k in report if k != "layers"},
                     indent=1, sort_keys=True))
    sys.exit(0 if report["all_pass"] else 1)


if __name__ == "__main__":
    main()
