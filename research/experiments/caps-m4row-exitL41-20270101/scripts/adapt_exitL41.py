#!/usr/bin/env python3
"""adapt_exitL41.py — machine-generate verify_exitL41_phase.py from
verify_exitL40_phase.py (L(40) -> L(41), a=40 -> a=41).

Protocol (same as adapt_exitL40.py): ordered replacement list, specific
reps before general reps, every rep with a measured count assert; the
three data blocks (NUML41_TPOLY table, A42_CS line, A42 def) are
regenerated from the independent constructor build_NumL_a(41) (K8303
G6 lineage) and spliced. STRUCTURAL CHANGES at a=41 (the first-ever
QUADRUPLE front-event year):
  (S1) G4 k_lo nest: EXTENDED to level 10 (k_lo=11 branch, assert v==2,
       fires at a=43) and the k_lo=7 branch assert CHANGES v==2 -> v==3
       (v=3 takes the 7-level front {0..6} — k_lo=7 FIRST firing).
  (S2) G3 equality asserts: NEW d_0(4,9) == 0 (v=9 SEEDS {0}, FIRST
       v=9 instance), d_1(4,7) == 0 (v=7 ADVANCES to {0,1}) and
       d_4(4,4) == 0 (FIRST d_4 equality — v=4 5-point deepened seed);
       positivity grids d_0 from v=10, d_1 from v=8, d_4 from v=5.
  (S3) ASC corroboration: v=4 flat through t=8 (lo=9), v=7 two-point
       seed (lo=6), v=9 joins the prev==0 set.

Constructor-confirmed facts embedded below (extracted 2027-01-01, this
session, from build_NumL_a(41); NOT trusted from any handoff):
  t^1 coefficient = +41! = 33452526613163807108170062053440751665152000000000
    (sign FLIPS from L(40)'s -40! — the alternating rule)
  42! = 1405006117752879898543142606244511569936384000000000
  A42(2) = -4953124064312598769 = -11*3^37 - 2^40
  A42(3) = -188906816980244865476641 = -10*4^37 - 3^39? NO: -10*4^37 - 3^40
  A42(4) = 217069802605888147924903199 > 0
  lead: 41 elements, v^40 coeff 0, v^39 coeff 34 (= a-7), v^0 coeff -1
"""
import re
import importlib.util
from math import factorial

SPEC = importlib.util.spec_from_file_location("pc41", "precheck_L41.py")
PC = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PC)

SRC_PATH = "verify_exitL40_phase.py"
DST_PATH = "verify_exitL41_phase.py"

# ---------------------------------------------------------- data blocks ---
tab41 = PC.build_NumL_a(41)
assert len(tab41) == 43, len(tab41)
assert tab41[0] == [0]
assert tab41[1] == [factorial(41), 0], tab41[1]          # t^1 = +41!
assert tab41[1][0] == 33452526613163807108170062053440751665152000000000
F42 = factorial(42)
assert F42 == 1405006117752879898543142606244511569936384000000000
lead = tab41[42]
assert len(lead) == 41 and lead[40] == 0 and lead[39] == 34 and lead[0] == -1
A42v = lambda v: PC.pval(lead, v)
assert A42v(2) == -11 * 3**37 - 2**40 == -4953124064312598769
assert A42v(3) == -10 * 4**37 - 3**40 == -188906816980244865476641
assert A42v(4) == 217069802605888147924903199
assert A42v(3) < 0 < A42v(4)
# cross-check formatting functions against the L(40) embedded blocks
src40 = open(SRC_PATH).read()
tab40 = PC.build_NumL_a(40)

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

m_old_tab = re.search(r"(NUML40_TPOLY = \[\n.*?\n\])\n", src40, re.S)
assert fmt_table("NUML40_TPOLY", tab40) == m_old_tab.group(1), "table fmt mismatch"
m_old_A = re.search(r"def A41\(v\):\n    return \(\n(.*?)\)\n\ndef pval", src40, re.S)
assert fmt_A(tab40[41], "A41") == "def A41(v):\n    return (\n" + m_old_A.group(1) + ")", "A fmt mismatch"

NEW_TABLE = fmt_table("NUML41_TPOLY", tab41)
NEW_ADEF = fmt_A(lead, "A42")
NEW_ACS = ("# A42_CS: v^0..v^40 (published convention: v^{a-1} coefficient 0 kept\n"
           "# at the tail, 41 elements) — identical to NUML41_TPOLY[42].\n"
           "A42_CS = [" + ", ".join(str(c) for c in lead) + "]   # v^0..v^40 (v^40 coeff 0)")

