#!/usr/bin/env python3
"""adapt_exitL46.py — machine-generate verify_exitL46_phase.py from
verify_exitL45_phase.py (L(45) -> L(46), a=45 -> a=46).

Protocol (same as adapt_exitL41/42/43/44/45.py): ordered replacement list,
specific reps before general reps, every rep with a measured count assert;
the three data blocks (NUML46_TPOLY table, A47_CS line, A47 def) are
regenerated from the independent constructor build_NumL_a(46) (K8303 G6
lineage) and spliced. STRUCTURAL CHANGES at a=46 (the TRIPLE FRONT-EVENT
YEAR — the second observed triple after a=43):
  (S1) G4 k_lo nest: the k_lo=12 dead branch FIRES FOR THE FIRST TIME
        with v=2 (the every-3 advance line 34, 37, 40, 43, 46) — a NEW
        k_lo=13 dead branch is added one level deeper for the a=49
        advance; the k_lo=8 selector NARROWS from "assert v in (2, 3)"
        to "assert v == 3" (v=2 has left the 8-level class).
  (S2) G3 equality lattice: v=4 DEEPENS to the 6-POINT seed {0..5} —
        the t-deepening chain reaches d_5 for the FIRST time (d_5(4) = 0,
        a NEW equality assert, D_K_CS[5] used for the first time;
        CHECKS 17 -> 19) and v=8 ADVANCES to the two-point front {0,1}
        (d_1(8) = 0, a NEW equality assert; the d_1 equality set EXTENDS
        to the FIVE-VALUE {4,5,6,7,8}, d_1 positivity from v = 9).
  (S3) positivity selectors: d_1 from 9, d_5 from 5 (new level), others
        KEPT (d_0 from 11, d_2 from 7, d_3 from 6, d_4 from 5).
  (S4) ascending corroboration: v=4 flat through t=9 (lo 9 -> 10, a new
        Num(9,4) = 0 assert); v=8 joins the two-point class (v in
        (7, 8), lo = 6); the seed tuple (4..10) is KEPT.
Constructor-confirmed facts embedded below (extracted 2027-01-01, this
session, from build_NumL_a(46); NOT trusted from any handoff — the 0225z
predict_L46.py advance run (92d0b6af) was confirmed point-by-point by the
fresh claim-first precheck_L46.py of this lane (0225z), ALL PASS, zero
REFUTED):
  t^1 coefficient = -46! (sign FLIPS from L(45)'s +45! — the alternating
    rule L(44) -44!, L(45) +45!, L(46) -46!)
  47! = 258623241511168180642964355153611979969197632389120000000000
  A47(2) = -11*3^42 - 2^45 = -1203608915631008040131
  A47(3) = -10*4^42 - 3^45 = -193431085451047218786686803
  A47(4) = 3*5^42 - 4^45 = 680883086290410798161380172651 > 0
  lead: 46 elements, v^45 coeff 0, v^44 coeff 39 (= a-7), v^0 coeff -1
  e(2) = 108, e(3) = 285, m(2) = 38, m(3) = 43
"""
import re
import importlib.util
from math import factorial

SPEC = importlib.util.spec_from_file_location("pc46", "precheck_L46.py")
PC = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PC)

SRC_PATH = "../exitL45/verify_exitL45_phase.py"
DST_PATH = "verify_exitL46_phase.py"

# ---------------------------------------------------------- data blocks ---
tab46 = PC.build_NumL_a(46)
assert len(tab46) == 48, len(tab46)
assert tab46[0] == [0]
assert tab46[1] == [-factorial(46), 0], tab46[1]         # t^1 = -46!
F47 = factorial(47)
assert F47 == 258623241511168180642964355153611979969197632389120000000000
lead = tab46[47]
assert len(lead) == 46 and lead[45] == 0 and lead[44] == 39 and lead[0] == -1
A47v = lambda v: PC.pval(lead, v)
assert A47v(2) == -11 * 3**42 - 2**45 == -1203608915631008040131
assert A47v(3) == -10 * 4**42 - 3**45 == -193431085451047218786686803
assert A47v(4) == 3 * 5**42 - 4**45 == 680883086290410798161380172651
assert A47v(3) < 0 < A47v(4)
# cross-check formatting functions against the L(45) embedded blocks
src45 = open(SRC_PATH).read()
tab45 = PC.build_NumL_a(45)


def fmt_table(name, tab):
    lines = [name + " = ["]
    for k, row in enumerate(tab):
        lines.append("    [" + ", ".join(str(c) for c in row) + "],  # t^%d" % k)
    lines.append("]")
    return "\n".join(lines)


def fmt_A(cs, name):
    terms = []
    for p in range(len(cs) - 2, -1, -1):
        terms.append("(%d)*v**%d" % (cs[p], p))
    lines = ["def %s(v):" % name, "    return ("]
    for i in range(0, len(terms), 6):
        chunk = " + ".join(terms[i:i + 6])
        if i + 6 < len(terms):
            lines.append("            " + chunk + " +")
        else:
            lines.append("            " + chunk + ")")
    return "\n".join(lines)


m_old_tab = re.search(r"(NUML45_TPOLY = \[\n.*?\n\])\n", src45, re.S)
assert fmt_table("NUML45_TPOLY", tab45) == m_old_tab.group(1), "table fmt mismatch"
m_old_A = re.search(r"def A46\(v\):\n    return \(\n(.*?)\)\n\ndef pval", src45, re.S)
assert fmt_A(tab45[46], "A46") == "def A46(v):\n    return (\n" + m_old_A.group(1) + ")", "A fmt mismatch"

NEW_TABLE = fmt_table("NUML46_TPOLY", tab46)
NEW_ADEF = fmt_A(lead, "A47")
NEW_ACS = ("# A47_CS: v^0..v^45 (published convention: v^{a-1} coefficient 0 kept\n"
           "# at the tail, 46 elements) — identical to NUML46_TPOLY[47].\n"
           "A47_CS = [" + ", ".join(str(c) for c in lead) + "]   # v^0..v^45 (v^45 coeff 0)")

