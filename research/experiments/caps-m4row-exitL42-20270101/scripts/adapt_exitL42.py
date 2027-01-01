#!/usr/bin/env python3
"""adapt_exitL42.py — machine-generate verify_exitL42_phase.py from
verify_exitL41_phase.py (L(41) -> L(42), a=41 -> a=42).

Protocol (same as adapt_exitL41.py): ordered replacement list, specific
reps before general reps, every rep with a measured count assert; the
three data blocks (NUML42_TPOLY table, A43_CS line, A43 def) are
regenerated from the independent constructor build_NumL_a(42) (K8303
G6 lineage) and spliced. NO STRUCTURAL CHANGES at a=42 (the STABLE
YEAR directly after the first-ever quadruple front-event year a=41):
the G4 k_lo nest is UNCHANGED (k_lo=11 stays a dead branch until the
a=43 v=2 advance; k_lo=10 asserts v==2 THIRD firing; k_lo=7 asserts
v==3 SECOND firing) and every equality assert set is KEPT (only the
year-count wording advances).

Constructor-confirmed facts embedded below (extracted 2027-01-01, this
session, from build_NumL_a(42); NOT trusted from any handoff):
  t^1 coefficient = -42! = -1405006117752879898543142606244511569936384000000000
    (sign FLIPS from L(41)'s +41! — the alternating rule)
  43! = 60415263063373835637355132068513997507264512000000000
  A43(2) = -14859371093426168531 = -11*3^38 - 2^41
  A43(3) = -755615110255520404977763 = -10*4^38 - 3^41
  A43(4) = 1086557938849055368799222171 > 0
  lead: 42 elements, v^41 coeff 0, v^40 coeff 35 (= a-7), v^0 coeff -1
  e(2) = 98, e(3) = 260 (pair-law anchor value), m(2) = 35, m(3) = 39
"""
import re
import importlib.util
from math import factorial

SPEC = importlib.util.spec_from_file_location("pc42", "precheck_L42.py")
PC = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PC)

SRC_PATH = "verify_exitL41_phase.py"
DST_PATH = "verify_exitL42_phase.py"

# ---------------------------------------------------------- data blocks ---
tab42 = PC.build_NumL_a(42)
assert len(tab42) == 44, len(tab42)
assert tab42[0] == [0]
assert tab42[1] == [-factorial(42), 0], tab42[1]         # t^1 = -42!
assert tab42[1][0] == -1405006117752879898543142606244511569936384000000000
F43 = factorial(43)
assert F43 == 60415263063373835637355132068513997507264512000000000
lead = tab42[43]
assert len(lead) == 42 and lead[41] == 0 and lead[40] == 35 and lead[0] == -1
A43v = lambda v: PC.pval(lead, v)
assert A43v(2) == -11 * 3**38 - 2**41 == -14859371093426168531
assert A43v(3) == -10 * 4**38 - 3**41 == -755615110255520404977763
assert A43v(4) == 1086557938849055368799222171
assert A43v(3) < 0 < A43v(4)
# cross-check formatting functions against the L(41) embedded blocks
src41 = open(SRC_PATH).read()
tab41 = PC.build_NumL_a(41)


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


m_old_tab = re.search(r"(NUML41_TPOLY = \[\n.*?\n\])\n", src41, re.S)
assert fmt_table("NUML41_TPOLY", tab41) == m_old_tab.group(1), "table fmt mismatch"
m_old_A = re.search(r"def A42\(v\):\n    return \(\n(.*?)\)\n\ndef pval", src41, re.S)
assert fmt_A(tab41[42], "A42") == "def A42(v):\n    return (\n" + m_old_A.group(1) + ")", "A fmt mismatch"

NEW_TABLE = fmt_table("NUML42_TPOLY", tab42)
NEW_ADEF = fmt_A(lead, "A43")
NEW_ACS = ("# A43_CS: v^0..v^41 (published convention: v^{a-1} coefficient 0 kept\n"
           "# at the tail, 42 elements) — identical to NUML42_TPOLY[43].\n"
           "A43_CS = [" + ", ".join(str(c) for c in lead) + "]   # v^0..v^41 (v^41 coeff 0)")

