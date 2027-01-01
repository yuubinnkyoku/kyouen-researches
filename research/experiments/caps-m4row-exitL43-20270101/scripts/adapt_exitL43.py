#!/usr/bin/env python3
"""adapt_exitL43.py — machine-generate verify_exitL43_phase.py from
verify_exitL42_phase.py (L(42) -> L(43), a=42 -> a=43).

Protocol (same as adapt_exitL41/42.py): ordered replacement list, specific
reps before general reps, every rep with a measured count assert; the
three data blocks (NUML43_TPOLY table, A44_CS line, A44 def) are
regenerated from the independent constructor build_NumL_a(43) (K8303 G6
lineage) and spliced. STRUCTURAL CHANGES at a=43 (the TRIPLE front-event
year — the second multi front-event year after the first-ever quadruple
a=41; three fronts advance at once for the first time):
  (S1) G4 k_lo nest: EXTENDED to level 11 (k_lo=12 dead branch created,
       assert v==2, fires at a=46) and the k_lo=11 branch assert CHANGES
       (v, 10) -> (v, 10) with k_lo = 11 FIRING at a=43 (v=2 takes the
       11-level front {0..10} — k_lo=11 FOURTH firing of the every-3
       line 34, 37, 40, 43).
  (S2) G3 equality lattice: the d_2 equality set EXTENDS to {4,5,6}
       (d_2(6) = 0 — v=6 takes the 3-point front {0,1,2}, FIRST v=6
       three-point year; d_2 positivity from v = 7) and the d_3 equality
       EXTENDS to {4,5} (d_3(5) = 0 — v=5 takes the 4-point front
       {0,1,2,3}, FIRST v=5 four-point year; d_3 positivity from v = 6);
       d_4 positivity stays from v = 5; the positivity-start selectors
       in both G3 loops change accordingly.
  (S3) ascending corroboration: v=5 deepens to the 4-point seed (flat
       t=5,6,7, strictly increasing from t=8), v=6 deepens to the 3-point
       seed (flat t=5,6, strictly increasing from t=7).
Constructor-confirmed facts embedded below (extracted 2027-01-01, this
session, from build_NumL_a(43); NOT trusted from any handoff — the 0111z
predict_L43.py advance run was confirmed point-by-point by the fresh
claim-first precheck_L43.py, ALL PASS):
  t^1 coefficient = +43! = 60415263063373835637355132068513997507264512000000000
    (sign FLIPS from L(42)'s -42! — the alternating rule)
  44! = 2658271574788448768043625811014615890319638528000000000
  A44(2) = -11*3^39 - 2^42
  A44(3) = -10*4^39 - 3^42 = -3022423968025704449124649
  A44(4) = 5437625397523735360694935559 > 0
  lead: 43 elements, v^42 coeff 0, v^41 coeff 36 (= a-7), v^0 coeff -1
  e(2) = 100, e(3) = 266, m(2) = 36, m(3) = 40
"""
import re
import importlib.util
from math import factorial

SPEC = importlib.util.spec_from_file_location("pc43", "precheck_L43.py")
PC = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PC)

SRC_PATH = "verify_exitL42_phase.py"
DST_PATH = "verify_exitL43_phase.py"

# ---------------------------------------------------------- data blocks ---
tab43 = PC.build_NumL_a(43)
assert len(tab43) == 45, len(tab43)
assert tab43[0] == [0]
assert tab43[1] == [factorial(43), 0], tab43[1]         # t^1 = +43!
assert tab43[1][0] == 60415263063373835637355132068513997507264512000000000
F44 = factorial(44)
assert F44 == 2658271574788448768043625811014615890319638528000000000
lead = tab43[44]
assert len(lead) == 43 and lead[42] == 0 and lead[41] == 36 and lead[0] == -1
A44v = lambda v: PC.pval(lead, v)
assert A44v(2) == -11 * 3**39 - 2**42
assert A44v(3) == -10 * 4**39 - 3**42 == -3022423968025704449124649
assert A44v(4) == 5437625397523735360694935559
assert A44v(3) < 0 < A44v(4)
# cross-check formatting functions against the L(42) embedded blocks
src42 = open(SRC_PATH).read()
tab42 = PC.build_NumL_a(42)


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


m_old_tab = re.search(r"(NUML42_TPOLY = \[\n.*?\n\])\n", src42, re.S)
assert fmt_table("NUML42_TPOLY", tab42) == m_old_tab.group(1), "table fmt mismatch"
m_old_A = re.search(r"def A43\(v\):\n    return \(\n(.*?)\)\n\ndef pval", src42, re.S)
assert fmt_A(tab42[43], "A43") == "def A43(v):\n    return (\n" + m_old_A.group(1) + ")", "A fmt mismatch"

NEW_TABLE = fmt_table("NUML43_TPOLY", tab43)
NEW_ADEF = fmt_A(lead, "A44")
NEW_ACS = ("# A44_CS: v^0..v^42 (published convention: v^{a-1} coefficient 0 kept\n"
           "# at the tail, 43 elements) — identical to NUML43_TPOLY[44].\n"
           "A44_CS = [" + ", ".join(str(c) for c in lead) + "]   # v^0..v^42 (v^42 coeff 0)")

