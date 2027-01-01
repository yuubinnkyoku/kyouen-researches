#!/usr/bin/env python3
"""adapt_exitL45.py — machine-generate verify_exitL45_phase.py from
verify_exitL44_phase.py (L(44) -> L(45), a=44 -> a=45).

Protocol (same as adapt_exitL41/42/43/44.py): ordered replacement list,
specific reps before general reps, every rep with a measured count assert;
the three data blocks (NUML45_TPOLY table, A46_CS line, A46 def) are
regenerated from the independent constructor build_NumL_a(45) (K8303 G6
lineage) and spliced. STRUCTURAL CHANGES at a=45 (the DOUBLE FRONT-EVENT
YEAR — the first structural-change case since L(40)):
  (S0a) G4 k_lo nest: the k_lo=8 branch (front {0..7}) FIRES FOR THE
        FIRST TIME with v=3 (the every-4 advance line 29, 33, 37, 41,
        45) — its selector widens from "assert v == 2" to
        "assert v in (2, 3)". No new nest level is needed (the level
        exists from the v=2 era); the k_lo=12 dead branch stays for
        the a=46 v=2 advance.
  (S0b) G3 equality lattice: v=10 SOWS its seed (d_0(4,10) = 0, the
        FIRST v=10 instance year, seed(10) = 45 = 4*10+5, SEED-T) — a
        SEVENTEENTH bare equality assert is added, the d_0 positivity
        grid starts from v=11 (was v=10) and the d_0 dominance bound
        positive_forall_ge(D_K_CS[0], 11). d_1..d_4 selectors KEPT
        (8/7/6/5).
  (S0c) ascending corroboration: the seed tuple widens to
        (4, 5, 6, 7, 8, 9, 10) — v=10 joins the Num(4,v) = 0,
        strictly-increasing-from-t=5 class.
Constructor-confirmed facts embedded below (extracted 2027-01-01, this
session, from build_NumL_a(45); NOT trusted from any handoff — the 0245z
predict_L45.py advance run (83df7ebd) was confirmed point-by-point by the
fresh claim-first precheck_L45.py of this lane (0225z), ALL PASS, zero
REFUTED):
  t^1 coefficient = +45! (sign FLIPS from L(44)'s -44! — the alternating
    rule L(43) +43!, L(44) -44!, L(45) +45!)
  46! = 5502622159812088949850305428800254892961651752960000000000
  A46(2) = -11*3^41 - 2^44 = -401202977741064694849
  A46(3) = -10*4^41 - 3^44 = -48358017555487350599479921
  A46(4) = 136114720256117890618531078319 > 0
  lead: 45 elements, v^44 coeff 0, v^43 coeff 38 (= a-7), v^0 coeff -1
  e(2) = 105, e(3) = 279, m(2) = 38, m(3) = 42
"""
import re
import importlib.util
from math import factorial

SPEC = importlib.util.spec_from_file_location("pc45", "precheck_L45.py")
PC = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PC)

SRC_PATH = "L44kit/verify_exitL44_phase.py"
DST_PATH = "verify_exitL45_phase.py"

# ---------------------------------------------------------- data blocks ---
tab45 = PC.build_NumL_a(45)
assert len(tab45) == 47, len(tab45)
assert tab45[0] == [0]
assert tab45[1] == [factorial(45), 0], tab45[1]         # t^1 = +45!
F46 = factorial(46)
assert F46 == 5502622159812088949850305428800254892961651752960000000000
lead = tab45[46]
assert len(lead) == 45 and lead[44] == 0 and lead[43] == 38 and lead[0] == -1
A46v = lambda v: PC.pval(lead, v)
assert A46v(2) == -11 * 3**41 - 2**44 == -401202977741064694849
assert A46v(3) == -10 * 4**41 - 3**44 == -48358017555487350599479921
assert A46v(4) == 136114720256117890618531078319
assert A46v(3) < 0 < A46v(4)
# cross-check formatting functions against the L(44) embedded blocks
src44 = open(SRC_PATH).read()
tab44 = PC.build_NumL_a(44)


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


m_old_tab = re.search(r"(NUML44_TPOLY = \[\n.*?\n\])\n", src44, re.S)
assert fmt_table("NUML44_TPOLY", tab44) == m_old_tab.group(1), "table fmt mismatch"
m_old_A = re.search(r"def A45\(v\):\n    return \(\n(.*?)\)\n\ndef pval", src44, re.S)
assert fmt_A(tab44[45], "A45") == "def A45(v):\n    return (\n" + m_old_A.group(1) + ")", "A fmt mismatch"

NEW_TABLE = fmt_table("NUML45_TPOLY", tab45)
NEW_ADEF = fmt_A(lead, "A46")
NEW_ACS = ("# A46_CS: v^0..v^44 (published convention: v^{a-1} coefficient 0 kept\n"
           "# at the tail, 45 elements) — identical to NUML45_TPOLY[46].\n"
           "A46_CS = [" + ", ".join(str(c) for c in lead) + "]   # v^0..v^44 (v^44 coeff 0)")

