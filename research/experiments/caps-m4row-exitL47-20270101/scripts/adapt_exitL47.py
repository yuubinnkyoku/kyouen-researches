#!/usr/bin/env python3
"""adapt_exitL47.py — machine-generate verify_exitL47_phase.py from
verify_exitL46_phase.py (L(46) -> L(47), a=46 -> a=47).

Protocol (same as adapt_exitL41/42/43/44/45/46.py): ordered replacement list,
specific reps before general reps, every rep with a measured count assert;
the three data blocks (NUML47_TPOLY table, A48_CS line, A48 def) are
regenerated from the independent constructor build_NumL_a(47) (K8303 G6
lineage) and spliced. NO STRUCTURAL CHANGES at a=47 (the STABLE YEAR after
the a=46 TRIPLE FRONT-EVENT YEAR — every tracked front is KEPT, no
advance, no deepening, no new equality set, no new dead branch): the G4
k_lo nest, the G3 equality lattice (19 asserts), the positivity
selectors (d_0 from 11, d_1 from 9, d_2 from 7, d_3 from 6, d_4/d_5
from 5) and the ascending-corroboration classes are all UNCHANGED; only
the ordinal wording (SECOND/THIRD/... year) and the a-dependent VALUES
move. Value updates: E_TABLE {2:110, 3:292}, M_TABLE {2:39, 3:44},
Pascal consts a+10 = 57 (below_fast) / a+11 = 58 (V_raw, G2 rhs, G3
V>=58), N-47 / tv-46 / t^46 exponents, D* factor range(46), 48!*A48,
G5 contrast 292/293 + far grid (293, 2930, 29300), G6 closed values
-11*3^43-2^46 / -10*4^43-3^46, lead v^46 coeff 0 / v^45 coeff 40 (= a-7).
Constructor-confirmed facts embedded below (extracted 2027-01-01, this
session, from build_NumL_a(47); NOT trusted from any handoff — the scope
claim (4a9ace07, 0315z lane) was confirmed point-by-point by the fresh
claim-first precheck_L47.py of this lane (0315z), ALL PASS, zero REFUTED):
  t^1 coefficient = +47! (alternating rule L(44) -44!, L(45) +45!,
    L(46) -46!, L(47) +47!)
  48! = 12413915592536072670862289047373375038521486354677760000000000
  A48(2) = -11*3^43 - 2^46 = -3610826711708652031561
  A48(3) = -10*4^43 - 3^46 = -773721387491482324313048569
  A48(4) = 3*5^43 - 4^46 = 3405653371491339371081799987479 > 0
  lead: 47 elements, v^46 coeff 0, v^45 coeff 40 (= a-7), v^0 coeff -1
  e(2) = 110, e(3) = 292, m(2) = 39, m(3) = 44
"""
import re
import importlib.util
from math import factorial

SPEC = importlib.util.spec_from_file_location("pc47", "precheck_L47.py")
PC = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PC)

SRC_PATH = "verify_exitL46_phase.py"
DST_PATH = "verify_exitL47_phase.py"

# ---------------------------------------------------------- data blocks ---
tab47 = PC.build_NumL_a(47)
assert len(tab47) == 49, len(tab47)
assert tab47[0] == [0]
assert tab47[1] == [factorial(47), 0], tab47[1]         # t^1 = +47!
F48 = factorial(48)
assert F48 == 12413915592536072670862289047373375038521486354677760000000000
lead = tab47[48]
assert len(lead) == 47 and lead[46] == 0 and lead[45] == 40 and lead[0] == -1
A48v = lambda v: PC.pval(lead, v)
assert A48v(2) == -11 * 3**43 - 2**46 == -3610826711708652031561
assert A48v(3) == -10 * 4**43 - 3**46 == -773721387491482324313048569
assert A48v(4) == 3 * 5**43 - 4**46 == 3405653371491339371081799987479
assert A48v(3) < 0 < A48v(4)
# cross-check formatting functions against the L(46) embedded blocks
src46 = open(SRC_PATH).read()
tab46 = PC.build_NumL_a(46)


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


m_old_tab = re.search(r"(NUML46_TPOLY = \[\n.*?\n\])\n", src46, re.S)
assert fmt_table("NUML46_TPOLY", tab46) == m_old_tab.group(1), "table fmt mismatch"
m_old_A = re.search(r"def A47\(v\):\n    return \(\n(.*?)\)\n\ndef pval", src46, re.S)
assert fmt_A(tab46[47], "A47") == "def A47(v):\n    return (\n" + m_old_A.group(1) + ")", "A fmt mismatch"

NEW_TABLE = fmt_table("NUML47_TPOLY", tab47)
NEW_ADEF = fmt_A(lead, "A48")
NEW_ACS = ("# A48_CS: v^0..v^46 (published convention: v^{a-1} coefficient 0 kept\n"
           "# at the tail, 47 elements) — identical to NUML47_TPOLY[48].\n"
           "A48_CS = [" + ", ".join(str(c) for c in lead) + "]   # v^0..v^46 (v^46 coeff 0)")

