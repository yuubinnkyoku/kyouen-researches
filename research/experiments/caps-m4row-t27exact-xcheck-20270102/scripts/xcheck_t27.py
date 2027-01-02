#!/usr/bin/env python3
"""xcheck_t27.py - third-party cross-check for K8481 (T27-EXACT), the
caps m4 row kit:

  research/experiments/caps-m4row-t27exact-20270101/ (K8481)

SPECIAL CONSTRAINT (documented in the kit README): the published
verify_t27exact.py is 1,160,994 bytes (literal-table style, the last
pre-T28 kit) and exceeds the fetching connector's ~1 MiB limit, so
the published verifier CANNOT be rerun here and its sha256 (1126c023
...) is recorded as published-but-unverified.  This xcheck therefore
verifies the kit from the PUBLISHED README claims (blob 7c5994c4...,
sha256-verified against the MANIFEST) plus the published output json
(sha256-verified): the theorem statement, the component lemmas
TT-POS-T27 and G27-POS, the T-FACTOR/Q27 facts, the N = 61
minimality observation, B27, the M27 drift/window facts, the band
structure, and the finite core - all recomputed from first principles
by the independent engine consumed from the published t2829 xcheck
kit (caps-m4row-t2829exact-xcheck-20270102, commit 43d3a117).

Layers:
  A. objects and certificates: Q27/T-FACTOR (deg 26, lead
     3*27^27*(a-5), exact for a >= 27, family fails 25/25 below),
     TT-POS-T27 (C27_i Taylor certificates at base 29, minimal bases
     {6,13,20,22,24,25,26,27,28,29}, the (28,27) exception closed by
     the P_27(28, 26+w) all-positive Taylor certificate), G27-POS
     (R27/R26p objects, bivariate identity, S27_i and E88_i
     all-positive Taylor at 88, exp bound equality at 88), N = 61
     minimal (N = 60 fails at base 87 with exactly 2 negative Taylor
     entries on row 26), PAIR-26-27/main chain/bracket identities.
  B. peek pins: the K8478 k=27 peek (15 pins) and the K8481 k=28..32
     peeks (16 each; the k=28 row includes the (28,36,2) value first
     computed in K8481) reproduced by the independent engine.
  C. theorem literals: six exception rows a=28..33, a=34 clean pin,
     positivity windows, a0(27)=88, B27 vs the closed formula,
     band structure (band-2 slices a=82..87, SIX), regime-ii at 53,
     slice counts (33 structural / 60 total).
  D. finite core: TT-POS zero-set grid, census [28,88) x [0,150],
     per-a complete identities a=34..87, M27 drift (61 rows), the
     [200,700] window dirty for a=80..87, base cleanliness.

Usage:
  python3 xcheck_t27.py <t2829_xcheck_script> [out.json]
Exit 0 iff every check passes (fail-closed).
"""
import importlib.util
import json
import sys
from fractions import Fraction
from math import comb