# ---------------------------------------------------------- docstring -----
NEW_DOC = '''"""verify_exitL43_phase.py — CAPS cross-divisor m=4 row L(43)=(43,1), d=2 side:
the THIRTY-SIXTH finite-v PHASE-TRANSITION EXIT theorem EXITL43-P. L(43)
exits for v in [2,3] with e(v) = 100, 266 and NEVER EXITS for v >= 4
(below-Phi(5) for every t >= 4). Thirty-sixth instance; the boundary
REPEATS at v=4 for the TWENTY-FIFTH time — the 2-element finite class is
maintained twenty-five times in a row (support 36 instances, a=8..43).
THIRTIETH CONSECUTIVE VSTAR-A HIT (v_A(a) = 4 for all a >= 18, K8310).
TRIPLE FRONT-EVENT YEAR (the second multi front-event year after the
first-ever quadruple a=41; three fronts ADVANCE in one year — the
FIRST-EVER simultaneous v=5/v=6 deep-front advance, extending the
equality lattice): v=2 ADVANCES to the 11-LEVEL front {0..10} (k_lo=11
FOURTH firing; the every-3 line 34, 37, 40, 43; next advance a=46 —
the k_lo=12 dead branch is created); v=5 ADVANCES to the 4-POINT front
{0,1,2,3} (FIRST v=5 four-point year; the d_3 equality EXTENDS to
{4,5}); v=6 ADVANCES to the 3-POINT front {0,1,2} (FIRST v=6
three-point year; the d_2 equality EXTENDS to {4,5,6}); v=3 KEEPS the
7-level front {0..6} (k_lo=7 THIRD year; the every-4 line 29, 33, 37,
41, next advance a=45); v=4 KEEPS the 5-POINT deepened seed
{0,1,2,3,4} (EIGHTEENTH deepened instance, THIRD year of the FIRST
5-point seed; d_4(4,4) = 0 is the THIRD d_4 equality year); v=7 KEEPS
{0,1} (THIRD v=7 two-point instance; the every-8 line 33, 41, next
advance a=49); v=8 KEEPS its seed {0} (SEVENTH v=8 instance year,
seed(8) = 37 = 4*8+5; next advance a=46); v=9 KEEPS its seed {0}
(THIRD v=9 instance year, seed(9) = 41 = 4*9+5); v=10 KEEPS the EMPTY
front (seed(10) = 45 = 4*10+5, SEED-T).
OBSERVATIONS AT a=43 (0111z advance computation dec71945: ALL targets
CONFIRMED by the fresh claim-first precheck_L43): the d_0 equality set
KEEPS the SIX-VALUE {4,5,6,7,8,9} (positivity from v = 10); d_1
equality KEEPS {4,5,6,7} (positivity from v = 8); d_2 equality EXTENDS
to {4,5,6} (FIRST v=6 three-point year; positivity from v = 7); d_3
equality EXTENDS to {4,5} (FIRST v=5 four-point year; positivity from
v = 6); d_4 equality {4} is in its THIRD year (positivity from v = 5).
Num(4,2) = Num(4,3) = 0 seeds both finite single crossings from
equality at t=4. e(2) = 100 (+2 — the +3/+2 alternation from a=40:
40:+3, 41:+2, 42:+3, 43:+2; next +3 = 103 predicted at a=44, observation
law unproven). e(3) = 266 (previous 260, +6 — EXACTLY the K8348/K8352
closed form e(3)(a) = 260 + 32*floor((a-43)/5) + r(a mod 5), r = {3: 6,
4: 12, 0: 19, 1: 25, 2: 32}; the THIRD consecutive out-of-sample hit
after a=41's 253 = 260 + 32*(-1) + 25 and a=42's 260 anchor). Final
sequential ratio e(3)/e(2) = 266/100 = 2.6600 (RISING from 2.6531 — the
first rise since a=38). m(2) = 36 — BOTH L3 stall laws AGREE at a=43
(the old law a-5-floor((a-22)/8) = 43-5-2 = 36 and the K8338 L3-PRIME
a-5-floor((a-21)/8) = 36; the laws branch only at a = 5 mod 8 and
43 = 3 mod 8; next branch a=45 — the 0112z adjudication cc747fb8 says
the OLD law wins there and L3-PRIME fails). m(3) = 40 = a-3 — SIXTH
year on the a-3 line (the 2010z K8352 offset-block model [38,55] -> -1).
A44(3) = -3022423968025704449124649 < 0 < A44(4) =
5437625397523735360694935559 (sign flip stays at v=4). Degenerate
region tv <= 41: the ALL-v tracked set (K8323 lesson) KEEPS
FORTY-EIGHT points with ZERO growth (a-2 = 41 is PRIME — the K8334
DEGEN-GROWTH law fires only on composite a-2; the next growth year is
a=44 with 42 = 2*3*7); the legacy v in {2,3,4} subset stays
THIRTY-FOUR points.

THEOREM EXITL43-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L43) = 54 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-43)C(N-1,t-1)
             - 2C(N-43,t) - (t-1)C(N-43,t-1)            (raw, 3 base levels)
    V*D* = C(N-43,t-1)*NumL43 + 54*D*,  D* = t(tv)(tv-1)...(tv-41) > 0
    NumL43 = A44(v) t^44 + ... (degree 44 in t; closed form below)
    A44(v) = 2v^3(v+1)^39 - (v+1)^42 - v^42
           = 36*v**41 + ... (machine-embedded expanded form, G2-checked)
    A44 < 0 for v in [2,3], A44 > 0 for v >= 4.  D^44 NumL43 = 44!*A44(v).

  (a) Lemma U43-up (v >= 4): d_k(v) := D^k NumL43(4,v) > 0 for k =
      5..44 and d_0, d_1, d_2, d_3, d_4 >= 0 with equality ONLY at
      v=4 (d_0 = d_1 = d_2 = d_3 = d_4 = 0 — the 5-point t-deepened
      seed Num(4,4) = Num(5,4) = Num(6,4) = Num(7,4) = Num(8,4) = 0,
      EIGHTEENTH deepened instance, THIRD year of the FIRST 5-point
      seed), at v=5 (d_0 = d_1 = d_2 = d_3 = 0 — the FIRST v=5
      four-point year, Num(4,5) = Num(5,5) = Num(6,5) = Num(7,5) =
      0), at v=6 (d_0 = d_1 = d_2 = 0 — the FIRST v=6 three-point
      year, Num(4,6) = Num(5,6) = Num(6,6) = 0), at v=7 (d_0 = d_1 =
      0 — the THIRD v=7 two-point instance, seed(7) = 33), at v=8
      (d_0 = 0 — the SEVENTH v=8 seed year, seed(8) = 37 = 4*8+5) and
      at v=9 (d_0 = 0 — the THIRD v=9 seed year, seed(9) = 41 =
      4*9+5); D^44 = 44!*A44(v) > 0. Ascending induction => NumL43
      non-negative and strictly increasing from t=9 (v=4) / t=8
      (v=5) / t=7 (v=6) / t=6 (v=7) / t=5 (v >= 8, including the
      kept v=8 and v=9 seeds) => V >= 54 => below for ALL t >= 4.
      NEVER EXIT.
  (b) Lemma U43-down (v in [2,3]): m(2) = 36 (BOTH L3 stall laws
      agree at a=43; next branch a=45 — the 0112z adjudication
      cc747fb8 says the OLD law wins and L3-PRIME fails there),
      m(3) = 40 = a-3 (SIXTH year on the a-3 line, 2010z K8352
      offset model). Descending induction above m; single crossings
      below. NumL43 >= 0 <=> [4, e_num(v)]. Zero fronts: v=2 ADVANCES
      to the 11-level {0..10} (k_lo = 11, FOURTH firing; next every-3
      advance a=46), v=3 KEEPS the 7-level {0..6} (k_lo = 7, THIRD
      year — the every-4 advance line 29, 33, 37, 41, next a=45);
      both seed single crossings from equality at t=4.
  (c) Assembly: chain R(t) = C(N-43,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H43(t,v) = (tv-42)t^42 - (t+1)(t+2)^42
      >= 0; base C > 53 D* at t0 => NOT beyond; window scanned.
      below <=> [4,e(v)].
  (d) Lead structure: A44(v) = A_a(v), a=43 in the K8303 general ladder
      lead lemma (v^{a-2} coefficient a-7 = 36); hardcoded table
      cross-checked against build_NumL_a(43).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^44 constant + t^44 lead + t^0 zero; G3 U43-up (v >= 4,
with the d_0(4)/d_0(5)/d_0(6)/d_0(7)/d_0(8)/d_0(9) = 0,
d_1(4)/d_1(5)/d_1(6)/d_1(7) = 0, d_2(4)/d_2(5)/d_2(6) = 0, d_3(4)/d_3(5) = 0
and d_4(4) = 0 equality-seed exceptions — the TRIPLE front-event year: the
d_2 and d_3 equality sets EXTEND, every other set is KEPT from a=42);
G4 U43-down (v in [2,3], v=2 ADVANCES to the 11-level front k_lo=11 —
FOURTH firing (the G4 nest is EXTENDED: the k_lo=12 dead branch is created
for the a=46 advance), v=3 KEEPS the 7-level front k_lo=7 — THIRD year)
+ chain H43; G5 assembly + phase-boundary contrast; G6 lead structure
(A44 sign grid, closed values A_a(2), A_a(3), v^{a-1}=0, v^{a-2} = a-7 =
36).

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

# B1: NUML42_TPOLY table -> NUML43_TPOLY (constructor output)
splice_regex(r"NUML42_TPOLY = \[\n.*?\n\]\n", NEW_TABLE + "\n", 1, "B1 table", re.S)

# B2: A43_CS comment block + line -> A44_CS
splice_regex(r"# A43_CS: v\^0\.\.v\^41.*?# v\^0\.\.v\^41 \(v\^41 coeff 0\)\n",
             NEW_ACS + "\n", 1, "B2 A44_CS", re.S)

# B3: def A43 -> def A44 (expanded constructor output)
splice_regex(r"def A43\(v\):\n    return \(\n.*?\)\n\ndef pval",
             NEW_ADEF + "\n\ndef pval", 1, "B3 A44 def", re.S)

# ------------------------------------------------- phase 3: comment blocks --
def splice_block(start_pat, end_pat, new, label):
    global src
    pat = re.compile("(" + start_pat + ".*?" + end_pat + ")\n", re.S)
    ms = pat.findall(src)
    assert len(ms) == 1, (label, len(ms))
    src = pat.sub(new.replace("\\", "\\\\") + "\n", src, count=1)

# C-G3: universal-positivity comment block
NEW_G3COMMENT = """    # universal positivity for v >= 4 (sound dominance bound + grid); the
    # a=43 TRIPLE FRONT-EVENT YEAR (0111z advance computation dec71945,
    # fresh claim-first precheck_L43 ALL PASS) for the equality
    # structure — v=2/v=5/v=6 fronts ADVANCE, everything else is KEPT
    # from a=42: d_0 equality set KEEPS the SIX-VALUE {4,5,6,7,8,9}
    # (v=9 KEEPS its seed {0}, THIRD v=9 instance year, seed(9) = 41 =
    # 4*9+5, SEED-T; d_0 positivity from v = 10); d_1 equality KEEPS
    # {4,5,6,7} (positivity from v = 8); the v=5 front ADVANCES to the
    # 4-point seed {0,1,2,3} (d_1(5) = d_2(5) = d_3(5) = 0, Num(4,5) =
    # Num(5,5) = Num(6,5) = Num(7,5) = 0, FIRST v=5 four-point year —
    # d_3 positivity from v = 6); the v=6 front ADVANCES to the 3-point
    # seed {0,1,2} (d_1(6) = d_2(6) = 0, Num(4,6) = Num(5,6) =
    # Num(6,6) = 0, FIRST v=6 three-point year — d_2 positivity from
    # v = 7); the v=4 front KEEPS the 5-point seed {0,1,2,3,4} (d_1(4) =
    # d_2(4) = d_3(4) = d_4(4) = 0, Num(4,4) = Num(5,4) = Num(6,4) =
    # Num(7,4) = Num(8,4) = 0, EIGHTEENTH deepened instance, THIRD
    # year of the FIRST 5-point seed; d_4 equality THIRD year,
    # positivity from v = 5); v=7 KEEPS {0,1} (d_1(7) = 0, THIRD v=7
    # two-point instance); v=8 KEEPS its seed {0} (d_0(8) = 0, SEVENTH
    # v=8 instance, seed(8) = 37)"""
splice_block(r"    # universal positivity for v >= 4",
             r"seed\(8\) = 37\)", NEW_G3COMMENT, "G3 comment")

# C-ASC: ascending corroboration comment block
NEW_ASCCOMMENT = """    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 KEEPS the DEEPENED five-point equality Num(4,4) = Num(5,4) =
    # Num(6,4) = Num(7,4) = Num(8,4) = 0 — eighteenth deepened instance,
    # THIRD year of the FIRST 5-point seed: flat at t=5,6,7,8, strictly
    # increasing from t=9; v=5 ADVANCES to the four-point seed Num(4,5)
    # = Num(5,5) = Num(6,5) = Num(7,5) = 0, strictly increasing from
    # t=8; v=6 ADVANCES to the three-point seed Num(4,6) = Num(5,6) =
    # Num(6,6) = 0, strictly increasing from t=7; v=7 KEEPS the two-point
    # seed Num(4,7) = Num(5,7) = 0, strictly increasing from t=6; v=8
    # (seventh year) and v=9 (third year) keep Num(4,v) = 0, strictly
    # increasing from t=5)"""
splice_block(r"    # ascending corroboration:",
             r"strictly increasing from t=5\)", NEW_ASCCOMMENT, "ASC comment")

# C-G4: m(v)-structure comment block
NEW_G4COMMENT = """        # (1) m(v) structure (zero fronts at a=43, the TRIPLE
        # FRONT-EVENT YEAR — the second multi front-event year after
        # the first-ever quadruple a=41: v=2 ADVANCES to the 11-LEVEL
        # front {0,..,10} (k_lo=11 FOURTH firing — the every-3 line
        # 34, 37, 40, 43; the G4 nest is EXTENDED with the k_lo=12
        # dead branch for the a=46 advance); v=3 KEEPS the 7-LEVEL
        # front {0,1,2,3,4,5,6} (k_lo=7 THIRD firing — the every-4
        # line 29, 33, 37, 41, next advance a=45); Num(4,v) = 0 for
        # both seeds the single crossing Num >= 0 on [4, e] from
        # equality at t=4; m(3) = 40 = a-3 is the SIXTH year on the
        # a-3 line (2010z K8352 offset model)"""
splice_block(r"        # \(1\) m\(v\) structure",
             r"offset model\)", NEW_G4COMMENT, "G4 comment")

# ------------------------------------------- phase 4: structural changes --
def rep(old, new, cnt, label):
    global src
    n = src.count(old)
    assert n == cnt, (label, n, cnt)
    src = src.replace(old, new)

# S1: G4 k_lo nest — extend to level 11 (k_lo=12 dead branch for a=46)
NEST_OLD = """                                                if dNum(4, v, 10) == 0:
                                                    assert v == 2, (v, 10)
                                                    k_lo = 11
                                                else:
                                                    assert v == 2, (v, 9)
                                                    k_lo = 10
"""
NEST_NEW = """                                                if dNum(4, v, 10) == 0:
                                                    if dNum(4, v, 11) == 0:
                                                        assert v == 2, (v, 11)
                                                        k_lo = 12
                                                    else:
                                                        assert v == 2, (v, 10)
                                                        k_lo = 11
                                                else:
                                                    assert v == 2, (v, 9)
                                                    k_lo = 10
"""
rep(NEST_OLD, NEST_NEW, 1, "S1 nest extend")

# S2a: G3 positivity-start selector — bound loop (d_2 from 7, d_3 from 6)
rep("""    for k in range(1, 44):
        nb = positive_forall_ge(D_K_CS[k], 8 if k == 1 else (6 if k == 2 else (5 if k == 3 or k == 4 else 4)))""",
    """    for k in range(1, 45):
        nb = positive_forall_ge(D_K_CS[k], 8 if k == 1 else (7 if k == 2 else (6 if k == 3 else (5 if k == 4 else 4))))""",
    1, "S2a bound loop")

# S2b: G3 positivity-start selector — grid corroboration loop
rep("""    for k in range(1, 44):
        for v in range(8 if k == 1 else (6 if k == 2 else (5 if k == 3 or k == 4 else 4)), 2001):""",
    """    for k in range(1, 45):
        for v in range(8 if k == 1 else (7 if k == 2 else (6 if k == 3 else (5 if k == 4 else 4))), 2001):""",
    1, "S2b grid loop")

# S3: ascending corroboration — v=5 deepens to 4-point, v=6 to 3-point
ASC_OLD = """        elif v == 5:
            assert NumL42(5, v) == 0, v
            assert NumL42(6, v) == 0, v
            prev = NumL42(6, v)
            lo = 7
        elif v == 6:
            assert NumL42(5, v) == 0, v
            prev = NumL42(5, v)
            lo = 6
"""
ASC_NEW = """        elif v == 5:
            assert NumL43(5, v) == 0, v
            assert NumL43(6, v) == 0, v
            assert NumL43(7, v) == 0, v
            prev = NumL43(7, v)
            lo = 8
        elif v == 6:
            assert NumL43(5, v) == 0, v
            assert NumL43(6, v) == 0, v
            prev = NumL43(6, v)
            lo = 7
"""
rep(ASC_OLD, ASC_NEW, 1, "S3 asc elifs")

# S4a: G3 equality-assert wording block (16 asserts, +2 equality lines)
G3FIRST_OLD = '''    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 5-point deepened seed {0,1,2,3,4} KEPT, SEVENTEENTH deepened instance)"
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
G3FIRST_NEW = '''    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 5-point deepened seed {0,1,2,3,4} KEPT, EIGHTEENTH deepened instance, THIRD year)"
    assert pval(D_K_CS[0], 5) == 0, "d0(5) must be 0 (v=5 front ADVANCES to {0,1,2,3}, FIRST v=5 four-point year)"
    assert pval(D_K_CS[0], 6) == 0, "d0(6) must be 0 (v=6 front ADVANCES to {0,1,2}, FIRST v=6 three-point year)"
    assert pval(D_K_CS[0], 7) == 0, "d0(7) must be 0 (v=7 front {0,1} KEPT, THIRD v=7 two-point instance: seed(7)=33)"
    assert pval(D_K_CS[0], 8) == 0, "d0(8) must be 0 (v=8 KEEPS its seed {0}, SEVENTH v=8 instance year: seed(8)=37=4*8+5)"
    assert pval(D_K_CS[0], 9) == 0, "d0(9) must be 0 (v=9 KEEPS its seed {0}, THIRD v=9 instance year: seed(9)=41=4*9+5, SEED-T)"
    assert pval(D_K_CS[1], 4) == 0, "d1(4) must be 0 (v=4 front {0,1,2,3,4} KEPT, first t-deepening of the 5-point seed)"
    assert pval(D_K_CS[1], 5) == 0, "d1(5) must be 0 (v=5 front {0,1,2,3} ADVANCE, FIRST v=5 four-point year)"
    assert pval(D_K_CS[1], 6) == 0, "d1(6) must be 0 (v=6 front {0,1,2} ADVANCE, FIRST v=6 three-point year)"
    assert pval(D_K_CS[1], 7) == 0, "d1(7) must be 0 (v=7 front {0,1} KEPT, THIRD v=7 two-point instance)"
    assert pval(D_K_CS[2], 4) == 0, "d2(4) must be 0 (v=4 front {0,1,2,3,4} KEPT, second t-deepening)"
    assert pval(D_K_CS[2], 5) == 0, "d2(5) must be 0 (v=5 front {0,1,2,3} ADVANCE, FIRST v=5 four-point year, second t-deepening)"
    assert pval(D_K_CS[2], 6) == 0, "d2(6) must be 0 (v=6 front {0,1,2} ADVANCE, FIRST v=6 three-point year, second t-deepening)"
    assert pval(D_K_CS[3], 4) == 0, "d3(4) must be 0 (v=4 front {0,1,2,3,4} KEPT, third t-deepening)"
    assert pval(D_K_CS[3], 5) == 0, "d3(5) must be 0 (v=5 front {0,1,2,3} ADVANCE, FIRST v=5 four-point year, third t-deepening)"
    assert pval(D_K_CS[4], 4) == 0, "d4(4) must be 0 (v=4 front {0,1,2,3,4} KEPT, FOURTH t-deepening — THIRD d_4 equality year, 5-point seed)"
    CHECKS[0] += 16
'''
rep(G3FIRST_OLD, G3FIRST_NEW, 1, "S4a G3 first block wording")