# ---------------------------------------------------------- docstring -----
NEW_DOC = '''"""verify_exitL47_phase.py — CAPS cross-divisor m=4 row L(47)=(47,1), d=2 side:
the FORTIETH finite-v PHASE-TRANSITION EXIT theorem EXITL47-P. L(47)
exits for v in [2,3] with e(v) = 110, 292 and NEVER EXITS for v >= 4
(below-Phi(5) for every t >= 4). Fortieth instance; the boundary
REPEATS at v=4 for the TWENTY-NINTH time — the 2-element finite class is
maintained thirty-four times in a row (support 40 instances, a=8..47).
THIRTY-FOURTH CONSECUTIVE VSTAR-A HIT (v_A(a) = 4 for all a >= 18, K8310;
the lead side is UNIVERSALLY PROVED by VSTAR-A-LEAD-COMPLETE, ad7f4f1b —
the b-side run here extends the observation to 34).
STABLE YEAR (every tracked front is KEPT — no advance, no deepening, no
new equality set; observation law, unproven): v=2 KEEPS the 12-LEVEL front {0..11}
(k_lo=12 SECOND year — the every-3 line 34, 37, 40, 43, 46; next
advance a=49 — the k_lo=13 dead branch fires there); v=3 KEEPS the
8-LEVEL front {0..7} (k_lo=8 THIRD year — the every-4 line 29, 33, 37,
41, 45; next advance a=49); v=4 KEEPS the 6-POINT seed {0..5} (SECOND
year of the FIRST 6-point seed; the every-5 line 36, 41, 46; next
deepening a=51); v=5 KEEPS {0,1,2,3} (FIFTH v=5 four-point year); v=6
KEEPS {0,1,2} (FIFTH v=6 three-point year); v=7 KEEPS {0,1} (SEVENTH
v=7 two-point instance; the every-8 line 33, 41, next advance a=49);
v=8 KEEPS {0,1} (SECOND v=8 two-point year); v=9 KEEPS its seed {0}
(SEVENTH v=9 instance year, seed(9) = 41 = 4*9+5); v=10 KEEPS its seed
{0} (THIRD v=10 instance year, seed(10) = 45 = 4*10+5); v=11 is on the
POSITIVE side, untracked (d_0(4,11) > 0, seed(11) = 49 = 4*11+5).
OBSERVATIONS AT a=47 (0315z scope claim 4a9ace07: ALL targets CONFIRMED
by the fresh claim-first precheck_L47 (0315z lane), zero REFUTED): the
d_0 equality set KEEPS the SEVEN-VALUE {4,5,6,7,8,9,10} (positivity from
v = 11); d_1 equality KEEPS the FIVE-VALUE {4,5,6,7,8} (positivity from
v = 9); d_2 equality KEEPS {4,5,6} (positivity from v = 7); d_3
equality KEEPS {4,5} (positivity from v = 6); d_4 equality KEEPS {4}
(positivity from v = 5); d_5 equality KEEPS {4} (positivity from v = 5).
Num(4,2) = Num(4,3) = 0 seeds both finite single crossings from
equality at t=4. e(2) = 110 (+2 — the +3/+2 alternation from a=40 holds
EIGHT consecutive terms: 40:+3, 41:+2, 42:+3, 43:+2, 44:+3, 45:+2,
46:+3, 47:+2; observation law unproven). e(3) = 292 (previous 285, +7 —
EXACTLY the K8348/K8352 closed form e(3)(a) = 260 + 32*floor((a-43)/5)
+ r(a mod 5), r = {3: 6, 4: 12, 0: 19, 1: 25, 2: 32}; r(2) = 32 — the
SEVENTH consecutive out-of-sample hit). Final sequential ratio
e(3)/e(2) = 292/110 = 2.6545 (TURNING UP from 2.6389 — the a=46 dip was
a single-year dip). m(2) = 39 (47 = 7 mod 8, OUTSIDE the L3 branch
years): the old law a-5-floor((a-22)/8) = 47-5-3 = 39 and the K8338
L3-PRIME a-5-floor((a-21)/8) = 47-5-3 = 39 AGREE, and the a-7 straight
line 40 takes its SECOND CONSECUTIVE LOSS (after the FIRST at a=46;
the winning law has diverged from the a-7 line two years running).
m(3) = 44 = a-3 — TENTH year on the a-3 line (the 2010z K8352
offset-block model [38,55] -> -1). A48(3) = -773721387491482324313048569
< 0 < A48(4) = 3405653371491339371081799987479 (sign flip stays at
v=4). Degenerate region tv <= 45: THREE-POINT GROWTH — the ALL-v
tracked set (K8323 lesson) grows from FIFTY-FIVE to FIFTY-EIGHT points
exactly as the K8334 DEGEN-GROWTH law predicts for the COMPOSITE a-2 =
45 = 3^2*5 (new points (15,3), (9,5), (5,9); (3,15) has t = 3 < 4 and
is OUTSIDE the t >= 4 convention, erratum 8bab5332); the legacy v in
{2,3,4} subset grows from THIRTY-EIGHT to THIRTY-NINE points ((15,3)
only).

THEOREM EXITL47-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L47) = 58 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-47)C(N-1,t-1)
             - 2C(N-47,t) - (t-1)C(N-47,t-1)            (raw, 3 base levels)
    V*D* = C(N-47,t-1)*NumL47 + 58*D*,  D* = t(tv)(tv-1)...(tv-45) > 0
    NumL47 = A48(v) t^48 + ... (degree 48 in t; closed form below)
    A48(v) = 2v^3(v+1)^43 - (v+1)^46 - v^46
           = 40*v**45 + ... (machine-embedded expanded form, G2-checked)
    A48 < 0 for v in [2,3], A48 > 0 for v >= 4.  D^48 NumL47 = 48!*A48(v).

  (a) Lemma U47-up (v >= 4): d_k(v) := D^k NumL47(4,v) > 0 for k =
      6..48 and d_0, d_1, d_2, d_3, d_4, d_5 >= 0 with equality ONLY at
      v=4 (d_0 = d_1 = d_2 = d_3 = d_4 = d_5 = 0 — the 6-point
      t-deepened seed Num(4,4) = Num(5,4) = Num(6,4) = Num(7,4) =
      Num(8,4) = Num(9,4) = 0, TWENTY-SECOND deepened instance, SECOND
      year of the FIRST 6-point seed), at v=5 (d_0 = d_1 = d_2 = d_3 =
      0 — the FIFTH v=5 four-point year, Num(4,5) = Num(5,5) =
      Num(6,5) = Num(7,5) = 0), at v=6 (d_0 = d_1 = d_2 = 0 — the
      FIFTH v=6 three-point year, Num(4,6) = Num(5,6) = Num(6,6) =
      0), at v=7 (d_0 = d_1 = 0 — the SEVENTH v=7 two-point instance,
      seed(7) = 33), at v=8 (d_0 = d_1 = 0 — the SECOND v=8 two-point
      year, seed(8) = 37 = 4*8+5), at v=9 (d_0 = 0 — the SEVENTH v=9
      seed year, seed(9) = 41 = 4*9+5) and at v=10 (d_0 = 0 — the THIRD
      v=10 seed year, seed(10) = 45 = 4*10+5, SEED-T); D^48 =
      48!*A48(v) > 0. Ascending induction => NumL47 non-negative and
      strictly increasing from t=10 (v=4) / t=8 (v=5) / t=7 (v=6) /
      t=6 (v=7 and v=8) / t=5 (v >= 9, including the kept v=9, v=10
      seeds) => V >= 58 => below for ALL t >= 4. NEVER EXIT.
  (b) Lemma U47-down (v in [2,3]): m(2) = 39 (47 = 7 mod 8 — both
      L3 laws AGREE at 39, the a-7 straight line 40 takes its SECOND
      CONSECUTIVE LOSS), m(3) = 44 = a-3 (TENTH year on the a-3 line,
      2010z K8352 offset model). Descending induction above m; single
      crossings below. NumL47 >= 0 <=> [4, e_num(v)]. Zero fronts: v=2
      KEEPS the 12-level {0..11} (k_lo = 12, SECOND year; next
      every-3 advance a=49), v=3 KEEPS the 8-level {0..7} (k_lo = 8,
      THIRD year — the every-4 advance line 29, 33, 37, 41, 45; next
      a=49); both seed single crossings from equality at t=4.
  (c) Assembly: chain R(t) = C(N-47,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H47(t,v) = (tv-46)t^46 - (t+1)(t+2)^46
      >= 0; base C > 57 D* at t0 => NOT beyond; window scanned.
      below <=> [4,e(v)].
  (d) Lead structure: A48(v) = A_a(v), a=47 in the K8303 general ladder
      lead lemma (v^{a-2} coefficient a-7 = 40); hardcoded table
      cross-checked against build_NumL_a(47).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^48 constant + t^48 lead + t^0 zero; G3 U47-up (v >= 4,
with the d_0(4)/d_0(5)/d_0(6)/d_0(7)/d_0(8)/d_0(9)/d_0(10) = 0,
d_1(4)/d_1(5)/d_1(6)/d_1(7)/d_1(8) = 0, d_2(4)/d_2(5)/d_2(6) = 0,
d_3(4)/d_3(5) = 0, d_4(4) = 0 and d_5(4) = 0 equality-seed exceptions —
the STABLE YEAR: EVERY equality set is KEPT from a=46); G4 U47-down (v
in [2,3], v=2 KEEPS the 12-level front k_lo=12 — SECOND year (the
every-3 line 34, 37, 40, 43, 46; the k_lo=13 dead branch fires at the
a=49 advance), v=3 KEEPS the 8-level front k_lo=8 — THIRD year (the
every-4 line 29, 33, 37, 41, 45)) + chain H47; G5 assembly +
phase-boundary contrast; G6 lead structure (A48 sign grid, closed
values A_a(2), A_a(3), v^{a-1}=0, v^{a-2} = a-7 = 40).

Standard library only. Exact integer arithmetic throughout.
Conventions (K8069/K8086/K8287): t >= 4, w >= 4, N = t(w-1),
below <=> B < Phi(5) <=> V >= 1 (proposition delta_5).
"""'''