# ---------------------------------------------------------- docstring -----
NEW_DOC = '''"""verify_exitL46_phase.py — CAPS cross-divisor m=4 row L(46)=(46,1), d=2 side:
the THIRTY-NINTH finite-v PHASE-TRANSITION EXIT theorem EXITL46-P. L(46)
exits for v in [2,3] with e(v) = 108, 285 and NEVER EXITS for v >= 4
(below-Phi(5) for every t >= 4). Thirty-ninth instance; the boundary
REPEATS at v=4 for the TWENTY-EIGHTH time — the 2-element finite class is
maintained thirty-three times in a row (support 39 instances, a=8..46).
THIRTY-THIRD CONSECUTIVE VSTAR-A HIT (v_A(a) = 4 for all a >= 18, K8310;
the lead side is UNIVERSALLY PROVED by VSTAR-A-LEAD-COMPLETE, ad7f4f1b —
the b-side run here extends the observation to 33).
TRIPLE FRONT-EVENT YEAR (the SECOND observed triple after a=43;
observation law, unproven): v=2 ADVANCES to the 12-LEVEL front {0..11}
(k_lo=12 FIRST FIRING — the every-3 line 34, 37, 40, 43, 46; next
advance a=49 — the k_lo=13 dead branch fires there), v=4 DEEPENS to the
6-POINT seed {0..5} (the t-deepening chain reaches d_5 for the FIRST
time; the every-5 line 36, 41, 46; next deepening a=51) and v=8 ADVANCES
to the two-point front {0,1} (the FIRST v=8 two-point year, predicted at
a=45; the d_1 equality set EXTENDS to the FIVE-VALUE {4,5,6,7,8}). All
other fronts KEPT: v=3 KEEPS the 8-LEVEL front {0..7} (k_lo=8 SECOND
year after the FIRST FIRING at a=45; the every-4 line 29, 33, 37, 41,
45; next advance a=49); v=5 KEEPS {0,1,2,3} (FOURTH v=5 four-point
year); v=6 KEEPS {0,1,2} (FOURTH v=6 three-point year); v=7 KEEPS {0,1}
(SIXTH v=7 two-point instance; the every-8 line 33, 41, next advance
a=49); v=9 KEEPS its seed {0} (SIXTH v=9 instance year, seed(9) = 41 =
4*9+5); v=10 KEEPS its seed {0} (SECOND v=10 instance year, seed(10) =
45 = 4*10+5); v=11 is on the POSITIVE side, untracked (d_0(4,11) > 0,
seed(11) = 49 = 4*11+5).
OBSERVATIONS AT a=46 (0225z predict 92d0b6af: ALL targets CONFIRMED by
the fresh claim-first precheck_L46 (0225z lane), zero REFUTED): the d_0
equality set KEEPS the SEVEN-VALUE {4,5,6,7,8,9,10} (positivity from
v = 11); d_1 equality EXTENDS to the FIVE-VALUE {4,5,6,7,8} (positivity
from v = 9); d_2 equality KEEPS {4,5,6} (positivity from v = 7); d_3
equality KEEPS {4,5} (positivity from v = 6); d_4 equality KEEPS {4}
(positivity from v = 5); d_5 equality {4} NEW (positivity from v = 5).
Num(4,2) = Num(4,3) = 0 seeds both finite single crossings from
equality at t=4. e(2) = 108 (+3 — the +3/+2 alternation from a=40 holds
SEVEN consecutive terms: 40:+3, 41:+2, 42:+3, 43:+2, 44:+3, 45:+2,
46:+3; observation law unproven). e(3) = 285 (previous 279, +6 — EXACTLY
the K8348/K8352 closed form e(3)(a) = 260 + 32*floor((a-43)/5) + r(a mod
5), r = {3: 6, 4: 12, 0: 19, 1: 25, 2: 32}; r(1) = 25 — the SIXTH
consecutive out-of-sample hit). Final sequential ratio e(3)/e(2) =
285/108 = 2.6389 (TURNING DOWN from 2.6571). m(2) = 38 — THE STALL YEAR
(46 = 6 mod 8, OUTSIDE the L3 branch years): the old law
a-5-floor((a-22)/8) = 46-5-3 = 38 and the K8338 L3-PRIME
a-5-floor((a-21)/8) = 46-5-3 = 38 AGREE, and the a-7 straight line 39
takes its FIRST LOSS (the winning law diverges from the a-7 line for
the first time; 46 is a stall year). m(3) = 43 = a-3 — NINTH year on
the a-3 line (the 2010z K8352 offset-block model [38,55] -> -1).
A47(3) = -193431085451047218786686803 < 0 < A47(4) =
680883086290410798161380172651 (sign flip stays at v=4). Degenerate
region tv <= 44: THREE-POINT GROWTH — the ALL-v tracked set (K8323
lesson) grows from FIFTY-TWO to FIFTY-FIVE points exactly as the K8334
DEGEN-GROWTH law predicts for the COMPOSITE a-2 = 44 = 2^2*11 (new
points (4,11), (11,4), (22,2); (2,22) has t = 2 < 4 and is OUTSIDE the
t >= 4 convention, erratum 8bab5332); the legacy v in {2,3,4} subset
grows from THIRTY-SIX to THIRTY-EIGHT points.

THEOREM EXITL46-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L46) = 57 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-46)C(N-1,t-1)
             - 2C(N-46,t) - (t-1)C(N-46,t-1)            (raw, 3 base levels)
    V*D* = C(N-46,t-1)*NumL46 + 57*D*,  D* = t(tv)(tv-1)...(tv-44) > 0
    NumL46 = A47(v) t^47 + ... (degree 47 in t; closed form below)
    A47(v) = 2v^3(v+1)^42 - (v+1)^45 - v^45
           = 39*v**44 + ... (machine-embedded expanded form, G2-checked)
    A47 < 0 for v in [2,3], A47 > 0 for v >= 4.  D^47 NumL46 = 47!*A47(v).

  (a) Lemma U46-up (v >= 4): d_k(v) := D^k NumL46(4,v) > 0 for k =
      6..47 and d_0, d_1, d_2, d_3, d_4, d_5 >= 0 with equality ONLY at
      v=4 (d_0 = d_1 = d_2 = d_3 = d_4 = d_5 = 0 — the 6-point
      t-deepened seed Num(4,4) = Num(5,4) = Num(6,4) = Num(7,4) =
      Num(8,4) = Num(9,4) = 0, TWENTY-FIRST deepened instance, FIRST
      year of the FIRST 6-point seed), at v=5 (d_0 = d_1 = d_2 = d_3 =
      0 — the FOURTH v=5 four-point year, Num(4,5) = Num(5,5) =
      Num(6,5) = Num(7,5) = 0), at v=6 (d_0 = d_1 = d_2 = 0 — the
      FOURTH v=6 three-point year, Num(4,6) = Num(5,6) = Num(6,6) =
      0), at v=7 (d_0 = d_1 = 0 — the SIXTH v=7 two-point instance,
      seed(7) = 33), at v=8 (d_0 = d_1 = 0 — the FIRST v=8 two-point
      year, seed(8) = 37 = 4*8+5), at v=9 (d_0 = 0 — the SIXTH v=9 seed
      year, seed(9) = 41 = 4*9+5) and at v=10 (d_0 = 0 — the SECOND
      v=10 seed year, seed(10) = 45 = 4*10+5, SEED-T); D^47 =
      47!*A47(v) > 0. Ascending induction => NumL46 non-negative and
      strictly increasing from t=10 (v=4) / t=8 (v=5) / t=7 (v=6) /
      t=6 (v=7 and the NEWLY ADVANCED v=8) / t=5 (v >= 9, including
      the kept v=9, v=10 seeds) => V >= 57 => below for ALL t >= 4.
      NEVER EXIT.
  (b) Lemma U46-down (v in [2,3]): m(2) = 38 (THE STALL YEAR 46 = 6
      mod 8 — both L3 laws AGREE at 38, the a-7 straight line 39 takes
      its FIRST LOSS), m(3) = 43 = a-3 (NINTH year on the a-3 line,
      2010z K8352 offset model). Descending induction above m; single
      crossings below. NumL46 >= 0 <=> [4, e_num(v)]. Zero fronts: v=2
      ADVANCES to the 12-level {0..11} (k_lo = 12, FIRST FIRING; next
      every-3 advance a=49), v=3 KEEPS the 8-level {0..7} (k_lo = 8,
      SECOND year — the every-4 advance line 29, 33, 37, 41, 45; next
      a=49); both seed single crossings from equality at t=4.
  (c) Assembly: chain R(t) = C(N-46,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H46(t,v) = (tv-45)t^45 - (t+1)(t+2)^45
      >= 0; base C > 56 D* at t0 => NOT beyond; window scanned.
      below <=> [4,e(v)].
  (d) Lead structure: A47(v) = A_a(v), a=46 in the K8303 general ladder
      lead lemma (v^{a-2} coefficient a-7 = 39); hardcoded table
      cross-checked against build_NumL_a(46).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^47 constant + t^47 lead + t^0 zero; G3 U46-up (v >= 4,
with the d_0(4)/d_0(5)/d_0(6)/d_0(7)/d_0(8)/d_0(9)/d_0(10) = 0,
d_1(4)/d_1(5)/d_1(6)/d_1(7)/d_1(8) = 0, d_2(4)/d_2(5)/d_2(6) = 0,
d_3(4)/d_3(5) = 0, d_4(4) = 0 and d_5(4) = 0 equality-seed exceptions —
the TRIPLE FRONT-EVENT YEAR: the d_1 set EXTENDS to {4..8} with the v=8
advance and the d_5 set {4} is NEW with the v=4 6-point deepening, every
other equality set is KEPT from a=45); G4 U46-down (v in [2,3], v=2
ADVANCES to the 12-level front k_lo=12 — FIRST FIRING (the every-3 line
34, 37, 40, 43, 46; the k_lo=13 dead branch fires at the a=49 advance),
v=3 KEEPS the 8-level front k_lo=8 — SECOND year (the every-4 line 29,
33, 37, 41, 45)) + chain H46; G5 assembly + phase-boundary contrast;
G6 lead structure (A47 sign grid, closed values A_a(2), A_a(3),
v^{a-1}=0, v^{a-2} = a-7 = 39).

Standard library only. Exact integer arithmetic throughout.
Conventions (K8069/K8086/K8287): t >= 4, w >= 4, N = t(w-1),
below <=> B < Phi(5) <=> V >= 1 (proposition delta_5).
"""'''