# ---------------------------------------------------------- docstring -----
NEW_DOC = '''"""verify_exitL42_phase.py — CAPS cross-divisor m=4 row L(42)=(42,1), d=2 side:
the THIRTY-FIFTH finite-v PHASE-TRANSITION EXIT theorem EXITL42-P. L(42)
exits for v in [2,3] with e(v) = 98, 260 and NEVER EXITS for v >= 4
(below-Phi(5) for every t >= 4). Thirty-fifth instance; the boundary
REPEATS at v=4 for the TWENTY-FOURTH time — the 2-element finite class is
maintained twenty-four times in a row (support 35 instances, a=8..42).
TWENTY-NINTH CONSECUTIVE VSTAR-A HIT (v_A(a) = 4 for all a >= 18, K8310).
STABLE YEAR — the FIRST stable year directly after an event year (a=41
was the first-ever QUADRUPLE front-event year): every front is KEPT.
v=2 KEEPS the 10-level front {0..9} (k_lo=10 THIRD firing; the every-3
line 28, 31, 34, 37, 40, next advance a=43 — the k_lo=11 branch stays
a DEAD branch); v=3 KEEPS the 7-LEVEL front {0..6} (k_lo=7 SECOND
firing; the every-4 line 29, 33, 37, 41, next advance a=45); v=4 KEEPS
the 5-POINT deepened seed {0,1,2,3,4} (SEVENTEENTH deepened instance,
SECOND year of the FIRST 5-point seed; d_4(4,4) = 0 is the SECOND d_4
equality year; Num(4,4) = Num(5,4) = Num(6,4) = Num(7,4) = Num(8,4) =
0); v=5 KEEPS the 3-point seed {0,1,2} (sixth year); v=6 KEEPS {0,1}
(seventh year); v=7 KEEPS {0,1} (SECOND v=7 two-point instance; the
every-8 line 33, 41, next advance a=49); v=8 KEEPS its seed {0} (SIXTH
v=8 instance year, seed(8) = 37 = 4*8+5; next advance a=46); v=9 KEEPS
its seed {0} (SECOND v=9 instance year, seed(9) = 41 = 4*9+5); v=10
KEEPS the EMPTY front (seed(10) = 45 = 4*10+5, SEED-T).
OBSERVATIONS AT a=42 (0052z claim ee69a57f: ALL constructor
predictions CONFIRMED by precheck_L42): the d_0 equality set KEEPS the
SIX-VALUE {4,5,6,7,8,9} (positivity from v = 10 — v=10 is the NEW tv=40
degenerate point and is POSITIVE at t=4); d_1 equality KEEPS {4,5,6,7}
(positivity from v = 8); d_2 equality KEEPS {4,5} (positivity from
v = 6); d_3 equality stays {4} (positivity from v = 5); d_4 equality
{4} is in its SECOND year (positivity from v = 5). Num(4,2) =
Num(4,3) = 0 seeds both finite single crossings from equality at t=4.
e(2) = 98 (+3 — non-glitch return; the sequence ..., 88, 90, 93, 95,
98 for a=37..42). e(3) = 260 (previous 253, +7 — EXACTLY the ANCHOR
VALUE of the K8348/K8352 closed form e(3)(a) = 260 + 32*floor((a-43)/5)
+ r(a mod 5), r = {3: 6, 4: 12, 0: 19, 1: 25, 2: 32}; the law holds
from a=38 and a=42 is its FIRST out-of-sample test year — the SECOND
hit after a=41's 253 = 260 + 32*(-1) + 25). Final sequential ratio
e(3)/e(2) = 260/98 = 2.6531 (FALLING from 2.6632). m(2) = 35 — BOTH
L3 stall laws AGREE at a=42 (the old law a-5-floor((a-22)/8) = 42-5-2
= 35 and the K8338 L3-PRIME a-5-floor((a-21)/8) = 35; the laws branch
only at a = 5 mod 8 and 42 = 2 mod 8; next branch a=45). m(3) = 39 =
a-3 — FIFTH year on the a-3 line (the 2010z K8352 offset-block model
[38,55] -> -1). A43(3) = -755615110255520404977763 < 0 < A43(4) =
1086557938849055368799222171 (sign flip stays at v=4). Degenerate
region tv <= 40: the ALL-v tracked set (K8323 lesson) grows by FIVE
points AT ONCE — the LARGEST growth ever observed (a-2 = 40 = 2^3*5
HIGHLY COMPOSITE — the K8334 DEGEN-GROWTH law fires; the new points
are (4,10),(5,8),(8,5),(10,4),(20,2)) => FORTY-EIGHT tracked points
(43 at a=41); the legacy v in {2,3,4} subset grows to THIRTY-FOUR
points.

THEOREM EXITL42-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L42) = 53 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-42)C(N-1,t-1)
             - 2C(N-42,t) - (t-1)C(N-42,t-1)            (raw, 3 base levels)
    V*D* = C(N-42,t-1)*NumL42 + 53*D*,  D* = t(tv)(tv-1)...(tv-40) > 0
    NumL42 = A43(v) t^43 + ... (degree 43 in t; closed form below)
    A43(v) = 2v^3(v+1)^38 - (v+1)^41 - v^41
           = 35*v**40 + ... (machine-embedded expanded form, G2-checked)
    A43 < 0 for v in [2,3], A43 > 0 for v >= 4.  D^43 NumL42 = 43!*A43(v).

  (a) Lemma U42-up (v >= 4): d_k(v) := D^k NumL42(4,v) > 0 for k =
      5..43 and d_0, d_1, d_2, d_3, d_4 >= 0 with equality ONLY at
      v=4 (d_0 = d_1 = d_2 = d_3 = d_4 = 0 — the 5-point t-deepened
      seed Num(4,4) = Num(5,4) = Num(6,4) = Num(7,4) = Num(8,4) = 0,
      SEVENTEENTH deepened instance, SECOND year of the FIRST 5-point
      seed), at v=5 (d_0 = d_1 = d_2 = 0, SIXTH v=5 three-point seed
      year, Num(4,5) = Num(5,5) = Num(6,5) = 0), at v=6 (d_0 = d_1 =
      0 — the SEVENTH v=6 two-point seed year, seed(6) = 29), at v=7
      (d_0 = d_1 = 0 — the SECOND v=7 two-point instance, seed(7) =
      33), at v=8 (d_0 = 0 — the SIXTH v=8 seed year, seed(8) = 37 =
      4*8+5) and at v=9 (d_0 = 0 — the SECOND v=9 seed year, seed(9)
      = 41 = 4*9+5); D^43 = 43!*A43(v) > 0. Ascending induction =>
      NumL42 non-negative and strictly increasing from t=9 (v=4) /
      t=7 (v=5) / t=6 (v=6 and v=7) / t=5 (v >= 8, including the
      kept v=8 and v=9 seeds) => V >= 53 => below for ALL t >= 4.
      NEVER EXIT.
  (b) Lemma U42-down (v in [2,3]): m(2) = 35 (BOTH L3 stall laws
      agree at a=42), m(3) = 39 = a-3 (FIFTH year on the a-3 line,
      2010z K8352 offset model). Descending induction above m;
      single crossings below. NumL42 >= 0 <=> [4, e_num(v)].
      Zero fronts: v=2 KEEPS the 10-level {0..9} (k_lo = 10, THIRD
      firing; next every-3 advance a=43), v=3 KEEPS the 7-level
      {0..6} (k_lo = 7, SECOND firing — the every-4 advance line 29,
      33, 37, 41); both seed single crossings from equality at t=4.
  (c) Assembly: chain R(t) = C(N-42,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H42(t,v) = (tv-41)t^41 - (t+1)(t+2)^41
      >= 0; base C > 52 D* at t0 => NOT beyond; window scanned.
      below <=> [4,e(v)].
  (d) Lead structure: A43(v) = A_a(v), a=42 in the K8303 general ladder
      lead lemma (v^{a-2} coefficient a-7 = 35); hardcoded table
      cross-checked against build_NumL_a(42).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^43 constant + t^43 lead + t^0 zero; G3 U42-up (v >= 4,
with the d_0(4)/d_0(5)/d_0(6)/d_0(7)/d_0(8)/d_0(9) = 0,
d_1(4)/d_1(5)/d_1(6)/d_1(7) = 0, d_2(4)/d_2(5) = 0, d_3(4) = 0 and
d_4(4) = 0 equality-seed exceptions — the STABLE YEAR: every equality
set is KEPT from a=41, only the year counts advance); G4 U42-down (v in
[2,3], v=2 KEEPS the 10-level front k_lo=10 — THIRD firing, v=3 KEEPS
the 7-level front k_lo=7 — SECOND firing (the G4 nest is UNCHANGED: the
k_lo=11 branch stays dead until the a=43 v=2 advance)) + chain H42;
G5 assembly + phase-boundary contrast; G6 lead structure (A43 sign
grid, closed values A_a(2), A_a(3), v^{a-1}=0, v^{a-2} = a-7 = 35).

Standard library only. Exact integer arithmetic throughout.
Conventions (K8069/K8086/K8287): t >= 4, w >= 4, N = t(w-1),
below <=> B < Phi(5) <=> V >= 1 (proposition delta_5).
"""'''