# S4b: G3 bare equality block (+2 lines)
BARE_OLD = '''    assert pval(D_K_CS[0], 4) == 0
    assert pval(D_K_CS[0], 5) == 0
    assert pval(D_K_CS[0], 6) == 0
    assert pval(D_K_CS[0], 7) == 0
    assert pval(D_K_CS[0], 8) == 0
    assert pval(D_K_CS[0], 9) == 0
    assert pval(D_K_CS[1], 4) == 0
    assert pval(D_K_CS[1], 5) == 0
    assert pval(D_K_CS[1], 6) == 0
    assert pval(D_K_CS[1], 7) == 0
    assert pval(D_K_CS[2], 4) == 0
    assert pval(D_K_CS[2], 5) == 0
    assert pval(D_K_CS[3], 4) == 0
    assert pval(D_K_CS[4], 4) == 0
'''
BARE_NEW = '''    assert pval(D_K_CS[0], 4) == 0
    assert pval(D_K_CS[0], 5) == 0
    assert pval(D_K_CS[0], 6) == 0
    assert pval(D_K_CS[0], 7) == 0
    assert pval(D_K_CS[0], 8) == 0
    assert pval(D_K_CS[0], 9) == 0
    assert pval(D_K_CS[1], 4) == 0
    assert pval(D_K_CS[1], 5) == 0
    assert pval(D_K_CS[1], 6) == 0
    assert pval(D_K_CS[1], 7) == 0
    assert pval(D_K_CS[2], 4) == 0
    assert pval(D_K_CS[2], 5) == 0
    assert pval(D_K_CS[2], 6) == 0
    assert pval(D_K_CS[3], 4) == 0
    assert pval(D_K_CS[3], 5) == 0
    assert pval(D_K_CS[4], 4) == 0
'''
rep(BARE_OLD, BARE_NEW, 1, "S4b G3 bare block")