# ---------------------------------------------------------- docstring -----
NEW_DOC = '''"""verify_exitL45_phase.py — CAPS cross-divisor m=4 row L(45)=(45,1), d=2 side:
the THIRTY-EIGHTH finite-v PHASE-TRANSITION EXIT theorem EXITL45-P. L(45)
exits for v in [2,3] with e(v) = 105, 279 and NEVER EXITS for v >= 4
(below-Phi(5) for every t >= 4). Thirty-eighth instance; the boundary
REPEATS at v=4 for the TWENTY-SEVENTH time — the 2-element finite class is
maintained thirty-two times in a row (support 38 instances, a=8..45).
THIRTY-SECOND CONSECUTIVE VSTAR-A HIT (v_A(a) = 4 for all a >= 18, K8310;
the lead side is UNIVERSALLY PROVED by VSTAR-A-LEAD-COMPLETE, ad7f4f1b —
the b-side run here extends the observation to 32).
DOUBLE FRONT-EVENT YEAR (the second observed double front-event year after
a=41; observation law, unproven): v=3 ADVANCES to the 8-LEVEL front
{0..7} (k_lo=8 FIRST FIRING — the every-4 line 29, 33, 37, 41, 45; next
advance a=49) and v=10 SOWS its seed {0} (seed(10) = 45 = 4*10+5, SEED-T;
the FIRST v=10 instance year; the d_0 equality set EXTENDS to the
SEVEN-VALUE {4,5,6,7,8,9,10}). All other fronts KEPT: v=2 KEEPS the
11-LEVEL front {0..10} (k_lo=11 THIRD year after the FOURTH firing at
a=43; the every-3 line 34, 37, 40, 43; next advance a=46 — the k_lo=12
dead branch fires there); v=4 KEEPS the 5-POINT deepened seed
{0,1,2,3,4} (TWENTIETH deepened instance, FIFTH year of the FIRST 5-point
seed; d_4 equality FIFTH year); v=5 KEEPS {0,1,2,3} (THIRD v=5 four-point
year); v=6 KEEPS {0,1,2} (THIRD v=6 three-point year); v=7 KEEPS {0,1}
(FIFTH v=7 two-point instance; the every-8 line 33, 41, next advance
a=49); v=8 KEEPS its seed {0} (NINTH v=8 instance year, seed(8) = 37 =
4*8+5; next advance a=46); v=9 KEEPS its seed {0} (FIFTH v=9 instance
year, seed(9) = 41 = 4*9+5); v=11 is on the POSITIVE side, untracked
(d_0(4,11) > 0, seed(11) = 49 = 4*11+5).
OBSERVATIONS AT a=45 (0245z advance computation 83df7ebd: ALL targets
CONFIRMED by the fresh claim-first precheck_L45 (0225z lane), zero
REFUTED): the d_0 equality set EXTENDS to the SEVEN-VALUE
{4,5,6,7,8,9,10} (positivity from v = 11); d_1 equality KEEPS {4,5,6,7}
(positivity from v = 8); d_2 equality KEEPS {4,5,6} (positivity from
v = 7); d_3 equality KEEPS {4,5} (positivity from v = 6); d_4 equality
KEEPS {4} (positivity from v = 5).
Num(4,2) = Num(4,3) = 0 seeds both finite single crossings from
equality at t=4. e(2) = 105 (+2 — the +3/+2 alternation from a=40 holds
SIX consecutive terms: 40:+3, 41:+2, 42:+3, 43:+2, 44:+3, 45:+2;
observation law unproven). e(3) = 279 (previous 272, +7 — EXACTLY the
K8348/K8352 closed form e(3)(a) = 260 + 32*floor((a-43)/5) + r(a mod
5), r = {3: 6, 4: 12, 0: 19, 1: 25, 2: 32}; r(0) = 19 — the FIFTH
consecutive out-of-sample hit). Final sequential ratio e(3)/e(2) =
279/105 = 2.6571 (RISING from 2.6408). m(2) = 38 — THE BRANCH YEAR
(45 = 5 mod 8): the old law a-5-floor((a-22)/8) = 45-5-2 = 38 WINS and
the K8338 L3-PRIME a-5-floor((a-21)/8) = 37 takes its FIRST
COUNTEREXAMPLE (the a-7 straight line = 38 agrees with the old law),
matching the 0112z adjudication advance computation cc747fb8. m(3) =
42 = a-3 — EIGHTH year on the a-3 line (the 2010z K8352 offset-block
model [38,55] -> -1).
A46(3) = -48358017555487350599479921 < 0 < A46(4) =
136114720256117890618531078319 (sign flip stays at v=4). Degenerate
region tv <= 43: ZERO GROWTH — the ALL-v tracked set (K8323 lesson)
KEEPS FIFTY-TWO points exactly as the K8334 DEGEN-GROWTH law predicts
for the PRIME a-2 = 43 (growth only on composite a-2; no (t,v) with
tv = 43 exists since 43 is prime and v >= 2); the legacy v in {2,3,4}
subset stays at THIRTY-SIX points.

THEOREM EXITL45-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L45) = 56 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-45)C(N-1,t-1)
             - 2C(N-45,t) - (t-1)C(N-45,t-1)            (raw, 3 base levels)
    V*D* = C(N-45,t-1)*NumL45 + 56*D*,  D* = t(tv)(tv-1)...(tv-43) > 0
    NumL45 = A46(v) t^46 + ... (degree 46 in t; closed form below)
    A46(v) = 2v^3(v+1)^41 - (v+1)^44 - v^44
           = 38*v**43 + ... (machine-embedded expanded form, G2-checked)
    A46 < 0 for v in [2,3], A46 > 0 for v >= 4.  D^46 NumL45 = 46!*A46(v).

  (a) Lemma U45-up (v >= 4): d_k(v) := D^k NumL45(4,v) > 0 for k =
      5..46 and d_0, d_1, d_2, d_3, d_4 >= 0 with equality ONLY at
      v=4 (d_0 = d_1 = d_2 = d_3 = d_4 = 0 — the 5-point t-deepened
      seed Num(4,4) = Num(5,4) = Num(6,4) = Num(7,4) = Num(8,4) = 0,
      TWENTIETH deepened instance, FIFTH year of the FIRST 5-point
      seed), at v=5 (d_0 = d_1 = d_2 = d_3 = 0 — the THIRD v=5
      four-point year, Num(4,5) = Num(5,5) = Num(6,5) = Num(7,5) =
      0), at v=6 (d_0 = d_1 = d_2 = 0 — the THIRD v=6 three-point
      year, Num(4,6) = Num(5,6) = Num(6,6) = 0), at v=7 (d_0 = d_1 =
      0 — the FIFTH v=7 two-point instance, seed(7) = 33), at v=8
      (d_0 = 0 — the NINTH v=8 seed year, seed(8) = 37 = 4*8+5), at
      v=9 (d_0 = 0 — the FIFTH v=9 seed year, seed(9) = 41 = 4*9+5)
      and at v=10 (d_0 = 0 — the FIRST v=10 seed year, seed(10) = 45
      = 4*10+5, SEED-T); D^46 = 46!*A46(v) > 0. Ascending induction =>
      NumL45 non-negative and strictly increasing from t=9 (v=4) / t=8
      (v=5) / t=7 (v=6) / t=6 (v=7) / t=5 (v >= 8, including the kept
      v=8, v=9 seeds and the NEWLY SOWN v=10 seed) => V >= 56 => below
      for ALL t >= 4.  NEVER EXIT.
  (b) Lemma U45-down (v in [2,3]): m(2) = 38 (THE BRANCH YEAR 45 = 5
      mod 8 — the old law WINS, the K8338 L3-PRIME takes its FIRST
      COUNTEREXAMPLE, matching the 0112z adjudication cc747fb8), m(3) =
      42 = a-3 (EIGHTH year on the a-3 line, 2010z K8352 offset
      model). Descending induction above m; single crossings below.
      NumL45 >= 0 <=> [4, e_num(v)]. Zero fronts: v=2 KEEPS the
      11-level {0..10} (k_lo = 11, THIRD year; next every-3 advance
      a=46), v=3 ADVANCES to the 8-level {0..7} (k_lo = 8, FIRST
      FIRING — the every-4 advance line 29, 33, 37, 41, 45; next
      a=49); both seed single crossings from equality at t=4.
  (c) Assembly: chain R(t) = C(N-45,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H45(t,v) = (tv-44)t^44 - (t+1)(t+2)^44
      >= 0; base C > 55 D* at t0 => NOT beyond; window scanned.
      below <=> [4,e(v)].
  (d) Lead structure: A46(v) = A_a(v), a=45 in the K8303 general ladder
      lead lemma (v^{a-2} coefficient a-7 = 38); hardcoded table
      cross-checked against build_NumL_a(45).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^46 constant + t^46 lead + t^0 zero; G3 U45-up (v >= 4,
with the d_0(4)/d_0(5)/d_0(6)/d_0(7)/d_0(8)/d_0(9)/d_0(10) = 0,
d_1(4)/d_1(5)/d_1(6)/d_1(7) = 0, d_2(4)/d_2(5)/d_2(6) = 0, d_3(4)/d_3(5) = 0
and d_4(4) = 0 equality-seed exceptions — the DOUBLE FRONT-EVENT YEAR: the
d_0 set EXTENDS to {4..10} with the v=10 sowing, every other equality set
is KEPT from a=44); G4 U45-down (v in [2,3], v=2 KEEPS the 11-level front
k_lo=11 — THIRD year (the k_lo=12 dead branch fires at the a=46 advance),
v=3 ADVANCES to the 8-level front k_lo=8 — FIRST FIRING (the every-4 line
29, 33, 37, 41, 45)) + chain H45; G5 assembly + phase-boundary contrast;
G6 lead structure (A46 sign grid, closed values A_a(2), A_a(3), v^{a-1}=0,
v^{a-2} = a-7 = 38).

Standard library only. Exact integer arithmetic throughout.
Conventions (K8069/K8086/K8287): t >= 4, w >= 4, N = t(w-1),
below <=> B < Phi(5) <=> V >= 1 (proposition delta_5).
"""'''