# ---------------------------------------------------------- docstring -----
NEW_DOC = '''"""verify_exitL41_phase.py — CAPS cross-divisor m=4 row L(41)=(41,1), d=2 side:
the THIRTY-FOURTH finite-v PHASE-TRANSITION EXIT theorem EXITL41-P. L(41)
exits for v in [2,3] with e(v) = 95, 253 and NEVER EXITS for v >= 4
(below-Phi(5) for every t >= 4). Thirty-fourth instance; the boundary
REPEATS at v=4 for the TWENTY-THIRD time — the 2-element finite class is
maintained twenty-three times in a row (support 34 instances, a=8..41).
TWENTY-EIGHTH CONSECUTIVE VSTAR-A HIT (v_A(a) = 4 for all a >= 18, K8310).
FIRST-EVER QUADRUPLE FRONT-EVENT YEAR (four front events in ONE year —
the series record): v=3 ADVANCES to the 7-LEVEL front {0..6} — the
k_lo=7 branch fires for the FIRST time (every-4 line 29, 33, 37, 41;
the G4 nest k_lo=7 assert changes v==2 -> v==3, the adapt protocol\'s
second structural change); v=4 ADVANCES to the 5-POINT deepened seed
{0,1,2,3,4} (every-5 line 21, 26, 31, 36, 41; SIXTEENTH deepened
instance, the FIRST 5-point seed; d_4(4,4) = 0 is the FIRST d_4
equality in the series; Num(4,4) = Num(5,4) = Num(6,4) = Num(7,4) =
Num(8,4) = 0); v=7 ADVANCES to the two-point seed {0,1} (every-8 line
33, 41 — the SECOND v=7 two-point instance); v=9 SEEDS {0} (seed(9) =
41 = 4*9+5, SEED-T — the FIRST v=9 instance year). v=2 KEEPS the
10-level front {0..9} (k_lo=10 SECOND firing; next every-3 advance
a=43). Every other front is KEPT: v=5 KEEPS the 3-point seed {0,1,2}
(fifth year), v=6 KEEPS {0,1} (sixth year), v=8 KEEPS its seed {0}
(FIFTH v=8 instance year; next advance a=46).
OBSERVATIONS AT a=41 (0022z claim b74d4650: ALL constructor
predictions CONFIRMED by precheck_L41): the d_0 equality set EXTENDS
to the SIX-VALUE {4,5,6,7,8,9} (v=9 joins at its seeding year; d_0
positivity from v = 10); d_1 equality EXTENDS to {4,5,6,7} (positivity
from v = 8); d_2 equality KEEPS {4,5} (positivity from v = 6); d_3
equality stays {4} (positivity from v = 5); d_4 equality {4} is NEW
(positivity from v = 5). Num(4,2) = Num(4,3) = 0 seeds both finite
single crossings from equality at t=4. e(2) = 95 (+2 — glitch year;
the sequence ..., 86, 88, 90, 93, 95 for a=36..41; the FIRST
odd-year glitch since a=39). e(3) = 253 (previous 247, +6 — the
K8348 L6-PAIR period-5 law, 41 = 1 mod 5 -> +6). Final sequential
ratio e(3)/e(2) = 253/95 = 2.6632 (RISING from 2.6559). m(2) = 34 —
BOTH L3 stall laws AGREE at a=41 (the old law a-5-floor((a-22)/8) =
41-5-2 = 34 and the K8338 L3-PRIME a-5-floor((a-21)/8) = 34; the laws
branch only at a = 5 mod 8 and 41 = 1 mod 8; next branch a=45).
m(3) = 38 = a-3 — FOURTH year on the a-3 line (the 2010z K8352
offset-block model [38,55] -> -1). A42(3) = -188906816980244865476641
< 0 < A42(4) = 217069802605888147924903199 (sign flip stays at v=4).
Degenerate region tv <= 39: the ALL-v tracked set (K8323 lesson) grows
by ONE point (a-2 = 39 = 3*13 COMPOSITE — the K8334 DEGEN-GROWTH law
fires; the new point is (13,3), (3,13) is invalid t < 4) =>
FORTY-THREE tracked points (42 at a=40); the legacy v in {2,3,4}
subset grows to THIRTY-TWO points.

THEOREM EXITL41-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L41) = 52 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-41)C(N-1,t-1)
             - 2C(N-41,t) - (t-1)C(N-41,t-1)            (raw, 3 base levels)
    V*D* = C(N-41,t-1)*NumL41 + 52*D*,  D* = t(tv)(tv-1)...(tv-39) > 0
    NumL41 = A42(v) t^42 + ... (degree 42 in t; closed form below)
    A42(v) = 2v^3(v+1)^37 - (v+1)^40 - v^40
           = 34*v**39 + ... (machine-embedded expanded form, G2-checked)
    A42 < 0 for v in [2,3], A42 > 0 for v >= 4.  D^42 NumL41 = 42!*A42(v).

  (a) Lemma U41-up (v >= 4): d_k(v) := D^k NumL41(4,v) > 0 for k =
      5..42 and d_0, d_1, d_2, d_3, d_4 >= 0 with equality ONLY at
      v=4 (d_0 = d_1 = d_2 = d_3 = d_4 = 0 — the 5-point t-deepened
      seed Num(4,4) = Num(5,4) = Num(6,4) = Num(7,4) = Num(8,4) = 0,
      SIXTEENTH deepened instance, the FIRST 5-point seed), at v=5
      (d_0 = d_1 = d_2 = 0, FIFTH v=5 three-point seed year, Num(4,5)
      = Num(5,5) = Num(6,5) = 0), at v=6 (d_0 = d_1 = 0 — the SIXTH
      v=6 two-point seed year, seed(6) = 29), at v=7 (d_0 = d_1 = 0 —
      the SECOND v=7 two-point instance, seed(7) = 33), at v=8 (d_0 =
      0 — the FIFTH v=8 seed year, seed(8) = 37 = 4*8+5) and at v=9
      (d_0 = 0 — the FIRST v=9 seed year, seed(9) = 41 = 4*9+5);
      D^42 = 42!*A42(v) > 0. Ascending induction => NumL41
      non-negative and strictly increasing from t=9 (v=4) / t=7
      (v=5) / t=6 (v=6 and v=7) / t=5 (v >= 8, including the kept
      v=8 seed and the NEW v=9 seed) => V >= 52 => below for ALL
      t >= 4. NEVER EXIT.
  (b) Lemma U41-down (v in [2,3]): m(2) = 34 (BOTH L3 stall laws
      agree at a=41), m(3) = 38 = a-3 (FOURTH year on the a-3 line,
      2010z K8352 offset model). Descending induction above m;
      single crossings below. NumL41 >= 0 <=> [4, e_num(v)].
      Zero fronts: v=2 KEEPS the 10-level {0..9} (k_lo = 10, SECOND
      firing; next every-3 advance a=43), v=3 TAKES the 7-level
      {0..6} (k_lo = 7, FIRST firing — the every-4 advance line 29,
      33, 37, 41); both seed single crossings from equality at t=4.
  (c) Assembly: chain R(t) = C(N-41,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H41(t,v) = (tv-40)t^40 - (t+1)(t+2)^40
      >= 0; base C > 51 D* at t0 => NOT beyond; window scanned.
      below <=> [4,e(v)].
  (d) Lead structure: A42(v) = A_a(v), a=41 in the K8303 general ladder
      lead lemma (v^{a-2} coefficient a-7 = 34); hardcoded table
      cross-checked against build_NumL_a(41).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^42 constant + t^42 lead + t^0 zero; G3 U41-up (v >= 4,
with the d_0(4)/d_0(5)/d_0(6)/d_0(7)/d_0(8)/d_0(9) = 0,
d_1(4)/d_1(5)/d_1(6)/d_1(7) = 0, d_2(4)/d_2(5) = 0, d_3(4) = 0 and
d_4(4) = 0 equality-seed exceptions — the FIRST-EVER quadruple
front-event year: SIX-VALUE d_0 equality set (v=9 joins), d_1 gains
v=7, d_4 equality debuts at v=4); G4 U41-down (v in [2,3], v=2 KEEPS
the 10-level front k_lo=10 — second firing, v=3 TAKES the 7-level
front k_lo=7 — FIRST firing (the G4 nest k_lo=7 assert changes
v==2 -> v==3 and the nest is EXTENDED to level 10 with the k_lo=11
branch for the a=43 v=2 advance)) + chain H41; G5 assembly +
phase-boundary contrast; G6 lead structure (A42 sign grid, closed
values A_a(2), A_a(3), v^{a-1}=0, v^{a-2} = a-7 = 34).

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

# B1: NUML40_TPOLY table -> NUML41_TPOLY (constructor output)
splice_regex(r"NUML40_TPOLY = \[\n.*?\n\]\n", NEW_TABLE + "\n", 1, "B1 table", re.S)

# B2: A41_CS comment block + line -> A42_CS
splice_regex(r"# A41_CS: v\^0\.\.v\^39.*?# v\^0\.\.v\^39 \(v\^39 coeff 0\)\n",
             NEW_ACS + "\n", 1, "B2 A42_CS", re.S)

# B3: def A41 -> def A42 (expanded constructor output)
splice_regex(r"def A41\(v\):\n    return \(\n.*?\)\n\ndef pval",
             NEW_ADEF + "\n\ndef pval", 1, "B3 A42 def", re.S)

# ------------------------------------------------- phase 3: comment blocks --
def splice_block(start_pat, end_pat, new, label):
    global src
    pat = re.compile("(" + start_pat + ".*?" + end_pat + ")\n", re.S)
    ms = pat.findall(src)
    assert len(ms) == 1, (label, len(ms))
    src = pat.sub(new.replace("\\", "\\\\") + "\n", src, count=1)

# C-G3: universal-positivity comment block
NEW_G3COMMENT = """    # universal positivity for v >= 4 (sound dominance bound + grid); the
    # a=41 FIRST-EVER QUADRUPLE FRONT-EVENT YEAR (0022z claim b74d4650,
    # constructor precheck P3/P4 ALL PASS) for the equality structure:
    # d_0 equality set EXTENDS to the SIX-VALUE {4,5,6,7,8,9} (v=9 SEEDS
    # {0} at its first instance year, seed(9) = 41 = 4*9+5, SEED-T;
    # d_0 positivity from v = 10); d_1 equality EXTENDS to {4,5,6,7}
    # (v=7 ADVANCES to {0,1}, SECOND v=7 two-point instance; positivity
    # from v = 8); the v=5 front KEEPS the 3-point seed {0,1,2}
    # (d_1(5) = d_2(5) = 0, Num(4,5) = Num(5,5) = Num(6,5) = 0, FIFTH
    # v=5 three-point seed year — d_2 positivity from v = 6); the v=4
    # front ADVANCES to the 5-point seed {0,1,2,3,4} (d_1(4) = d_2(4) =
    # d_3(4) = d_4(4) = 0, Num(4,4) = Num(5,4) = Num(6,4) = Num(7,4) =
    # Num(8,4) = 0, SIXTEENTH deepened instance, FIRST 5-point seed;
    # d_4 equality debuts, positivity from v = 5); v=6 KEEPS {0,1}
    # (d_1(6) = 0, SIXTH v=6 two-point seed year); v=8 KEEPS its seed
    # {0} (d_0(8) = 0, FIFTH v=8 instance, seed(8) = 37)"""
splice_block(r"    # universal positivity for v >= 4",
             r"seed\(7\) = 33\)", NEW_G3COMMENT, "G3 comment")

# C-ASC: ascending corroboration comment block
NEW_ASCCOMMENT = """    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 ADVANCES to the DEEPENED five-point equality Num(4,4) =
    # Num(5,4) = Num(6,4) = Num(7,4) = Num(8,4) = 0 — sixteenth
    # deepened instance, FIRST 5-point seed: flat at t=5,6,7,8,
    # strictly increasing from t=9; v=5 KEEPS the three-point seed
    # Num(4,5) = Num(5,5) = Num(6,5) = 0, strictly increasing from
    # t=7; v=6 keeps the two-point seed Num(4,6) = Num(5,6) = 0,
    # strictly increasing from t=6; v=7 ADVANCES to the two-point
    # seed Num(4,7) = Num(5,7) = 0, strictly increasing from t=6;
    # v=8 (fifth year) and the NEW v=9 seed keep Num(4,v) = 0,
    # strictly increasing from t=5)"""
splice_block(r"    # ascending corroboration:",
             r"strictly increasing from t=5\)", NEW_ASCCOMMENT, "ASC comment")

# C-G4: m(v)-structure comment block
NEW_G4COMMENT = """        # (1) m(v) structure (zero fronts at a=41, the FIRST-EVER
        # QUADRUPLE FRONT-EVENT YEAR: v=2 KEEPS the 10-LEVEL front
        # {0,..,9} (k_lo=10 SECOND firing — the every-3 line 28, 31,
        # 34, 37, 40, next advance a=43; the G4 nest is EXTENDED to
        # level 10 with the k_lo=11 branch for that advance); v=3
        # ADVANCES to the 7-LEVEL front {0,1,2,3,4,5,6} (k_lo=7 FIRST
        # firing — the every-4 line 29, 33, 37, 41; the k_lo=7 assert
        # CHANGES v==2 -> v==3, the adapt protocol's second structural
        # change); Num(4,v) = 0 for both seeds the single crossing
        # Num >= 0 on [4, e] from equality at t=4; m(3) = 38 = a-3 is
        # the FOURTH year on the a-3 line (2010z K8352 offset model)"""
splice_block(r"        # \(1\) m\(v\) structure",
             r"offset model\)", NEW_G4COMMENT, "G4 comment")

# ------------------------------- phase 4: structural blocks (exact reps) --
def rep(old, new, cnt, label):
    global src
    n = src.count(old)
    assert n == cnt, (label, n, cnt)
    src = src.replace(old, new)

# S1: G4 k_lo nest — extend to level 10 (k_lo=11 branch) + k_lo=7 assert v==3
NEST_OLD = open("nest_old.txt").read()
assert src.count(NEST_OLD) == 1, "nest old text"
NEST_NEW = """        k_lo = 1
        if dNum(4, v, 0) == 0:
            if dNum(4, v, 1) == 0:
                if dNum(4, v, 2) == 0:
                    if dNum(4, v, 3) == 0:
                        if dNum(4, v, 4) == 0:
                            if dNum(4, v, 5) == 0:
                                if dNum(4, v, 6) == 0:
                                    if dNum(4, v, 7) == 0:
                                        if dNum(4, v, 8) == 0:
                                            if dNum(4, v, 9) == 0:
                                                if dNum(4, v, 10) == 0:
                                                    assert v == 2, (v, 10)
                                                    k_lo = 11
                                                else:
                                                    assert v == 2, (v, 9)
                                                    k_lo = 10
                                            else:
                                                assert v == 2, (v, 8)
                                                k_lo = 9
                                        else:
                                            assert v == 2, (v, 7)
                                            k_lo = 8
                                    else:
                                        assert v == 3, (v, 6)
                                        k_lo = 7
                                else:
                                    assert v == 3, (v, 5)
                                    k_lo = 6
                            else:
                                assert v == 3, (v, 4)
                                k_lo = 5
                        else:
                            assert v == 3, (v, 3)
                            k_lo = 4
                    else:
                        assert v in (2, 3), (v, 2)
                        k_lo = 3
                else:
                    assert v in (2, 3), (v, 1)
                    k_lo = 2
            else:
                assert v in (2, 3), (v, 0)
"""
rep(NEST_OLD, NEST_NEW, 1, "S1 nest")

# S2a: G3 first equality-assert block
G3FIRST_OLD = '''    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 equality seed)"
    assert pval(D_K_CS[0], 5) == 0, "d0(5) must be 0 (v=5 front {0,1,2}, FOURTH v=5 three-point seed year)"
    assert pval(D_K_CS[0], 6) == 0, "d0(6) must be 0 (v=6 front {0,1}, FIFTH v=6 two-point seed year)"
    assert pval(D_K_CS[0], 7) == 0, "d0(7) must be 0 (v=7 seed {0}, EIGHTH v=7 instance: seed(7)=33)"
    assert pval(D_K_CS[0], 8) == 0, "d0(8) must be 0 (v=8 KEEPS its seed {0}, FOURTH v=8 instance year: seed(8)=37=4*8+5)"
    assert pval(D_K_CS[1], 4) == 0, "d1(4) must be 0 (v=4 front {0,1,2,3}, first t-deepening)"
    assert pval(D_K_CS[1], 5) == 0, "d1(5) must be 0 (v=5 front {0,1,2}, FOURTH v=5 three-point seed year)"
    assert pval(D_K_CS[1], 6) == 0, "d1(6) must be 0 (v=6 front {0,1}, FIFTH v=6 two-point seed year)"
    assert pval(D_K_CS[2], 4) == 0, "d2(4) must be 0 (v=4 front {0,1,2,3}, second t-deepening)"
    assert pval(D_K_CS[2], 5) == 0, "d2(5) must be 0 (v=5 front {0,1,2}, FOURTH v=5 3-point seed year, second t-deepening)"
    assert pval(D_K_CS[3], 4) == 0, "d3(4) must be 0 (v=4 front {0,1,2,3}, third t-deepening — 4-point seed KEPT)"
    CHECKS[0] += 11