# --------------------------------------------- phase 1: splices ----------
src = src45
i = src.index('"""verify_exitL45_phase.py')
j = src.index('"""', i + 10) + 3
assert src[i:j].count('"""') == 2
src = src[:i] + NEW_DOC + src[j:]


def splice_regex(pat_str, new, cnt, label, flags=0):
    global src
    pat = re.compile("(" + pat_str + ")", flags)
    ms = pat.findall(src)
    assert len(ms) == cnt, (label, len(ms), cnt)
    src = pat.sub(new.replace("\\", "\\\\") + "\n", src, count=cnt)


# B1: NUML45_TPOLY table -> NUML46_TPOLY
splice_regex(r"NUML45_TPOLY = \[\n.*?\n\]", NEW_TABLE, 1, "B1 table", re.S)

# B2: A46_CS comment block + line -> A47_CS
splice_regex(r"# A46_CS: v\^0\.\.v\^44.*?# v\^0\.\.v\^44 \(v\^44 coeff 0\)",
             NEW_ACS, 1, "B2 A47_CS", re.S)

# B3: def A46 -> def A47 (expanded constructor output; the pattern ends
# at the def's closing paren newline, so "def pval" is untouched)
splice_regex(r"def A46\(v\):\n    return \(\n.*?\)\n",
             NEW_ADEF, 1, "B3 A47 def", re.S)

# ------------------------------------------------- phase 3: comment blocks --
def splice_block(start_pat, end_pat, new, label):
    global src
    pat = re.compile("(" + start_pat + ".*?" + end_pat + ")\n", re.S)
    ms = pat.findall(src)
    assert len(ms) == 1, (label, len(ms))
    src = pat.sub(new.replace("\\", "\\\\") + "\n", src, count=1)


