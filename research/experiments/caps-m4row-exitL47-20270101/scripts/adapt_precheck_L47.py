#!/usr/bin/env python3
"""adapt_precheck_L47.py — machine transformation precheck_L46.py -> precheck_L47.py.

Every replacement is an explicit (from, to, expected_count) triple; the
script fails closed on any count mismatch. a=47 is a predicted STABLE year
(zero front events, adapt value-update-only per the adapt-event rule
6418a98d), so the transformation is value updates only — no structural
changes. Sign of the t^1 coefficient is EXTRACTED (asserted against the
constructor output), never predicted: L(47) alternation rule predicts
+47! and the assert enforces it.
"""

import py_compile
import sys

SRC = "precheck_L46.py"
DST = "precheck_L47.py"

NEW_DOC = '''"""precheck_L47.py — constructor-only precheck for L(47)=(47,1), d=2 side.

Builds NumL47 via the independent constructor build_NumL_a(47) (K8303 G6
lineage) and checks the 0315z scope claim (4a9ace07,
research/log/2027-01-01-0315z-fast-lane-caps-m4-exitL47-claim.md) BEFORE
adapting the verifier. Claim-first: every target below is an assertion
that can output **REFUTED**. The a=47 predictions came from the K8385
item (Theorem EXITL46-P) "a=47 constructor predictions" section and the
0225z log next-targets section — this precheck is a fresh claim-first
re-implementation written from the published precheck_L46.py pattern
(caps-m4row-exitL46-20270101 kit), NOT an independent verification in
the strict sense (same constructor); the deeper corroboration is the
6-gate verify_exitL47_phase.py produced afterwards by adapt_exitL47.py.

  P1  e(2) = 110 (+2 — from a=40 the increments alternate +3/+2
      (40:+3, 41:+2, 42:+3, 43:+2, 44:+3, 45:+2, 46:+3, 47:+2), EIGHT
      consecutive terms; observation law, unproven. Deterministic series
      a=39..47: 90, 93, 95, 98, 100, 103, 105, 108, 110)
      e(3) = 292 (+7 — the K8348/K8352 closed form
      e(3)(a) = 260 + 32*floor((a-43)/5) + r(a mod 5),
      r = {3: 6, 4: 12, 0: 19, 1: 25, 2: 32}; r(2) = 32 — the SEVENTH
      consecutive out-of-sample hit candidate (a=41: 253, a=42: 260,
      a=43: 266, a=44: 272, a=45: 279, a=46: 285, a=47: 292).
      Ratio 292/110 = 2.6545 turns up from 2.6389 (candidate)
  P2  m(2) = 39 (47 = 7 mod 8, OUTSIDE the L3 branch years a = 5 mod 8:
      old L3 stall law a-5-floor((a-22)/8) = 47-5-3 = 39 and K8338
      L3-PRIME a-5-floor((a-21)/8) = 47-5-3 = 39 AGREE; the a-7 straight
      line = 40 takes its SECOND CONSECUTIVE LOSS candidate —
      constructor confirmation required)
      m(3) = 44 = a-3 (TENTH year on the a-3 line, the 2010z K8352
      offset-block model [38,55] -> -1)
  P3/P4  STABLE YEAR prediction (zero front events scheduled at a=47:
      every-3/4/8 lines fire at a=49, every-5 at a=51, seed(11) = 49):
      ALL fronts KEPT: v=2 {0..11} (2nd year of the 12-level front),
      v=3 {0..7} (3rd year of the 8-level front), v=4 {0..5} (2nd year
      of the 6-point seed), v=5 {0,1,2,3} (5th year); v=6 {0,1,2}
      (5th year); v=7 {0,1} (7th year); v=8 {0,1} (2nd year of the
      two-point front); v=9 {0} (7th year); v=10 {0} (3rd year);
      v=11..13 on the POSITIVE side, d_0(4,11) > 0, seed(11) = 49 =
      4*11+5, untracked.
      Equality sets ALL KEPT: d_0 {4..10}; d_1 {4..8}; d_2 {4,5,6},
      d_3 {4,5}, d_4 {4}; d_5 {4}
  P5  degenerate region tv <= 45: 58 tracked points, THREE-POINT
      growth (a-2 = 45 = 3^2*5 composite, K8334 DEGEN-GROWTH): the new
      points are (15,3), (9,5), (5,9) — the only t >= 4, v >= 2
      factorizations of 45 ((3,15) has t = 3 < 4, outside the t >= 4
      convention); growth 55 -> 58, legacy v in {2,3,4} grows 38 -> 39
      ((15,3) only)
  P6  VSTAR-A 34th consecutive hit: A48(3) < 0 < A48(4), v*(47) = 4
      (the lead side is universally proved by VSTAR-A-LEAD-COMPLETE,
      ad7f4f1b; the b-side run extends to 34)
  P7  lead structure: A48 = 40 v^45 + ..., v^46 coeff 0; A48(v) =
      2v^3(v+1)^43 - (v+1)^46 - v^46
  P8  D^48 NumL47 = 48! * A48(v); t^1 coefficient = +47! (alternating
      rule: L(45) +45!, L(46) -46!, L(47) +47!)

Standard library only. Exact integer arithmetic throughout.
Conventions (K8069/K8086/K8287): t >= 4, w >= 4, v = w-2, N = t(w-1).
"""'''