# --------------------------------------------- phase 1: splices ----------
src = src46
i = src.index('"""verify_exitL46_phase.py')
j = src.index('"""', i + 10) + 3
assert src[i:j].count('"""') == 2
src = src[:i] + NEW_DOC + src[j:]


def splice_regex(pat_str, new, cnt, label, flags=0):
    global src
    pat = re.compile("(" + pat_str + ")", flags)
    ms = pat.findall(src)
    assert len(ms) == cnt, (label, len(ms), cnt)
    src = pat.sub(new.replace("\\", "\\\\") + "\n", src, count=cnt)


# B1: NUML46_TPOLY table -> NUML47_TPOLY
splice_regex(r"NUML46_TPOLY = \[\n.*?\n\]", NEW_TABLE, 1, "B1 table", re.S)

# B2: A47_CS comment block + line -> A48_CS
splice_regex(r"# A47_CS: v\^0\.\.v\^45.*?# v\^0\.\.v\^45 \(v\^45 coeff 0\)",
             NEW_ACS, 1, "B2 A48_CS", re.S)

# B3: def A47 -> def A48 (expanded constructor output; the pattern ends
# at the def's closing paren newline, so "def pval" is untouched)
splice_regex(r"def A47\(v\):\n    return \(\n.*?\)\n",
             NEW_ADEF, 1, "B3 A48 def", re.S)