'''
G3FIRST_NEW = '''    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 5-point deepened seed {0,1,2,3,4}, SIXTEENTH deepened instance)"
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
rep(G3FIRST_OLD, G3FIRST_NEW, 1, "S2a G3 first block")

# S2b: G3 duplicate equality-assert block + positivity grids
G3DUP_OLD = '''    assert pval(D_K_CS[0], 4) == 0
    assert pval(D_K_CS[0], 5) == 0
    assert pval(D_K_CS[0], 6) == 0
    assert pval(D_K_CS[0], 7) == 0
    assert pval(D_K_CS[0], 8) == 0
    assert pval(D_K_CS[1], 4) == 0
    assert pval(D_K_CS[1], 5) == 0
    assert pval(D_K_CS[1], 6) == 0
    assert pval(D_K_CS[2], 4) == 0
    assert pval(D_K_CS[2], 5) == 0
    assert pval(D_K_CS[3], 4) == 0
    for v in range(9, 2001):
        assert pval(D_K_CS[0], v) > 0, (0, v)
        CHECKS[0] += 1
    for k in range(1, 42):
        for v in range(7 if k == 1 else (6 if k == 2 else (5 if k == 3 else 4)), 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
'''
G3DUP_NEW = '''    assert pval(D_K_CS[0], 4) == 0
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
    for v in range(10, 2001):
        assert pval(D_K_CS[0], v) > 0, (0, v)
        CHECKS[0] += 1
    for k in range(1, 43):
        for v in range(8 if k == 1 else (6 if k == 2 else (5 if k == 3 or k == 4 else 4)), 2001):
            assert pval(D_K_CS[k], v) > 0, (k, v)
            CHECKS[0] += 1
'''
rep(G3DUP_OLD, G3DUP_NEW, 1, "S2b G3 dup block")