# --------------------------------------------- phase 1: splices ----------
src = src44
i = src.index('"""verify_exitL44_phase.py')
j = src.index('"""', i + 10) + 3
assert src[i:j].count('"""') == 2
src = src[:i] + NEW_DOC + src[j:]


def splice_regex(pat_str, new, cnt, label, flags=0):
    global src
    pat = re.compile("(" + pat_str + ")", flags)
    ms = pat.findall(src)
    assert len(ms) == cnt, (label, len(ms), cnt)
    src = pat.sub(new.replace("\\", "\\\\") + "\n", src, count=cnt)


# B1: NUML44_TPOLY table -> NUML45_TPOLY
splice_regex(r"NUML44_TPOLY = \[\n.*?\n\]", NEW_TABLE, 1, "B1 table", re.S)

# B2: A45_CS comment block + line -> A46_CS
splice_regex(r"# A45_CS: v\^0\.\.v\^43.*?# v\^0\.\.v\^43 \(v\^43 coeff 0\)",
             NEW_ACS, 1, "B2 A46_CS", re.S)

# B3: def A45 -> def A46 (expanded constructor output; the pattern ends
# at the def's closing paren newline, so "def pval" is untouched)
splice_regex(r"def A45\(v\):\n    return \(\n.*?\)\n",
             NEW_ADEF, 1, "B3 A46 def", re.S)