# ------------------------------------------------- phase 3: comment blocks --
def splice_block(start_pat, end_pat, new, label):
    global src
    pat = re.compile("(" + start_pat + ".*?" + end_pat + ")\n", re.S)
    ms = pat.findall(src)
    assert len(ms) == 1, (label, len(ms))
    src = pat.sub(new.replace("\\", "\\\\") + "\n", src, count=1)


# C-G3: universal-positivity comment block
NEW_G3COMMENT = """    # universal positivity for v >= 4 (sound dominance bound + grid); the
    # a=47 STABLE YEAR (0315z precheck_L47 ALL PASS, this lane) for the
    # equality structure: EVERY front is KEPT — d_0 equality set KEEPS
    # the SEVEN-VALUE {4,5,6,7,8,9,10} (positivity from v = 11); d_1
    # equality KEEPS the FIVE-VALUE {4,5,6,7,8} (v=8 SECOND two-point
    # year, seed(8) = 37 = 4*8+5; d_1 positivity from v = 9); the v=5
    # front KEEPS the 4-point seed {0,1,2,3} (FIFTH v=5 four-point year
    # — d_3 positivity from v = 6); the v=6 front KEEPS the 3-point
    # seed {0,1,2} (FIFTH v=6 three-point year — d_2 positivity from
    # v = 7); the v=4 front KEEPS the 6-point seed {0,1,2,3,4,5}
    # (TWENTY-SECOND deepened instance, SECOND year of the FIRST
    # 6-point seed; d_5 equality SECOND year, positivity from v = 5;
    # d_4 positivity from v = 5); v=7 KEEPS {0,1} (SEVENTH v=7
    # two-point instance); v=9 KEEPS its seed {0} (SEVENTH v=9
    # instance, seed(9) = 41); v=10 KEEPS its seed {0} (THIRD v=10
    # instance, seed(10) = 45)"""
splice_block(r"    # universal positivity for v >= 4",
             r"seed\(10\) = 45\)", NEW_G3COMMENT, "G3 comment")

# C-ASC: ascending corroboration comment block
NEW_ASCCOMMENT = """    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 KEEPS the SIX-point equality Num(4,4) = Num(5,4) =
    # Num(6,4) = Num(7,4) = Num(8,4) = Num(9,4) = 0 — twenty-second
    # deepened instance, SECOND year of the FIRST 6-point seed: flat at
    # t=5,6,7,8,9, strictly increasing from t=10; v=5 KEEPS the
    # four-point seed Num(4,5) = Num(5,5) = Num(6,5) = Num(7,5) = 0,
    # strictly increasing from t=8; v=6 KEEPS the three-point seed
    # Num(4,6) = Num(5,6) = Num(6,6) = 0, strictly increasing from t=7;
    # v=7 and v=8 KEEP the two-point seed Num(4,7) = Num(5,7) = 0,
    # Num(4,8) = Num(5,8) = 0, strictly increasing from t=6; v=9
    # (seventh year) and v=10 (third year) keep Num(4,v) = 0, strictly
    # increasing from t=5)"""
splice_block(r"    # ascending corroboration:",
             r"t=5\)", NEW_ASCCOMMENT, "ASC comment")

# C-G4: m(v)-structure comment block
NEW_G4COMMENT = """        # (1) m(v) structure (zero fronts at a=47, the STABLE YEAR —
        # every front KEPT: v=2 KEEPS the 12-LEVEL front {0,..,11}
        # (k_lo=12 SECOND year — the every-3 line 34, 37, 40, 43, 46;
        # next advance a=49 — the k_lo=13 dead branch fires there)
        # and v=4 KEEPS the 6-POINT seed {0,..,5} (SECOND year of the
        # FIRST 6-point seed; the every-5 line 36, 41, 46; next
        # deepening a=51) and v=8 KEEPS the two-point front {0,1}
        # (SECOND v=8 two-point year): v=3 KEEPS the 8-LEVEL front
        # {0,..,7} (k_lo=8 THIRD year — the every-4 line 29, 33, 37,
        # 41, 45; next advance a=49); Num(4,v) = 0 for both seeds the
        # single crossing Num >= 0 on [4, e] from equality at t=4;
        # m(3) = 44 = a-3 is the TENTH year on the a-3 line (2010z
        # K8352 offset model)"""