# ------------------------------------------------------ phase 5: rep list --
R = [
    # below_fast block (Pascal form const a+11 = 54, N-43)
    ("# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 52 D* >= 0\ndef below_fast(t, v):\n    N = t * (v + 1)\n    return C(N - 42, t - 1) * NumL42(t, v) + 52 * Dstar(t, v) >= 0",
     "# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 53 D* >= 0\ndef below_fast(t, v):\n    N = t * (v + 1)\n    return C(N - 43, t - 1) * NumL43(t, v) + 53 * Dstar(t, v) >= 0", 1, "below_fast"),
    # H42_cs -> H43_cs block
    ("# H42(t, v) = (tv-41)t^41 - (t+1)(t+2)^41 as t-poly at fixed v (ascending)\ndef H42_cs(v):\n    h = [0]*43\n    b41 = [comb(41, j) * 2**(41 - j) for j in range(42)]   # (t+2)^41\n    for j in range(42):\n        h[j + 1] += b41[j]\n        h[j] += b41[j]\n    cs = [0]*43\n    cs[42] += v\n    cs[41] += -41\n    for j in range(43):\n        cs[j] -= h[j]\n    return cs",
     "# H43(t, v) = (tv-42)t^42 - (t+1)(t+2)^42 as t-poly at fixed v (ascending)\ndef H43_cs(v):\n    h = [0]*44\n    b42 = [comb(42, j) * 2**(42 - j) for j in range(43)]   # (t+2)^42\n    for j in range(43):\n        h[j + 1] += b42[j]\n        h[j] += b42[j]\n    cs = [0]*44\n    cs[43] += v\n    cs[42] += -42\n    for j in range(44):\n        cs[j] -= h[j]\n    return cs", 1, "H43_cs"),
    ("DEFS = (1, 42)", "DEFS = (1, 43)", 1, "DEFS"),
    ("    return (53 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)\n            - 2 * C(N - 1, t) - (t - 42) * C(N - 1, t - 1)\n            - 2 * C(N - 42, t) - (t - 1) * C(N - 42, t - 1))",
     "    return (54 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)\n            - 2 * C(N - 1, t) - (t - 43) * C(N - 1, t - 1)\n            - 2 * C(N - 43, t) - (t - 1) * C(N - 43, t - 1))", 1, "V_raw"),
    ('"""Raw 3-base-level closed form of V(L42)."""',
     '"""Raw 3-base-level closed form of V(L43)."""', 1, "V_raw doc"),
    ("# ------------------------------------------------ L(42) machinery ----------",
     "# ------------------------------------------------ L(43) machinery ----------", 1, "machinery hdr"),
    ("    for i in range(41):", "    for i in range(42):", 1, "Dstar range"),
    ('"""D^k NumL42 at t via binomial sum (k <= 43)."""',
     '"""D^k NumL43 at t via binomial sum (k <= 44)."""', 1, "dNum doc"),
    ("    for k in range(43, -1, -1):", "    for k in range(44, -1, -1):", 1, "NumL43 def range"),
    ("# D_K_CS[k] = d_k(v) = D^k NumL42(4, v) as v-polynomial, k = 0..43.",
     "# D_K_CS[k] = d_k(v) = D^k NumL43(4, v) as v-polynomial, k = 0..44.", 1, "dk comment"),
    ("E_TABLE = {2: 98, 3: 260}", "E_TABLE = {2: 100, 3: 266}", 1, "E_TABLE"),
    ("M_TABLE = {2: 35, 3: 39}", "M_TABLE = {2: 36, 3: 40}", 1, "M_TABLE"),
    ("for k in range(0, 44):", "for k in range(0, 45):", 1, "range0_44"),
    ("for v in range(2, 44):", "for v in range(2, 45):", 1, "range2_44"),
    ("for v in range(4, 44):", "for v in range(4, 45):", 1, "range4_44"),
    ("for k in range(44):", "for k in range(45):", 1, "range44 loop"),
    ("for k in range(44)]", "for k in range(45)]", 1, "range44 cs_t"),
    ("    for k in range(0, 43):", "    for k in range(0, 44):", 1, "step identity"),
    ("    for t in range(42, 53):", "    for t in range(43, 54):", 1, "pascal grid"),
    ("range(m + 1, 44):", "range(m + 1, 45):", 2, "range_m_44"),
    ("    built = build_NumL_a(42)", "    built = build_NumL_a(43)", 1, "built a43"),
    ("    # hardcoded table == independent constructor (build_NumL_a(42), K8303 G6)",
     "    # hardcoded table == independent constructor (build_NumL_a(43), K8303 G6)", 1, "G2 hdr comment"),
    ("            n = N - 42", "            n = N - 43", 1, "G2 n"),
    ("            assert n - t + 1 == t * v - 41, (t, w)", "            assert n - t + 1 == t * v - 42, (t, w)", 1, "G2 n-t+1"),
    ("* NumL42(t, v) + 53 * Ds", "* NumL43(t, v) + 54 * Ds", 1, "G2 rhs const"),
    ("assert pval(NUML42_TPOLY[43], v) == A43(v), v", "assert pval(NUML43_TPOLY[44], v) == A44(v), v", 1, "G2 lead pval"),
    ("assert A43(v) == 2*v**3*(v+1)**38 - (v+1)**41 - v**41, v",
     "assert A44(v) == 2*v**3*(v+1)**39 - (v+1)**42 - v**42, v", 1, "G2 lead closed"),
    ("assert dNum(4, v, 43) == 60415263063373835637355132068513997507264512000000000 * A43(v), v",
     "assert dNum(4, v, 44) == 2658271574788448768043625811014615890319638528000000000 * A44(v), v", 1, "G2 D44 const"),
    ("assert dNum(9, v, 43) == dNum(4, v, 43), v", "assert dNum(9, v, 44) == dNum(4, v, 44), v", 1, "G2 D44 t9"),
    ("    # t^43 lead: A43(v) and its structural form", "    # t^44 lead: A44(v) and its structural form", 1, "G2 lead comment"),
    ("    # D^43 constant", "    # D^44 constant", 1, "G2 D44 comment"),
    ("    # D^43 > 0 for v >= 4", "    # D^44 > 0 for v >= 4", 1, "G3 D44 comment"),
    ("nbA = positive_forall_ge(A43_CS, 4)", "nbA = positive_forall_ge(A44_CS, 4)", 1, "nbA"),
    ('BOUNDS["up_A43_nb"] = nbA', 'BOUNDS["up_A44_nb"] = nbA', 1, "up_A44_nb"),
    ("            assert V_raw(t, w) >= 53, (v, t)", "            assert V_raw(t, w) >= 54, (v, t)", 1, "G3 V>=54"),
    ("assert A43(v) < 0, v", "assert A44(v) < 0, v", 2, "A<0"),
    ("assert A43(v) > 0, v", "assert A44(v) > 0, v", 2, "A>0"),
    ("        hcs = H42_cs(v)", "        hcs = H43_cs(v)", 1, "H43_cs call"),
    ("        # (5) chain: H42 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 52 D* at t0",
     "        # (5) chain: H43 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 53 D* at t0", 1, "G4 chain comment"),
    ("        n0 = t0 * (v + 1) - 42", "        n0 = t0 * (v + 1) - 43", 1, "n0"),
    ("        assert C(n0, t0 - 1) > 52 * Dstar(t0, v), (v, t0)",
     "        assert C(n0, t0 - 1) > 53 * Dstar(t0, v), (v, t0)", 1, "C>53D*"),
    ("            n = t * (v + 1) - 42", "            n = t * (v + 1) - 43", 1, "ratio n"),
    ("            assert C(n, t) * t == C(n, t - 1) * (t * v - 41), (v, t)",
     "            assert C(n, t) * t == C(n, t - 1) * (t * v - 42), (v, t)", 1, "ratio id1"),
    ("            assert Dstar(t + 1, v) * t**41 <= Dstar(t, v) * (t + 1) * (t + 2)**41, (v, t)",
     "            assert Dstar(t + 1, v) * t**42 <= Dstar(t, v) * (t + 1) * (t + 2)**42, (v, t)", 1, "ratio id2"),
    ("            assert (t * v - 41) * t**41 >= (t + 1) * (t + 2)**41, (v, t)",
     "            assert (t * v - 42) * t**42 >= (t + 1) * (t + 2)**42, (v, t)", 1, "ratio id3"),
    ("        assert E_TABLE[v] == {2: 98, 3: 260}[v]", "        assert E_TABLE[v] == {2: 100, 3: 266}[v]", 1, "G5 E assert"),
    ("    # phase-boundary contrast: v=3 exits at 260; v=4 never exits",
     "    # phase-boundary contrast: v=3 exits at 266; v=4 never exits", 1, "G5 contrast comment"),
    ("    assert below_fast(260, 3) and not below_fast(261, 3)",
     "    assert below_fast(266, 3) and not below_fast(267, 3)", 1, "G5 contrast"),
    ("    for t in (261, 2610, 26100):", "    for t in (267, 2670, 26700):", 1, "G5 far grid"),
    ("    # A43 = A_a with a=42: structural form already asserted in G2; here the\n    # v*(42) = 4 observation grid and the universal small-v closed values.",
     "    # A44 = A_a with a=43: structural form already asserted in G2; here the\n    # v*(43) = 4 observation grid and the universal small-v closed values.", 1, "G6 comment"),
    ("    assert A43(2) == -11 * 3**38 - 2**41, A43(2)", "    assert A44(2) == -11 * 3**39 - 2**42, A44(2)", 1, "G6 A2"),
    ("    assert A43(3) == -10 * 4**38 - 3**41, A43(3)", "    assert A44(3) == -10 * 4**39 - 3**42, A44(3)", 1, "G6 A3"),
    ("    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=42: v^41 -> 0, v^40 -> 35)",
     "    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=43: v^42 -> 0, v^41 -> 36)", 1, "G6 lead comment"),
    ("    assert A43_CS[41] == 0 and A43_CS[40] == 35, A43_CS",
     "    assert A44_CS[42] == 0 and A44_CS[41] == 36, A44_CS", 1, "G6 A_CS idx"),
    ("(Same constructor as K8303 G6 / K8305-K8369 G2; independence check for a=42.)",
     "(Same constructor as K8303 G6 / K8305-K8371 G2; independence check for a=43.)", 1, "builder doc"),
    ("G2_lemma_P_L42", "G2_lemma_P_L43", 1, "gate G2 name"),
    ("G3_lemma_U42up_never_exit", "G3_lemma_U43up_never_exit", 1, "gate G3 name"),
    ("G4_lemma_U42down_finite_classes", "G4_lemma_U43down_finite_classes", 1, "gate G4 name"),
    # general name reps (LAST; remaining occurrences measured after all
    # specific reps: NUML42_TPOLY 10 = raw 13 minus B1 table def 1, B2
    # comment 1 and the G2-lead specific 1; NumL42 17 = raw 26 minus
    # dNum-doc 1, dk-comment 1, below_fast 1, G2-rhs 1 and the S3 elif 5.
    # A43/A43_CS fully consumed above — verified by STALE audit)
    ("NUML42_TPOLY", "NUML43_TPOLY", 10, "gen NUML43_TPOLY"),
    ("NumL42", "NumL43", 17, "gen NumL43"),
]
for old, new, cnt, label in R:
    rep(old, new, cnt, label)