src = open(SRC_PATH).read()

# ------------------------------------------------------ phase 1: docstring
i0 = src.index('"""')
i1 = src.index('"""', 3) + 3
assert src[:i0] == "", "docstring must start at byte 0"
src = NEW_DOC + src[i1:]

# ------------------------------------------------------ phase 2: splices ---
def splice_regex(pat, new, cnt, label, flags=0):
    global src
    ms = re.findall(pat, src, flags)
    assert len(ms) == cnt, (label, len(ms), cnt)
    src = re.sub(pat, new.replace("\\", "\\\\"), src, flags=flags)

# B1: NUML41_TPOLY table -> NUML42_TPOLY (constructor output)
splice_regex(r"NUML41_TPOLY = \[\n.*?\n\]\n", NEW_TABLE + "\n", 1, "B1 table", re.S)

# B2: A42_CS comment block + line -> A43_CS
splice_regex(r"# A42_CS: v\^0\.\.v\^40.*?# v\^0\.\.v\^40 \(v\^40 coeff 0\)\n",
             NEW_ACS + "\n", 1, "B2 A43_CS", re.S)

# B3: def A42 -> def A43 (expanded constructor output)
splice_regex(r"def A42\(v\):\n    return \(\n.*?\)\n\ndef pval",
             NEW_ADEF + "\n\ndef pval", 1, "B3 A43 def", re.S)