splice_block(r"        # \(1\) m\(v\) structure",
             r"offset model\)", NEW_G4COMMENT, "G4 comment")

# ------------------------------------------- phase 4: wording block -------
# W1: G3 equality-assert wording block (19 asserts, count UNCHANGED — the
# STABLE YEAR only moves the ordinals: every front KEPT)
G3FIRST_OLD = '''    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 6-point deepened seed {0,1,2,3,4,5} DEEPENED, TWENTY-FIRST deepened instance, FIRST year of the 6-point seed)"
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
G3FIRST_NEW = '''    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 6-point seed {0,1,2,3,4,5} KEPT, TWENTY-SECOND deepened instance, SECOND year of the FIRST 6-point seed)"
    assert pval(D_K_CS[0], 5) == 0, "d0(5) must be 0 (v=5 front {0,1,2,3} KEPT, FIFTH v=5 four-point year)"
    assert pval(D_K_CS[0], 6) == 0, "d0(6) must be 0 (v=6 front {0,1,2} KEPT, FIFTH v=6 three-point year)"
    assert pval(D_K_CS[0], 7) == 0, "d0(7) must be 0 (v=7 front {0,1} KEPT, SEVENTH v=7 two-point instance: seed(7)=33)"
    assert pval(D_K_CS[0], 8) == 0, "d0(8) must be 0 (v=8 KEEPS the two-point front {0,1}, SECOND v=8 two-point year: seed(8)=37=4*8+5)"
    assert pval(D_K_CS[0], 9) == 0, "d0(9) must be 0 (v=9 KEEPS its seed {0}, SEVENTH v=9 instance year: seed(9)=41=4*9+5)"
    assert pval(D_K_CS[0], 10) == 0, "d0(10) must be 0 (v=10 KEEPS its seed {0}, THIRD v=10 instance year: seed(10)=45=4*10+5, SEED-T)"
    assert pval(D_K_CS[1], 4) == 0, "d1(4) must be 0 (v=4 front {0,1,2,3,4,5} KEPT, first t-deepening of the 6-point seed, second year)"
    assert pval(D_K_CS[1], 5) == 0, "d1(5) must be 0 (v=5 front {0,1,2,3} KEPT, FIFTH v=5 four-point year)"
    assert pval(D_K_CS[1], 6) == 0, "d1(6) must be 0 (v=6 front {0,1,2} KEPT, FIFTH v=6 three-point year)"
    assert pval(D_K_CS[1], 7) == 0, "d1(7) must be 0 (v=7 front {0,1} KEPT, SEVENTH v=7 two-point instance)"
    assert pval(D_K_CS[1], 8) == 0, "d1(8) must be 0 (v=8 KEEPS the two-point front {0,1}, SECOND v=8 two-point year)"
    assert pval(D_K_CS[2], 4) == 0, "d2(4) must be 0 (v=4 front {0,1,2,3,4,5} KEPT, second t-deepening, second year)"
    assert pval(D_K_CS[2], 5) == 0, "d2(5) must be 0 (v=5 front {0,1,2,3} KEPT, FIFTH v=5 four-point year, second t-deepening)"
    assert pval(D_K_CS[2], 6) == 0, "d2(6) must be 0 (v=6 front {0,1,2} KEPT, FIFTH v=6 three-point year, second t-deepening)"
    assert pval(D_K_CS[3], 4) == 0, "d3(4) must be 0 (v=4 front {0,1,2,3,4,5} KEPT, third t-deepening, second year)"
    assert pval(D_K_CS[3], 5) == 0, "d3(5) must be 0 (v=5 front {0,1,2,3} KEPT, FIFTH v=5 four-point year, third t-deepening)"
    assert pval(D_K_CS[4], 4) == 0, "d4(4) must be 0 (v=4 front {0,1,2,3,4,5} KEPT, FOURTH t-deepening — SEVENTH d_4 equality year)"
    assert pval(D_K_CS[5], 4) == 0, "d5(4) must be 0 (v=4 front {0,1,2,3,4,5} KEPT, FIFTH t-deepening — SECOND d_5 equality year, the FIRST 6-point seed)"
    CHECKS[0] += 19