# S2c: positivity nb lines
rep("    nb = positive_forall_ge(D_K_CS[0], 9)\n", "    nb = positive_forall_ge(D_K_CS[0], 10)\n", 1, "S2c d0 nb")
rep("    for k in range(1, 42):\n        nb = positive_forall_ge(D_K_CS[k], 7 if k == 1 else (6 if k == 2 else (5 if k == 3 else 4)))",
    "    for k in range(1, 43):\n        nb = positive_forall_ge(D_K_CS[k], 8 if k == 1 else (6 if k == 2 else (5 if k == 3 or k == 4 else 4)))",
    1, "S2c k-nb line")

# S3: ASC corroboration branch block
ASC_OLD = '''    for v in range(4, 42):
        prev = NumL40(4, v)
        if v in (4, 5, 6, 7, 8):
            assert prev == 0, v
        else:
            assert prev > 0, v
        if v == 4:
            assert NumL40(5, v) == 0, v
            assert NumL40(6, v) == 0, v
            assert NumL40(7, v) == 0, v
            prev = NumL40(7, v)
            lo = 8
        elif v == 5:
            assert NumL40(5, v) == 0, v
            assert NumL40(6, v) == 0, v
            prev = NumL40(6, v)
            lo = 7
        elif v == 6:
            assert NumL40(5, v) == 0, v
            prev = NumL40(5, v)
            lo = 6
        else:
            lo = 5
'''
ASC_NEW = '''    for v in range(4, 43):
        prev = NumL41(4, v)
        if v in (4, 5, 6, 7, 8, 9):
            assert prev == 0, v
        else:
            assert prev > 0, v
        if v == 4:
            assert NumL41(5, v) == 0, v
            assert NumL41(6, v) == 0, v
            assert NumL41(7, v) == 0, v
            assert NumL41(8, v) == 0, v
            prev = NumL41(8, v)
            lo = 9
        elif v == 5:
            assert NumL41(5, v) == 0, v
            assert NumL41(6, v) == 0, v
            prev = NumL41(6, v)
            lo = 7
        elif v == 6:
            assert NumL41(5, v) == 0, v
            prev = NumL41(5, v)
            lo = 6
        elif v == 7:
            assert NumL41(5, v) == 0, v
            prev = NumL41(5, v)
            lo = 6
        else:
            lo = 5
'''
rep(ASC_OLD, ASC_NEW, 1, "S3 ASC block")