# ------------------------------------------------- phase 3: comment blocks --
def splice_block(start_pat, end_pat, new, label):
    global src
    pat = re.compile("(" + start_pat + ".*?" + end_pat + ")\n", re.S)
    ms = pat.findall(src)
    assert len(ms) == 1, (label, len(ms))
    src = pat.sub(new.replace("\\", "\\\\") + "\n", src, count=1)

# C-G3: universal-positivity comment block
NEW_G3COMMENT = """    # universal positivity for v >= 4 (sound dominance bound + grid); the
    # a=42 STABLE YEAR (0052z claim ee69a57f, constructor precheck
    # P3/P4 ALL PASS) for the equality structure — EVERY equality set
    # is KEPT from a=41: d_0 equality set KEEPS the SIX-VALUE
    # {4,5,6,7,8,9} (v=9 KEEPS its seed {0}, SECOND v=9 instance year,
    # seed(9) = 41 = 4*9+5, SEED-T; d_0 positivity from v = 10 — v=10
    # is the NEW tv=40 degenerate point and is POSITIVE at t=4); d_1
    # equality KEEPS {4,5,6,7} (positivity from v = 8); the v=5 front
    # KEEPS the 3-point seed {0,1,2} (d_1(5) = d_2(5) = 0, Num(4,5) =
    # Num(5,5) = Num(6,5) = 0, SIXTH v=5 three-point seed year — d_2
    # positivity from v = 6); the v=4 front KEEPS the 5-point seed
    # {0,1,2,3,4} (d_1(4) = d_2(4) = d_3(4) = d_4(4) = 0, Num(4,4) =
    # Num(5,4) = Num(6,4) = Num(7,4) = Num(8,4) = 0, SEVENTEENTH
    # deepened instance, SECOND year of the FIRST 5-point seed; d_4
    # equality SECOND year, positivity from v = 5); v=6 KEEPS {0,1}
    # (d_1(6) = 0, SEVENTH v=6 two-point seed year); v=8 KEEPS its
    # seed {0} (d_0(8) = 0, SIXTH v=8 instance, seed(8) = 37)"""
splice_block(r"    # universal positivity for v >= 4",
             r"seed\(8\) = 37\)", NEW_G3COMMENT, "G3 comment")

# C-ASC: ascending corroboration comment block
NEW_ASCCOMMENT = """    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 KEEPS the DEEPENED five-point equality Num(4,4) =
    # Num(5,4) = Num(6,4) = Num(7,4) = Num(8,4) = 0 — seventeenth
    # deepened instance, SECOND year of the FIRST 5-point seed: flat
    # at t=5,6,7,8, strictly increasing from t=9; v=5 KEEPS the
    # three-point seed Num(4,5) = Num(5,5) = Num(6,5) = 0, strictly
    # increasing from t=7; v=6 keeps the two-point seed Num(4,6) =
    # Num(5,6) = 0, strictly increasing from t=6; v=7 KEEPS the
    # two-point seed Num(4,7) = Num(5,7) = 0, strictly increasing
    # from t=6; v=8 (sixth year) and v=9 (second year) keep Num(4,v)
    # = 0, strictly increasing from t=5)"""
splice_block(r"    # ascending corroboration:",
             r"strictly increasing from t=5\)", NEW_ASCCOMMENT, "ASC comment")

# C-G4: m(v)-structure comment block
NEW_G4COMMENT = """        # (1) m(v) structure (zero fronts at a=42, the STABLE YEAR
        # directly after the first-ever quadruple front-event year
        # a=41: v=2 KEEPS the 10-LEVEL front {0,..,9} (k_lo=10 THIRD
        # firing — the every-3 line 28, 31, 34, 37, 40, next advance
        # a=43; the G4 nest KEEPS the k_lo=11 dead branch for that
        # advance); v=3 KEEPS the 7-LEVEL front {0,1,2,3,4,5,6}
        # (k_lo=7 SECOND firing — the every-4 line 29, 33, 37, 41,
        # next advance a=45); Num(4,v) = 0 for both seeds the single
        # crossing Num >= 0 on [4, e] from equality at t=4;
        # m(3) = 39 = a-3 is the FIFTH year on the a-3 line
        # (2010z K8352 offset model)"""
splice_block(r"        # \(1\) m\(v\) structure",
             r"offset model\)", NEW_G4COMMENT, "G4 comment")