'''

# ------------------------------------------------------ phase 5: rep list --
def rep(old, new, cnt, label):
    global src
    n = src.count(old)
    assert n == cnt, (label, n, cnt)
    src = src.replace(old, new)


R = [
    # below_fast block (Pascal form const a+10 = 57, N-47)
    ("# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 56 D* >= 0\ndef below_fast(t, v):\n    N = t * (v + 1)\n    return C(N - 46, t - 1) * NumL46(t, v) + 56 * Dstar(t, v) >= 0",
     "# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 57 D* >= 0\ndef below_fast(t, v):\n    N = t * (v + 1)\n    return C(N - 47, t - 1) * NumL47(t, v) + 57 * Dstar(t, v) >= 0", 1, "below_fast"),
    # H46_cs -> H47_cs block
    ("# H46(t, v) = (tv-45)t^45 - (t+1)(t+2)^45 as t-poly at fixed v (ascending)\ndef H46_cs(v):\n    h = [0]*47\n    b45 = [comb(45, j) * 2**(45 - j) for j in range(46)]   # (t+2)^45\n    for j in range(46):\n        h[j + 1] += b45[j]\n        h[j] += b45[j]\n    cs = [0]*47\n    cs[46] += v\n    cs[45] += -45\n    for j in range(47):\n        cs[j] -= h[j]\n    return cs",
     "# H47(t, v) = (tv-46)t^46 - (t+1)(t+2)^46 as t-poly at fixed v (ascending)\ndef H47_cs(v):\n    h = [0]*48\n    b46 = [comb(46, j) * 2**(46 - j) for j in range(47)]   # (t+2)^46\n    for j in range(47):\n        h[j + 1] += b46[j]\n        h[j] += b46[j]\n    cs = [0]*48\n    cs[47] += v\n    cs[46] += -46\n    for j in range(48):\n        cs[j] -= h[j]\n    return cs", 1, "H47_cs"),
    ("DEFS = (1, 46)", "DEFS = (1, 47)", 1, "DEFS"),
    ("    return (57 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)\n            - 2 * C(N - 1, t) - (t - 46) * C(N - 1, t - 1)\n            - 2 * C(N - 46, t) - (t - 1) * C(N - 46, t - 1))",
     "    return (58 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)\n            - 2 * C(N - 1, t) - (t - 47) * C(N - 1, t - 1)\n            - 2 * C(N - 47, t) - (t - 1) * C(N - 47, t - 1))", 1, "V_raw"),
    ('"""Raw 3-base-level closed form of V(L46)."""',
     '"""Raw 3-base-level closed form of V(L47)."""', 1, "V_raw doc"),
    ("# ------------------------------------------------ L(46) machinery ----------",
     "# ------------------------------------------------ L(47) machinery ----------", 1, "machinery hdr"),
    ("    for i in range(45):", "    for i in range(46):", 1, "Dstar range"),
    ('"""D^k NumL46 at t via binomial sum (k <= 47)."""',
     '"""D^k NumL47 at t via binomial sum (k <= 48)."""', 1, "dNum doc"),
    ("    for k in range(47, -1, -1):", "    for k in range(48, -1, -1):", 1, "NumL47 def range"),
    ("# D_K_CS[k] = d_k(v) = D^k NumL46(4, v) as v-polynomial, k = 0..47.",
     "# D_K_CS[k] = d_k(v) = D^k NumL47(4, v) as v-polynomial, k = 0..48.", 1, "dk comment"),
    ("E_TABLE = {2: 108, 3: 285}", "E_TABLE = {2: 110, 3: 292}", 1, "E_TABLE"),
    ("M_TABLE = {2: 38, 3: 43}", "M_TABLE = {2: 39, 3: 44}", 1, "M_TABLE"),
    ("    for k in range(0, 48):", "    for k in range(0, 49):", 1, "range0_49"),
    ("for v in range(2, 48):", "for v in range(2, 49):", 1, "range2_49"),
    ("for v in range(4, 48):", "for v in range(4, 49):", 1, "range4_49"),
    ("for k in range(1, 48):", "for k in range(1, 49):", 2, "range1_49 bound+grid"),
    ("    for k in range(0, 47):", "    for k in range(0, 48):", 1, "step identity"),
    ("for k in range(48):", "for k in range(49):", 1, "range49 loop"),
    ("for k in range(48)]", "for k in range(49)]", 1, "range49 cs_t"),
    ("    for t in range(46, 57):", "    for t in range(47, 58):", 1, "pascal grid"),
    ("range(m + 1, 48):", "range(m + 1, 49):", 2, "range_m_49"),
    ("    built = build_NumL_a(46)", "    built = build_NumL_a(47)", 1, "built a47"),
    ("    # hardcoded table == independent constructor (build_NumL_a(46), K8303 G6)",
     "    # hardcoded table == independent constructor (build_NumL_a(47), K8303 G6)", 1, "G2 hdr comment"),
    ("            n = N - 46", "            n = N - 47", 1, "G2 n"),
    ("            assert n - t + 1 == t * v - 45, (t, w)", "            assert n - t + 1 == t * v - 46, (t, w)", 1, "G2 n-t+1"),
    ("* NumL46(t, v) + 57 * Ds", "* NumL47(t, v) + 58 * Ds", 1, "G2 rhs const"),
    ("assert pval(NUML46_TPOLY[47], v) == A47(v), v", "assert pval(NUML47_TPOLY[48], v) == A48(v), v", 1, "G2 lead pval"),
    ("assert A47(v) == 2*v**3*(v+1)**42 - (v+1)**45 - v**45, v",
     "assert A48(v) == 2*v**3*(v+1)**43 - (v+1)**46 - v**46, v", 1, "G2 lead closed"),
    ("assert dNum(4, v, 47) == 258623241511168180642964355153611979969197632389120000000000 * A47(v), v",
     "assert dNum(4, v, 48) == 12413915592536072670862289047373375038521486354677760000000000 * A48(v), v", 1, "G2 D48 const"),
    ("assert dNum(9, v, 47) == dNum(4, v, 47), v", "assert dNum(9, v, 48) == dNum(4, v, 48), v", 1, "G2 D48 t9"),
    ("    # t^47 lead: A47(v) and its structural form", "    # t^48 lead: A48(v) and its structural form", 1, "G2 lead comment"),
    ("    # D^47 constant", "    # D^48 constant", 1, "G2 D48 comment"),
    ("    # D^47 > 0 for v >= 4", "    # D^48 > 0 for v >= 4", 1, "G3 D48 comment"),
    ("nbA = positive_forall_ge(A47_CS, 4)", "nbA = positive_forall_ge(A48_CS, 4)", 1, "nbA"),
    ('BOUNDS["up_A47_nb"] = nbA', 'BOUNDS["up_A48_nb"] = nbA', 1, "up_A48_nb"),
    ("            assert V_raw(t, w) >= 57, (v, t)", "            assert V_raw(t, w) >= 58, (v, t)", 1, "G3 V>=58"),
    ("        hcs = H46_cs(v)", "        hcs = H47_cs(v)", 1, "H47_cs call"),
    ("        # (5) chain: H46 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 56 D* at t0",
     "        # (5) chain: H47 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 57 D* at t0", 1, "G4 chain comment"),
    ("        n0 = t0 * (v + 1) - 46", "        n0 = t0 * (v + 1) - 47", 1, "n0"),
    ("        assert C(n0, t0 - 1) > 56 * Dstar(t0, v), (v, t0)",
     "        assert C(n0, t0 - 1) > 57 * Dstar(t0, v), (v, t0)", 1, "C>57D*"),
    ("            n = t * (v + 1) - 46", "            n = t * (v + 1) - 47", 1, "ratio n"),
    ("            assert C(n, t) * t == C(n, t - 1) * (t * v - 45), (v, t)",
     "            assert C(n, t) * t == C(n, t - 1) * (t * v - 46), (v, t)", 1, "ratio id1"),
    ("            assert Dstar(t + 1, v) * t**45 <= Dstar(t, v) * (t + 1) * (t + 2)**45, (v, t)",
     "            assert Dstar(t + 1, v) * t**46 <= Dstar(t, v) * (t + 1) * (t + 2)**46, (v, t)", 1, "ratio id2"),
    ("            assert (t * v - 45) * t**45 >= (t + 1) * (t + 2)**45, (v, t)",
     "            assert (t * v - 46) * t**46 >= (t + 1) * (t + 2)**46, (v, t)", 1, "ratio id3"),
    ("        assert E_TABLE[v] == {2: 108, 3: 285}[v]", "        assert E_TABLE[v] == {2: 110, 3: 292}[v]", 1, "G5 E assert"),
    ("    # phase-boundary contrast: v=3 exits at 285; v=4 never exits",
     "    # phase-boundary contrast: v=3 exits at 292; v=4 never exits", 1, "G5 contrast comment"),
    ("    assert below_fast(285, 3) and not below_fast(286, 3)",
     "    assert below_fast(292, 3) and not below_fast(293, 3)", 1, "G5 contrast"),
    ("    for t in (286, 2860, 28600):", "    for t in (293, 2930, 29300):", 1, "G5 far grid"),
    ("    # A47 = A_a with a=46: structural form already asserted in G2; here the\n    # v*(46) = 4 observation grid and the universal small-v closed values.",
     "    # A48 = A_a with a=47: structural form already asserted in G2; here the\n    # v*(47) = 4 observation grid and the universal small-v closed values.", 1, "G6 comment"),
    ("    assert A47(2) == -11 * 3**42 - 2**45, A47(2)", "    assert A48(2) == -11 * 3**43 - 2**46, A48(2)", 1, "G6 A2"),
    ("    assert A47(3) == -10 * 4**42 - 3**45, A47(3)", "    assert A48(3) == -10 * 4**43 - 3**46, A48(3)", 1, "G6 A3"),
    ("    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=46: v^45 -> 0, v^44 -> 39)",
     "    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=47: v^46 -> 0, v^45 -> 40)", 1, "G6 lead comment"),
    ("    assert A47_CS[45] == 0 and A47_CS[44] == 39, A47_CS",
     "    assert A48_CS[46] == 0 and A48_CS[45] == 40, A48_CS", 1, "G6 A_CS idx"),
    ("(Same constructor as K8303 G6 / K8305-K8376 G2; independence check for a=46.)",
     "(Same constructor as K8303 G6 / K8305-K8377 G2; independence check for a=47.)", 1, "builder doc"),
    ("G2_lemma_P_L46", "G2_lemma_P_L47", 1, "gate G2 name"),
    ("G3_lemma_U46up_never_exit", "G3_lemma_U47up_never_exit", 1, "gate G3 name"),
    ("G4_lemma_U46down_finite_classes", "G4_lemma_U47down_finite_classes", 1, "gate G4 name"),
    # general name reps (LAST; remaining occurrences measured after all
    # specific reps: NUML46_TPOLY 10 = raw 13 minus B1 table def 1, B2
    # comment 1 and the G2-lead specific 1; NumL46 25 = raw 29 minus
    # below_fast 1, G2-rhs 1, dNum-doc 1 and the dk-comment 1; A47 4 =
    # the bare sign asserts A<0 (G4, G6) and A>0 (G3 grid, G6) — the
    # STABLE YEAR keeps the assert count at 19 (W1 wording-only)).
    ("NUML46_TPOLY", "NUML47_TPOLY", 10, "gen NUML47_TPOLY"),
    ("NumL46", "NumL47", 25, "gen NumL47"),
    ("A47", "A48", 4, "gen A48"),
]
rep(G3FIRST_OLD, G3FIRST_NEW, 1, "W1 G3 wording block 19 asserts, ordinals only")
for old, new, cnt, label in R:
    rep(old, new, cnt, label)

# ------------------------------------------------------ phase 6: audit ----
STALE = ["NumL46", "NUML46", "A47", "H46", "L46", "U46", "EXITL46",
         " 56 *", "+ 56", "56 D*", "{2: 108", "{3: 43}",
         "(t - 46)", "N - 46", "(v + 1) - 46", "t * v - 45", "t**45",
         "(t + 2)**45", "3**42", "4**42", "2**45",
         "258623241511168180642964355153611979969197632389120000000000 *",
         "K8305-K8376", "below_fast(285", "below_fast(286",
         "(286, 2860, 28600)", "exits at 285", "P_L46", "v^45 -> 0",
         "v^44 -> 39", "k = 0..47", "(k <= 47)", "range(47, -1", "b45",
         "cs[45] += -45", "cs[46] += v\n    cs[45]",
         "for i in range(45)",
         "TWENTY-FIRST", "FOURTH v=5", "FOURTH v=6", "SIXTH v=7",
         "FIRST v=8 two-point year", "SIXTH v=9", "SECOND v=10",
         "NINTH year on the a-3", "TRIPLE FRONT-EVENT",
         "range(1, 48)", "range(2, 48)", "range(4, 48)",
         "range(m + 1, 48)", "for k in range(48)", "range(0, 47)",
         "range(46, 57)", "for k in range(48)]",
         "build_NumL_a(46)", "DEFS = (1, 46)"]
for t in STALE:
    n = src.count(t)
    assert n == 0, ("stale token", t, n)

# positive sanity: key new tokens present
for t, c in [("NUML47_TPOLY", 13), ("A48", None), ("H47_cs", 2),
             ("k_lo = 13", 1), ("k_lo = 12", 2), ("k_lo = 11", 1),
             ("k_lo = 10", 1), ("k_lo = 8", 2), ("k_lo = 7", 1), ("k_lo = 9", 1),
             ("assert v == 2, (v, 12)", 1), ("assert v == 2, (v, 11)", 1),
             ("assert v == 3, (v, 7)", 1), ("assert v == 2, (v, 10)", 1),
             ("range(47, 58)", 1),
             ("12413915592536072670862289047373375038521486354677760000000000", 1),
             ("{2: 110, 3: 292}", 2), ("{2: 39, 3: 44}", 1),
             ("below_fast(292, 3)", 1), ("(293, 2930, 29300)", 1),
             ("DEFS = (1, 47)", 1), ("build_NumL_a(47)", 3),
             ("pval(D_K_CS[2], 6) == 0", None), ("pval(D_K_CS[3], 5) == 0", None),
             ("pval(D_K_CS[4], 4) == 0", 2),
             ("assert pval(D_K_CS[1], 8) == 0", 2),
             ("assert pval(D_K_CS[5], 4) == 0", 2),
             ("lo = 10", 2), ("lo = 9", 1), ("lo = 8", 3), ("lo = 7", 2),
             ("CHECKS[0] += 19", 1),
             ("STABLE YEAR", None), ("TWENTY-SECOND", None),
             ("TENTH year on the a-3", 3), ("SEVENTH v=9", None),
             ("SECOND v=8 two-point year", None),
             ("VSTAR-A-LEAD-COMPLETE", 1),
             ("positive_forall_ge(D_K_CS[0], 11)", 1),
             ("for v in range(11, 2001)", 1),
             ("if v in (4, 5, 6, 7, 8, 9, 10):", 1),
             ("elif v in (7, 8):", 1),
             ("9 if k == 1 else (7 if k == 2 else (6 if k == 3 else (5 if k == 4 else (5 if k == 5 else 4))))", 2),
             ("for v in range(9 if k == 1 else (7 if k == 2 else (6 if k == 3 else (5 if k == 4 else (5 if k == 5 else 4)))), 2001)", 1),
             ("range(0, 49)", 1), ("range(1, 49)", 2),
             ("range(2, 49)", 1), ("range(4, 49)", 1),
             ("range(m + 1, 49)", 2),
             ("dNum(4, v, 48)", 2),
             ("assert NumL47(9, v) == 0", 1)]:
    n = src.count(t)
    print("SANITY %-70s %s" % (t[:70], n))
    if c is not None:
        assert n == c, ("new token", t, n, c)

open(DST_PATH, "w").write(src)
print("written", DST_PATH, len(src), "bytes")
import py_compile
py_compile.compile(DST_PATH, doraise=True)
print("py_compile OK")
