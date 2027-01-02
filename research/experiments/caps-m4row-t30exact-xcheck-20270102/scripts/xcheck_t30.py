#!/usr/bin/env python3
"""xcheck_t30.py - third-party cross-check for K8485 (T30-EXACT), the
caps m4 row kit:

  research/experiments/caps-m4row-t30exact-20270102/ (K8485, commit
  cb12cd7c, published 2027-01-02T01:46:14Z by the 0145z fast lane)

Third-party xcheck from the PUBLISHED claims only, following the
published T28/T29 xcheck kit (caps-m4row-t2829exact-xcheck-20270102,
commit 43d3a117).  The independent engine (NumL/d/band/M/W, rational
value interpolation for the s-substitution objects, divided-difference
Newton machinery) is CONSUMED from that published xcheck kit's script
(the same way the theorem kits consume the K8400..K8406 engine
lineage); this script adds the k = 30 layer on top:

  A. engine grids vs the kit module, T-FACTOR Q30 (deg 29, lead
     3*30^30*(a-5)), the Q30 coefficient family (31-point Newton form,
     28/28 below-band mismatch), s-substitution objects C30/R30/S29
     via rational value interpolation vs the kit's symbolic path
     (S-side convention mult_pow = t = k-1), the bivariate
     s-decomposition identity, the E_N minimality scan vs the
     PUBLISHED output-json failure table (N = 71 = a0(30)-30 first
     all-nonneg pass), S/E certificates (Newton AND Taylor), the
     exponential bound, PAIR/main-chain/bracket identities.
  B. the kit's PEEK_PINS (95) vs the 94 original peek pins published
     in K8478/K8481 (consumed from the t2829 xcheck kit's ORIG_PINS
     double anchor) plus the documented (28,36,2) engine row.
  C. theorem literals: six exception rows a=31..36 (values, clean
     a=37 pin, positivity windows), a0(5..30) table + the a0(31)=105
     watch item, B30 vs the closed formula b_j=(k-j-1)C(k,k-j),
     band structure, TEN band-2 slices a=91..100, regime-ii.
  D. finite core: census [31,101) x [0,150], per-a complete
     identities, M30 first-negative drift (70 rows), [200,700]
     window (69 fully-dirty rows + a=100 partial 159/501), base
     cleanliness.

Prerequisites (verified in-session, recorded in the kit README):
  (a) all published kit files sha256-match their MANIFEST,
  (b) the published verifier reruns ALL PASS with byte-identical
      output json (md5 5bea502df769e9868fc7496a04d15c59).

Usage:
  python3 xcheck_t30.py <t30_kit_dir> <t2829_xcheck_script> [out.json]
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
    t30dir = sys.argv[1].rstrip("/")
    eng = load("x2829engine", sys.argv[2])
    t30 = load("kit30", t30dir + "/scripts/verify_t30exact.py")

    NumL = eng.NumL
    d = eng.d
    band = eng.band
    Mpart = eng.Mpart
    Wval = eng.Wval
    my_Q = eng.my_Q
    polyval_rat = eng.polyval_rat
    s_cv = eng.s_coeffs_by_values
    fwd_newton = eng.fwd_newton
    newton_taylor = eng.newton_taylor
    ORIG_PINS = eng.ORIG_PINS

    K, A0, NEXP, NROW = 30, 101, 71, 30

    # ---------------- Layer B: pins anchor (consumed double anchor)
    extra_val = d(28, 36, 2)
    require(len(ORIG_PINS) == 94, "consumed ORIG_PINS count %d" % len(ORIG_PINS))
    require(len(t30.PEEK_PINS) == 95,
            "t30 PEEK_PINS count %d" % len(t30.PEEK_PINS))
    orig_keys = {(k, a, v) for (k, a, v, _) in ORIG_PINS}
    kmap = {(k, a, v): val for (k, a, v, val) in t30.PEEK_PINS}
    for (k, a, v, val) in ORIG_PINS:
        require(kmap.get((k, a, v)) == val,
                "t30 kit pin vs original k=%d a=%d v=%d" % (k, a, v))
    extras = [(k, a, v, val) for (k, a, v, val) in t30.PEEK_PINS
              if (k, a, v) not in orig_keys]
    require(len(extras) == 1 and extras[0][:3] == (28, 36, 2)
            and extras[0][3] == extra_val,
            "t30 kit extra pin %s" % (extras,))

    # ---------------- Layer A: engine grids vs kit module
    for a in range(2, 60):
        for t in range(0, min(a + 3, 40)):
            for v in range(0, 6):
                require(NumL(a, t, v) == t30.NumL_a(a, t, v),
                        "NumL mismatch a=%d t=%d v=%d" % (a, t, v))
    for a in range(60, 140, 7):
        for t in (0, 15, 29, 30, a - 1, a, a + 1):
            for v in (0, 1, 2, 5, 40):
                require(NumL(a, t, v) == t30.NumL_a(a, t, v),
                        "NumL mismatch a=%d t=%d v=%d" % (a, t, v))
    for a in range(31, 101):
        require(band(30, a) == t30.band(30, a), "band30(%d)" % a)
        for v in range(0, min(a + 2, 40)):
            require(d(30, a, v) == t30.d30(a, v),
                    "d30 mismatch a=%d v=%d" % (a, v))
    for a in (101, 110, 150, 200, 500):
        for v in range(0, 30):
            require(d(30, a, v) == t30.d30(a, v),
                    "d30 tall a=%d v=%d" % (a, v))

    # ---- Q30 division, degree, lead, residue vs kit
    for a in list(range(31, 52)) + [60, 90, 100, 101]:
        mq, mr = my_Q(a, 30)
        kq, kr = t30.Q_of(a, 30)
        require([Fraction(x) for x in kq] == mq, "Q30 coeff a=%d" % a)
        require([Fraction(x) for x in kr] == mr, "R30 resid a=%d" % a)
        require(len(mq) == 30, "Q30 deg a=%d" % a)
        require(mq[29] == 3 * 30 ** 30 * (a - 5), "Q30 lead a=%d" % a)

    # ---- Q30 coefficient family in a (independent Newton machinery)
    agrid = list(range(31, 62))
    Qgrid = {a: my_Q(a, 30)[0] for a in agrid}
    fams = [eng.interp_newton(agrid, [Qgrid[a][j] for a in agrid])
            for j in range(30)]
    for at in (62, 63, 64, 70, 101, 130):
        q, _ = my_Q(at, 30)
        for j in range(30):
            require(eng.newton_evalF(fams[j], agrid, at) == q[j],
                    "Q30 family a=%d j=%d" % (at, j))
    mm = 0
    for a in range(2, 30):
        qfam = [eng.newton_evalF(fams[j], agrid, a) for j in range(30)]
        nm = [Fraction(x) for x in eng.my_Numl_poly(a, 30)]
        l = max(len(qfam), len(nm))
        qfam = qfam + [Fraction(0)] * (l - len(qfam))
        nm = nm + [Fraction(0)] * (l - len(nm))
        if qfam != nm:
            mm += 1
    require(mm == 28, "Q30 family mismatch count %d != 28" % mm)

    # ---- s-substitution objects: my rational-value path vs kit symbolic
    for a in (31, 45, 70, 100):
        require(s_cv(a, 30, 30, 30, 29) == t30.P30_s_coeffs(a, 30, 30),
                "C30 object a=%d" % a)
        require(s_cv(a, 30, 29, 29, 29) == t30.P30_s_coeffs(a, 29, 29),
                "R30 object a=%d" % a)
        require(s_cv(a, 29, 29, 29, 29, extra_s1=True)
                == t30.R29p_s_coeffs(a), "S29 object a=%d" % a)

    # ---- bivariate s-decomposition identity (sample)
    for a in (101, 110):
        Rv = s_cv(a, 30, 29, 29, 29)
        Sp = s_cv(a, 29, 29, 29, 29, extra_s1=True)
        q30v, _ = my_Q(a, 30)
        q29v, _ = my_Q(a, 29)
        for s in range(0, 30):
            v = Fraction(a - 29 + s, 29)
            G = (30 ** (a - 30) * polyval_rat(q30v, v)
                 - 30 * 29 ** (a - 30) * (s + 1) * polyval_rat(q29v, v))
            rhs = Fraction(30 ** (a - 30) * polyval_rat(Rv, s)
                           - 30 * 29 ** (a - 30) * polyval_rat(Sp, s),
                           29 ** 29)
            require(G == rhs, "s-decomp identity a=%d s=%d" % (a, s))

    # ---- E_N minimality scan replication + certificates vs published
    scan_a = range(99, 130)
    nrange = range(55, 72)
    a_all = list(range(99, A0 + NROW + 2))
    Ptab = {}
    Stab = {}
    for a in a_all:
        Ptab[a] = s_cv(a, 30, 29, 29, 29)
        Stab[a] = s_cv(a, 29, 29, 29, 29, extra_s1=True)
    scan = {}
    for Nsc in nrange:
        ok = True
        bad = {}
        for i in range(NROW):
            ev = [30 ** Nsc * Ptab[a][i] - 30 * 29 ** Nsc * Stab[a][i]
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
    with open(t30dir + "/output/t30_verification.json") as f:
        pub = json.load(f)["en_scan_base99"]
    require(set(pub.keys()) == set(str(x) for x in nrange),
            "published E_N scan key set")
    for Nsc in nrange:
        pbad = {int(i): c for i, c in pub[str(Nsc)]["bad_rows"].items()}
        require(pub[str(Nsc)]["all_rows_pass"] == scan[Nsc][0],
                "E_N=%d pass flag vs published" % Nsc)
        require(pbad == scan[Nsc][1],
                "E_N=%d failure table vs published: %s vs %s"
                % (Nsc, pbad, scan[Nsc][1]))
    # S and E certificates at the base (Newton AND Taylor)
    for i in range(NROW):
        sv = [Stab[a][i] for a in range(A0, A0 + NROW)]
        ncS = fwd_newton(sv)
        require(ncS[0] > 0, "S_%d const nonpos at %d" % (i, A0))
        require(all(c >= 0 for c in ncS),
                "S_%d Newton negative at %d" % (i, A0))
        tcS = newton_taylor(ncS)
        require(all(c >= 0 for c in tcS),
                "S_%d Taylor negative at %d" % (i, A0))
        ev = [30 ** NEXP * Ptab[a][i] - 30 * 29 ** NEXP * Stab[a][i]
              for a in range(A0, A0 + NROW + 1)]
        ncE = fwd_newton(ev)
        require(ncE[0] > 0, "E_%d const nonpos at %d" % (i, A0))
        require(all(c >= 0 for c in ncE),
                "E_%d Newton negative at %d" % (i, A0))
        tcE = newton_taylor(ncE)
        require(all(c >= 0 for c in tcE),
                "E_%d Taylor negative at %d" % (i, A0))
    # exponential bound (published form), equality at the base
    for a in range(A0, A0 + 40):
        require(29 ** (a - 30) * 30 ** NEXP <= 29 ** NEXP * 30 ** (a - 30),
                "exp bound a=%d" % a)
    require(29 ** (A0 - 30) * 30 ** NEXP
            == 29 ** NEXP * 30 ** (A0 - 30),
            "exp bound equality at %d" % A0)

    # ---- PAIR / main chain / bracket identity on the usage grid
    for a in range(A0, A0 + 8):
        s_off = band(29, a) + 1
        for v in range(s_off, s_off + 15):
            s = 29 * v - a + 29
            require(s >= 0, "s negative a=%d v=%d" % (a, v))
            W29 = Wval(a, 29, v)
            W30 = Wval(a, 30, v)
            require(W30 * 29 ** (a - 30) * (29 * v - a + 30)
                    >= 30 ** (a - 30) * W29,
                    "PAIR product inequality a=%d v=%d" % (a, v))
            q30v, _ = my_Q(a, 30)
            q29v, _ = my_Q(a, 29)
            G = (30 ** (a - 30) * polyval_rat(q30v, v)
                 - 30 * 29 ** (a - 30) * (s + 1) * polyval_rat(q29v, v))
            require(G > 0, "G30 nonpos a=%d v=%d" % (a, v))
            Mv = Mpart(30, a, v)
            require(Fraction(Mv) >= Fraction(W29 * G,
                                            29 ** (a - 30) * (s + 1)),
                    "main chain bound a=%d v=%d" % (a, v))
            B1 = sum((30 - j - 1) * comb(30, 30 - j) * d(j, a, v)
                     for j in range(1, 29))
            require(d(30, a, v) == Mv + B1,
                    "bracket identity a=%d v=%d" % (a, v))
            require(B1 >= 0, "bracket negative a=%d v=%d" % (a, v))

    # ---------------- Layer C: theorem literals
    t30_exc = [
        (31, 1, -4594426752121262208735135527803331543040000000),
        (31, 2, -670522653597322464899799174224526374778961920000000),
        (32, 1, -607040223316546240864823356234168553963520000000),
        (32, 2, -145413148479628703013093300850640740953819709440000000),
        (33, 1, -57195946594373908212767228266138118620446720000000),
        (33, 2, -17832602213345186994939274038883486842492656025600000000),
        (34, 1, -3976973939406394857639128487217610604989644800000000),
        (35, 1, -198339279497934630458132921835456459106261401600000000),
        (36, 1, -5684189810643983684490835258111749140766523392000000000),
    ]
    for (a, v, val) in t30_exc:
        require(d(30, a, v) == val, "T30 exc literal a=%d v=%d" % (a, v))
        require(kmap.get((30, a, v)) == val,
                "T30 exc vs kit pin a=%d v=%d" % (a, v))
    require(d(30, 37, 1)
            == 100516132076954789516605518222247751305861791744000000000,
            "T30 a=37 v=1 clean pin")
    for a, w in ((31, 3), (32, 3), (33, 3), (34, 2), (35, 2), (36, 2)):
        for v in range(w, w + 25):
            require(d(30, a, v) > 0, "T30 exc positivity a=%d v=%d" % (a, v))

    # a0 thresholds (published closed-form check), incl. watch item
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
    require(a0_first(31) == 105, "a0(31)=%d want 105 (watch item)"
            % a0_first(31))

    # B30 published list vs closed formula b_j=(k-j-1)C(k,k-j)
    B30 = [435, 8120, 82215, 570024, 2968875, 12214800, 40970475,
           114457200, 270405135, 546273000, 951425475, 1437118200,
           1890494775, 2171645280, 2181340125, 1916157600,
           1470384825, 983291400, 570855285, 286143000, 122911425,
           44787600, 13656825, 3420144, 685125, 105560, 11745, 840]
    require(len(B30) == 28, "B30 list length %d" % len(B30))
    for idx, val in enumerate(B30):
        j = 28 - idx
        require((30 - j - 1) * comb(30, 30 - j) == val, "B30 j=%d" % j)
        require(t30.bcoeff(30, j) == val, "kit bcoeff B30 j=%d" % j)

    # band structure / band-2 slices / regime-(ii) first nonempty
    for a in range(37, 101):
        require(band(30, a) == (0 if a <= 60 else (1 if a <= 90 else 2)),
                "T30 band a=%d" % a)
    require(sum(1 for a in range(31, 101) if band(30, a) == 2) == 10,
            "T30 band-2 count (TEN slices a=91..100)")
    require(band(29, 59) == 1 and band(30, 59) == 0, "T30 regime ii 59")
    for a in range(31, 59):
        require(band(29, a) <= band(30, a), "T30 regime ii a=%d" % a)

    # ---------------- Layer D: finite core re-verification
    for a in range(31, 101):
        for v in range(0, 151):
            dv = d(30, a, v)
            if v <= band(30, a):
                require(dv == 0, "T30 census band a=%d v=%d" % (a, v))
            elif a in (31, 32, 33) and v in (1, 2):
                require(dv < 0, "T30 census exc a=%d v=%d" % (a, v))
            elif a in (34, 35, 36) and v == 1:
                require(dv < 0, "T30 census exc a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T30 census outside a=%d v=%d" % (a, v))
    for a in range(37, 101):
        for v in range(0, a + 2):
            dv = d(30, a, v)
            if v <= band(30, a):
                require(dv == 0, "T30 ident band a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T30 ident outside a=%d v=%d" % (a, v))
    for a in (101, 110, 150):
        for v in range(0, 60):
            dv = d(30, a, v)
            if v <= band(30, a):
                require(dv == 0, "T30 tall band a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T30 tall outside a=%d v=%d" % (a, v))

    # M30 first-negative drift list (70 rows, a=31..100)
    exp30 = {}
    for a in range(31, 49):
        exp30[a] = 1
    for a in range(49, 61):
        exp30[a] = 2
    for a in range(61, 68):
        exp30[a] = 3
    for a in range(68, 74):
        exp30[a] = 4
    for a in range(74, 77):
        exp30[a] = 5
    for a in range(77, 80):
        exp30[a] = 6
    for a in range(80, 82):
        exp30[a] = 7
    for a in range(82, 84):
        exp30[a] = 8
    for a in range(84, 86):
        exp30[a] = 9
    for a, val in zip(range(86, 101), (10, 11, 12, 13, 15, 17, 19, 22,
                                       26, 31, 38, 51, 74, 131, 542)):
        exp30[a] = val
    require(len(exp30) == 70, "M30 drift rows %d" % len(exp30))
    for a, want in exp30.items():
        first = None
        for v in range(0, want + 2):
            if Mpart(30, a, v) < 0:
                first = v
                break
        require(first == want, "M30 drift a=%d got %s want %d"
                % (a, first, want))
    # [200,700] window: fully dirty a=31..99, a=100 partial 159/501
    for a in range(31, 100):
        dirty = sum(1 for v in range(200, 701) if Mpart(30, a, v) < 0)
        require(dirty == 501, "M30 window a=%d dirty %d/501" % (a, dirty))
    dirty = sum(1 for v in range(200, 701) if Mpart(30, 100, v) < 0)
    require(dirty == 159, "M30 window a=100 dirty %d/501 (want 159)" % dirty)
    # cleanliness at/above the base (M zero exactly on the band)
    for a in (101, 110, 150):
        for v in range(0, 151):
            mv = Mpart(30, a, v)
            if v <= band(30, a):
                require(mv == 0, "M30 band a=%d v=%d" % (a, v))
            else:
                require(mv > 0, "M30 clean a=%d v=%d" % (a, v))

    engine_fails = list(eng.FAILS)
    report = {
        "xcheck_kit": "caps-m4row-t30exact-xcheck-20270102",
        "published_kit":
            "caps-m4row-t30exact-20270102 (K8485, commit cb12cd7c)",
        "engine_consumed_from":
            "caps-m4row-t2829exact-xcheck-20270102 (commit 43d3a117)",
        "layers": {
            "A_engine_objects": "independent engine (consumed) + "
                                "rational value interpolation vs kit "
                                "symbolic path",
            "B_original_pins": 94,
            "C_theorem_literals": "exceptions, clean pin, a0 bases "
                                  "(incl. a0(31)=105 watch item), B30, "
                                  "bands, regime-ii",
            "D_finite_core": "census [31,101) x [0,150], per-a "
                             "identities, drift 70 rows, window, "
                             "cleanliness",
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