# ------------------------------------------------------ phase 5: rep list --
R = [
    # below_fast block (Pascal form const a+11 = 52, N-41)
    ("# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 50 D* >= 0\ndef below_fast(t, v):\n    N = t * (v + 1)\n    return C(N - 40, t - 1) * NumL40(t, v) + 50 * Dstar(t, v) >= 0",
     "# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 51 D* >= 0\ndef below_fast(t, v):\n    N = t * (v + 1)\n    return C(N - 41, t - 1) * NumL41(t, v) + 51 * Dstar(t, v) >= 0", 1, "below_fast"),
    # H40_cs -> H41_cs block
    ("# H40(t, v) = (tv-39)t^39 - (t+1)(t+2)^39 as t-poly at fixed v (ascending)\ndef H40_cs(v):\n    h = [0]*41\n    b39 = [comb(39, j) * 2**(39 - j) for j in range(40)]   # (t+2)^39\n    for j in range(40):\n        h[j + 1] += b39[j]\n        h[j] += b39[j]\n    cs = [0]*41\n    cs[40] += v\n    cs[39] += -39\n    for j in range(41):\n        cs[j] -= h[j]\n    return cs",
     "# H41(t, v) = (tv-40)t^40 - (t+1)(t+2)^40 as t-poly at fixed v (ascending)\ndef H41_cs(v):\n    h = [0]*42\n    b40 = [comb(40, j) * 2**(40 - j) for j in range(41)]   # (t+2)^40\n    for j in range(41):\n        h[j + 1] += b40[j]\n        h[j] += b40[j]\n    cs = [0]*42\n    cs[41] += v\n    cs[40] += -40\n    for j in range(42):\n        cs[j] -= h[j]\n    return cs", 1, "H41_cs"),
    ("DEFS = (1, 40)", "DEFS = (1, 41)", 1, "DEFS"),
    ("    return (51 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)\n            - 2 * C(N - 1, t) - (t - 40) * C(N - 1, t - 1)\n            - 2 * C(N - 40, t) - (t - 1) * C(N - 40, t - 1))",
     "    return (52 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)\n            - 2 * C(N - 1, t) - (t - 41) * C(N - 1, t - 1)\n            - 2 * C(N - 41, t) - (t - 1) * C(N - 41, t - 1))", 1, "V_raw"),
    ('"""Raw 3-base-level closed form of V(L40)."""',
     '"""Raw 3-base-level closed form of V(L41)."""', 1, "V_raw doc"),
    ("# ------------------------------------------------ L(40) machinery ----------",
     "# ------------------------------------------------ L(41) machinery ----------", 1, "machinery hdr"),
    ("    for i in range(39):", "    for i in range(40):", 1, "Dstar range"),
    ('"""D^k NumL40 at t via binomial sum (k <= 41)."""',
     '"""D^k NumL41 at t via binomial sum (k <= 42)."""', 1, "dNum doc"),
    ("    for k in range(41, -1, -1):", "    for k in range(42, -1, -1):", 1, "NumL41 def range"),
    ("# D_K_CS[k] = d_k(v) = D^k NumL40(4, v) as v-polynomial, k = 0..41.",
     "# D_K_CS[k] = d_k(v) = D^k NumL41(4, v) as v-polynomial, k = 0..42.", 1, "dk comment"),
    ("E_TABLE = {2: 93, 3: 247}", "E_TABLE = {2: 95, 3: 253}", 1, "E_TABLE"),
    ("M_TABLE = {2: 33, 3: 37}", "M_TABLE = {2: 34, 3: 38}", 1, "M_TABLE"),
    ("range(0, 42)", "range(0, 43)", 1, "range0_42"),
    ("range(2, 42)", "range(2, 43)", 1, "range2_42"),
    ("range(m + 1, 42)", "range(m + 1, 43)", 2, "range_m_42"),
    ("for k in range(42):", "for k in range(43):", 1, "range42 loop"),
    ("for k in range(42)]", "for k in range(43)]", 1, "range42 cs_t"),
    ("    for k in range(0, 41):", "    for k in range(0, 42):", 1, "step identity"),
    ("    for t in range(40, 51):", "    for t in range(41, 52):", 1, "pascal grid"),
    ("    built = build_NumL_a(40)", "    built = build_NumL_a(41)", 1, "built a41"),
    ("    # hardcoded table == independent constructor (build_NumL_a(40), K8303 G6)",
     "    # hardcoded table == independent constructor (build_NumL_a(41), K8303 G6)", 1, "G2 hdr comment"),
    ("            n = N - 40", "            n = N - 41", 1, "G2 n"),
    ("            assert n - t + 1 == t * v - 39, (t, w)", "            assert n - t + 1 == t * v - 40, (t, w)", 1, "G2 n-t+1"),
    ("* NumL40(t, v) + 51 * Ds", "* NumL41(t, v) + 52 * Ds", 1, "G2 rhs const"),
    ("assert pval(NUML40_TPOLY[41], v) == A41(v), v", "assert pval(NUML41_TPOLY[42], v) == A42(v), v", 1, "G2 lead pval"),
    ("assert A41(v) == 2*v**3*(v+1)**36 - (v+1)**39 - v**39, v",
     "assert A42(v) == 2*v**3*(v+1)**37 - (v+1)**40 - v**40, v", 1, "G2 lead closed"),
    ("assert dNum(4, v, 41) == 33452526613163807108170062053440751665152000000000 * A41(v), v",
     "assert dNum(4, v, 42) == 1405006117752879898543142606244511569936384000000000 * A42(v), v", 1, "G2 D42 const"),
    ("assert dNum(9, v, 41) == dNum(4, v, 41), v", "assert dNum(9, v, 42) == dNum(4, v, 42), v", 1, "G2 D42 t9"),
    ("    # t^41 lead: A41(v) and its structural form", "    # t^42 lead: A42(v) and its structural form", 1, "G2 lead comment"),
    ("    # D^41 constant", "    # D^42 constant", 1, "G2 D42 comment"),
    ("    # D^41 > 0 for v >= 4", "    # D^42 > 0 for v >= 4", 1, "G3 D42 comment"),
    ("nbA = positive_forall_ge(A41_CS, 4)", "nbA = positive_forall_ge(A42_CS, 4)", 1, "nbA"),
    ('BOUNDS["up_A41_nb"] = nbA', 'BOUNDS["up_A42_nb"] = nbA', 1, "up_A42_nb"),
    ("            assert V_raw(t, w) >= 51, (v, t)", "            assert V_raw(t, w) >= 52, (v, t)", 1, "G3 V>=52"),
    ("assert A41(v) < 0, v", "assert A42(v) < 0, v", 2, "A<0"),
    ("        hcs = H40_cs(v)", "        hcs = H41_cs(v)", 1, "H41_cs call"),
    ("        # (5) chain: H40 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 50 D* at t0",
     "        # (5) chain: H41 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 51 D* at t0", 1, "G4 chain comment"),
    ("        n0 = t0 * (v + 1) - 40", "        n0 = t0 * (v + 1) - 41", 1, "n0"),
    ("        assert C(n0, t0 - 1) > 50 * Dstar(t0, v), (v, t0)",
     "        assert C(n0, t0 - 1) > 51 * Dstar(t0, v), (v, t0)", 1, "C>51D*"),
    ("            n = t * (v + 1) - 40", "            n = t * (v + 1) - 41", 1, "ratio n"),
    ("            assert C(n, t) * t == C(n, t - 1) * (t * v - 39), (v, t)",
     "            assert C(n, t) * t == C(n, t - 1) * (t * v - 40), (v, t)", 1, "ratio id1"),
    ("            assert Dstar(t + 1, v) * t**39 <= Dstar(t, v) * (t + 1) * (t + 2)**39, (v, t)",
     "            assert Dstar(t + 1, v) * t**40 <= Dstar(t, v) * (t + 1) * (t + 2)**40, (v, t)", 1, "ratio id2"),
    ("            assert (t * v - 39) * t**39 >= (t + 1) * (t + 2)**39, (v, t)",
     "            assert (t * v - 40) * t**40 >= (t + 1) * (t + 2)**40, (v, t)", 1, "ratio id3"),
    ("        assert E_TABLE[v] == {2: 93, 3: 247}[v]", "        assert E_TABLE[v] == {2: 95, 3: 253}[v]", 1, "G5 E assert"),
    ("    # phase-boundary contrast: v=3 exits at 247; v=4 never exits",
     "    # phase-boundary contrast: v=3 exits at 253; v=4 never exits", 1, "G5 contrast comment"),
    ("    assert below_fast(247, 3) and not below_fast(248, 3)",
     "    assert below_fast(253, 3) and not below_fast(254, 3)", 1, "G5 contrast"),
    ("    for t in (248, 2480, 24800):", "    for t in (254, 2540, 25400):", 1, "G5 far grid"),
    ("    # A41 = A_a with a=40: structural form already asserted in G2; here the\n    # v*(40) = 4 observation grid and the universal small-v closed values.",
     "    # A42 = A_a with a=41: structural form already asserted in G2; here the\n    # v*(41) = 4 observation grid and the universal small-v closed values.", 1, "G6 comment"),
    ("    assert A41(2) == -11 * 3**36 - 2**39, A41(2)", "    assert A42(2) == -11 * 3**37 - 2**40, A42(2)", 1, "G6 A2"),
    ("    assert A41(3) == -10 * 4**36 - 3**39, A41(3)", "    assert A42(3) == -10 * 4**37 - 3**40, A42(3)", 1, "G6 A3"),
    ("    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=40: v^39 -> 0, v^38 -> 33)",
     "    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=41: v^40 -> 0, v^39 -> 34)", 1, "G6 lead comment"),
    ("    assert A41_CS[39] == 0 and A41_CS[38] == 33, A41_CS",
     "    assert A42_CS[40] == 0 and A42_CS[39] == 34, A42_CS", 1, "G6 A_CS idx"),
    ("(Same constructor as K8303 G6 / K8305-K8355 G2; independence check for a=40.)",
     "(Same constructor as K8303 G6 / K8305-K8357 G2; independence check for a=41.)", 1, "builder doc"),
    ("G2_lemma_P_L40", "G2_lemma_P_L41", 1, "gate G2 name"),
    ("G3_lemma_U40up_never_exit", "G3_lemma_U41up_never_exit", 1, "gate G3 name"),
    ("G4_lemma_U40down_finite_classes", "G4_lemma_U41down_finite_classes", 1, "gate G4 name"),
    # A>0 grid lines (G3 + G6) — the last standalone-A41 consumers
    ("assert A41(v) > 0, v", "assert A42(v) > 0, v", 2, "A>0"),
    # general name reps (LAST; remaining occurrences measured after all
    # specific reps: NUML40_TPOLY 10 = raw 13 minus B1/B2/lead-pval 3,
    # NumL40 9; A41/A41_CS fully consumed above — verified by STALE audit)
    ("NUML40_TPOLY", "NUML41_TPOLY", 10, "gen NUML41_TPOLY"),
    ("NumL40", "NumL41", 9, "gen NumL41"),
]
for old, new, cnt, label in R:
    rep(old, new, cnt, label)