# ------------------------------- phase 4: equality-assert wording block ----
def rep(old, new, cnt, label):
    global src
    n = src.count(old)
    assert n == cnt, (label, n, cnt)
    src = src.replace(old, new)

G3FIRST_OLD = '''    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 5-point deepened seed {0,1,2,3,4}, SIXTEENTH deepened instance)"
    assert pval(D_K_CS[0], 5) == 0, "d0(5) must be 0 (v=5 front {0,1,2}, FIFTH v=5 three-point seed year)"
    assert pval(D_K_CS[0], 6) == 0, "d0(6) must be 0 (v=6 front {0,1}, SIXTH v=6 two-point seed year)"
    assert pval(D_K_CS[0], 7) == 0, "d0(7) must be 0 (v=7 front {0,1} ADVANCE, SECOND v=7 two-point instance: seed(7)=33)"
    assert pval(D_K_CS[0], 8) == 0, "d0(8) must be 0 (v=8 KEEPS its seed {0}, FIFTH v=8 instance year: seed(8)=37=4*8+5)"
    assert pval(D_K_CS[0], 9) == 0, "d0(9) must be 0 (v=9 SEEDS {0}, FIRST v=9 instance year: seed(9)=41=4*9+5, SEED-T)"
    assert pval(D_K_CS[1], 4) == 0, "d1(4) must be 0 (v=4 front {0,1,2,3,4}, first t-deepening of the 5-point seed)"
    assert pval(D_K_CS[1], 5) == 0, "d1(5) must be 0 (v=5 front {0,1,2}, FIFTH v=5 three-point seed year)"
    assert pval(D_K_CS[1], 6) == 0, "d1(6) must be 0 (v=6 front {0,1}, SIXTH v=6 two-point seed year)"
    assert pval(D_K_CS[1], 7) == 0, "d1(7) must be 0 (v=7 front {0,1} ADVANCE, SECOND v=7 two-point instance)"
    assert pval(D_K_CS[2], 4) == 0, "d2(4) must be 0 (v=4 front {0,1,2,3,4}, second t-deepening)"
    assert pval(D_K_CS[2], 5) == 0, "d2(5) must be 0 (v=5 front {0,1,2}, FIFTH v=5 3-point seed year, second t-deepening)"
    assert pval(D_K_CS[3], 4) == 0, "d3(4) must be 0 (v=4 front {0,1,2,3,4}, third t-deepening)"
    assert pval(D_K_CS[4], 4) == 0, "d4(4) must be 0 (v=4 front {0,1,2,3,4}, FOURTH t-deepening — FIRST d_4 equality in the series, 5-point seed)"
    CHECKS[0] += 14
'''
G3FIRST_NEW = '''    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 5-point deepened seed {0,1,2,3,4} KEPT, SEVENTEENTH deepened instance)"
    assert pval(D_K_CS[0], 5) == 0, "d0(5) must be 0 (v=5 front {0,1,2} KEPT, SIXTH v=5 three-point seed year)"
    assert pval(D_K_CS[0], 6) == 0, "d0(6) must be 0 (v=6 front {0,1} KEPT, SEVENTH v=6 two-point seed year)"
    assert pval(D_K_CS[0], 7) == 0, "d0(7) must be 0 (v=7 front {0,1} KEPT, SECOND v=7 two-point instance: seed(7)=33)"
    assert pval(D_K_CS[0], 8) == 0, "d0(8) must be 0 (v=8 KEEPS its seed {0}, SIXTH v=8 instance year: seed(8)=37=4*8+5)"
    assert pval(D_K_CS[0], 9) == 0, "d0(9) must be 0 (v=9 KEEPS its seed {0}, SECOND v=9 instance year: seed(9)=41=4*9+5, SEED-T)"
    assert pval(D_K_CS[1], 4) == 0, "d1(4) must be 0 (v=4 front {0,1,2,3,4} KEPT, first t-deepening of the 5-point seed)"
    assert pval(D_K_CS[1], 5) == 0, "d1(5) must be 0 (v=5 front {0,1,2} KEPT, SIXTH v=5 three-point seed year)"
    assert pval(D_K_CS[1], 6) == 0, "d1(6) must be 0 (v=6 front {0,1} KEPT, SEVENTH v=6 two-point seed year)"
    assert pval(D_K_CS[1], 7) == 0, "d1(7) must be 0 (v=7 front {0,1} KEPT, SECOND v=7 two-point instance)"
    assert pval(D_K_CS[2], 4) == 0, "d2(4) must be 0 (v=4 front {0,1,2,3,4} KEPT, second t-deepening)"
    assert pval(D_K_CS[2], 5) == 0, "d2(5) must be 0 (v=5 front {0,1,2} KEPT, SIXTH v=5 3-point seed year, second t-deepening)"
    assert pval(D_K_CS[3], 4) == 0, "d3(4) must be 0 (v=4 front {0,1,2,3,4} KEPT, third t-deepening)"
    assert pval(D_K_CS[4], 4) == 0, "d4(4) must be 0 (v=4 front {0,1,2,3,4} KEPT, FOURTH t-deepening — SECOND d_4 equality year, 5-point seed)"
    CHECKS[0] += 14
'''
rep(G3FIRST_OLD, G3FIRST_NEW, 1, "S4a G3 first block wording")