# C-G3: universal-positivity comment block
NEW_G3COMMENT = """    # universal positivity for v >= 4 (sound dominance bound + grid); the
    # a=46 TRIPLE FRONT-EVENT YEAR (0225z predict 92d0b6af, fresh
    # claim-first precheck_L46 ALL PASS, 0225z lane) for the equality
    # structure: d_0 equality set KEEPS the SEVEN-VALUE {4,5,6,7,8,9,10}
    # (positivity from v = 11); d_1 equality EXTENDS to the FIVE-VALUE
    # {4,5,6,7,8} (v=8 ADVANCES to the two-point seed {0,1}, FIRST v=8
    # two-point year, seed(8) = 37 = 4*8+5; d_1 positivity from v = 9);
    # the v=5 front KEEPS the 4-point seed {0,1,2,3} (d_1(5) = d_2(5) =
    # d_3(5) = 0, Num(4,5) = Num(5,5) = Num(6,5) = Num(7,5) = 0, FOURTH
    # v=5 four-point year — d_3 positivity from v = 6); the v=6 front
    # KEEPS the 3-point seed {0,1,2} (d_1(6) = d_2(6) = 0, Num(4,6) =
    # Num(5,6) = Num(6,6) = 0, FOURTH v=6 three-point year — d_2
    # positivity from v = 7); the v=4 front DEEPENS to the 6-point seed
    # {0,1,2,3,4,5} (d_1(4) = d_2(4) = d_3(4) = d_4(4) = d_5(4) = 0,
    # Num(4,4) = Num(5,4) = Num(6,4) = Num(7,4) = Num(8,4) = Num(9,4)
    # = 0, TWENTY-FIRST deepened instance, FIRST year of the FIRST
    # 6-point seed; d_5 equality FIRST year, positivity from v = 5; d_4
    # positivity from v = 5); v=7 KEEPS {0,1} (d_1(7) = 0, SIXTH v=7
    # two-point instance); v=9 KEEPS its seed {0} (d_0(9) = 0, SIXTH
    # v=9 instance, seed(9) = 41); v=10 KEEPS its seed {0} (d_0(10) =
    # 0, SECOND v=10 instance, seed(10) = 45)"""
splice_block(r"    # universal positivity for v >= 4",
             r"seed\(9\) = 41\)", NEW_G3COMMENT, "G3 comment")

# C-ASC: ascending corroboration comment block
NEW_ASCCOMMENT = """    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 DEEPENS to the SIX-point equality Num(4,4) = Num(5,4) =
    # Num(6,4) = Num(7,4) = Num(8,4) = Num(9,4) = 0 — twenty-first
    # deepened instance, FIRST year of the FIRST 6-point seed: flat at
    # t=5,6,7,8,9, strictly increasing from t=10; v=5 KEEPS the
    # four-point seed Num(4,5) = Num(5,5) = Num(6,5) = Num(7,5) = 0,
    # strictly increasing from t=8; v=6 KEEPS the three-point seed
    # Num(4,6) = Num(5,6) = Num(6,6) = 0, strictly increasing from t=7;
    # v=7 and the NEWLY ADVANCED v=8 KEEP the two-point seed Num(4,7) =
    # Num(5,7) = 0, Num(4,8) = Num(5,8) = 0, strictly increasing from
    # t=6; v=9 (sixth year) and v=10 (second year) keep Num(4,v) = 0,
    # strictly increasing from t=5)"""
splice_block(r"    # ascending corroboration:",
             r"t=5\)", NEW_ASCCOMMENT, "ASC comment")

# C-G4: m(v)-structure comment block
NEW_G4COMMENT = """        # (1) m(v) structure (zero fronts at a=46, the TRIPLE
        # FRONT-EVENT YEAR: v=2 ADVANCES to the 12-LEVEL front
        # {0,..,11} (k_lo=12 FIRST FIRING — the every-3 line 34, 37,
        # 40, 43, 46; next advance a=49 — the k_lo=13 dead branch
        # fires there) and v=4 DEEPENS to the 6-POINT seed {0,..,5}
        # (the t-deepening chain reaches d_5 for the FIRST time) and
        # v=8 ADVANCES to the two-point front {0,1} (the FIRST v=8
        # two-point year, predicted at a=45): v=3 KEEPS the 8-LEVEL
        # front {0,..,7} (k_lo=8 SECOND year — the every-4 line 29,
        # 33, 37, 41, 45; next advance a=49); Num(4,v) = 0 for both
        # seeds the single crossing Num >= 0 on [4, e] from equality
        # at t=4; m(3) = 43 = a-3 is the NINTH year on the a-3 line
        # (2010z K8352 offset model)"""
splice_block(r"        # \(1\) m\(v\) structure",
             r"offset model\)", NEW_G4COMMENT, "G4 comment")