# ------------------------------------------------- phase 3: comment blocks --
def splice_block(start_pat, end_pat, new, label):
    global src
    pat = re.compile("(" + start_pat + ".*?" + end_pat + ")\n", re.S)
    ms = pat.findall(src)
    assert len(ms) == 1, (label, len(ms))
    src = pat.sub(new.replace("\\", "\\\\") + "\n", src, count=1)


# C-G3: universal-positivity comment block
NEW_G3COMMENT = """    # universal positivity for v >= 4 (sound dominance bound + grid); the
    # a=45 DOUBLE FRONT-EVENT YEAR (0245z advance computation 83df7ebd,
    # fresh claim-first precheck_L45 ALL PASS, 0225z lane) for the
    # equality structure: d_0 equality set EXTENDS to the SEVEN-VALUE
    # {4,5,6,7,8,9,10} (v=10 SOWS its seed {0}, FIRST v=10 instance
    # year, seed(10) = 45 = 4*10+5, SEED-T; d_0 positivity from
    # v = 11); d_1 equality KEEPS {4,5,6,7} (positivity from v = 8);
    # the v=5 front KEEPS the 4-point seed {0,1,2,3} (d_1(5) = d_2(5) =
    # d_3(5) = 0, Num(4,5) = Num(5,5) = Num(6,5) = Num(7,5) = 0, THIRD
    # v=5 four-point year — d_3 positivity from v = 6); the v=6 front
    # KEEPS the 3-point seed {0,1,2} (d_1(6) = d_2(6) = 0, Num(4,6) =
    # Num(5,6) = Num(6,6) = 0, THIRD v=6 three-point year — d_2
    # positivity from v = 7); the v=4 front KEEPS the 5-point seed
    # {0,1,2,3,4} (d_1(4) = d_2(4) = d_3(4) = d_4(4) = 0, Num(4,4) =
    # Num(5,4) = Num(6,4) = Num(7,4) = Num(8,4) = 0, TWENTIETH
    # deepened instance, FIFTH year of the FIRST 5-point seed; d_4
    # equality FIFTH year, positivity from v = 5); v=7 KEEPS {0,1}
    # (d_1(7) = 0, FIFTH v=7 two-point instance); v=8 KEEPS its seed
    # {0} (d_0(8) = 0, NINTH v=8 instance, seed(8) = 37); v=9 KEEPS
    # its seed {0} (d_0(9) = 0, FIFTH v=9 instance, seed(9) = 41)"""
splice_block(r"    # universal positivity for v >= 4",
             r"seed\(8\) = 37\)", NEW_G3COMMENT, "G3 comment")

# C-ASC: ascending corroboration comment block
NEW_ASCCOMMENT = """    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 KEEPS the DEEPENED five-point equality Num(4,4) = Num(5,4) =
    # Num(6,4) = Num(7,4) = Num(8,4) = 0 — twentieth deepened instance,
    # FIFTH year of the FIRST 5-point seed: flat at t=5,6,7,8, strictly
    # increasing from t=9; v=5 KEEPS the four-point seed Num(4,5) =
    # Num(5,5) = Num(6,5) = Num(7,5) = 0, strictly increasing from t=8;
    # v=6 KEEPS the three-point seed Num(4,6) = Num(5,6) = Num(6,6) = 0,
    # strictly increasing from t=7; v=7 KEEPS the two-point seed Num(4,7)
    # = Num(5,7) = 0, strictly increasing from t=6; v=8 (ninth year),
    # v=9 (fifth year) and the NEWLY SOWN v=10 (first year) keep
    # Num(4,v) = 0, strictly increasing from t=5)"""
splice_block(r"    # ascending corroboration:",
             r"t=5\)", NEW_ASCCOMMENT, "ASC comment")

# C-G4: m(v)-structure comment block
NEW_G4COMMENT = """        # (1) m(v) structure (zero fronts at a=45, the DOUBLE
        # FRONT-EVENT YEAR: v=3 ADVANCES to the 8-LEVEL front
        # {0,..,7} (k_lo=8 FIRST FIRING — the every-4 line 29, 33,
        # 37, 41, 45; next advance a=49) and v=10 SOWS its seed {0}
        # (seed(10) = 45 = 4*10+5, SEED-T): v=2 KEEPS the 11-LEVEL
        # front {0,..,10} (k_lo=11 THIRD year — the every-3 line
        # 34, 37, 40, 43; the k_lo=12 dead branch fires at the a=46
        # advance); Num(4,v) = 0 for both seeds the single
        # crossing Num >= 0 on [4, e] from equality at t=4; m(3) =
        # 42 = a-3 is the EIGHTH year on the a-3 line (2010z K8352
        # offset model)"""