# ------------------------------------------------------ phase 5: rep list --
R = [
    # below_fast block (Pascal form const a+11 = 53, N-42)
    ("# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 51 D* >= 0\ndef below_fast(t, v):\n    N = t * (v + 1)\n    return C(N - 41, t - 1) * NumL41(t, v) + 51 * Dstar(t, v) >= 0",
     "# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 52 D* >= 0\ndef below_fast(t, v):\n    N = t * (v + 1)\n    return C(N - 42, t - 1) * NumL42(t, v) + 52 * Dstar(t, v) >= 0", 1, "below_fast"),
    # H41_cs -> H42_cs block
    ("# H41(t, v) = (tv-40)t^40 - (t+1)(t+2)^40 as t-poly at fixed v (ascending)\ndef H41_cs(v):\n    h = [0]*42\n    b40 = [comb(40, j) * 2**(40 - j) for j in range(41)]   # (t+2)^40\n    for j in range(41):\n        h[j + 1] += b40[j]\n        h[j] += b40[j]\n    cs = [0]*42\n    cs[41] += v\n    cs[40] += -40\n    for j in range(42):\n        cs[j] -= h[j]\n    return cs",
     "# H42(t, v) = (tv-41)t^41 - (t+1)(t+2)^41 as t-poly at fixed v (ascending)\ndef H42_cs(v):\n    h = [0]*43\n    b41 = [comb(41, j) * 2**(41 - j) for j in range(42)]   # (t+2)^41\n    for j in range(42):\n        h[j + 1] += b41[j]\n        h[j] += b41[j]\n    cs = [0]*43\n    cs[42] += v\n    cs[41] += -41\n    for j in range(43):\n        cs[j] -= h[j]\n    return cs", 1, "H42_cs"),
    ("DEFS = (1, 41)", "DEFS = (1, 42)", 1, "DEFS"),
    ("    return (52 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)\n            - 2 * C(N - 1, t) - (t - 41) * C(N - 1, t - 1)\n            - 2 * C(N - 41, t) - (t - 1) * C(N - 41, t - 1))",
     "    return (53 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)\n            - 2 * C(N - 1, t) - (t - 42) * C(N - 1, t - 1)\n            - 2 * C(N - 42, t) - (t - 1) * C(N - 42, t - 1))", 1, "V_raw"),
    ('"""Raw 3-base-level closed form of V(L41)."""',
     '"""Raw 3-base-level closed form of V(L42)."""', 1, "V_raw doc"),
    ("# ------------------------------------------------ L(41) machinery ----------",
     "# ------------------------------------------------ L(42) machinery ----------", 1, "machinery hdr"),
    ("    for i in range(40):", "    for i in range(41):", 1, "Dstar range"),
    ('"""D^k NumL41 at t via binomial sum (k <= 42)."""',
     '"""D^k NumL42 at t via binomial sum (k <= 43)."""', 1, "dNum doc"),
    ("    for k in range(42, -1, -1):", "    for k in range(43, -1, -1):", 1, "NumL42 def range"),
    ("# D_K_CS[k] = d_k(v) = D^k NumL41(4, v) as v-polynomial, k = 0..42.",
     "# D_K_CS[k] = d_k(v) = D^k NumL42(4, v) as v-polynomial, k = 0..43.", 1, "dk comment"),
    ("E_TABLE = {2: 95, 3: 253}", "E_TABLE = {2: 98, 3: 260}", 1, "E_TABLE"),
    ("M_TABLE = {2: 34, 3: 38}", "M_TABLE = {2: 35, 3: 39}", 1, "M_TABLE"),
    ("for k in range(1, 43):", "for k in range(1, 44):", 2, "range1_43"),
    ("for k in range(0, 43):", "for k in range(0, 44):", 1, "range0_43"),
    ("for v in range(2, 43):", "for v in range(2, 44):", 1, "range2_43"),
    ("for v in range(4, 43):", "for v in range(4, 44):", 1, "range4_43"),
    ("for k in range(43):", "for k in range(44):", 1, "range43 loop"),
    ("for k in range(43)]", "for k in range(44)]", 1, "range43 cs_t"),
    ("    for k in range(0, 42):", "    for k in range(0, 43):", 1, "step identity"),
    ("    for t in range(41, 52):", "    for t in range(42, 53):", 1, "pascal grid"),
    ("range(m + 1, 43):", "range(m + 1, 44):", 2, "range_m_43"),
    ("    built = build_NumL_a(41)", "    built = build_NumL_a(42)", 1, "built a42"),
    ("    # hardcoded table == independent constructor (build_NumL_a(41), K8303 G6)",
     "    # hardcoded table == independent constructor (build_NumL_a(42), K8303 G6)", 1, "G2 hdr comment"),
    ("            n = N - 41", "            n = N - 42", 1, "G2 n"),
    ("            assert n - t + 1 == t * v - 40, (t, w)", "            assert n - t + 1 == t * v - 41, (t, w)", 1, "G2 n-t+1"),
    ("* NumL41(t, v) + 52 * Ds", "* NumL42(t, v) + 53 * Ds", 1, "G2 rhs const"),
    ("assert pval(NUML41_TPOLY[42], v) == A42(v), v", "assert pval(NUML42_TPOLY[43], v) == A43(v), v", 1, "G2 lead pval"),
    ("assert A42(v) == 2*v**3*(v+1)**37 - (v+1)**40 - v**40, v",
     "assert A43(v) == 2*v**3*(v+1)**38 - (v+1)**41 - v**41, v", 1, "G2 lead closed"),
    ("assert dNum(4, v, 42) == 1405006117752879898543142606244511569936384000000000 * A42(v), v",
     "assert dNum(4, v, 43) == 60415263063373835637355132068513997507264512000000000 * A43(v), v", 1, "G2 D43 const"),
    ("assert dNum(9, v, 42) == dNum(4, v, 42), v", "assert dNum(9, v, 43) == dNum(4, v, 43), v", 1, "G2 D43 t9"),
    ("    # t^42 lead: A42(v) and its structural form", "    # t^43 lead: A43(v) and its structural form", 1, "G2 lead comment"),
    ("    # D^42 constant", "    # D^43 constant", 1, "G2 D43 comment"),
    ("    # D^42 > 0 for v >= 4", "    # D^43 > 0 for v >= 4", 1, "G3 D43 comment"),
    ("nbA = positive_forall_ge(A42_CS, 4)", "nbA = positive_forall_ge(A43_CS, 4)", 1, "nbA"),
    ('BOUNDS["up_A42_nb"] = nbA', 'BOUNDS["up_A43_nb"] = nbA', 1, "up_A43_nb"),
    ("            assert V_raw(t, w) >= 52, (v, t)", "            assert V_raw(t, w) >= 53, (v, t)", 1, "G3 V>=53"),
    ("assert A42(v) < 0, v", "assert A43(v) < 0, v", 2, "A<0"),
    ("        hcs = H41_cs(v)", "        hcs = H42_cs(v)", 1, "H42_cs call"),
    ("        # (5) chain: H41 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 51 D* at t0",
     "        # (5) chain: H42 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 52 D* at t0", 1, "G4 chain comment"),
    ("        n0 = t0 * (v + 1) - 41", "        n0 = t0 * (v + 1) - 42", 1, "n0"),
    ("        assert C(n0, t0 - 1) > 51 * Dstar(t0, v), (v, t0)",
     "        assert C(n0, t0 - 1) > 52 * Dstar(t0, v), (v, t0)", 1, "C>52D*"),
    ("            n = t * (v + 1) - 41", "            n = t * (v + 1) - 42", 1, "ratio n"),
    ("            assert C(n, t) * t == C(n, t - 1) * (t * v - 40), (v, t)",
     "            assert C(n, t) * t == C(n, t - 1) * (t * v - 41), (v, t)", 1, "ratio id1"),
    ("            assert Dstar(t + 1, v) * t**40 <= Dstar(t, v) * (t + 1) * (t + 2)**40, (v, t)",
     "            assert Dstar(t + 1, v) * t**41 <= Dstar(t, v) * (t + 1) * (t + 2)**41, (v, t)", 1, "ratio id2"),
    ("            assert (t * v - 40) * t**40 >= (t + 1) * (t + 2)**40, (v, t)",
     "            assert (t * v - 41) * t**41 >= (t + 1) * (t + 2)**41, (v, t)", 1, "ratio id3"),
    ("        assert E_TABLE[v] == {2: 95, 3: 253}[v]", "        assert E_TABLE[v] == {2: 98, 3: 260}[v]", 1, "G5 E assert"),
    ("    # phase-boundary contrast: v=3 exits at 253; v=4 never exits",
     "    # phase-boundary contrast: v=3 exits at 260; v=4 never exits", 1, "G5 contrast comment"),
    ("    assert below_fast(253, 3) and not below_fast(254, 3)",
     "    assert below_fast(260, 3) and not below_fast(261, 3)", 1, "G5 contrast"),
    ("    for t in (254, 2540, 25400):", "    for t in (261, 2610, 26100):", 1, "G5 far grid"),
    ("    # A42 = A_a with a=41: structural form already asserted in G2; here the\n    # v*(41) = 4 observation grid and the universal small-v closed values.",
     "    # A43 = A_a with a=42: structural form already asserted in G2; here the\n    # v*(42) = 4 observation grid and the universal small-v closed values.", 1, "G6 comment"),
    ("    assert A42(2) == -11 * 3**37 - 2**40, A42(2)", "    assert A43(2) == -11 * 3**38 - 2**41, A43(2)", 1, "G6 A2"),
    ("    assert A42(3) == -10 * 4**37 - 3**40, A42(3)", "    assert A43(3) == -10 * 4**38 - 3**41, A43(3)", 1, "G6 A3"),
    ("    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=41: v^40 -> 0, v^39 -> 34)",
     "    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=42: v^41 -> 0, v^40 -> 35)", 1, "G6 lead comment"),
    ("    assert A42_CS[40] == 0 and A42_CS[39] == 34, A42_CS",
     "    assert A43_CS[41] == 0 and A43_CS[40] == 35, A43_CS", 1, "G6 A_CS idx"),
    ("(Same constructor as K8303 G6 / K8305-K8357 G2; independence check for a=41.)",
     "(Same constructor as K8303 G6 / K8305-K8369 G2; independence check for a=42.)", 1, "builder doc"),
    ("G2_lemma_P_L41", "G2_lemma_P_L42", 1, "gate G2 name"),
    ("G3_lemma_U41up_never_exit", "G3_lemma_U42up_never_exit", 1, "gate G3 name"),
    ("G4_lemma_U41down_finite_classes", "G4_lemma_U42down_finite_classes", 1, "gate G4 name"),
    # A>0 grid lines (G3 + G6) — the last standalone-A42 consumers
    ("assert A42(v) > 0, v", "assert A43(v) > 0, v", 2, "A>0"),
    # general name reps (LAST; remaining occurrences measured)
    ("NUML41_TPOLY", "NUML42_TPOLY", 10, "gen NUML42_TPOLY"),
    ("NumL41", "NumL42", 22, "gen NumL42"),
]
for old, new, cnt, label in R:
    rep(old, new, cnt, label)