# ------------------------------------------- phase 4: structural changes ---
# S4a: G3 equality-assert wording block (17 -> 19 asserts; the d_1(8)
# and d_5(4) asserts are NEW — v=8 ADVANCES to {0,1} and v=4 DEEPENS to
# the 6-point seed {0..5})
G3FIRST_OLD = '''    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 5-point deepened seed {0,1,2,3,4} KEPT, TWENTIETH deepened instance, FIFTH year)"
    assert pval(D_K_CS[0], 5) == 0, "d0(5) must be 0 (v=5 front {0,1,2,3} KEPT, THIRD v=5 four-point year)"
    assert pval(D_K_CS[0], 6) == 0, "d0(6) must be 0 (v=6 front {0,1,2} KEPT, THIRD v=6 three-point year)"
    assert pval(D_K_CS[0], 7) == 0, "d0(7) must be 0 (v=7 front {0,1} KEPT, FIFTH v=7 two-point instance: seed(7)=33)"
    assert pval(D_K_CS[0], 8) == 0, "d0(8) must be 0 (v=8 KEEPS its seed {0}, NINTH v=8 instance year: seed(8)=37=4*8+5)"
    assert pval(D_K_CS[0], 9) == 0, "d0(9) must be 0 (v=9 KEEPS its seed {0}, FIFTH v=9 instance year: seed(9)=41=4*9+5, SEED-T)"
    assert pval(D_K_CS[0], 10) == 0, "d0(10) must be 0 (v=10 SOWS its seed {0}, FIRST v=10 instance year: seed(10)=45=4*10+5, SEED-T)"
    assert pval(D_K_CS[1], 4) == 0, "d1(4) must be 0 (v=4 front {0,1,2,3,4} KEPT, first t-deepening of the 5-point seed)"
    assert pval(D_K_CS[1], 5) == 0, "d1(5) must be 0 (v=5 front {0,1,2,3} KEPT, THIRD v=5 four-point year)"
    assert pval(D_K_CS[1], 6) == 0, "d1(6) must be 0 (v=6 front {0,1,2} KEPT, THIRD v=6 three-point year)"
    assert pval(D_K_CS[1], 7) == 0, "d1(7) must be 0 (v=7 front {0,1} KEPT, FIFTH v=7 two-point instance)"
    assert pval(D_K_CS[2], 4) == 0, "d2(4) must be 0 (v=4 front {0,1,2,3,4} KEPT, second t-deepening)"
    assert pval(D_K_CS[2], 5) == 0, "d2(5) must be 0 (v=5 front {0,1,2,3} KEPT, THIRD v=5 four-point year, second t-deepening)"
    assert pval(D_K_CS[2], 6) == 0, "d2(6) must be 0 (v=6 front {0,1,2} KEPT, THIRD v=6 three-point year, second t-deepening)"
    assert pval(D_K_CS[3], 4) == 0, "d3(4) must be 0 (v=4 front {0,1,2,3,4} KEPT, third t-deepening)"
    assert pval(D_K_CS[3], 5) == 0, "d3(5) must be 0 (v=5 front {0,1,2,3} KEPT, THIRD v=5 four-point year, third t-deepening)"
    assert pval(D_K_CS[4], 4) == 0, "d4(4) must be 0 (v=4 front {0,1,2,3,4} KEPT, FOURTH t-deepening — FIFTH d_4 equality year, 5-point seed)"
    CHECKS[0] += 17
'''
G3FIRST_NEW = '''    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 6-point deepened seed {0,1,2,3,4,5} DEEPENED, TWENTY-FIRST deepened instance, FIRST year of the 6-point seed)"
    assert pval(D_K_CS[0], 5) == 0, "d0(5) must be 0 (v=5 front {0,1,2,3} KEPT, FOURTH v=5 four-point year)"
    assert pval(D_K_CS[0], 6) == 0, "d0(6) must be 0 (v=6 front {0,1,2} KEPT, FOURTH v=6 three-point year)"
    assert pval(D_K_CS[0], 7) == 0, "d0(7) must be 0 (v=7 front {0,1} KEPT, SIXTH v=7 two-point instance: seed(7)=33)"
    assert pval(D_K_CS[0], 8) == 0, "d0(8) must be 0 (v=8 ADVANCES to the two-point front {0,1}, FIRST v=8 two-point year: seed(8)=37=4*8+5)"
    assert pval(D_K_CS[0], 9) == 0, "d0(9) must be 0 (v=9 KEEPS its seed {0}, SIXTH v=9 instance year: seed(9)=41=4*9+5)"
    assert pval(D_K_CS[0], 10) == 0, "d0(10) must be 0 (v=10 KEEPS its seed {0}, SECOND v=10 instance year: seed(10)=45=4*10+5, SEED-T)"
    assert pval(D_K_CS[1], 4) == 0, "d1(4) must be 0 (v=4 front {0,1,2,3,4,5} DEEPENED, first t-deepening of the 6-point seed)"
    assert pval(D_K_CS[1], 5) == 0, "d1(5) must be 0 (v=5 front {0,1,2,3} KEPT, FOURTH v=5 four-point year)"
    assert pval(D_K_CS[1], 6) == 0, "d1(6) must be 0 (v=6 front {0,1,2} KEPT, FOURTH v=6 three-point year)"
    assert pval(D_K_CS[1], 7) == 0, "d1(7) must be 0 (v=7 front {0,1} KEPT, SIXTH v=7 two-point instance)"
    assert pval(D_K_CS[1], 8) == 0, "d1(8) must be 0 (v=8 ADVANCES to the two-point front {0,1}, FIRST v=8 two-point year)"
    assert pval(D_K_CS[2], 4) == 0, "d2(4) must be 0 (v=4 front {0,1,2,3,4,5} DEEPENED, second t-deepening)"
    assert pval(D_K_CS[2], 5) == 0, "d2(5) must be 0 (v=5 front {0,1,2,3} KEPT, FOURTH v=5 four-point year, second t-deepening)"
    assert pval(D_K_CS[2], 6) == 0, "d2(6) must be 0 (v=6 front {0,1,2} KEPT, FOURTH v=6 three-point year, second t-deepening)"
    assert pval(D_K_CS[3], 4) == 0, "d3(4) must be 0 (v=4 front {0,1,2,3,4,5} DEEPENED, third t-deepening)"
    assert pval(D_K_CS[3], 5) == 0, "d3(5) must be 0 (v=5 front {0,1,2,3} KEPT, FOURTH v=5 four-point year, third t-deepening)"
    assert pval(D_K_CS[4], 4) == 0, "d4(4) must be 0 (v=4 front {0,1,2,3,4,5} DEEPENED, FOURTH t-deepening — SIXTH d_4 equality year)"
    assert pval(D_K_CS[5], 4) == 0, "d5(4) must be 0 (v=4 front {0,1,2,3,4,5} DEEPENED, FIFTH t-deepening — FIRST d_5 equality year, the FIRST 6-point seed)"
    CHECKS[0] += 19
'''

# ------------------------------------------------------ phase 5: rep list --
def rep(old, new, cnt, label):
    global src
    n = src.count(old)
    assert n == cnt, (label, n, cnt)
    src = src.replace(old, new)