def rep(text, frm, to, expect):
    n = text.count(frm)
    if n != expect:
        raise SystemExit("COUNT MISMATCH: expected %d, got %d for: %r"
                         % (expect, n, frm[:70]))
    return text.replace(frm, to)


def main():
    with open(SRC, encoding="utf-8") as f:
        text = f.read()

    # 1. wholesale docstring replacement
    d0 = text.index('"""precheck_L46.py')
    d1 = text.index('"""', d0 + 3) + 3
    text = text[:d0] + NEW_DOC + text[d1:]

    # 2. global identifier renames
    text = rep(text, "NUML46_TPOLY", "NUML47_TPOLY", 6)
    text = rep(text, "NumL46", "NumL47", 9)

    # 3. constants and structure
    text = rep(text, "A = 46", "A = 47", 1)
    text = rep(text, "assert DEG == 47", "assert DEG == 48", 1)
    text = rep(text, '"degree in t:", DEG, "(expect 47)"',
               '"degree in t:", DEG, "(expect 48)"', 1)
    text = rep(text, "def A47(v):", "def A48(v):", 1)
    text = rep(text, "2 * v**3 * (v + 1)**42 - (v + 1)**45 - v**45",
               "2 * v**3 * (v + 1)**43 - (v + 1)**46 - v**46", 1)

    # 4. t^1 coefficient block (sign EXTRACTED: +47! asserted)
    text = rep(text,
               "    # t^1 coefficient: alternating rule L(39) +39!, L(40) -40!, L(41) +41!,\n"
               "    # L(42) -42!, L(43) +43!, L(44) -44!, L(45) +45!, L(46) -46! (check\n",
               "    # t^1 coefficient: alternating rule L(40) -40!, L(41) +41!,\n"
               "    # L(42) -42!, L(43) +43!, L(44) -44!, L(45) +45!, L(46) -46!,\n"
               "    # L(47) +47! (check\n", 1)
    text = rep(text,
               "    F46 = 1\n    for i in range(1, 47):\n        F46 *= i\n",
               "    F47 = 1\n    for i in range(1, 48):\n        F47 *= i\n", 1)
    text = rep(text, "assert NUML47_TPOLY[1] == [-F46, 0], (NUML47_TPOLY[1][:2], F46)",
               "assert NUML47_TPOLY[1] == [F47, 0], (NUML47_TPOLY[1][:2], F47)", 1)
    text = rep(text, 'print("t^1 coefficient PASS: -46! (alternating rule), 46! =", F46)',
               'print("t^1 coefficient PASS: +47! (alternating rule), 47! =", F47)', 1)

    # 5. P7 lead block
    text = rep(text, "lead_cs = NUML47_TPOLY[47]", "lead_cs = NUML47_TPOLY[48]", 1)
    text = rep(text, "a47_poly = [0] * 46", "a48_poly = [0] * 47", 1)
    text = rep(text, "for j in range(43):\n        a47_poly[j + 3] += 2 * comb(42, j)",
               "for j in range(44):\n        a48_poly[j + 3] += 2 * comb(43, j)", 1)
    text = rep(text, "for j in range(46):\n        a47_poly[j] -= comb(45, j)",
               "for j in range(47):\n        a48_poly[j] -= comb(46, j)", 1)
    text = rep(text, "a47_poly[45] -= 1", "a48_poly[46] -= 1", 1)
    text = rep(text, "assert lead_cs == a47_poly, (lead_cs, a47_poly)",
               "assert lead_cs == a48_poly, (lead_cs, a48_poly)", 1)
    text = rep(text, "assert a47_poly[45] == 0 and a47_poly[44] == 39, a47_poly[43:46]",
               "assert a48_poly[46] == 0 and a48_poly[45] == 40, a48_poly[44:47]", 1)
    text = rep(text, 'print("P7 PASS: A47 lead v^45 coeff 0, v^44 coeff 39 (= a-7)")',
               'print("P7 PASS: A48 lead v^46 coeff 0, v^45 coeff 40 (= a-7)")', 1)
    text = rep(text, "assert pval(lead_cs, v) == A47(v), v",
               "assert pval(lead_cs, v) == A48(v), v", 1)
    text = rep(text, 'print("P7b PASS: A47(v) closed form 2v^3(v+1)^42-(v+1)^45-v^45, 14 values")',
               'print("P7b PASS: A48(v) closed form 2v^3(v+1)^43-(v+1)^46-v^46, 14 values")', 1)

    # 6. P6 VSTAR-A block
    text = rep(text, "assert A47(3) < 0 < A47(4), (A47(3), A47(4))",
               "assert A48(3) < 0 < A48(4), (A48(3), A48(4))", 1)
    text = rep(text,
               'print("P6 PASS: A47(3) = ", A47(3), "< 0 < A47(4) = ", A47(4),\n'
               '          "-> v*(46) = 4, VSTAR-A 33rd consecutive hit")',
               'print("P6 PASS: A48(3) = ", A48(3), "< 0 < A48(4) = ", A48(4),\n'
               '          "-> v*(47) = 4, VSTAR-A 34th consecutive hit")', 1)
    text = rep(text, "assert A47(2) == -11 * 3**42 - 2**45",
               "assert A48(2) == -11 * 3**43 - 2**46", 1)
    text = rep(text, "assert A47(3) == -10 * 4**42 - 3**45",
               "assert A48(3) == -10 * 4**43 - 3**46", 1)
    text = rep(text, 'print("P6b PASS: closed values A47(2), A47(3)")',
               'print("P6b PASS: closed values A48(2), A48(3)")', 1)

    # 7. P8 D^48 block
    text = rep(text, "    F47 = F46 * 47\n", "    F48 = F47 * 48\n", 1)
    text = rep(text, "assert dNum(4, v, 47) == F47 * A47(v), v",
               "assert dNum(4, v, 48) == F48 * A48(v), v", 1)
    text = rep(text, "assert dNum(9, v, 47) == dNum(4, v, 47)",
               "assert dNum(9, v, 48) == dNum(4, v, 48)", 1)
    text = rep(text, 'print("P8 PASS: D^47 NumL47 = 47! * A47(v), 47! =", F47)',
               'print("P8 PASS: D^48 NumL47 = 48! * A48(v), 48! =", F48)', 1)

    # 8. P1 e(v) predictions
    text = rep(text, "for v, pred in ((2, 108), (3, 285)):",
               "for v, pred in ((2, 110), (3, 292)):", 1)

    # 9. P2 m(v) predictions + k-range widening
    text = rep(text, "for v, pred in ((2, 38), (3, 43)):",
               "for v, pred in ((2, 39), (3, 44)):", 1)
    text = rep(text, "range(48)", "range(49)", 3)
    text = rep(text, "for k in range(m + 1, 48):", "for k in range(m + 1, 49):", 1)

    # 10. P2b print block
    text = rep(text,
               'print("P2b m(2): 46 = 6 mod 8 OUTSIDE the L3 branch years — old L3")\n'
               '    print("    stall law 46-5-floor((46-22)/8) = 38 and K8338 L3-PRIME")\n'
               '    print("    46-5-floor((46-21)/8) = 38 AGREE; the a-7 straight line 39")\n'
               '    print("    takes its FIRST LOSS (the winning law diverges from the")\n'
               '    print("    a-7 line for the first time; 46 is a stall year). m(3) =")\n'
               '    print("    43 = a-3: offset block [38,55] -> -1, 9th year (K8352).")',
               'print("P2b m(2): 47 = 7 mod 8 OUTSIDE the L3 branch years — old L3")\n'
               '    print("    stall law 47-5-floor((47-22)/8) = 39 and K8338 L3-PRIME")\n'
               '    print("    47-5-floor((47-21)/8) = 39 AGREE; the a-7 straight line 40")\n'
               '    print("    takes its SECOND CONSECUTIVE LOSS candidate (46 was the")\n'
               '    print("    first). m(3) = 44 = a-3: offset block [38,55] -> -1,")\n'
               '    print("    10th year (K8352).")', 1)

    # 11. P5 degenerate region
    text = rep(text, "    # P5 degenerate region: tracked points (t,v), t >= 4, v >= 2, tv <= 43",
               "    # P5 degenerate region: tracked points (t,v), t >= 4, v >= 2, tv <= 45", 1)
    text = rep(text,
               "pts = [(t, v) for t in range(4, 45) for v in range(2, 45)\n"
               "           if t * v <= 44 and v >= 2]",
               "pts = [(t, v) for t in range(4, 46) for v in range(2, 46)\n"
               "           if t * v <= 45 and v >= 2]", 1)
    text = rep(text, 'print("P5 degenerate region tv <= 44: %d points (predicted 55)" % len(pts))',
               'print("P5 degenerate region tv <= 45: %d points (predicted 58)" % len(pts))', 1)
    text = rep(text, "assert len(pts) == 55, len(pts)", "assert len(pts) == 58, len(pts)", 1)
    text = rep(text,
               "new44 = [(t, v) for (t, v) in pts if t * v == 44]\n"
               "    assert new44 == [(4, 11), (11, 4), (22, 2)], new44",
               "new45 = [(t, v) for (t, v) in pts if t * v == 45]\n"
               "    assert new45 == [(5, 9), (9, 5), (15, 3)], new45", 1)
    text = rep(text,
               'print("   tv = 44 new points: %s (predicted [(4,11),(11,4),(22,2)] —"\n'
               '          % (new44,))\n'
               '    print("   a-2 = 44 = 2^2*11 composite, K8334 DEGEN-GROWTH; (2,22) has")\n'
               '    print("   t = 2 < 4 and is OUTSIDE the t >= 4 convention (erratum")\n'
               '    print("   8bab5332), THREE-point growth 52 -> 55)")\n'
               '    print("   below-engine note: all tracked points have t <= %d < e(2) = 108"\n'
               '          % max(t for (t, v) in pts))',
               'print("   tv = 45 new points: %s (predicted [(15,3),(9,5),(5,9)] —"\n'
               '          % (new45,))\n'
               '    print("   a-2 = 45 = 3^2*5 composite, K8334 DEGEN-GROWTH; (3,15) has")\n'
               '    print("   t = 3 < 4 and is OUTSIDE the t >= 4 convention,")\n'
               '    print("   THREE-point growth 55 -> 58, legacy 38 -> 39 ((15,3) only)")\n'
               '    print("   below-engine note: all tracked points have t <= %d < e(2) = 110"\n'
               '          % max(t for (t, v) in pts))', 1)

    # 12. ratio print
    text = rep(text,
               'print("e(3)/e(2) ratio: 285/108 = %.4f (prev 279/105 = %.4f, turn down)" %\n'
               '          (285 / 108, 279 / 105))',
               'print("e(3)/e(2) ratio: 292/110 = %.4f (prev 285/108 = %.4f, turn up candidate)" %\n'
               '          (292 / 110, 285 / 108))', 1)

    # STALE audit: no leftover L(46)-specific tokens outside the docstring
    body = text[text.index("import sys"):]
    for stale in ("NumL46", "NUML46", "A47", "F46", "a47_poly",
                  "(2, 108)", "(3, 285)", "(2, 38)", "(3, 43)", "t * v <= 44",
                  "range(4, 45)", "new44"):
        if stale in body:
            raise SystemExit("STALE token in body: %r" % stale)

    with open(DST, "w", encoding="utf-8") as f:
        f.write(text)
    py_compile.compile(DST, doraise=True)
    print("adapt OK ->", DST, len(text), "bytes")


if __name__ == "__main__":
    main()