splice_block(r"        # \(1\) m\(v\) structure",
             r"offset model\)", NEW_G4COMMENT, "G4 comment")

# ------------------------------------------- phase 4: structural changes ---
# S4a: G3 equality-assert wording block (16 -> 17 asserts; the v=10
# SOWING assert is NEW — the only structural addition to the lattice)
G3FIRST_OLD = '''    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 5-point deepened seed {0,1,2,3,4} KEPT, NINETEENTH deepened instance, FOURTH year)"
    assert pval(D_K_CS[0], 5) == 0, "d0(5) must be 0 (v=5 front {0,1,2,3} KEPT, SECOND v=5 four-point year)"
    assert pval(D_K_CS[0], 6) == 0, "d0(6) must be 0 (v=6 front {0,1,2} KEPT, SECOND v=6 three-point year)"
    assert pval(D_K_CS[0], 7) == 0, "d0(7) must be 0 (v=7 front {0,1} KEPT, FOURTH v=7 two-point instance: seed(7)=33)"
    assert pval(D_K_CS[0], 8) == 0, "d0(8) must be 0 (v=8 KEEPS its seed {0}, EIGHTH v=8 instance year: seed(8)=37=4*8+5)"
    assert pval(D_K_CS[0], 9) == 0, "d0(9) must be 0 (v=9 KEEPS its seed {0}, FOURTH v=9 instance year: seed(9)=41=4*9+5, SEED-T)"
    assert pval(D_K_CS[1], 4) == 0, "d1(4) must be 0 (v=4 front {0,1,2,3,4} KEPT, first t-deepening of the 5-point seed)"
    assert pval(D_K_CS[1], 5) == 0, "d1(5) must be 0 (v=5 front {0,1,2,3} KEPT, SECOND v=5 four-point year)"
    assert pval(D_K_CS[1], 6) == 0, "d1(6) must be 0 (v=6 front {0,1,2} KEPT, SECOND v=6 three-point year)"
    assert pval(D_K_CS[1], 7) == 0, "d1(7) must be 0 (v=7 front {0,1} KEPT, FOURTH v=7 two-point instance)"
    assert pval(D_K_CS[2], 4) == 0, "d2(4) must be 0 (v=4 front {0,1,2,3,4} KEPT, second t-deepening)"
    assert pval(D_K_CS[2], 5) == 0, "d2(5) must be 0 (v=5 front {0,1,2,3} KEPT, SECOND v=5 four-point year, second t-deepening)"
    assert pval(D_K_CS[2], 6) == 0, "d2(6) must be 0 (v=6 front {0,1,2} KEPT, SECOND v=6 three-point year, second t-deepening)"
    assert pval(D_K_CS[3], 4) == 0, "d3(4) must be 0 (v=4 front {0,1,2,3,4} KEPT, third t-deepening)"
    assert pval(D_K_CS[3], 5) == 0, "d3(5) must be 0 (v=5 front {0,1,2,3} KEPT, SECOND v=5 four-point year, third t-deepening)"
    assert pval(D_K_CS[4], 4) == 0, "d4(4) must be 0 (v=4 front {0,1,2,3,4} KEPT, FOURTH t-deepening — FOURTH d_4 equality year, 5-point seed)"
    CHECKS[0] += 16
'''
G3FIRST_NEW = '''    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 5-point deepened seed {0,1,2,3,4} KEPT, TWENTIETH deepened instance, FIFTH year)"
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

# ------------------------------------------------------ phase 5: rep list --
def rep(old, new, cnt, label):
    global src
    n = src.count(old)
    assert n == cnt, (label, n, cnt)
    src = src.replace(old, new)


R = [
    # --- structural changes FIRST (S0a/S0b/S0c) ---
    ("assert v == 2, (v, 7)", "assert v in (2, 3), (v, 7)", 1, "S0a k_lo=8 selector widens to v in (2,3)"),
    ("nb = positive_forall_ge(D_K_CS[0], 10)", "nb = positive_forall_ge(D_K_CS[0], 11)", 1, "S0b d0 dominance from 11"),
    ("for v in range(10, 2001):", "for v in range(11, 2001):", 1, "S0b d0 grid from 11"),
    ("if v in (4, 5, 6, 7, 8, 9):", "if v in (4, 5, 6, 7, 8, 9, 10):", 1, "S0c ASC seed tuple +10"),
    ("    assert pval(D_K_CS[0], 9) == 0\n    assert pval(D_K_CS[1], 4) == 0",
     "    assert pval(D_K_CS[0], 9) == 0\n    assert pval(D_K_CS[0], 10) == 0\n    assert pval(D_K_CS[1], 4) == 0",
     1, "S0b bare d0(10) assert inserted"),
    # below_fast block (Pascal form const a+11 = 56, N-45)
    ("# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 54 D* >= 0\ndef below_fast(t, v):\n    N = t * (v + 1)\n    return C(N - 44, t - 1) * NumL44(t, v) + 54 * Dstar(t, v) >= 0",
     "# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 55 D* >= 0\ndef below_fast(t, v):\n    N = t * (v + 1)\n    return C(N - 45, t - 1) * NumL45(t, v) + 55 * Dstar(t, v) >= 0", 1, "below_fast"),
    # H44_cs -> H45_cs block
    ("# H44(t, v) = (tv-43)t^43 - (t+1)(t+2)^43 as t-poly at fixed v (ascending)\ndef H44_cs(v):\n    h = [0]*45\n    b43 = [comb(43, j) * 2**(43 - j) for j in range(44)]   # (t+2)^43\n    for j in range(44):\n        h[j + 1] += b43[j]\n        h[j] += b43[j]\n    cs = [0]*45\n    cs[44] += v\n    cs[43] += -43\n    for j in range(45):\n        cs[j] -= h[j]\n    return cs",
     "# H45(t, v) = (tv-44)t^44 - (t+1)(t+2)^44 as t-poly at fixed v (ascending)\ndef H45_cs(v):\n    h = [0]*46\n    b44 = [comb(44, j) * 2**(44 - j) for j in range(45)]   # (t+2)^44\n    for j in range(45):\n        h[j + 1] += b44[j]\n        h[j] += b44[j]\n    cs = [0]*46\n    cs[45] += v\n    cs[44] += -44\n    for j in range(46):\n        cs[j] -= h[j]\n    return cs", 1, "H45_cs"),
    ("DEFS = (1, 44)", "DEFS = (1, 45)", 1, "DEFS"),
    ("    return (55 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)\n            - 2 * C(N - 1, t) - (t - 44) * C(N - 1, t - 1)\n            - 2 * C(N - 44, t) - (t - 1) * C(N - 44, t - 1))",
     "    return (56 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)\n            - 2 * C(N - 1, t) - (t - 45) * C(N - 1, t - 1)\n            - 2 * C(N - 45, t) - (t - 1) * C(N - 45, t - 1))", 1, "V_raw"),
    ('"""Raw 3-base-level closed form of V(L44)."""',
     '"""Raw 3-base-level closed form of V(L45)."""', 1, "V_raw doc"),
    ("# ------------------------------------------------ L(44) machinery ----------",
     "# ------------------------------------------------ L(45) machinery ----------", 1, "machinery hdr"),
    ("    for i in range(43):", "    for i in range(44):", 1, "Dstar range"),
    ('"""D^k NumL44 at t via binomial sum (k <= 45)."""',
     '"""D^k NumL45 at t via binomial sum (k <= 46)."""', 1, "dNum doc"),
    ("    for k in range(45, -1, -1):", "    for k in range(46, -1, -1):", 1, "NumL45 def range"),
    ("# D_K_CS[k] = d_k(v) = D^k NumL44(4, v) as v-polynomial, k = 0..45.",
     "# D_K_CS[k] = d_k(v) = D^k NumL45(4, v) as v-polynomial, k = 0..46.", 1, "dk comment"),
    ("E_TABLE = {2: 103, 3: 272}", "E_TABLE = {2: 105, 3: 279}", 1, "E_TABLE"),
    ("M_TABLE = {2: 37, 3: 41}", "M_TABLE = {2: 38, 3: 42}", 1, "M_TABLE"),
    ("for k in range(0, 46):", "for k in range(0, 47):", 1, "range0_47"),
    ("for v in range(2, 46):", "for v in range(2, 47):", 1, "range2_47"),
    ("for v in range(4, 46):", "for v in range(4, 47):", 1, "range4_47"),
    ("for k in range(1, 46):", "for k in range(1, 47):", 2, "range1_47 bound+grid"),
    ("    for k in range(0, 45):", "    for k in range(0, 46):", 1, "step identity"),
    ("for k in range(46):", "for k in range(47):", 1, "range47 loop"),
    ("for k in range(46)]", "for k in range(47)]", 1, "range47 cs_t"),
    ("    for t in range(44, 55):", "    for t in range(45, 56):", 1, "pascal grid"),
    ("range(m + 1, 46):", "range(m + 1, 47):", 2, "range_m_47"),
    ("    built = build_NumL_a(44)", "    built = build_NumL_a(45)", 1, "built a45"),
    ("    # hardcoded table == independent constructor (build_NumL_a(44), K8303 G6)",
     "    # hardcoded table == independent constructor (build_NumL_a(45), K8303 G6)", 1, "G2 hdr comment"),
    ("            n = N - 44", "            n = N - 45", 1, "G2 n"),
    ("            assert n - t + 1 == t * v - 43, (t, w)", "            assert n - t + 1 == t * v - 44, (t, w)", 1, "G2 n-t+1"),
    ("* NumL44(t, v) + 55 * Ds", "* NumL45(t, v) + 56 * Ds", 1, "G2 rhs const"),
    ("assert pval(NUML44_TPOLY[45], v) == A45(v), v", "assert pval(NUML45_TPOLY[46], v) == A46(v), v", 1, "G2 lead pval"),
    ("assert A45(v) == 2*v**3*(v+1)**40 - (v+1)**43 - v**43, v",
     "assert A46(v) == 2*v**3*(v+1)**41 - (v+1)**44 - v**44, v", 1, "G2 lead closed"),
    ("assert dNum(4, v, 45) == 119622220865480194561963161495657715064383733760000000000 * A45(v), v",
     "assert dNum(4, v, 46) == 5502622159812088949850305428800254892961651752960000000000 * A46(v), v", 1, "G2 D46 const"),
    ("assert dNum(9, v, 45) == dNum(4, v, 45), v", "assert dNum(9, v, 46) == dNum(4, v, 46), v", 1, "G2 D46 t9"),
    ("    # t^45 lead: A45(v) and its structural form", "    # t^46 lead: A46(v) and its structural form", 1, "G2 lead comment"),
    ("    # D^45 constant", "    # D^46 constant", 1, "G2 D46 comment"),
    ("    # D^45 > 0 for v >= 4", "    # D^46 > 0 for v >= 4", 1, "G3 D46 comment"),
    ("nbA = positive_forall_ge(A45_CS, 4)", "nbA = positive_forall_ge(A46_CS, 4)", 1, "nbA"),
    ('BOUNDS["up_A45_nb"] = nbA', 'BOUNDS["up_A46_nb"] = nbA', 1, "up_A46_nb"),
    ("            assert V_raw(t, w) >= 55, (v, t)", "            assert V_raw(t, w) >= 56, (v, t)", 1, "G3 V>=56"),
    ("assert A45(v) < 0, v", "assert A46(v) < 0, v", 2, "A<0"),
    ("assert A45(v) > 0, v", "assert A46(v) > 0, v", 2, "A>0"),
    ("        hcs = H44_cs(v)", "        hcs = H45_cs(v)", 1, "H45_cs call"),
    ("        # (5) chain: H44 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 54 D* at t0",
     "        # (5) chain: H45 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 55 D* at t0", 1, "G4 chain comment"),
    ("        n0 = t0 * (v + 1) - 44", "        n0 = t0 * (v + 1) - 45", 1, "n0"),
    ("        assert C(n0, t0 - 1) > 54 * Dstar(t0, v), (v, t0)",
     "        assert C(n0, t0 - 1) > 55 * Dstar(t0, v), (v, t0)", 1, "C>55D*"),
    ("            n = t * (v + 1) - 44", "            n = t * (v + 1) - 45", 1, "ratio n"),
    ("            assert C(n, t) * t == C(n, t - 1) * (t * v - 43), (v, t)",
     "            assert C(n, t) * t == C(n, t - 1) * (t * v - 44), (v, t)", 1, "ratio id1"),
    ("            assert Dstar(t + 1, v) * t**43 <= Dstar(t, v) * (t + 1) * (t + 2)**43, (v, t)",
     "            assert Dstar(t + 1, v) * t**44 <= Dstar(t, v) * (t + 1) * (t + 2)**44, (v, t)", 1, "ratio id2"),
    ("            assert (t * v - 43) * t**43 >= (t + 1) * (t + 2)**43, (v, t)",
     "            assert (t * v - 44) * t**44 >= (t + 1) * (t + 2)**44, (v, t)", 1, "ratio id3"),
    ("        assert E_TABLE[v] == {2: 103, 3: 272}[v]", "        assert E_TABLE[v] == {2: 105, 3: 279}[v]", 1, "G5 E assert"),
    ("    # phase-boundary contrast: v=3 exits at 272; v=4 never exits",
     "    # phase-boundary contrast: v=3 exits at 279; v=4 never exits", 1, "G5 contrast comment"),
    ("    assert below_fast(272, 3) and not below_fast(273, 3)",
     "    assert below_fast(279, 3) and not below_fast(280, 3)", 1, "G5 contrast"),
    ("    for t in (273, 2730, 27300):", "    for t in (280, 2800, 28000):", 1, "G5 far grid"),
    ("    # A45 = A_a with a=44: structural form already asserted in G2; here the\n    # v*(44) = 4 observation grid and the universal small-v closed values.",
     "    # A46 = A_a with a=45: structural form already asserted in G2; here the\n    # v*(45) = 4 observation grid and the universal small-v closed values.", 1, "G6 comment"),
    ("    assert A45(2) == -11 * 3**40 - 2**43, A45(2)", "    assert A46(2) == -11 * 3**41 - 2**44, A46(2)", 1, "G6 A2"),
    ("    assert A45(3) == -10 * 4**40 - 3**43, A45(3)", "    assert A46(3) == -10 * 4**41 - 3**44, A46(3)", 1, "G6 A3"),
    ("    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=44: v^43 -> 0, v^42 -> 37)",
     "    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=45: v^44 -> 0, v^43 -> 38)", 1, "G6 lead comment"),
    ("    assert A45_CS[43] == 0 and A45_CS[42] == 37, A45_CS",
     "    assert A46_CS[44] == 0 and A46_CS[43] == 38, A46_CS", 1, "G6 A_CS idx"),
    ("(Same constructor as K8303 G6 / K8305-K8372 G2; independence check for a=44.)",
     "(Same constructor as K8303 G6 / K8305-K8375 G2; independence check for a=45.)", 1, "builder doc"),
    ("G2_lemma_P_L44", "G2_lemma_P_L45", 1, "gate G2 name"),
    ("G3_lemma_U44up_never_exit", "G3_lemma_U45up_never_exit", 1, "gate G3 name"),
    ("G4_lemma_U44down_finite_classes", "G4_lemma_U45down_finite_classes", 1, "gate G4 name"),
    # general name reps (LAST; remaining occurrences measured after all
    # specific reps: NUML44_TPOLY 10 = raw 13 minus B1 table def 1, B2
    # comment 1 and the G2-lead specific 1; NumL44 30 = rest 34 minus
    # dNum-doc 1, dk-comment 1, below_fast 1 and the G2-rhs 1.
    # A45/A45_CS/H44 fully consumed above — verified by STALE audit; NumL44 24 = 34 total minus 6 docstring (spliced) minus 4 specific)
    ("NUML44_TPOLY", "NUML45_TPOLY", 10, "gen NUML45_TPOLY"),
    ("NumL44", "NumL45", 24, "gen NumL45"),
]
rep(G3FIRST_OLD, G3FIRST_NEW, 1, "S4a G3 first block wording")
for old, new, cnt, label in R:
    rep(old, new, cnt, label)

# ------------------------------------------------------ phase 6: audit ----
STALE = ["NumL44", "NUML44", "A45", "H44", "L44", "U44", "EXITL44",
         "range(44, 55)", " 54 *", "+ 54", "54 D*", "{2: 103", "{2: 37",
         "(t - 44)", "N - 44", "(v + 1) - 44", "t * v - 43", "t**43",
         "(t + 2)**43", "3**40", "4**40", "2**43",
         "119622220865480194561963161495657715064383733760000000000 *",
         "K8305-K8372", "below_fast(272", "below_fast(273",
         "(273, 2730, 27300)", "exits at 272", "P_L44", "v^43 -> 0",
         "v^42 -> 37", "k = 0..45", "(k <= 45)", "range(45, -1", "b43",
         "cs[43] += -43", "cs[44] += v\n    cs[43]",
         "for i in range(43)", "CHECKS[0] += 16",
         "NINETEENTH", "FOURTH v=9", "EIGHTH v=8", "FOURTH v=7",
         "SEVENTH year on the a-3", "SECOND STABLE YEAR",
         "range(1, 46)", "range(2, 46)", "range(4, 46)",
         "range(m + 1, 46)", "for k in range(46)",
         "positive_forall_ge(D_K_CS[0], 10)", "for v in range(10, 2001)",
         "assert v == 2, (v, 7)", "if v in (4, 5, 6, 7, 8, 9):"]
for t in STALE:
    n = src.count(t)
    assert n == 0, ("stale token", t, n)

# positive sanity: key new tokens present
for t, c in [("NUML45_TPOLY", 13), ("A46", None), ("H45_cs", 2),
             ("k_lo = 12", 1), ("k_lo = 11", 2), ("k_lo = 10", 1),
             ("k_lo = 8", 2), ("k_lo = 7", 1),
             ("assert v == 2, (v, 11)", 1), ("assert v == 2, (v, 10)", 1),
             ("assert v in (2, 3), (v, 7)", 1), ("assert v == 3, (v, 6)", 1),
             ("range(45, 56)", 1),
             ("5502622159812088949850305428800254892961651752960000000000", 1),
             ("{2: 105, 3: 279}", 2), ("{2: 38, 3: 42}", 1),
             ("below_fast(279, 3)", 1), ("(280, 2800, 28000)", 1),
             ("DEFS = (1, 45)", 1), ("build_NumL_a(45)", 3),
             ("pval(D_K_CS[2], 6) == 0", None), ("pval(D_K_CS[3], 5) == 0", None),
             ("pval(D_K_CS[4], 4) == 0", 2),
             ("assert pval(D_K_CS[0], 10) == 0", 2),
             ("lo = 8", 3), ("lo = 7", 2), ("lo = 9", 2),
             ("CHECKS[0] += 17", 1),
             ("DOUBLE FRONT-EVENT YEAR", None), ("TWENTIETH", None),
             ("NINTH v=8", 4), ("FIFTH v=9", None), ("FIFTH v=7", None),
             ("EIGHTH year on the a-3", 3),
             ("VSTAR-A-LEAD-COMPLETE", 1),
             ("positive_forall_ge(D_K_CS[0], 11)", 1),
             ("for v in range(11, 2001)", 1),
             ("if v in (4, 5, 6, 7, 8, 9, 10):", 1),
             ("positive_forall_ge(D_K_CS[k], 8 if k == 1 else (7 if k == 2 else (6 if k == 3 else (5 if k == 4 else 4))))", 1),
             ("for v in range(8 if k == 1 else (7 if k == 2 else (6 if k == 3 else (5 if k == 4 else 4))), 2001)", 1),
             ("range(0, 47)", 1), ("range(1, 47)", 2),
             ("range(2, 47)", 1), ("range(4, 47)", 1),
             ("range(m + 1, 47)", 2)]:
    n = src.count(t)
    print("SANITY %-70s %s" % (t[:70], n))
    if c is not None:
        assert n == c, ("new token", t, n, c)

open(DST_PATH, "w").write(src)
print("written", DST_PATH, len(src), "bytes")
import py_compile
py_compile.compile(DST_PATH, doraise=True)
print("py_compile OK")