# ------------------------------------------------------ phase 6: audit ----
STALE = ["NumL42", "NUML42", "A43", "H42", "L42", "U42", "EXITL42",
         "range(42, 53)", " 52 *", "+ 52", "52 D*", "{2: 98",
         "(t - 42)", "N - 42", "(v + 1) - 42", "t * v - 41", "t**41", "(t + 2)**41",
         "3**38", "4**38", "2**41", "60415263063373835637355132068513997507264512000000000 *",
         "K8305-K8369", "below_fast(260", "below_fast(261", "(261, 2610, 26100)",
         "exits at 260", "P_L42", "v^41 -> 0", "v^40 -> 35", "k = 0..43",
         "(k <= 43)", "range(43, -1", "b41", "cs[41] += -41", "cs[42] += v\n    cs[41]",
         "range(1, 44)", "range(2, 44)", "range(4, 44)",
         "for k in range(44):", "for i in range(41)", "CHECKS[0] += 14",
         "STABLE YEAR", "SIXTH v=5", "SEVENTH v=6", "SECOND v=9", "SIXTH v=8",
         "SECOND v=7", "SEVENTEENTH", "FIFTH year on the a-3"]
for t in STALE:
    n = src.count(t)
    assert n == 0, ("stale token", t, n)

# positive sanity: key new tokens present
for t, c in [("NUML43_TPOLY", 13), ("A44", None), ("H43_cs", 2),
             ("k_lo = 12", 1), ("k_lo = 11", 2), ("k_lo = 10", 1), ("k_lo = 7", 2),
             ("assert v == 2, (v, 11)", 1), ("assert v == 2, (v, 10)", 1),
             ("range(43, 54)", 1),
             ("2658271574788448768043625811014615890319638528000000000", 1),
             ("60415263063373835637355132068513997507264512000000000", 1),
             ("{2: 100, 3: 266}", 2), ("{2: 36, 3: 40}", 1),
             ("below_fast(266, 3)", 1), ("(267, 2670, 26700)", 1),
             ("DEFS = (1, 43)", 1), ("build_NumL_a(43)", 3),
             ("pval(D_K_CS[2], 6) == 0", None), ("pval(D_K_CS[3], 5) == 0", None),
             ("pval(D_K_CS[4], 4) == 0", 2),
             ("lo = 8", 2), ("lo = 7", 3), ("CHECKS[0] += 16", 1),
             ("TRIPLE FRONT-EVENT", None), ("d2(6) must be 0", 1),
             ("d3(5) must be 0", 1), ("SEVENTH v=8", None), ("EIGHTEENTH", None)]:
    n = src.count(t)
    print("SANITY %-55s %s" % (t, n))
    if c is not None:
        assert n == c, ("new token", t, n, c)

open(DST_PATH, "w").write(src)
print("written", DST_PATH, len(src), "bytes")
import py_compile
py_compile.compile(DST_PATH, doraise=True)
print("py_compile OK")
