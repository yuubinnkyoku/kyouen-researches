"""xcheck_t33_lt.py - third-party cross-check for K8488 (T33-EXACT), the
caps m4 row kit:

  research/experiments/caps-m4row-t33exact-20270102/ (K8488, commit
  857ec134, published 2027-01-02T02:53Z by the 0245z fast lane)

Third-party xcheck from the PUBLISHED claims only, following the
published T28/T29/T30/T31/T32 xcheck kits (commits 43d3a117, 72d95669,
1ed5211c, e9bfe05a, 2542888f).  The independent engine (NumL/d/band/
M/W, rational value interpolation for the s-substitution objects,
divided-difference Newton machinery) is CONSUMED from the published
T28/T29 xcheck kit script; this script adds the k = 33 layer on top:

  A. engine grids vs the kit module, T-FACTOR Q33 (deg 32, lead
     3*33^33*(a-5)), the Q33 coefficient family (34-point Newton form,
     31/31 below-band mismatch), s-substitution objects C33/R33/S32p
     via rational value interpolation vs the kit's symbolic path,
     the C33_i family + base-35 certificates, the (34,33) s_min=32
     exception object, the NumL(33) sign census, the bivariate
     s-decomposition identity, the E_N minimality scan vs the
     PUBLISHED output-json failure table (N = 81 = a0(33)-33 first
     all-nonneg pass), S32/E114 certificates (Newton AND Taylor), the
     exponential bound, c_i chain spots, PAIR/main-chain/bracket
     identities, B33 two paths + closed formula, B32 explicit list
     reproduction (first published here), d31 re-tie.
  B. the kit's PEEK_PINS (111) vs the 94 original peek pins (consumed
     double anchor) plus (28,36,2) plus the 16 k=33 census peek pins,
     ALL 111 pins re-pinned against the engine, and the NEW depth-3
     pin d_33(34,3) (the THIRD EVER depth-3 value, first published in
     this kit) two-path verified.
  C. theorem literals: the seven exception rows a=34..40 (12 literals
     + the depth-3 pin; the SECOND seven-row band w(33)=7 repeating
     the k=31/32 interior shape a THIRD time), clean a=41 pin,
     positivity windows, a0(5..30) + a0(31)=105 + a0(32)=110 +
     a0(33)=114 + watch a0(34)=119 / a0(35)=123 / a0(36)=128, B33
     spot literals, B32 vs the closed formula, w/depth2/depth3
     staircase (w=7 second ever, depth2 wave law floor((7k-25)/47)
     for k=11..33 with the k=5..10 failure range, depth3=1 for k in
     {31,32,33}), band structure, FOURTEEN band-2 slices a=100..113,
     regime-ii at 65, shift_off, and the T34 outlook (w(34)=7 same
     shape, a0(34)=119, NEXP 85, SIXTEEN band-2 slices a=103..118,
     regime-ii at 67).
  D. finite core: census [34,114) x [0,150], 80 per-a complete
     identities + 80 shift certificates (Newton AND Taylor), M33
     first-negative drift (80 rows, a=113 opening at v=326 the
     FALL-BACK-INSIDE top slice after k=32's one-off clean top),
     [200,700] window (79 fully-dirty rows a=34..112 + a=113 PARTIAL
     375/501 with the opening inside), tall/sparse rows, base
     cleanliness, DK-ZEROS k in {1..33}, exact converse k in {14..33}
     with the kit's skip table independently re-derived.

Prerequisites (verified in-session, recorded in the kit README):
  (a) all published kit files sha256-match their MANIFEST,
  (b) the published verifier reruns ALL PASS with byte-identical
      output json (md5 58b5f23bae9119ae1f898d5d03aa77d3).

Usage:
  python3 xcheck_t33_lt.py <t33_kit_dir> <t2829_xcheck_script> [out.json]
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
    t33dir = sys.argv[1].rstrip("/")
    eng = load("x2829engine", sys.argv[2])
    t33 = load("kit33", t33dir + "/scripts/verify_t33exact.py")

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

    K, A0, NEXP, NROW = 33, 114, 81, 33

    # ---------------- Layer B: pins anchor (consumed double anchor)
    extra_val = d(28, 36, 2)
    require(len(ORIG_PINS) == 94, "consumed ORIG_PINS count %d" % len(ORIG_PINS))
    require(len(t33.PEEK_PINS) == 111,
            "t33 PEEK_PINS count %d" % len(t33.PEEK_PINS))
    orig_keys = {(k, a, v) for (k, a, v, _) in ORIG_PINS}
    kmap = {(k, a, v): val for (k, a, v, val) in t33.PEEK_PINS}
    for (k, a, v, val) in ORIG_PINS:
        require(kmap.get((k, a, v)) == val,
                "t33 kit pin vs original k=%d a=%d v=%d" % (k, a, v))
    extras = [(k, a, v, val) for (k, a, v, val) in t33.PEEK_PINS
              if (k, a, v) not in orig_keys]
    require(len(extras) == 17, "t33 kit extra pins %d != 17" % len(extras))
    ex28 = [e for e in extras if e[0] == 28]
    ex33 = [e for e in extras if e[0] == 33]
    require(len(ex28) == 1 and ex28[0][:3] == (28, 36, 2)
            and ex28[0][3] == extra_val,
            "t33 kit extra pin (28,36,2) %s" % (ex28,))
    require(len(ex33) == 16, "t33 kit k=33 pins %d != 16" % len(ex33))
    require({(a, v) for (_, a, v, _) in ex33}
            == {(a, v) for a in range(34, 42) for v in (1, 2)},
            "t33 kit k=33 pin grid != a=34..41 x v={1,2}")
    # ALL 111 kit pins re-pinned against the independent engine
    for (k, a, v, val) in t33.PEEK_PINS:
        require(d(k, a, v) == val,
                "t33 kit pin vs engine k=%d a=%d v=%d" % (k, a, v))
    # NEW depth-3 pin d_33(34,3): not covered by any peek (v in {1,2}
    # only); the THIRD EVER depth-3 value of the t=0 column, first
    # published in this kit.  Two-path verified: engine NumL sums vs
    # independent W*Q polynomial evaluation.
    require((33, 34, 3) not in kmap, "d33(34,3) unexpectedly pinned")
    pin33_34_3 = -655760850402115976331106139849389352567709121527152640000000
    path1 = d(33, 34, 3)
    path2 = 0
    for j in range(1, 34):
        W = my_W_poly(34, j)
        q, r = my_Q(34, j)
        require(all(x == 0 for x in r), "pinpath T-FACTOR t=%d" % j)
        path2 += (-1) ** (33 - j) * comb(33, j) * polyval_rat(polymul(W, q), 3)
    require(path1 == path2, "depth-3 pin two-path mismatch")
    require(path1 == pin33_34_3, "depth-3 pin literal mismatch")

    # ---------------- Layer A: engine grids vs kit module
    for a in range(2, 60):
        for t in range(0, min(a + 3, 40)):
            for v in range(0, 6):
                require(NumL(a, t, v) == t33.NumL_a(a, t, v),
                        "NumL mismatch a=%d t=%d v=%d" % (a, t, v))
    for a in range(60, 140, 7):
        for t in (0, 15, 30, 31, 32, 33, a - 1, a, a + 1):
            for v in (0, 1, 2, 5, 40):
                require(NumL(a, t, v) == t33.NumL_a(a, t, v),
                        "NumL mismatch a=%d t=%d v=%d" % (a, t, v))
    for a in range(34, 115):
        require(band(33, a) == t33.band(33, a), "band33(%d)" % a)
        for v in range(0, min(a + 2, 40)):
            require(d(33, a, v) == t33.d33(a, v),
                    "d33 mismatch a=%d v=%d" % (a, v))
    for a in (114, 120, 150, 200, 500):
        for v in range(0, 30):
            require(d(33, a, v) == t33.d33(a, v),
                    "d33 tall a=%d v=%d" % (a, v))

    # ---- Q33 division, degree, lead, residue vs kit
    for a in list(range(33, 54)) + [60, 90, 113, 114]:
        mq, mr = my_Q(a, 33)
        kq, kr = t33.Q_of(a, 33)
        require([Fraction(x) for x in kq] == mq, "Q33 coeff a=%d" % a)
        require([Fraction(x) for x in kr] == mr, "R33 resid a=%d" % a)
        require(all(x == 0 for x in mr), "Q33 inexact a=%d" % a)
        require(len(mq) == 33, "Q33 deg a=%d" % a)
        require(mq[32] == 3 * 33 ** 33 * (a - 5), "Q33 lead a=%d" % a)

    # ---- Q33 coefficient family in a (independent Newton machinery)
    agrid = list(range(34, 68))
    Qgrid = {a: my_Q(a, 33)[0] for a in agrid}
    fams = [interp_newton(agrid, [Qgrid[a][j] for a in agrid])
            for j in range(33)]
    for at in (68, 69, 70, 72, 114, 140):
        q, _ = my_Q(at, 33)
        for j in range(33):
            require(newton_evalF(fams[j], agrid, at) == q[j],
                    "Q33 family a=%d j=%d" % (at, j))
    mm = 0
    for a in range(2, 33):
        qfam = [newton_evalF(fams[j], agrid, a) for j in range(33)]
        nm = [Fraction(x) for x in eng.my_Numl_poly(a, 33)]
        l = max(len(qfam), len(nm))
        qfam = qfam + [Fraction(0)] * (l - len(qfam))
        nm = nm + [Fraction(0)] * (l - len(nm))
        if qfam != nm:
            mm += 1
    require(mm == 31, "Q33 family mismatch count %d != 31" % mm)

    # ---- s-substitution objects: my rational-value path vs kit symbolic
    for a in (34, 45, 70, 113):
        require(s_cv(a, 33, 33, 33, 32) == t33.P33_s_coeffs(a, 33, 33),
                "C33 object a=%d" % a)
        require(s_cv(a, 33, 32, 32, 32) == t33.P33_s_coeffs(a, 32, 32),
                "R33 object a=%d" % a)
        require(s_cv(a, 32, 32, 32, 32, extra_s1=True)
                == t33.R32p_s_coeffs(a), "S32p object a=%d" % a)

    # ---- C33_i family (deg_a <= 33) + base-35 certificates (G3 mirror)
    agridC = list(range(34, 68))
    Cv = {a: s_cv(a, 33, 33, 33, 32) for a in agridC}
    famC = [interp_newton(agridC, [Cv[a][i] for a in agridC])
            for i in range(33)]
    for at in (68, 69, 70, 72, 114, 140):
        direct = s_cv(at, 33, 33, 33, 32)
        for i in range(33):
            require(newton_evalF(famC[i], agridC, at) == direct[i],
                    "C33_i family a=%d i=%d" % (at, i))
    for i in range(33):
        vals = [newton_evalF(famC[i], agridC, a) for a in range(35, 69)]
        nc = fwd_newton(vals)
        require(nc[0] > 0, "C33_%d const nonpos at base 35" % i)
        require(all(c >= 0 for c in nc),
                "C33_%d Newton negative at base 35" % i)
        tc = newton_taylor(nc)
        require(all(c >= 0 for c in tc),
                "C33_%d Taylor negative at base 35" % i)
    # exception (34,33): P_33(34, 32+w) all-positive (Newton AND Taylor)
    base_coeffs = Cv[34]
    vals = [polyval_rat(base_coeffs, 32 + w) for w in range(33)]
    nc = fwd_newton(vals)
    require(nc[0] > 0, "exc(34,33) const nonpos")
    require(all(c > 0 for c in nc), "exc(34,33) Newton not all-positive")
    tc = newton_taylor(nc)
    require(all(c > 0 for c in tc), "exc(34,33) Taylor not all-positive")

    # ---- NumL(33) sign census (TT-POS-T33, G3 mirror)
    for a in range(34, 69):
        for v in range(0, 100):
            val = NumL(a, 33, v)
            if v <= band(33, a):
                require(val == 0, "NumL33 census band a=%d v=%d" % (a, v))
            else:
                require(val > 0, "NumL33 census nonpos a=%d v=%d" % (a, v))

    # ---- bivariate s-decomposition identity (sample of the 34x33 grid)
    for a in (114, 119, 130, 142):
        Rv = s_cv(a, 33, 32, 32, 32)
        Sp = s_cv(a, 32, 32, 32, 32, extra_s1=True)
        q33v, _ = my_Q(a, 33)
        q32v, _ = my_Q(a, 32)
        for s in range(0, 33):
            v = Fraction(a - 32 + s, 32)
            G = (33 ** (a - 33) * polyval_rat(q33v, v)
                 - 33 * 32 ** (a - 33) * (s + 1) * polyval_rat(q32v, v))
            rhs = Fraction(33 ** (a - 33) * polyval_rat(Rv, s)
                           - 33 * 32 ** (a - 33) * polyval_rat(Sp, s),
                           32 ** 32)
            require(G == rhs, "s-decomp identity a=%d s=%d" % (a, s))

    # ---- E_N minimality scan replication + certificates vs published
    scan_a = range(112, 146)
    nrange = range(55, 82)
    a_all = list(range(112, A0 + NROW + 1))
    Ptab = {}
    Stab = {}
    for a in a_all:
        Ptab[a] = s_cv(a, 33, 32, 32, 32)
        Stab[a] = s_cv(a, 32, 32, 32, 32, extra_s1=True)
    scan = {}
    for Nsc in nrange:
        ok = True
        bad = {}
        for i in range(NROW):
            ev = [33 ** Nsc * Ptab[a][i] - 33 * 32 ** Nsc * Stab[a][i]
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
    require(scan[80][1] == {32: 3}, "E_N=80 failure != {32: 3}")
    require(scan[79][1] == {31: 4, 32: 3}, "E_N=79 failure table")
    require(scan[78][1] == {30: 5, 31: 4, 32: 3}, "E_N=78 failure table")
    require(set(scan[55][1].keys()) == set(range(15, 33)),
            "E_N=55 bad rows != 15..32")
    require(sum(scan[55][1].values()) == 207, "E_N=55 total negatives")
    for i, c in scan[55][1].items():
        require(c == 35 - i, "E_N=55 staircase count(i)=35-i i=%d" % i)
    with open(t33dir + "/output/t33_verification.json") as f:
        pub = json.load(f)["en_scan_base112"]
    require(set(pub.keys()) == set(str(x) for x in nrange),
            "published E_N scan key set")
    for Nsc in nrange:
        pbad = {int(i): c for i, c in pub[str(Nsc)]["bad_rows"].items()}
        require(pub[str(Nsc)]["all_rows_pass"] == scan[Nsc][0],
                "E_N=%d pass flag vs published" % Nsc)
        require(pbad == scan[Nsc][1],
                "E_N=%d failure table vs published: %s vs %s"
                % (Nsc, pbad, scan[Nsc][1]))
    # S32 and E114 certificates at the base (Newton AND Taylor)
    for i in range(NROW):
        sv = [Stab[a][i] for a in range(A0, A0 + NROW)]
        ncS = fwd_newton(sv)
        require(ncS[0] > 0, "S32_%d const nonpos at %d" % (i, A0))
        require(all(c >= 0 for c in ncS),
                "S32_%d Newton negative at %d" % (i, A0))
        tcS = newton_taylor(ncS)
        require(all(c >= 0 for c in tcS),
                "S32_%d Taylor negative at %d" % (i, A0))
        ev = [33 ** NEXP * Ptab[a][i] - 33 * 32 ** NEXP * Stab[a][i]
              for a in range(A0, A0 + NROW + 1)]
        ncE = fwd_newton(ev)
        require(ncE[0] > 0, "E114_%d const nonpos at %d" % (i, A0))
        require(all(c >= 0 for c in ncE),
                "E114_%d Newton negative at %d" % (i, A0))
        tcE = newton_taylor(ncE)
        require(all(c >= 0 for c in tcE),
                "E114_%d Taylor negative at %d" % (i, A0))
    # exponential bound (published form), equality at the base
    for a in range(A0, A0 + 40):
        require(32 ** (a - 33) * 33 ** NEXP <= 32 ** NEXP * 33 ** (a - 33),
                "exp bound a=%d" % a)
    require(32 ** (A0 - 33) * 33 ** NEXP == 32 ** NEXP * 33 ** (A0 - 33),
            "exp bound equality at %d" % A0)
    # c_i >= 33^(a-114) E114_i direct spot checks
    for a in (114, 119, 134):
        for i in (0, 16, 32):
            ci = (33 ** (a - 33) * Ptab[a][i]
                  - 33 * 32 ** (a - 33) * Stab[a][i])
            ei = (33 ** NEXP * Ptab[a][i]
                  - 33 * 32 ** NEXP * Stab[a][i])
            require(ci >= 33 ** (a - A0) * ei,
                    "chain spot a=%d i=%d" % (a, i))
            require(ei > 0, "E114 spot nonpos a=%d i=%d" % (a, i))

    # ---- PAIR / main chain / bracket identity on the usage grid
    for a in range(A0, A0 + 8):
        s_off = band(32, a) + 1
        for v in range(s_off, s_off + 15):
            s = 32 * v - a + 32
            require(s >= 0, "s negative a=%d v=%d" % (a, v))
            for m in (0, 1, (a - 33) // 2, a - 33):
                require(32 * (33 * v - m) - 33 * (32 * v - m) == m,
                        "PAIR factor a=%d v=%d m=%d" % (a, v, m))
                require(33 * v - m > 0 and 32 * v - m > 0,
                        "PAIR positivity a=%d v=%d m=%d" % (a, v, m))
            W32 = Wval(a, 32, v)
            W33 = Wval(a, 33, v)
            require(W33 * 32 ** (a - 33) * (32 * v - a + 33)
                    >= 33 ** (a - 33) * W32,
                    "PAIR product inequality a=%d v=%d" % (a, v))
            q33v, _ = my_Q(a, 33)
            q32v, _ = my_Q(a, 32)
            G = (33 ** (a - 33) * polyval_rat(q33v, v)
                 - 33 * 32 ** (a - 33) * (s + 1) * polyval_rat(q32v, v))
            require(G > 0, "G33 nonpos a=%d v=%d" % (a, v))
            Mv = Mpart(33, a, v)
            require(Fraction(Mv) >= Fraction(W32 * G,
                                            33 ** (a - 33) * (s + 1)),
                    "main chain bound a=%d v=%d" % (a, v))
            B1 = sum((33 - j - 1) * comb(33, 33 - j) * d(j, a, v)
                     for j in range(1, 32))
            require(d(33, a, v) == Mv + B1,
                    "bracket identity a=%d v=%d" % (a, v))
            require(B1 >= 0, "bracket negative a=%d v=%d" % (a, v))
            require(d(33, a, v) > 0, "d33 nonpos a=%d v=%d" % (a, v))
    # B33 closed formula vs kit bcoeff
    for j in range(1, 32):
        require((33 - j - 1) * comb(33, 33 - j) == t33.bcoeff(33, j),
                "kit bcoeff B33 j=%d" % j)
    for j, val in ((31, 528), (30, 10912), (1, 1023)):
        require((33 - j - 1) * comb(33, 33 - j) == val, "B33 literal j=%d" % j)
    # B32 explicit list (published in this kit for the first time) vs
    # my own closed-form derivation, both against the kit literal list.
    import re as _re
    src = open(t33dir + "/scripts/verify_t33exact.py").read()
    m32 = _re.search(r"B32_pub = \[(.*?)\]", src, _re.S)
    require(m32 is not None, "B32_pub literal not found in kit source")
    kit_list = [int(x) for x in m32.group(1).replace("\n", "").split(",")]
    my_list = [(32 - j - 1) * comb(32, 32 - j) for j in range(30, 0, -1)]
    require(kit_list == my_list, "B32 published list vs closed formula")
    require([t33.bcoeff(32, j) for j in range(30, 0, -1)] == my_list,
            "kit bcoeff B32 list reproduction")
    for j, val in ((30, 496), (29, 9920), (2, 14384), (1, 960)):
        require((32 - j - 1) * comb(32, 32 - j) == val, "B32 literal j=%d" % j)
    # d31 re-tie (use needs a >= 38 per K8486's a=32..37 exception rows)
    for a in range(38, 48):
        for v in range(0, 60):
            dv = d(31, a, v)
            if v <= band(31, a):
                require(dv == 0, "d31 band a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "d31 nonpos a=%d v=%d" % (a, v))
    # M33 >= 0 with equality exactly on the band (chain range)
    for a in range(A0, A0 + 6):
        for v in range(0, 120):
            m = Mpart(33, a, v)
            if v <= band(33, a):
                require(m == 0, "M33 band a=%d v=%d" % (a, v))
            else:
                require(m >= 0, "M33 negative in chain range a=%d v=%d"
                        % (a, v))

    # ---------------- Layer C: theorem literals
    t33_exc = [
        (34, 1, -1788978335959246529113607692511465125749719040000000),
        (34, 2, -905988477289383086644359120785596563192266191011840000000),
        (35, 1, -290781095626420259853613406708287997673492971520000000),
        (35, 2, -251532826518858104870441080443614564182764540615720960000000),
        (36, 1, -34102505699682716919326305748349181149206355640320000000),
        (36, 2, -44059708691743906085464087089339014784612661850894499840000000),
        (37, 1, -3019225691894327374942121786638106540633262076723200000000),
        (37, 2, -3097764515453849225880448602129920303723848292615847936000000000),
        (38, 1, -202410407809991736557029220182841908993926277103616000000000),
        (39, 1, -9598338949657097608246694194673826072724724427993907200000000),
        (40, 1, -206381977591274126886210741485391611327186368660399718400000000),
    ]
    for (a, v, val) in t33_exc:
        require(d(33, a, v) == val, "T33 exc literal a=%d v=%d" % (a, v))
        require(kmap.get((33, a, v)) == val,
                "T33 exc vs kit pin a=%d v=%d" % (a, v))
    require(d(33, 34, 3) == pin33_34_3, "T33 depth-3 exc literal a=34 v=3")
    require(d(33, 41, 1)
            == 15328925421732234261646408411509388109323665515619129753600000000,
            "T33 a=41 v=1 clean pin")
    for a, w in ((34, 4), (35, 3), (36, 3), (37, 3), (38, 2), (39, 2),
                 (40, 2)):
        for v in range(w, w + 25):
            require(d(33, a, v) > 0, "T33 exc positivity a=%d v=%d" % (a, v))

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
    require(a0_first(33) == 114, "a0(33)=%d want 114" % a0_first(33))
    require(a0_first(34) == 119, "a0(34)=%d want 119 (watch item)"
            % a0_first(34))
    require(a0_first(35) == 123, "a0(35)=%d want 123 (watch item)"
            % a0_first(35))
    require(a0_first(36) == 128, "a0(36)=%d want 128 (watch item)"
            % a0_first(36))
    require(NEXP == a0_first(33) - 33, "NEXP != a0(33)-33")

    # w/depth2/depth3 staircase (independent scan vs published claims)
    def exc_rows(k):
        rows = []
        for a in range(k + 1, k + 13):
            neg = [v for v in range(1, 11) if d(k, a, v) < 0]
            if neg:
                rows.append((a, neg))
        return rows
    for k in range(5, 34):
        rows = exc_rows(k)
        w = len(rows)
        d2 = sum(1 for a, n in rows if len(n) >= 2)
        d3 = sum(1 for a, n in rows if len(n) >= 3)
        if 27 <= k <= 31:
            require(w == 6, "w(%d)=%d want 6 (five-row era tail)"
                    % (k, w))
        if k in (32, 33):
            require(w == 7, "w(%d)=%d want 7" % (k, w))
        if 11 <= k <= 33:
            require(d2 == (7 * k - 25) // 47,
                    "depth2(%d)=%d want wave law %d"
                    % (k, d2, (7 * k - 25) // 47))
        elif 5 <= k <= 10:
            require(d2 == 1, "depth2(%d)=%d want 1 (law failure range)"
                    % (k, d2))
        if k <= 30:
            require(d3 == 0, "depth3(%d)=%d want 0" % (k, d3))
        elif k in (31, 32, 33):
            require(d3 == 1, "depth3(%d)=%d want 1" % (k, d3))
    rows33 = exc_rows(33)
    require(rows33 == [(34, [1, 2, 3]), (35, [1, 2]), (36, [1, 2]),
                       (37, [1, 2]), (38, [1]), (39, [1]), (40, [1])],
            "T33 exception rows exact profile")
    require(len(rows33) == 7
            and sum(1 for a, n in rows33 if len(n) >= 2) == 4
            and sum(1 for a, n in rows33 if len(n) >= 3) == 1,
            "T33 w=7 depth2=4 depth3=1")
    # T34 outlook confirmation (published in the T33 kit README as a
    # finite outlook scan run by the publishing lane; re-observed here)
    rows34 = exc_rows(34)
    require(rows34 == [(35, [1, 2, 3]), (36, [1, 2]), (37, [1, 2]),
                       (38, [1, 2]), (39, [1]), (40, [1]), (41, [1])],
            "T34 outlook shape w=7 same interior")
    require(len(rows34) == 7, "T34 outlook w(34)=7")
    require(d(34, 35, 3) < 0, "T34 outlook d(34,35,3) not negative")
    require(d(34, 42, 1) > 0 and d(34, 43, 1) > 0,
            "T34 outlook clean at k+8")
    require(85 == a0_first(34) - 34, "T34 outlook NEXP 85 != a0(34)-34")

    # band structure / band-2 slices / regime-(ii) / shift_off
    for a in range(34, 143):
        require(band(33, a) == (a - 34) // 33, "T33 band a=%d" % a)
    require({a for a in range(34, 114) if band(33, a) == 2}
            == set(range(100, 114)),
            "T33 band-2 slices != a=100..113 (FOURTEEN)")
    first = None
    for a in range(34, 90):
        if band(32, a) > band(33, a):
            first = a
            break
    require(first == 65, "T33 regime ii first nonempty != 65")
    for a in range(34, 65):
        require(band(32, a) <= band(33, a), "T33 regime ii a=%d" % a)
    # T34 outlook band structure (published in the T33 kit README)
    for a in range(35, 144):
        require(band(34, a) == (a - 35) // 34, "T34 band a=%d" % a)
    require({a for a in range(35, 119) if band(34, a) == 2}
            == set(range(103, 119)),
            "T34 outlook band-2 slices != a=103..118 (SIXTEEN)")
    first34 = None
    for a in range(35, 95):
        if band(33, a) > band(34, a):
            first34 = a
            break
    require(first34 == 67, "T34 outlook regime ii first nonempty != 67")
    # kit shift_off vs independently derived first-clean offset
    for a in range(34, 114):
        lastneg = 0
        for v in range(1, 11):
            if d(33, a, v) < 0:
                lastneg = v
        off_mine = max(band(33, a) + 1, lastneg + 1)
        require(t33.shift_off(a) == off_mine,
                "shift_off a=%d kit=%d mine=%d"
                % (a, t33.shift_off(a), off_mine))

    # ---------------- Layer D: finite core re-verification
    for a in range(34, 114):
        for v in range(0, 151):
            dv = d(33, a, v)
            if v <= band(33, a):
                require(dv == 0, "T33 census band a=%d v=%d" % (a, v))
            elif a == 34 and v in (1, 2, 3):
                require(dv < 0, "T33 census exc a=%d v=%d" % (a, v))
            elif a in (35, 36, 37) and v in (1, 2):
                require(dv < 0, "T33 census exc a=%d v=%d" % (a, v))
            elif a in (38, 39, 40) and v == 1:
                require(dv < 0, "T33 census exc a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T33 census outside a=%d v=%d" % (a, v))
    for a in range(34, 114):
        for v in range(0, a + 2):
            dv = d(33, a, v)
            if v <= band(33, a):
                require(dv == 0, "T33 ident band a=%d v=%d" % (a, v))
            elif a == 34 and v in (1, 2, 3):
                require(dv < 0, "T33 ident exc a=%d v=%d" % (a, v))
            elif a in (35, 36, 37) and v in (1, 2):
                require(dv < 0, "T33 ident exc a=%d v=%d" % (a, v))
            elif a in (38, 39, 40) and v == 1:
                require(dv < 0, "T33 ident exc a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T33 ident outside a=%d v=%d" % (a, v))
        # shift certificate (Newton AND Taylor, a+1 values complete)
        off = t33.shift_off(a)
        vals = [d(33, a, off + w) for w in range(a + 1)]
        nc = fwd_newton(vals)
        require(nc[0] > 0, "T33 shift const a=%d" % a)
        require(all(c >= 0 for c in nc), "T33 shift Newton a=%d" % a)
        tc = newton_taylor(nc)
        require(all(c >= 0 for c in tc), "T33 shift Taylor a=%d" % a)
    # tall / sparse rows
    for a in (120, 200, 500):
        for v in range(0, 60):
            dv = d(33, a, v)
            if v <= band(33, a):
                require(dv == 0, "T33 sparse band a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T33 sparse outside a=%d v=%d" % (a, v))
    for a in (114, 118, 159):
        for v in range(0, 151):
            dv = d(33, a, v)
            if v <= band(33, a):
                require(dv == 0, "T33 sparse2 band a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T33 sparse2 outside a=%d v=%d" % (a, v))
    for a in (115, 150):
        for v in range(0, 61):
            dv = d(33, a, v)
            if v <= band(33, a):
                require(dv == 0, "T33 tall band a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T33 tall outside a=%d v=%d" % (a, v))

    # M33 first-negative drift list (80 rows, a=34..113)
    exp33 = {}
    for a in range(34, 55):
        exp33[a] = 1
    for a in range(55, 68):
        exp33[a] = 2
    for a in range(68, 77):
        exp33[a] = 3
    for a in range(77, 82):
        exp33[a] = 4
    for a in range(82, 87):
        exp33[a] = 5
    for a in range(87, 90):
        exp33[a] = 6
    for a in range(90, 93):
        exp33[a] = 7
    for a in range(93, 95):
        exp33[a] = 8
    for a, val in zip(range(95, 114), (9, 10, 10, 11, 12, 13, 14, 15,
                                       17, 19, 21, 25, 29, 34, 42,
                                       54, 76, 124, 326)):
        exp33[a] = val
    require(len(exp33) == 80, "M33 drift rows %d" % len(exp33))
    for a, want in exp33.items():
        firstv = None
        for v in range(0, want + 2):
            if Mpart(33, a, v) < 0:
                firstv = v
                break
        require(firstv == want, "M33 drift a=%d got %s want %d"
                % (a, firstv, want))
    # [200,700] window: fully dirty a=34..112 (79 rows), a=113 PARTIAL
    # 375/501 with the opening at v=326 INSIDE the window (the k=32
    # clean top slice was a ONE-OFF; the opening falls back inside).
    for a in range(34, 113):
        dirty = sum(1 for v in range(200, 701) if Mpart(33, a, v) < 0)
        require(dirty == 501, "M33 window a=%d dirty %d/501" % (a, dirty))
    dirty = sum(1 for v in range(200, 701) if Mpart(33, 113, v) < 0)
    require(dirty == 375, "M33 window a=113 dirty %d/501 (want 375 PARTIAL)"
            % dirty)
    require(all(Mpart(33, 113, v) >= 0 for v in range(200, 326)),
            "M33 window a=113 negative below the opening")
    require(all(Mpart(33, 113, v) < 0 for v in range(326, 701)),
            "M33 window a=113 nonneg above the opening")
    require(Mpart(33, 113, 326) < 0, "M33 window a=113 opens at 326")
    # cleanliness at/above the base (M zero exactly on the band)
    for a in (114, 118, 150):
        for v in range(0, 151):
            mv = Mpart(33, a, v)
            if v <= band(33, a):
                require(mv == 0, "M33 band a=%d v=%d" % (a, v))
            else:
                require(mv > 0, "M33 clean a=%d v=%d" % (a, v))

    # DK-ZEROS k in {1..33} + exact converse k in {14..33} (G7 mirror)
    for k in range(1, 34):
        for a in range(k + 1, 46):
            for v in range(0, band(k, a) + 1):
                require(d(k, a, v) == 0,
                        "DK-ZEROS k=%d a=%d v=%d" % (k, a, v))
    for k in range(14, 34):
        skips_mine = {a for a in range(k + 1, k + 13)
                      if any(d(k, a, v) < 0 for v in range(1, 11))}
        require(skips_mine == set(t33.CONVERSE_SKIPS[k]),
                "converse skips k=%d mine=%s kit=%s"
                % (k, sorted(skips_mine), sorted(t33.CONVERSE_SKIPS[k])))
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
        "xcheck_kit": "caps-m4row-t33exact-xcheck-20270102",
        "published_kit":
            "caps-m4row-t33exact-20270102 (K8488, commit 857ec134)",
        "engine_consumed_from":
            "caps-m4row-t2829exact-xcheck-20270102 (commit 43d3a117)",
        "layers": {
            "A_engine_objects": "independent engine (consumed) + "
                                "rational value interpolation vs kit "
                                "symbolic path; C33 family + base-35 "
                                "certs; E_N scan vs published json; "
                                "B32 list reproduction",
            "B_original_pins": 111,
            "C_theorem_literals": "exceptions + depth-3 pin, clean pin, "
                                   "a0 bases (incl. a0(34)=119 / "
                                   "a0(35)=123 / a0(36)=128 watch "
                                   "items), B33/B32, w/depth2/depth3 "
                                   "staircase (w(33)=7 SECOND ever), "
                                   "bands, regime-ii, shift_off, T34 "
                                   "outlook (w(34)=7, SIXTEEN slices, "
                                   "regime-ii at 67)",
            "D_finite_core": "census [34,114) x [0,150], 80 per-a "
                             "identities + 80 shift certs, drift 80 "
                             "rows (a=113 opens 326 INSIDE the "
                             "window), window (79 fully-dirty + a=113 "
                             "PARTIAL 375/501), cleanliness, DK-ZEROS "
                             "+ converse",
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