R = [
    # --- structural changes FIRST (S1/S2/S3/S4) ---
    # S1: G4 k_lo nest — the level-12 dead branch is NEW (v=2 advances to
    # the 12-level front {0..11}; the old k_lo=12 dead branch now FIRES
    # and a k_lo=13 dead branch is added for the a=49 advance)
    ("                                                    if dNum(4, v, 11) == 0:\n"
     "                                                        assert v == 2, (v, 11)\n"
     "                                                        k_lo = 12\n"
     "                                                    else:",
     "                                                    if dNum(4, v, 11) == 0:\n"
     "                                                        if dNum(4, v, 12) == 0:\n"
     "                                                            assert v == 2, (v, 12)\n"
     "                                                            k_lo = 13\n"
     "                                                        else:\n"
     "                                                            assert v == 2, (v, 11)\n"
     "                                                            k_lo = 12\n"
     "                                                    else:", 1, "S1 k_lo=13 dead branch"),
    # S1b: k_lo=8 selector narrows (v=2 has left the 8-level class)
    ("assert v in (2, 3), (v, 7)", "assert v == 3, (v, 7)", 1, "S1b k_lo=8 selector narrows"),
    # S2b: bare equality asserts — d_1(8) and d_5(4) inserted
    ("    assert pval(D_K_CS[1], 7) == 0\n    assert pval(D_K_CS[2], 4) == 0",
     "    assert pval(D_K_CS[1], 7) == 0\n    assert pval(D_K_CS[1], 8) == 0\n    assert pval(D_K_CS[2], 4) == 0",
     1, "S2b bare d1(8) assert inserted"),
    ("    assert pval(D_K_CS[4], 4) == 0\n    for v in range(11, 2001):",
     "    assert pval(D_K_CS[4], 4) == 0\n    assert pval(D_K_CS[5], 4) == 0\n    for v in range(11, 2001):",
     1, "S2b bare d5(4) assert inserted"),
    # S3: positivity selectors — d_1 from 9, d_5 from 5 (new level)
    ("positive_forall_ge(D_K_CS[k], 8 if k == 1 else (7 if k == 2 else (6 if k == 3 else (5 if k == 4 else 4))))",
     "positive_forall_ge(D_K_CS[k], 9 if k == 1 else (7 if k == 2 else (6 if k == 3 else (5 if k == 4 else (5 if k == 5 else 4)))))",
     1, "S3 positivity selector"),
    ("for v in range(8 if k == 1 else (7 if k == 2 else (6 if k == 3 else (5 if k == 4 else 4))), 2001):",
     "for v in range(9 if k == 1 else (7 if k == 2 else (6 if k == 3 else (5 if k == 4 else (5 if k == 5 else 4)))), 2001):",
     1, "S3 grid selector"),
    # S4: ASC — v=4 flat through t=9 (lo 9 -> 10); v=8 joins the two-point class
    ("            assert NumL45(8, v) == 0, v\n            prev = NumL45(8, v)\n            lo = 9",
     "            assert NumL45(8, v) == 0, v\n            assert NumL45(9, v) == 0, v\n            prev = NumL45(9, v)\n            lo = 10",
     1, "S4 ASC v=4 lo 9->10"),
    ("        elif v == 7:", "        elif v in (7, 8):", 1, "S4 ASC v=8 joins two-point class"),
    # below_fast block (Pascal form const a+10 = 56, N-46)
    ("# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 55 D* >= 0\ndef below_fast(t, v):\n    N = t * (v + 1)\n    return C(N - 45, t - 1) * NumL45(t, v) + 55 * Dstar(t, v) >= 0",
     "# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 56 D* >= 0\ndef below_fast(t, v):\n    N = t * (v + 1)\n    return C(N - 46, t - 1) * NumL46(t, v) + 56 * Dstar(t, v) >= 0", 1, "below_fast"),
    # H45_cs -> H46_cs block
    ("# H45(t, v) = (tv-44)t^44 - (t+1)(t+2)^44 as t-poly at fixed v (ascending)\ndef H45_cs(v):\n    h = [0]*46\n    b44 = [comb(44, j) * 2**(44 - j) for j in range(45)]   # (t+2)^44\n    for j in range(45):\n        h[j + 1] += b44[j]\n        h[j] += b44[j]\n    cs = [0]*46\n    cs[45] += v\n    cs[44] += -44\n    for j in range(46):\n        cs[j] -= h[j]\n    return cs",
     "# H46(t, v) = (tv-45)t^45 - (t+1)(t+2)^45 as t-poly at fixed v (ascending)\ndef H46_cs(v):\n    h = [0]*47\n    b45 = [comb(45, j) * 2**(45 - j) for j in range(46)]   # (t+2)^45\n    for j in range(46):\n        h[j + 1] += b45[j]\n        h[j] += b45[j]\n    cs = [0]*47\n    cs[46] += v\n    cs[45] += -45\n    for j in range(47):\n        cs[j] -= h[j]\n    return cs", 1, "H46_cs"),
    ("DEFS = (1, 45)", "DEFS = (1, 46)", 1, "DEFS"),
    ("    return (56 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)\n            - 2 * C(N - 1, t) - (t - 45) * C(N - 1, t - 1)\n            - 2 * C(N - 45, t) - (t - 1) * C(N - 45, t - 1))",
     "    return (57 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)\n            - 2 * C(N - 1, t) - (t - 46) * C(N - 1, t - 1)\n            - 2 * C(N - 46, t) - (t - 1) * C(N - 46, t - 1))", 1, "V_raw"),
    ('"""Raw 3-base-level closed form of V(L45)."""',
     '"""Raw 3-base-level closed form of V(L46)."""', 1, "V_raw doc"),
    ("# ------------------------------------------------ L(45) machinery ----------",
     "# ------------------------------------------------ L(46) machinery ----------", 1, "machinery hdr"),
    ("    for i in range(44):", "    for i in range(45):", 1, "Dstar range"),
    ('"""D^k NumL45 at t via binomial sum (k <= 46)."""',
     '"""D^k NumL46 at t via binomial sum (k <= 47)."""', 1, "dNum doc"),
    ("    for k in range(46, -1, -1):", "    for k in range(47, -1, -1):", 1, "NumL46 def range"),
    ("# D_K_CS[k] = d_k(v) = D^k NumL45(4, v) as v-polynomial, k = 0..46.",
     "# D_K_CS[k] = d_k(v) = D^k NumL46(4, v) as v-polynomial, k = 0..47.", 1, "dk comment"),
    ("E_TABLE = {2: 105, 3: 279}", "E_TABLE = {2: 108, 3: 285}", 1, "E_TABLE"),
    ("M_TABLE = {2: 38, 3: 42}", "M_TABLE = {2: 38, 3: 43}", 1, "M_TABLE"),
    ("    for k in range(0, 47):", "    for k in range(0, 48):", 1, "range0_48"),
    ("for v in range(2, 47):", "for v in range(2, 48):", 1, "range2_48"),
    ("for v in range(4, 47):", "for v in range(4, 48):", 1, "range4_48"),
    ("for k in range(1, 47):", "for k in range(1, 48):", 2, "range1_48 bound+grid"),
    ("    for k in range(0, 46):", "    for k in range(0, 47):", 1, "step identity"),
    ("for k in range(47):", "for k in range(48):", 1, "range48 loop"),
    ("for k in range(47)]", "for k in range(48)]", 1, "range48 cs_t"),
    ("    for t in range(45, 56):", "    for t in range(46, 57):", 1, "pascal grid"),
    ("range(m + 1, 47):", "range(m + 1, 48):", 2, "range_m_48"),
    ("    built = build_NumL_a(45)", "    built = build_NumL_a(46)", 1, "built a46"),
    ("    # hardcoded table == independent constructor (build_NumL_a(45), K8303 G6)",
     "    # hardcoded table == independent constructor (build_NumL_a(46), K8303 G6)", 1, "G2 hdr comment"),
    ("            n = N - 45", "            n = N - 46", 1, "G2 n"),
    ("            assert n - t + 1 == t * v - 44, (t, w)", "            assert n - t + 1 == t * v - 45, (t, w)", 1, "G2 n-t+1"),
    ("* NumL45(t, v) + 56 * Ds", "* NumL46(t, v) + 57 * Ds", 1, "G2 rhs const"),
    ("assert pval(NUML45_TPOLY[46], v) == A46(v), v", "assert pval(NUML46_TPOLY[47], v) == A47(v), v", 1, "G2 lead pval"),
    ("assert A46(v) == 2*v**3*(v+1)**41 - (v+1)**44 - v**44, v",
     "assert A47(v) == 2*v**3*(v+1)**42 - (v+1)**45 - v**45, v", 1, "G2 lead closed"),
    ("assert dNum(4, v, 46) == 5502622159812088949850305428800254892961651752960000000000 * A46(v), v",
     "assert dNum(4, v, 47) == 258623241511168180642964355153611979969197632389120000000000 * A47(v), v", 1, "G2 D47 const"),
    ("assert dNum(9, v, 46) == dNum(4, v, 46), v", "assert dNum(9, v, 47) == dNum(4, v, 47), v", 1, "G2 D47 t9"),
    ("    # t^46 lead: A46(v) and its structural form", "    # t^47 lead: A47(v) and its structural form", 1, "G2 lead comment"),
    ("    # D^46 constant", "    # D^47 constant", 1, "G2 D47 comment"),
    ("    # D^46 > 0 for v >= 4", "    # D^47 > 0 for v >= 4", 1, "G3 D47 comment"),
    ("nbA = positive_forall_ge(A46_CS, 4)", "nbA = positive_forall_ge(A47_CS, 4)", 1, "nbA"),
    ('BOUNDS["up_A46_nb"] = nbA', 'BOUNDS["up_A47_nb"] = nbA', 1, "up_A47_nb"),
    ("            assert V_raw(t, w) >= 56, (v, t)", "            assert V_raw(t, w) >= 57, (v, t)", 1, "G3 V>=57"),
    ("assert A46(v) < 0, v", "assert A47(v) < 0, v", 2, "A<0"),
    ("assert A46(v) > 0, v", "assert A47(v) > 0, v", 2, "A>0"),
    ("        hcs = H45_cs(v)", "        hcs = H46_cs(v)", 1, "H46_cs call"),
    ("        # (5) chain: H45 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 55 D* at t0",
     "        # (5) chain: H46 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 56 D* at t0", 1, "G4 chain comment"),
    ("        n0 = t0 * (v + 1) - 45", "        n0 = t0 * (v + 1) - 46", 1, "n0"),
    ("        assert C(n0, t0 - 1) > 55 * Dstar(t0, v), (v, t0)",
     "        assert C(n0, t0 - 1) > 56 * Dstar(t0, v), (v, t0)", 1, "C>56D*"),
    ("            n = t * (v + 1) - 45", "            n = t * (v + 1) - 46", 1, "ratio n"),
    ("            assert C(n, t) * t == C(n, t - 1) * (t * v - 44), (v, t)",
     "            assert C(n, t) * t == C(n, t - 1) * (t * v - 45), (v, t)", 1, "ratio id1"),
    ("            assert Dstar(t + 1, v) * t**44 <= Dstar(t, v) * (t + 1) * (t + 2)**44, (v, t)",
     "            assert Dstar(t + 1, v) * t**45 <= Dstar(t, v) * (t + 1) * (t + 2)**45, (v, t)", 1, "ratio id2"),
    ("            assert (t * v - 44) * t**44 >= (t + 1) * (t + 2)**44, (v, t)",
     "            assert (t * v - 45) * t**45 >= (t + 1) * (t + 2)**45, (v, t)", 1, "ratio id3"),
    ("        assert E_TABLE[v] == {2: 105, 3: 279}[v]", "        assert E_TABLE[v] == {2: 108, 3: 285}[v]", 1, "G5 E assert"),
    ("    # phase-boundary contrast: v=3 exits at 279; v=4 never exits",
     "    # phase-boundary contrast: v=3 exits at 285; v=4 never exits", 1, "G5 contrast comment"),
    ("    assert below_fast(279, 3) and not below_fast(280, 3)",
     "    assert below_fast(285, 3) and not below_fast(286, 3)", 1, "G5 contrast"),
    ("    for t in (280, 2800, 28000):", "    for t in (286, 2860, 28600):", 1, "G5 far grid"),
    ("    # A46 = A_a with a=45: structural form already asserted in G2; here the\n    # v*(45) = 4 observation grid and the universal small-v closed values.",
     "    # A47 = A_a with a=46: structural form already asserted in G2; here the\n    # v*(46) = 4 observation grid and the universal small-v closed values.", 1, "G6 comment"),
    ("    assert A46(2) == -11 * 3**41 - 2**44, A46(2)", "    assert A47(2) == -11 * 3**42 - 2**45, A47(2)", 1, "G6 A2"),
    ("    assert A46(3) == -10 * 4**41 - 3**44, A46(3)", "    assert A47(3) == -10 * 4**42 - 3**45, A47(3)", 1, "G6 A3"),
    ("    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=45: v^44 -> 0, v^43 -> 38)",
     "    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=46: v^45 -> 0, v^44 -> 39)", 1, "G6 lead comment"),
    ("    assert A46_CS[44] == 0 and A46_CS[43] == 38, A46_CS",
     "    assert A47_CS[45] == 0 and A47_CS[44] == 39, A47_CS", 1, "G6 A_CS idx"),
    ("(Same constructor as K8303 G6 / K8305-K8375 G2; independence check for a=45.)",
     "(Same constructor as K8303 G6 / K8305-K8376 G2; independence check for a=46.)", 1, "builder doc"),
    ("G2_lemma_P_L45", "G2_lemma_P_L46", 1, "gate G2 name"),
    ("G3_lemma_U45up_never_exit", "G3_lemma_U46up_never_exit", 1, "gate G3 name"),
    ("G4_lemma_U45down_finite_classes", "G4_lemma_U46down_finite_classes", 1, "gate G4 name"),
    # general name reps (LAST; remaining occurrences measured after all
    # specific reps: NUML45_TPOLY 10 = raw 13 minus B1 table def 1, B2
    # comment 1 and the G2-lead specific 1; NumL45 25 = rest 28 minus
    # below_fast 1, G2-rhs 1, dNum-doc 1 and the dk-comment 1, PLUS the
    # new NumL45(9, v) assert introduced by the S4 ASC structural rep
    # (2 old occurrences -> 3 new, net +1).
    # A46/H45 fully consumed above — verified by STALE audit.)
    ("NUML45_TPOLY", "NUML46_TPOLY", 10, "gen NUML46_TPOLY"),
    ("NumL45", "NumL46", 25, "gen NumL46"),
]
rep(G3FIRST_OLD, G3FIRST_NEW, 1, "S4a G3 wording block 17->19 asserts")
for old, new, cnt, label in R:
    rep(old, new, cnt, label)