CHECKS = 0
FAILS = []
REPORT = {}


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
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    eng = load("x2829engine", sys.argv[1])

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

    def taylor_at(vals):
        """Taylor coefficients (in w) of the polynomial through vals
        at w = 0, 1, 2, ... (independent path: Newton then Taylor)."""
        nc = fwd_newton(vals)
        return newton_taylor(nc)

    K, A0, NEXP = 27, 88, 61

    # ---------------- Layer B: peek pins reproduced by the engine
    # K8478 k=27 peek: 15 pins; K8481 k=28..32 peeks: 16 each (the
    # k=28 peek's 16th value (28,36,2) was first computed in K8481).
    pins27 = [(a, v, val) for (k, a, v, val) in ORIG_PINS if k == 27]
    require(len(pins27) == 15, "k=27 peek pins %d" % len(pins27))
    for (a, v, val) in pins27:
        require(d(27, a, v) == val, "k=27 peek a=%d v=%d" % (a, v))
    for kk in (29, 30, 31, 32):
        pk = [(a, v, val) for (k, a, v, val) in ORIG_PINS if k == kk]
        require(len(pk) == 16, "k=%d peek pins %d" % (kk, len(pk)))
        for (a, v, val) in pk:
            require(d(kk, a, v) == val, "k=%d peek a=%d v=%d" % (kk, a, v))
    pk28 = [(a, v, val) for (k, a, v, val) in ORIG_PINS if k == 28]
    require(len(pk28) == 15,
            "k=28 original peek pins %d (the 16th, (28,36,2), is "
            "the K8481-first-computed value checked below)" % len(pk28))
    for (a, v, val) in pk28:
        require(d(28, a, v) == val, "k=28 peek a=%d v=%d" % (a, v))
    require(d(28, 36, 2) == 280077538317765049365606298406991606872554581400328601600000000,
            "(28,36,2) K8481-first-computed value")

    # ---------------- Layer A: Q27 / T-FACTOR / families
    for a in list(range(28, 50)) + [60, 87, 88, 120]:
        q, r = my_Q(a, 27)
        require(all(x == 0 for x in r), "T-FACTOR inexact a=%d" % a)
        require(len(q) == 27, "Q27 deg a=%d" % a)
        require(q[26] == 3 * 27 ** 27 * (a - 5), "Q27 lead a=%d" % a)
    q, r = my_Q(27, 27)
    require(all(x == 0 for x in r), "T-FACTOR t=a borderline a=27")
    # Q27 coefficient family: does NOT extend below a = t (25/25)
    agrid = list(range(28, 56))
    Qgrid = {a: my_Q(a, 27)[0] for a in agrid}
    fams = [eng.interp_newton(agrid, [Qgrid[a][j] for a in agrid])
            for j in range(27)]
    for at in (56, 57, 70, 88, 120):
        q, _ = my_Q(at, 27)
        for j in range(27):
            require(eng.newton_evalF(fams[j], agrid, at) == q[j],
                    "Q27 family a=%d j=%d" % (at, j))
    mm = 0
    for a in range(2, 27):
        qfam = [eng.newton_evalF(fams[j], agrid, a) for j in range(27)]
        nm = [Fraction(x) for x in eng.my_Numl_poly(a, 27)]
        l = max(len(qfam), len(nm))
        qfam = qfam + [Fraction(0)] * (l - len(qfam))
        nm = nm + [Fraction(0)] * (l - len(nm))
        if qfam != nm:
            mm += 1
    require(mm == 25, "Q27 family below-band mismatch %d != 25" % mm)

    # ---------------- Layer A: TT-POS-T27
    # C27_i: s-coeffs of 27^26 Q_27(a, (a-27+s)/27), deg_a <= 27.
    # All-nonneg Taylor at base 29 (const > 0); minimal bases range
    # over {6,13,20,22,24,25,26,27,28,29}.  For a < 28 the per-a
    # division is not the object (W = 1 there), so C27_i(a) is
    # evaluated through the unique deg_a <= 27 coefficient family
    # (28-point interpolation, validated at extension points).
    def C27(a):
        return s_cv(a, 27, 27, 27, 26)

    agridC = list(range(28, 56))
    Ctab = {a: C27(a) for a in agridC}
    famC = [eng.interp_newton(agridC, [Ctab[a][i] for a in agridC])
            for i in range(27)]
    for at in (56, 70, 88, 120):
        dc = C27(at)
        for i in range(27):
            require(eng.newton_evalF(famC[i], agridC, at) == dc[i],
                    "C27_%d family a=%d" % (i, at))

    def C27f(a, i):
        return eng.newton_evalF(famC[i], agridC, a)

    minbases = []
    for i in range(27):
        vals = [C27f(29 + w, i) for w in range(28)]
        tc = taylor_at(vals)
        require(all(c >= 0 for c in tc) and tc[0] > 0,
                "C27_%d Taylor at 29 not all-nonneg" % i)
        mb = None
        for B in range(2, 30):
            vals = [C27f(B + w, i) for w in range(28)]
            tc = taylor_at(vals)
            if all(c >= 0 for c in tc) and tc[0] > 0:
                mb = B
                break
        require(mb is not None and mb <= 29,
                "C27_%d no minimal base <= 29" % i)
        minbases.append(mb)
    require(set(minbases) == {6, 13, 20, 22, 24, 25, 26, 27, 28, 29},
            "C27 minimal bases set %s" % sorted(set(minbases)))
    REPORT["C27_min_bases"] = sorted(minbases)
    # (28,27) exception: P_27(28, 26+w) all-positive Taylor
    c28 = C27(28)
    pw = []
    for w in range(0, 27):
        s = 26 + w
        pw.append(sum(c * s ** i for i, c in enumerate(c28)))
    tc = taylor_at(pw)
    require(all(c > 0 for c in tc),
            "P_27(28,26+w) Taylor not all-positive")

    # ---------------- Layer A: G27-POS
    # R27 = 26^26 Q_27(a, (a-26+s)/26)  (P27_i, deg_a <= 27)
    # R26p = 26^26 (s+1) Q_26(a, (a-26+s)/26)  (S27_i, deg_a <= 26)
    def P27(a):
        return s_cv(a, 27, 26, 26, 26)

    def S27(a):
        return s_cv(a, 26, 26, 26, 26, extra_s1=True)

    # bivariate identity: 26^26 G27 = 27^(a-27) R27 - 27*26^(a-27) R26p
    for a in (88, 96):
        Rv = P27(a)
        Sp = S27(a)
        q27v, _ = my_Q(a, 27)
        q26v, _ = my_Q(a, 26)
        for s in range(0, 27):
            v = Fraction(a - 26 + s, 26)
            G = (27 ** (a - 27) * polyval_rat(q27v, v)
                 - 27 * 26 ** (a - 27) * (s + 1) * polyval_rat(q26v, v))
            rhs = Fraction(27 ** (a - 27) * polyval_rat(Rv, s)
                           - 27 * 26 ** (a - 27) * polyval_rat(Sp, s),
                           26 ** 26)
            require(G == rhs, "s-decomp identity a=%d s=%d" % (a, s))
    # S27_i and E88_i all-positive Taylor at a = 88
    e88_strict = True
    for i in range(27):
        sv = [S27(a)[i] for a in range(88, 115)]
        tc = taylor_at(sv)
        require(all(c >= 0 for c in tc) and tc[0] > 0,
                "S27_%d Taylor at 88 not all-nonneg" % i)
        if not all(c > 0 for c in tc):
            e88_strict = False
        ev = [27 ** NEXP * P27(a)[i] - 27 * 26 ** NEXP * S27(a)[i]
              for a in range(88, 116)]
        tc = taylor_at(ev)
        require(all(c >= 0 for c in tc) and tc[0] > 0,
                "E88_%d Taylor at 88 not all-nonneg" % i)
        if not all(c > 0 for c in tc):
            e88_strict = False
    REPORT["E88_S88_strictly_positive"] = e88_strict
    # N = 60 fails at base 87: exactly 2 negative Taylor entries,
    # both on row i = 26; N = 61 passes (checked above at base 88).
    neg_rows = {}
    for i in range(27):
        ev = [27 ** 60 * P27(a)[i] - 27 * 26 ** 60 * S27(a)[i]
              for a in range(87, 115)]
        tc = taylor_at(ev)
        nneg = sum(1 for c in tc if c < 0)
        if nneg:
            neg_rows[i] = nneg
    require(neg_rows == {26: 2},
            "E87 (N=60) failure table %s != {26: 2}" % (neg_rows,))
    # exp bound: 26^(a-27) * 27^61 <= 26^61 * 27^(a-27), eq at 88
    for a in range(88, 128):
        require(26 ** (a - 27) * 27 ** NEXP
                <= 26 ** NEXP * 27 ** (a - 27), "exp bound a=%d" % a)
    require(26 ** (A0 - 27) * 27 ** NEXP
            == 26 ** NEXP * 27 ** (A0 - 27), "exp bound eq at 88")

    # ---------------- PAIR-26-27 / main chain / bracket
    for a in range(88, 96):
        s_off = band(26, a) + 1
        for v in range(s_off, s_off + 15):
            s = 26 * v - a + 26
            require(s >= 0, "s negative a=%d v=%d" % (a, v))
            W26 = Wval(a, 26, v)
            W27 = Wval(a, 27, v)
            require(W27 * 26 ** (a - 27) * (26 * v - a + 27)
                    >= 27 ** (a - 27) * W26,
                    "PAIR product inequality a=%d v=%d" % (a, v))
            q27v, _ = my_Q(a, 27)
            q26v, _ = my_Q(a, 26)
            G = (27 ** (a - 27) * polyval_rat(q27v, v)
                 - 27 * 26 ** (a - 27) * (s + 1) * polyval_rat(q26v, v))
            require(G > 0, "G27 nonpos a=%d v=%d" % (a, v))
            Mv = Mpart(27, a, v)
            require(Fraction(Mv) >= Fraction(W26 * G,
                                            26 ** (a - 27) * (s + 1)),
                    "main chain bound a=%d v=%d" % (a, v))
            B1 = sum((27 - j - 1) * comb(27, 27 - j) * d(j, a, v)
                     for j in range(1, 26))
            require(d(27, a, v) == Mv + B1,
                    "bracket identity a=%d v=%d" % (a, v))
            require(B1 >= 0, "bracket negative a=%d v=%d" % (a, v))

    # ---------------- Layer C: theorem literals
    t27_exc = [
        (28, 1, -15177280041444467201891870999052288000000),
        (28, 2, -632974875038324024042993960251067203584000000),
        (29, 1, -1588920314664151737754905066917068800000000),
        (29, 2, -102216068306153480278063219787096128487424000000),
        (30, 1, -116489303076889780157897774382396211200000000),
        (30, 2, -7167192283267284751427607343228271298871296000000),
        (31, 1, -6055231804199603953932443539826383257600000000),
        (32, 1, -199196576009021041042578242972688580608000000000),
        (33, 1, -776798316398030860995546795275597119488000000000),
    ]
    for (a, v, val) in t27_exc:
        require(d(27, a, v) == val, "T27 exc literal a=%d v=%d" % (a, v))
    require(d(27, 34, 1)
            == 419487762996862536824119021248085116321792000000000,
            "T27 a=34 v=1 clean pin")
    for a, w in ((28, 3), (29, 3), (30, 3), (31, 2), (32, 2), (33, 2)):
        for v in range(w, w + 25):
            require(d(27, a, v) > 0, "T27 exc positivity a=%d v=%d" % (a, v))

    def a0_first(k):
        A = 3
        while True:
            if (k ** (A - 2) <= (k - 1) ** (A - 1)
                    and (k - 1) ** A < k ** (A - 1)):
                return A
            A += 1
    require(a0_first(27) == 88, "a0(27)=%d want 88" % a0_first(27))

    # B27 published list vs closed formula b_j=(k-j-1)C(k,k-j)
    B27 = [351, 5850, 52650, 322920, 1480050, 5328180, 15540525,
           37494600, 75926565, 130378950, 191222460, 240699600,
           260757900, 243374040, 195568425, 134980560, 79676025,
           39961350, 16872570, 5920200, 1695330, 386100, 67275,
           8424, 675]
    require(len(B27) == 25, "B27 list length %d" % len(B27))
    for idx, val in enumerate(B27):
        j = 25 - idx
        require((27 - j - 1) * comb(27, 27 - j) == val, "B27 j=%d" % j)

    # band structure: band27 = 0 (a<=55), 1 (56..81), 2 (82..108);
    # SIX band-2 slices below base 88 (a=82..87); regime-ii at 53;
    # 33 structural slices (a=55..87), 60 total small-a slices.
    for a in range(34, 88):
        require(band(27, a) == (0 if a <= 54 else (1 if a <= 81 else 2)),
                "T27 band a=%d" % a)
    require(sum(1 for a in range(28, 88) if band(27, a) == 2) == 6,
            "T27 band-2 count (SIX slices a=82..87)")
    require(band(26, 53) == 1 and band(27, 53) == 0, "T27 regime ii 53")
    for a in range(28, 53):
        require(band(26, a) <= band(27, a), "T27 regime ii a=%d" % a)
    require(sum(1 for a in range(55, 88) if band(27, a) >= 1) == 33,
            "T27 structural slices (a=55..87)")
    require(88 - 28 == 60, "T27 total small-a slices (a=28..87)")

    # ---------------- Layer D: finite core
    # TT-POS-T27 zero-set grid: NumL(27) = 0 iff v <= band27, > 0 beyond
    for a in range(28, 101):
        for v in range(0, 151):
            nv = NumL(a, 27, v)
            if v <= band(27, a):
                require(nv == 0, "TTPOS band a=%d v=%d" % (a, v))
            else:
                require(nv > 0, "TTPOS outside a=%d v=%d" % (a, v))
    # census [28,88) x [0,150] with the six exception rows
    for a in range(28, 88):
        for v in range(0, 151):
            dv = d(27, a, v)
            if v <= band(27, a):
                require(dv == 0, "T27 census band a=%d v=%d" % (a, v))
            elif a in (28, 29, 30) and v in (1, 2):
                require(dv < 0, "T27 census exc a=%d v=%d" % (a, v))
            elif a in (31, 32, 33) and v == 1:
                require(dv < 0, "T27 census exc a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T27 census outside a=%d v=%d" % (a, v))
    # per-a complete identities a=34..87
    for a in range(34, 88):
        for v in range(0, a + 2):
            dv = d(27, a, v)
            if v <= band(27, a):
                require(dv == 0, "T27 ident band a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T27 ident outside a=%d v=%d" % (a, v))
    # tall rows
    for a in (88, 96, 150):
        for v in range(0, 60):
            dv = d(27, a, v)
            if v <= band(27, a):
                require(dv == 0, "T27 tall band a=%d v=%d" % (a, v))
            else:
                require(dv > 0, "T27 tall outside a=%d v=%d" % (a, v))

    # M27 first-negative drift, 61 rows a=27..87
    exp27 = {}
    for a in range(27, 44):
        exp27[a] = 1
    for a in range(44, 54):
        exp27[a] = 2
    for a in range(54, 60):
        exp27[a] = 3
    for a in range(60, 65):
        exp27[a] = 4
    for a in range(65, 68):
        exp27[a] = 5
    for a in range(68, 70):
        exp27[a] = 6
    for a in range(70, 72):
        exp27[a] = 7
    for a in range(72, 74):
        exp27[a] = 8
    for a, val in zip(range(74, 88), (9, 10, 11, 12, 14, 16, 18, 21,
                                      26, 32, 43, 62, 110, 452)):
        exp27[a] = val
    require(len(exp27) == 61, "M27 drift rows %d" % len(exp27))
    for a, want in exp27.items():
        first = None
        for v in range(0, want + 2):
            if Mpart(27, a, v) < 0:
                first = v
                break
        require(first == want, "M27 drift a=%d got %s want %d"
                % (a, first, want))
    # [200,700] window dirty for every a in [80,87]: fully dirty
    # (501/501) for a=80..86; a=87 opens at v=452 -> 249/501 dirty
    for a in range(80, 87):
        dirty = sum(1 for v in range(200, 701) if Mpart(27, a, v) < 0)
        require(dirty == 501, "M27 window a=%d dirty %d/501" % (a, dirty))
    dirty = sum(1 for v in range(200, 701) if Mpart(27, 87, v) < 0)
    require(dirty == 249,
            "M27 window a=87 dirty %d/501 (want 249 = 700-452+1)" % dirty)
    # cleanliness at/above the base
    for a in (88, 96, 150):
        for v in range(0, 151):
            mv = Mpart(27, a, v)
            if v <= band(27, a):
                require(mv == 0, "M27 band a=%d v=%d" % (a, v))
            else:
                require(mv > 0, "M27 clean a=%d v=%d" % (a, v))

    engine_fails = list(eng.FAILS)
    report = {
        "xcheck_kit": "caps-m4row-t27exact-xcheck-20270102",
        "published_kit":
            "caps-m4row-t27exact-20270101 (K8481)",
        "engine_consumed_from":
            "caps-m4row-t2829exact-xcheck-20270102 (commit 43d3a117)",
        "constraint": "published verify_t27exact.py is 1,160,994 bytes "
                      "(> connector ~1MiB limit): verifier rerun NOT "
                      "possible; script sha256 1126c023... recorded as "
                      "published-but-unverified; README and output json "
                      "sha256-verified against the MANIFEST",
        "layers": {
            "A_engine_objects": "Q27/T-FACTOR, TT-POS-T27 (C27_i "
                                "minimal bases), G27-POS (S27/E88 "
                                "Taylor at 88), N=61 vs N=60 at 87, "
                                "PAIR/bracket",
            "B_peek_pins": "k=27 (15) + k=28..32 (16 each, incl. "
                           "(28,36,2) first computed in K8481)",
            "C_theorem_literals": "exceptions, clean pin, a0(27)=88, "
                                  "B27, bands, slices, regime-ii",
            "D_finite_core": "TT-POS grid, census [28,88)x[0,150], "
                             "identities, drift 61 rows, window, "
                             "cleanliness",
        },
        "report": REPORT,
        "total_checks": CHECKS,
        "failures": (FAILS + engine_fails)[:100],
        "all_pass": not FAILS and not engine_fails,
    }
    out = sys.argv[2] if len(sys.argv) > 2 else None
    if out:
        with open(out, "w") as f:
            json.dump(report, f, indent=1, sort_keys=True)
    print(json.dumps({k: report[k] for k in report
                      if k not in ("layers", "report")},
                     indent=1, sort_keys=True))
    sys.exit(0 if report["all_pass"] else 1)


if __name__ == "__main__":
    main()