# ------------------------------------------------------ phase 6: audit ----
STALE = ["NumL41", "NUML41", "A42", "H41", "L41", "U41", "EXITL41",
         "range(41, 52)", " 51 *", "+ 51", "51 D*", "{2: 95",
         "(t - 41)", "N - 41", "(v + 1) - 41", "t * v - 40", "t**40", "(t + 2)**40",
         "3**37", "4**37", "2**40", "1405006117752879898543142606244511569936384000000000 *",
         "K8305-K8357", "below_fast(253", "below_fast(254", "(254, 2540, 25400)",
         "exits at 253", "P_L41", "v^40 -> 0", "v^39 -> 34", "k = 0..42",
         "(k <= 42)", "range(42, -1", "b40", "cs[40] += -40", "cs[41] += v\n    cs[40]",
         "range(1, 43)", "range(m + 1, 43)", "range(2, 43)",
         "range(4, 43)", "for i in range(40)", "CHECKS[0] += 11",
         "SECOND firing; next every-3 advance\na=43)", "SIXTEENTH"]
for t in STALE:
    n = src.count(t)
    assert n == 0, ("stale token", t, n)

# positive sanity: key new tokens present
for t, c in [("NUML42_TPOLY", 13), ("NumL42", 32), ("A43", 31), ("H42_cs", 2),
             ("k_lo = 11", 1), ("k_lo = 10", 2), ("k_lo = 7", 2),
             ("assert v == 3, (v, 6)", 1),
             ("range(42, 53)", 1),
             ("60415263063373835637355132068513997507264512000000000", 1),
             ("-1405006117752879898543142606244511569936384000000000", 1),
             ("{2: 98, 3: 260}", 2), ("{2: 35, 3: 39}", 1),
             ("below_fast(260, 3)", 1), ("(261, 2610, 26100)", 1),
             ("DEFS = (1, 42)", 1), ("build_NumL_a(42)", 3),
             ("pval(D_K_CS[4], 4) == 0", 2), ("range(10, 2001)", 1),
             ("d0(9) must be 0", 1), ("d4(4) must be 0", 1),
             ("lo = 9", 2), ("SEVENTEENTH", None), ("range(44)", None),
             ("(4, 10), (5, 8), (8, 5), (10, 4), (20, 2)", None),
             ("STABLE YEAR", None)]:
    n = src.count(t)
    print("SANITY %-55s %s" % (t, n))
    if c is not None:
        assert n == c, ("new token", t, n, c)

open(DST_PATH, "w").write(src)
print("written", DST_PATH, len(src), "bytes")
import py_compile
py_compile.compile(DST_PATH, doraise=True)
print("py_compile OK")