# ------------------------------------------------------ phase 6: audit ----
STALE = ["NumL45", "NUML45", "A46", "H45", "L45", "U45", "EXITL45",
         " 55 *", "+ 55", "55 D*", "{2: 105", "{3: 42}",
         "(t - 45)", "N - 45", "(v + 1) - 45", "t * v - 44", "t**44",
         "(t + 2)**44", "3**41", "4**41", "2**44",
         "5502622159812088949850305428800254892961651752960000000000 *",
         "K8305-K8375", "below_fast(279", "below_fast(280",
         "(280, 2800, 28000)", "exits at 279", "P_L45", "v^44 -> 0",
         "v^43 -> 38", "k = 0..46", "(k <= 46)", "range(46, -1", "b44",
         "cs[44] += -44", "cs[45] += v\n    cs[44]",
         "for i in range(44)", "CHECKS[0] += 17",
         "TWENTIETH", "THIRD v=5", "THIRD v=6", "FIFTH v=7", "NINTH v=8",
         "FIFTH v=9", "FIRST v=10",
         "EIGHTH year on the a-3", "SECOND STABLE YEAR",
         "range(1, 47)", "range(2, 47)", "range(4, 47)",
         "range(m + 1, 47)", "for k in range(47)",
         "range(0, 46)", "range(46, -1",
         "positive_forall_ge(D_K_CS[0], 10)", "for v in range(10, 2001)",
         "assert v in (2, 3), (v, 7)", "8 if k == 1"]
