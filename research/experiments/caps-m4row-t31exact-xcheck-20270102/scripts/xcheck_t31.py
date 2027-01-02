#!/usr/bin/env python3
"""xcheck_t31.py - third-party cross-check for K8486 (T31-EXACT), the
caps m4 row kit:

  research/experiments/caps-m4row-t31exact-20270102/ (K8486, commit
  aa5206ca, published 2027-01-02T02:15Z by the 0215z fast lane)

Third-party xcheck from the PUBLISHED claims only, following the
published T28/T29/T30/T27 xcheck kits (caps-m4row-t2829exact-xcheck-
20270102 commit 43d3a117, caps-m4row-t30exact-xcheck-20270102 commit
72d95669).  The independent engine (NumL/d/band/M/W, rational value
interpolation for the s-substitution objects, divided-difference
Newton machinery) is CONSUMED from the published T28/T29 xcheck kit
script; this script adds the k = 31 layer on top:

  A. engine grids vs the kit module, T-FACTOR Q31 (deg 30, lead
     3*31^31*(a-5)), the Q31 coefficient family (32-point Newton form,
     29/29 below-band mismatch), s-substitution objects C31/R31/S30p
     via rational value interpolation vs the kit's symbolic path,
     the C31_i family + base-33 certificates, the (32,31) s_min=30
     exception object, the NumL(31) sign census, the bivariate
     s-decomposition identity, the E_N minimality scan vs the
     PUBLISHED output-json failure table (N = 74 = a0(31)-31 first
     all-nonneg pass), S30/E105 certificates (Newton AND Taylor),
     the exponential bound, c_i chain spots, PAIR/main-chain/bracket
     identities, B31 two paths, B30 reproduction, d29 re-tie.
  B. the kit's PEEK_PINS (95) vs the 94 original peek pins (consumed
     double anchor) plus (28,36,2), ALL 95 pins re-pinned against the
     engine, and the EXTERNAL depth-3 pin d_31(32,3) (published in
     advance by the 0200z depth-3 wave census, commit 9a006ad3)
     two-path verified.
  C. theorem literals: the six exception rows a=32..37 (10 literals
     + the depth-3 pin; a=32 the FIRST EVER three-negative row,
     a=32..35 the FIRST EVER four-row depth-2 block), clean a=38 pin,
     positivity windows, a0(5..30) + a0(31)=105 + watch a0(32)=110 /
     a0(33)=114, B31 vs the closed formula, w/depth2/depth3 staircase
     (w=6 FIFTH consecutive, depth2 wave law floor((7k-25)/47) for
     k=11..31 with the k=5..10 failure range, depth3=1 first ever),
     band structure, ELEVEN band-2 slices a=94..104, regime-ii at 61,
     shift_off, the T32 outlook erratum (band-2 slices a=97..109
     THIRTEEN) and the T32 outlook shape w(32)=7 confirmed.
  D. finite core: census [32,105) x [0,150], 73 per-a complete
     identities + 73 shift certificates (Newton AND Taylor, incl.
     the first ever off=4 slice), M31 first-negative drift (73 rows),
     [200,700] window (72 fully-dirty rows + a=104 partial 447/501
     opening at v=254), tall/sparse rows, base cleanliness, DK-ZEROS
     k in {1..31}, exact converse k in {14..31} with the kit's skip
     table independently re-derived.

Prerequisites (verified in-session, recorded in the kit README):
  (a) all published kit files sha256-match their MANIFEST,
  (b) the published verifier reruns ALL PASS with byte-identical
      output json (md5 d9e4b6a7b6ca7373f02228c221dc5b53).

Usage:
  python3 xcheck_t31.py <t31_kit_dir> <t2829_xcheck_script> [out.json]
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
    t31dir = sys.argv[1].rstrip("/")
    eng = load("x2829engine", sys.argv[2])
    t31 = load("kit31", t31dir + "/scripts/verify_t31exact.py")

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

    K, A0, NEXP, NROW = 31, 105, 74, 31

    # ---------------- Layer B: pins anchor (consumed double anchor)
    extra_val = d(28, 36, 2)
    require(len(ORIG_PINS) == 94, "consumed ORIG_PINS count %d" % len(ORIG_PINS))
    require(len(t31.PEEK_PINS) == 95,
            "t31 PEEK_PINS count %d" % len(t31.PEEK_PINS))
    orig_keys = {(k, a, v) for (k, a, v, _) in ORIG_PINS}
    kmap = {(k, a, v): val for (k, a, v, val) in t31.PEEK_PINS}
    for (k, a, v, val) in ORIG_PINS:
        require(kmap.get((k, a, v)) == val,
                "t31 kit pin vs original k=%d a=%d v=%d" % (k, a, v))
    extras = [(k, a, v, val) for (k, a, v, val) in t31.PEEK_PINS
              if (k, a, v) not in orig_keys]
    require(len(extras) == 1 and extras[0][:3] == (28, 36, 2)
            and extras[0][3] == extra_val,
            "t31 kit extra pin %s" % (extras,))
    # ALL 95 kit pins re-pinned against the independent engine
    for (k, a, v, val) in t31.PEEK_PINS:
        require(d(k, a, v) == val,
                "t31 kit pin vs engine k=%d a=%d v=%d" % (k, a, v))
    # EXTERNAL depth-3 pin d_31(32,3): not covered by any peek; the
    # published literal (0200z depth-3 wave census, commit 9a006ad3)
    # two-path verified: engine NumL sums vs W*Q polynomial evaluation.
    require((31, 32, 3) not in kmap, "d31(32,3) unexpectedly pinned")
    pin31_32_3 = -7097906435645478145134348130006027499102609080320000000
    path1 = d(31, 32, 3)
    path2 = 0
    for j in range(1, 32):
        W = my_W_poly(32, j)
        q, r = my_Q(32, j)
        require(all(x == 0 for x in r), "pinpath T-FACTOR t=%d" % j)
        path2 += (-1) ** (31 - j) * comb(31, j) * polyval_rat(polymul(W, q), 3)
    require(path1 == path2, "depth-3 pin two-path mismatch")
    require(path1 == pin31_32_3, "depth-3 pin literal mismatch")

    # ---------------- Layer A: engine grids vs kit module
    for a in range(2, 60):
        for t in range(0, min(a + 3, 40)):
            for v in range(0, 6):
                require(NumL(a, t, v) == t31.NumL_a(a, t, v),
                        "NumL mismatch a=%d t=%d v=%d" % (a, t, v))
    for a in range(60, 140, 7):
        for t in (0, 15, 29, 30, 31, a - 1, a, a + 1):
            for v in (0, 1, 2, 5, 40):
                require(NumL(a, t, v) == t31.NumL_a(a, t, v),
                        "NumL mismatch a=%d t=%d v=%d" % (a, t, v))
    for a in range(32, 106):
        require(band(31, a) == t31.band(31, a), "band31(%d)" % a)
        for v in range(0, min(a + 2, 40)):
            require(d(31, a, v) == t31.d31(a, v),
                    "d31 mismatch a=%d v=%d" % (a, v))
    for a in (105, 110, 150, 200, 500):
        for v in range(0, 30):
            require(d(31, a, v) == t31.d31(a, v),
                    "d31 tall a=%d v=%d" % (a, v))

    # ---- Q31 division, degree, lead, residue vs kit
    for a in list(range(31, 52)) + [60, 90, 104, 105]:
        mq, mr = my_Q(a, 31)
        kq, kr = t31.Q_of(a, 31)
        require([Fraction(x) for x in kq] == mq, "Q31 coeff a=%d" % a)
        require([Fraction(x) for x in kr] == mr, "R31 resid a=%d" % a)
        require(all(x == 0 for x in mr), "Q31 inexact a=%d" % a)
        require(len(mq) == 31, "Q31 deg a=%d" % a)
        require(mq[30] == 3 * 31 ** 31 * (a - 5), "Q31 lead a=%d" % a)

    # ---- Q31 coefficient family in a (independent Newton machinery)
    agrid = list(range(31, 63))
    Qgrid = {a: my_Q(a, 31)[0] for a in agrid}
    fams = [interp_newton(agrid, [Qgrid[a][j] for a in agrid])
            for j in range(31)]
    for at in (63, 64, 65, 70, 105, 130):
        q, _ = my_Q(at, 31)
        for j in range(31):
            require(newton_evalF(fams[j], agrid, at) == q[j],
                    "Q31 family a=%d j=%d" % (at, j))
    mm = 0
    for a in range(2, 31):
        qfam = [newton_evalF(fams[j], agrid, a) for j in range(31)]
        nm = [Fraction(x) for x in eng.my_Numl_poly(a, 31)]
        l = max(len(qfam), len(nm))
        qfam = qfam + [Fraction(0)] * (l - len(qfam))
        nm = nm + [Fraction(0)] * (l - len(nm))
        if qfam != nm:
            mm += 1
    require(mm == 29, "Q31 family mismatch count %d != 29" % mm)

    # ---- s-substitution objects: my rational-value path vs kit symbolic
    for a in (32, 45, 70, 104):
        require(s_cv(a, 31, 31, 31, 30) == t31.P31_s_coeffs(a, 31, 31),
                "C31 object a=%d" % a)
        require(s_cv(a, 31, 30, 30, 30) == t31.P31_s_coeffs(a, 30, 30),
                "R31 object a=%d" % a)
        require(s_cv(a, 30, 30, 30, 30, extra_s1=True)
                == t31.R30p_s_coeffs(a), "S30p object a=%d" % a)

    # ---- C31_i family (deg_a <= 31) + base-33 certificates (G3 mirror)
    agridC = list(range(32, 64))
    Cv = {a: s_cv(a, 31, 31, 31, 30) for a in agridC}
    famC = [interp_newton(agridC, [Cv[a][i] for a in agridC])
            for i in range(31)]
    for at in (64, 65, 66, 70, 105, 130):
        direct = s_cv(at, 31, 31, 31, 30)
        for i in range(31):
            require(newton_evalF(famC[i], agridC, at) == direct[i],
                    "C31_i family a=%d i=%d" % (at, i))
    for i in range(31):
        vals = [newton_evalF(famC[i], agridC, a) for a in range(33, 65)]
        nc = fwd_newton(vals)
        require(nc[0] > 0, "C31_%d const nonpos at base 33" % i)
        require(all(c >= 0 for c in nc),
                "C31_%d Newton negative at base 33" % i)
        tc = newton_taylor(nc)
        require(all(c >= 0 for c in tc),
                "C31_%d Taylor negative at base 33" % i)
    # exception (32,31): P_31(32, 30+w) all-positive (Newton AND Taylor)
    base_coeffs = Cv[32]
    vals = [polyval_rat(base_coeffs, 30 + w) for w in range(31)]
    nc = fwd_newton(vals)
    require(nc[0] > 0, "exc(32,31) const nonpos")
    require(all(c > 0 for c in nc), "exc(32,31) Newton not all-positive")
    tc = newton_taylor(nc)
    require(all(c > 0 for c in tc), "exc(32,31) Taylor not all-positive")

    # ---- NumL(31) sign census (TT-POS-T31, G3 mirror)
    for a in range(32, 67):
        for v in range(0, 100):
            val = NumL(a, 31, v)
            if v <= band(31, a):
                require(val == 0, "NumL31 census band a=%d v=%d" % (a, v))
            else:
                require(val > 0, "NumL31 census nonpos a=%d v=%d" % (a, v))

    # ---- bivariate s-decomposition identity (sample of the 32x31 grid)
    for a in (105, 110, 120, 136):
        Rv = s_cv(a, 31, 30, 30, 30)
        Sp = s_cv(a, 30, 30, 30, 30, extra_s1=True)
        q31v, _ = my_Q(a, 31)
        q30v, _ = my_Q(a, 30)
        for s in range(0, 31):
            v = Fraction(a - 30 + s, 30)
            G = (31 ** (a - 31) * polyval_rat(q31v, v)
                 - 31 * 30 ** (a - 31) * (s + 1) * polyval_rat(q30v, v))
            rhs = Fraction(31 ** (a - 31) * polyval_rat(Rv, s)
                           - 31 * 30 ** (a - 31) * polyval_rat(Sp, s),
                           30 ** 30)
            require(G == rhs, "s-decomp identity a=%d s=%d" % (a, s))

    # ---- E_N minimality scan replication + certificates vs published
    scan_a = range(103, 135)
    nrange = range(55, 75)
    a_all = list(range(103, A0 + NROW + 2))
    Ptab = {}
    Stab = {}
    for a in a_all:
        Ptab[a] = s_cv(a, 31, 30, 30, 30)
        Stab[a] = s_cv(a, 30, 30, 30, 30, extra_s1=True)
    scan = {}
    for Nsc in nrange:
        ok = True
        bad = {}
        for i in range(NROW):
            ev = [31 ** Nsc * Ptab[a][i] - 31 * 30 ** Nsc * Stab[a][i]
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
    require(scan[73][1] == {30: 3}, "E_N=73 failure != {30: 3}")
    require(scan[72][1] == {29: 4, 30: 3}, "E_N=72 failure table")
    require(scan[71][1] == {28: 5, 29: 4, 30: 3}, "E_N=71 failure table")
    require(set(scan[55][1].keys()) == set(range(17, 31)),
            "E_N=55 bad rows != 17..30")
    require(sum(scan[55][1].values()) == 133, "E_N=55 total negatives")
    with open(t31dir + "/output/t31_verification.json") as f:
        pub = json.load(f)["en_scan_base103"]
    require(set(pub.keys()) == set(str(x) for x in nrange),
            "published E_N scan key set")
    for Nsc in nrange:
        pbad = {int(i): c for i, c in pub[str(Nsc)]["bad_rows"].items()}
        require(pub[str(Nsc)]["all_rows_pass"] == scan[Nsc][0],
                "E_N=%d pass flag vs published" % Nsc)
        require(pbad == scan[Nsc][1],
                "E_N=%d failure table vs published: %s vs %s"
                % (Nsc, pbad, scan[Nsc][1]))
    # S30 and E105 certificates at the base (Newton AND Taylor)
    for i in range(NROW):
        sv = [Stab[a][i] for a in range(A0, A0 + NROW)]
        ncS = fwd_newton(sv)
        require(ncS[0] > 0, "S30_%d const nonpos at %d" % (i, A0))
        require(all(c >= 0 for c in ncS),
                "S30_%d Newton negative at %d" % (i, A0))
        tcS = newton_taylor(ncS)
        require(all(c >= 0 for c in tcS),
                "S30_%d Taylor negative at %d" % (i, A0))
        ev = [31 ** NEXP * Ptab[a][i] - 31 * 30 ** NEXP * Stab[a][i]
              for a in range(A0, A0 + NROW + 1)]
        ncE = fwd_newton(ev)
        require(ncE[0] > 0, "E105_%d const nonpos at %d" % (i, A0))
        require(all(c >= 0 for c in ncE),
                "E105_%d Newton negative at %d" % (i, A0))
        tcE = newton_taylor(ncE)
        require(all(c >= 0 for c in tcE),
                "E105_%d Taylor negative at %d" % (i, A0))
    # exponential bound (published form), equality at the base
    for a in range(A0, A0 + 40):
        require(30 ** (a - 31) * 31 ** NEXP <= 30 ** NEXP * 31 ** (a - 31),
                "exp bound a=%d" % a)
    require(30 ** (A0 - 31) * 31 ** NEXP == 30 ** NEXP * 31 ** (A0 - 31),
            "exp bound equality at %d" % A0)
    # c_i >= 31^(a-105) E105_i direct spot checks
    for a in (105, 110, 125):
        for i in (0, 15, 30):
            ci = (31 ** (a - 31) * Ptab[a][i]
                  - 31 * 30 ** (a - 31) * Stab[a][i])
            ei = (31 ** NEXP * Ptab[a][i]
                  - 31 * 30 ** NEXP * Stab[a][i])
            require(ci >= 31 ** (a - A0) * ei,
                    "chain spot a=%d i=%d" % (a, i))
            require(ei > 0, "E105 spot nonpos a=%d i=%d" % (a, i))

    # ---- PAIR / main chain / bracket identity on the usage grid
    for a in range(A0, A0 + 8):
        s_off = band(30, a) + 1
        for v in range(s_off, s_off + 15):
            s = 30 * v - a + 30
            require(s >= 0, "s negative a=%d v=%d" % (a, v))
            for m in (0, 1, (a - 32) // 2, a - 32):
                require(30 * (31 * v - m) - 31 * (30 * v - m) == m,
                        "PAIR factor a=%d v=%d m=%d" % (a, v, m))
                require(31 * v - m > 0 and 30 * v - m > 0,
                        "PAIR positivity a=%d v=%d m=%d" % (a, v, m))
            W30 = Wval(a, 30, v)
            W31 = Wval(a, 31, v)
            require(W31 * 30 ** (a - 31) * (30 * v - a + 31)
                    >= 31 ** (a - 31) * W30,
                    "PAIR product inequality a=%d v=%d" % (a, v))
            q31v, _ = my_Q(a, 31)
            q30v, _ = my_Q(a, 30)
            G = (31 ** (a - 31) * polyval_rat(q31v, v)
                 - 31 * 30 ** (a - 31) * (s + 1) * polyval_rat(q30v, v))
            require(G > 0, "G31 nonpos a=%d v=%d" % (a, v))
            Mv = Mpart(31, a, v)
            require(Fraction(Mv) >= Fraction(W30 * G,
                                            31 ** (a - 31) * (s + 1)),
                    "main chain bound a=%d v=%d" % (a, v))
            B1 = sum((31 - j - 1) * comb(31, 31 - j) * d(j, a, v)
                     for j in range(1, 30))
            require(d(31, a, v) == Mv + B1,
                    "bracket identity a=%d v=%d" % (a, v))
            require(B1 >= 0, "bracket negative a=%d v=%d" % (a, v))
            require(d(31, a, v) > 0, "d31 nonpos a=%d v=%d" % (a, v))
    # B31 closed formula vs kit bcoeff (both k=31 and the B30 list)
    for j in range(1, 30):
        require((31 - j - 1) * comb(31, 31 - j) == t31.bcoeff(31, j),
                "kit bcoeff B31 j=%d" % j)
    B30_pub = [435, 8120, 82215, 570024, 2968875, 12214800, 40970475,
               114457200, 270405135, 546273000, 951425475, 1437118200,
               1890494775, 2171645280, 2181340125, 1916157600,
               1470384825, 983291400, 570855285, 286143000, 122911425,
               44787600, 13656825, 3420144, 685125, 105560, 11745, 840]
    require([t31.bcoeff(30, j) for j in range(28, 0, -1)] == B30_pub,
            "kit bcoeff B30 list reproduction")
    for j, val in ((29, 465), (28, 8990), (27, 94395), (26, 679644),
                   (25, 3681405), (2, 13020), (1, 899)):
        require((31 - j - 1) * comb(31, 31 - j) == val, "B31 literal j=%d" % j)
    # d29 re-tie (use needs a >= 36)
    for a in range(36, 47):
        for v in range(0, 60):
            dv = d(29, a, v)
            if v <= band(29, a):
                require(dv == 0, "d29 band a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "d29 nonpos a=%d v=%d" % (a, v))
    # M31 >= 0 with equality exactly on the band (chain range)
    for a in range(A0, A0 + 6):
        for v in range(0, 120):
            m = Mpart(31, a, v)
            if v <= band(31, a):
                require(m == 0, "M31 band a=%d v=%d" % (a, v))
            else:
                require(m >= 0, "M31 negative in chain range a=%d v=%d"
                        % (a, v))

    # ---------------- Layer C: theorem literals
    t31_exc = [
        (32, 1, -326560315753767135523901850027483872624640000000),
        (32, 2, -72209686643106734076273815431683423992304107520000000),
        (33, 1, -46349430017071113438599768701990449960714240000000),
        (33, 2, -17078329207855172666905306377541862875939649617920000000),
        (34, 1, -4712165646892042356042164103692346114598502400000000),
        (34, 2, -2391044982437132257234360919838120111771328551321600000000),
        (35, 1, -356693749580533892391378886818049863348702412800000000),
        (35, 2, -51400594696500451724454968274583371514301901491404800000000),
        (36, 1, -19806933253754176077132701156622795757096167014400000000),
        (37, 1, -697379895535195313625807292450549246476479889408000000000),
    ]
    for (a, v, val) in t31_exc:
        require(d(31, a, v) == val, "T31 exc literal a=%d v=%d" % (a, v))
        require(kmap.get((31, a, v)) == val,
                "T31 exc vs kit pin a=%d v=%d" % (a, v))
    require(d(31, 32, 3) == pin31_32_3, "T31 depth-3 exc literal a=32 v=3")
    require(d(31, 38, 1)
            == 334583547264402693468001778754436236106266574848000000000,
            "T31 a=38 v=1 clean pin")
    for a, w in ((32, 4), (33, 3), (34, 3), (35, 3), (36, 2), (37, 2)):
        for v in range(w, w + 25):
            require(d(31, a, v) > 0, "T31 exc positivity a=%d v=%d" % (a, v))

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
    require(a0_first(32) == 110, "a0(32)=%d want 110 (watch item)"
            % a0_first(32))
    require(a0_first(33) == 114, "a0(33)=%d want 114 (watch item)"
            % a0_first(33))
    require(NEXP == a0_first(31) - 31, "NEXP != a0(31)-31")

    # w/depth2/depth3 staircase (independent scan vs published claims)
    def exc_rows(k):
        rows = []
        for a in range(k + 1, k + 13):
            neg = [v for v in range(1, 11) if d(k, a, v) < 0]
            if neg:
                rows.append((a, neg))
        return rows
    for k in range(5, 32):
        rows = exc_rows(k)
        w = len(rows)
        d2 = sum(1 for a, n in rows if len(n) >= 2)
        d3 = sum(1 for a, n in rows if len(n) >= 3)
        if 27 <= k <= 31:
            require(w == 6, "w(%d)=%d want 6 (FIFTH consecutive era)"
                    % (k, w))
        if 11 <= k <= 31:
            require(d2 == (7 * k - 25) // 47,
                    "depth2(%d)=%d want wave law %d"
                    % (k, d2, (7 * k - 25) // 47))
        elif 5 <= k <= 10:
            require(d2 == 1, "depth2(%d)=%d want 1 (law failure range)"
                    % (k, d2))
        if k <= 30:
            require(d3 == 0, "depth3(%d)=%d want 0" % (k, d3))
    rows31 = exc_rows(31)
    require(rows31 == [(32, [1, 2, 3]), (33, [1, 2]), (34, [1, 2]),
                       (35, [1, 2]), (36, [1]), (37, [1])],
            "T31 exception rows exact profile")
    require(len(rows31) == 6 and sum(1 for a, n in rows31 if len(n) >= 2) == 4
            and sum(1 for a, n in rows31 if len(n) >= 3) == 1,
            "T31 w=6 depth2=4 depth3=1")
    # T32 outlook confirmation (0215z forecast, finite observation here)
    rows32 = exc_rows(32)
    require(rows32 == [(33, [1, 2, 3]), (34, [1, 2]), (35, [1, 2]),
                       (36, [1, 2]), (37, [1]), (38, [1]), (39, [1])],
            "T32 outlook shape w=7")
    require(len(rows32) == 7, "T32 outlook w(32)=7")
    require(d(32, 33, 3) < 0, "T32 outlook d(32,33,3) not negative")
    require(d(32, 40, 1) > 0 and d(32, 41, 1) > 0,
            "T32 outlook clean at k+8")

    # band structure / band-2 slices / regime-(ii) / shift_off
    for a in range(32, 141):
        require(band(31, a) == (a - 32) // 31, "T31 band a=%d" % a)
    require({a for a in range(32, 105) if band(31, a) == 2}
            == set(range(94, 105)),
            "T31 band-2 slices != a=94..104 (ELEVEN)")
    require(band(32, 97) == 2, "T32 erratum band(32,97) != 2")
    require({a for a in range(33, 110) if band(32, a) == 2}
            == set(range(97, 110)),
            "T32 erratum band-2 slices != a=97..109 (THIRTEEN)")
    first = None
    for a in range(32, 90):
        if band(30, a) > band(31, a):
            first = a
            break
    require(first == 61, "T31 regime ii first nonempty != 61")
    for a in range(32, 61):
        require(band(30, a) <= band(31, a), "T31 regime ii a=%d" % a)
    # kit shift_off vs independently derived first-clean offset
    for a in range(32, 105):
        lastneg = 0
        for v in range(1, 11):
            if d(31, a, v) < 0:
                lastneg = v
        off_mine = max(band(31, a) + 1, lastneg + 1)
        require(t31.shift_off(a) == off_mine,
                "shift_off a=%d kit=%d mine=%d"
                % (a, t31.shift_off(a), off_mine))

    # ---------------- Layer D: finite core re-verification
    for a in range(32, 105):
        for v in range(0, 151):
            dv = d(31, a, v)
            if v <= band(31, a):
                require(dv == 0, "T31 census band a=%d v=%d" % (a, v))
            elif a == 32 and v in (1, 2, 3):
                require(dv < 0, "T31 census exc a=%d v=%d" % (a, v))
            elif a in (33, 34, 35) and v in (1, 2):
                require(dv < 0, "T31 census exc a=%d v=%d" % (a, v))
            elif a in (36, 37) and v == 1:
                require(dv < 0, "T31 census exc a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T31 census outside a=%d v=%d" % (a, v))
    for a in range(32, 105):
        for v in range(0, a + 2):
            dv = d(31, a, v)
            if v <= band(31, a):
                require(dv == 0, "T31 ident band a=%d v=%d" % (a, v))
            elif a == 32 and v in (1, 2, 3):
                require(dv < 0, "T31 ident exc a=%d v=%d" % (a, v))
            elif a in (33, 34, 35) and v in (1, 2):
                require(dv < 0, "T31 ident exc a=%d v=%d" % (a, v))
            elif a in (36, 37) and v == 1:
                require(dv < 0, "T31 ident exc a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T31 ident outside a=%d v=%d" % (a, v))
        # shift certificate (Newton AND Taylor, a+1 values complete)
        off = t31.shift_off(a)
        vals = [d(31, a, off + w) for w in range(a + 1)]
        nc = fwd_newton(vals)
        require(nc[0] > 0, "T31 shift const a=%d" % a)
        require(all(c >= 0 for c in nc), "T31 shift Newton a=%d" % a)
        tc = newton_taylor(nc)
        require(all(c >= 0 for c in tc), "T31 shift Taylor a=%d" % a)
    # tall / sparse rows
    for a in (120, 200, 500):
        for v in range(0, 60):
            dv = d(31, a, v)
            if v <= band(31, a):
                require(dv == 0, "T31 sparse band a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T31 sparse outside a=%d v=%d" % (a, v))
    for a in (105, 109, 155):
        for v in range(0, 151):
            dv = d(31, a, v)
            if v <= band(31, a):
                require(dv == 0, "T31 sparse2 band a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T31 sparse2 outside a=%d v=%d" % (a, v))
    for a in (110, 150):
        for v in range(0, 61):
            dv = d(31, a, v)
            if v <= band(31, a):
                require(dv == 0, "T31 tall band a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T31 tall outside a=%d v=%d" % (a, v))

    # M31 first-negative drift list (73 rows, a=32..104)
    exp31 = {}
    for a in range(32, 51):
        exp31[a] = 1
    for a in range(51, 63):
        exp31[a] = 2
    for a in range(63, 71):
        exp31[a] = 3
    for a in range(71, 76):
        exp31[a] = 4
    for a in range(76, 80):
        exp31[a] = 5
    for a in range(80, 83):
        exp31[a] = 6
    for a in range(83, 86):
        exp31[a] = 7
    for a in range(86, 88):
        exp31[a] = 8
    for a, val in zip(range(88, 105), (9, 10, 11, 11, 12, 14, 15, 17,
                                       19, 22, 25, 30, 37, 48, 66,
                                       105, 254)):
        exp31[a] = val
    require(len(exp31) == 73, "M31 drift rows %d" % len(exp31))
    for a, want in exp31.items():
        firstv = None
        for v in range(0, want + 2):
            if Mpart(31, a, v) < 0:
                firstv = v
                break
        require(firstv == want, "M31 drift a=%d got %s want %d"
                % (a, firstv, want))
    # [200,700] window: fully dirty a=32..103, a=104 partial 447/501
    for a in range(32, 104):
        dirty = sum(1 for v in range(200, 701) if Mpart(31, a, v) < 0)
        require(dirty == 501, "M31 window a=%d dirty %d/501" % (a, dirty))
    dirty = sum(1 for v in range(200, 701) if Mpart(31, 104, v) < 0)
    require(dirty == 447, "M31 window a=104 dirty %d/501 (want 447)" % dirty)
    require(Mpart(31, 104, 254) < 0, "M31 window a=104 opens at v=254")
    require(all(Mpart(31, 104, v) >= 0 for v in range(200, 254)),
            "M31 window a=104 negative before 254")
    # cleanliness at/above the base (M zero exactly on the band)
    for a in (105, 110, 150):
        for v in range(0, 151):
            mv = Mpart(31, a, v)
            if v <= band(31, a):
                require(mv == 0, "M31 band a=%d v=%d" % (a, v))
            else:
                require(mv > 0, "M31 clean a=%d v=%d" % (a, v))

    # DK-ZEROS k in {1..31} + exact converse k in {14..31} (G7 mirror)
    for k in range(1, 32):
        for a in range(k + 1, 46):
            for v in range(0, band(k, a) + 1):
                require(d(k, a, v) == 0,
                        "DK-ZEROS k=%d a=%d v=%d" % (k, a, v))
    for k in range(14, 32):
        skips_mine = {a for a in range(k + 1, k + 13)
                      if any(d(k, a, v) < 0 for v in range(1, 11))}
        require(skips_mine == set(t31.CONVERSE_SKIPS[k]),
                "converse skips k=%d mine=%s kit=%s"
                % (k, sorted(skips_mine), sorted(t31.CONVERSE_SKIPS[k])))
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
        "xcheck_kit": "caps-m4row-t31exact-xcheck-20270102",
        "published_kit":
            "caps-m4row-t31exact-20270102 (K8486, commit aa5206ca)",
        "engine_consumed_from":
            "caps-m4row-t2829exact-xcheck-20270102 (commit 43d3a117)",
        "layers": {
            "A_engine_objects": "independent engine (consumed) + "
                                "rational value interpolation vs kit "
                                "symbolic path; C31 family + base-33 "
                                "certs; E_N scan vs published json",
            "B_original_pins": 95,
            "C_theorem_literals": "exceptions + depth-3 pin, clean pin, "
                                   "a0 bases (incl. a0(32)=110 / "
                                   "a0(33)=114 watch items), B31/B30, "
                                   "w/depth2/depth3 staircase, bands, "
                                   "regime-ii, shift_off, T32 outlook "
                                   "(erratum THIRTEEN + w(32)=7 shape)",
            "D_finite_core": "census [32,105) x [0,150], 73 per-a "
                             "identities + 73 shift certs, drift 73 "
                             "rows, window, cleanliness, DK-ZEROS + "
                             "converse",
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