# ------------------------------------------------------ phase 6: audit ----
STALE = ["NumL40", "NUML40", "A41", "H40", "L40", "U40", "EXITL40",
         "range(39)", "range(40, 51)", " 50 *", "+ 50", "50 D*", "{2: 93",
         "(t - 40)", "N - 40", "(v + 1) - 40", "t * v - 39", "t**39", "(t + 2)**39",
         "3**36", "4**36", "2**39", "33452526613163807108170062053440751665152000000000 *",
         "K8305-K8355", "below_fast(247", "below_fast(248", "(248, 2480, 24800)",
         "exits at 247", "P_L40", "v^39 -> 0", "v^38 -> 33", "k = 0..41",
         "(k <= 41)", "range(41, -1", "b39", "cs[39] += -39", "cs[40] += v\n    cs[39]",
         "range(1, 42)", "range(m + 1, 42)", "range(2, 42)",
         "range(4, 42)", "range(9, 2001)", "CHECKS[0] += 11"]
for t in STALE:
    n = src.count(t)
    assert n == 0, ("stale token", t, n)

# positive sanity: key new tokens present
for t, c in [("NUML41_TPOLY", 13), ("NumL41", 32), ("A42", None), ("H41_cs", 2),
             ("k_lo = 11", 1), ("k_lo = 10", 2), ("k_lo = 7", 2),
             ("assert v == 3, (v, 6)", 1),
             ("range(41, 52)", 1), ("1405006117752879898543142606244511569936384000000000", 1),
             ("33452526613163807108170062053440751665152000000000", 1),
             ("{2: 95, 3: 253}", 2), ("{2: 34, 3: 38}", 1),
             ("below_fast(253, 3)", 1), ("(254, 2540, 25400)", 1),
             ("DEFS = (1, 41)", 1), ("build_NumL_a(41)", 3),
             ("pval(D_K_CS[4], 4) == 0", 2), ("range(10, 2001)", 1),
             ("d0(9) must be 0", 1), ("d1(7) must be 0", 1), ("d4(4) must be 0", 1),
             ("lo = 9", 2), ("elif v == 7:", 1)]:
    n = src.count(t)
    if c is not None:
        assert n == c, ("new token", t, n, c)

open(DST_PATH, "w").write(src)
print("written", DST_PATH, len(src), "bytes")
import py_compile
py_compile.compile(DST_PATH, doraise=True)
print("py_compile OK")