for t in STALE:
    n = src.count(t)
    assert n == 0, ("stale token", t, n)

# positive sanity: key new tokens present
for t, c in [("NUML46_TPOLY", 13), ("A47", None), ("H46_cs", 2),
             ("k_lo = 13", 1), ("k_lo = 12", 2), ("k_lo = 11", 1),
             ("k_lo = 10", 1), ("k_lo = 8", 2), ("k_lo = 7", 1),
             ("k_lo = 9", 1),
             ("assert v == 2, (v, 12)", 1), ("assert v == 2, (v, 11)", 1),
             ("assert v == 3, (v, 7)", 1), ("assert v == 2, (v, 10)", 1),
             ("range(46, 57)", 1),
             ("258623241511168180642964355153611979969197632389120000000000", 1),
             ("{2: 108, 3: 285}", 2), ("{2: 38, 3: 43}", 1),
             ("below_fast(285, 3)", 1), ("(286, 2860, 28600)", 1),
             ("DEFS = (1, 46)", 1), ("build_NumL_a(46)", 3),
             ("pval(D_K_CS[2], 6) == 0", None), ("pval(D_K_CS[3], 5) == 0", None),
             ("pval(D_K_CS[4], 4) == 0", 2),
             ("assert pval(D_K_CS[1], 8) == 0", 2),
             ("assert pval(D_K_CS[5], 4) == 0", 2),
             ("lo = 10", 2), ("lo = 9", 1), ("lo = 8", 3), ("lo = 7", 2),
             ("CHECKS[0] += 19", 1),
             ("TRIPLE FRONT-EVENT YEAR", None), ("TWENTY-FIRST", None),
             ("NINTH year on the a-3", 2), ("SIXTH v=9", None),
             ("FIRST v=8 two-point year", None),
             ("VSTAR-A-LEAD-COMPLETE", 1),
             ("positive_forall_ge(D_K_CS[0], 11)", 1),
             ("for v in range(11, 2001)", 1),
             ("if v in (4, 5, 6, 7, 8, 9, 10):", 1),
             ("elif v in (7, 8):", 1),
             ("9 if k == 1 else (7 if k == 2 else (6 if k == 3 else (5 if k == 4 else (5 if k == 5 else 4))))", 2),
             ("for v in range(9 if k == 1 else (7 if k == 2 else (6 if k == 3 else (5 if k == 4 else (5 if k == 5 else 4)))), 2001)", 1),
             ("range(0, 48)", 1), ("range(1, 48)", 2),
             ("range(2, 48)", 1), ("range(4, 48)", 1),
             ("range(m + 1, 48)", 2),
             ("dNum(4, v, 12)", 1),
             ("assert NumL46(9, v) == 0", 1)]:
    n = src.count(t)
    print("SANITY %-70s %s" % (t[:70], n))
    if c is not None:
        assert n == c, ("new token", t, n, c)

open(DST_PATH, "w").write(src)
print("written", DST_PATH, len(src), "bytes")
import py_compile
py_compile.compile(DST_PATH, doraise=True)
print("py_compile OK")
