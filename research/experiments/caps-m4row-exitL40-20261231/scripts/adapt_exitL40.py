#!/usr/bin/env python3
"""adapt_exitL40.py — machine-generate verify_exitL40_phase.py from
verify_exitL39_phase.py (L(39) -> L(40), a=39 -> a=40).

Protocol (same as adapt_exitL39.py / adapt_precheck_L40.py): ordered
replacement list, specific reps before general reps, every rep with a
measured count assert; the three data blocks (NUML40_TPOLY table,
A41_CS line, A41 def) are regenerated from the independent constructor
build_NumL_a(40) (K8303 G6 lineage) and spliced; the G4 k_lo nest is
EXTENDED to level 9 (the adapt protocol's first structural change —
v=2 takes the 10-level front {0..9}, k_lo=10 first firing).

Constructor-confirmed facts embedded below (extracted 2026-12-31, this
session; NOT trusted from any handoff):
  t^1 coefficient = -40! = -815915283247897734345611269596115894272000000000
    (sign FLIPS from L(39)'s +39!)
  41! = 33452526613163807108170062053440751665152000000000
  A41(2) = -1651041538022804219 = -11*3^36 - 2^39
  A41(3) = -47227717383849471113227 = -10*4^36 - 3^39 < 0
  A41(4) = 43353514230196898126245331 > 0
  lead: 40 elements, v^39 coeff 0, v^38 coeff 33 (= a-7), v^0 coeff -1
"""
import re
import importlib.util
from math import factorial

SPEC = importlib.util.spec_from_file_location("pc40", "precheck_L40.py")
PC = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PC)

SRC_PATH = "verify_exitL39_phase.py"
DST_PATH = "verify_exitL40_phase.py"

# ---------------------------------------------------------- data blocks ---
tab40 = PC.build_NumL_a(40)
assert len(tab40) == 42, len(tab40)
assert tab40[0] == [0]
assert tab40[1] == [-factorial(40), 0], tab40[1]          # t^1 = -40!
assert tab40[1][0] == -815915283247897734345611269596115894272000000000
F41 = factorial(41)
assert F41 == 33452526613163807108170062053440751665152000000000
lead = tab40[41]
assert len(lead) == 40 and lead[39] == 0 and lead[38] == 33 and lead[0] == -1
A41v = lambda v: PC.pval(lead, v)
assert A41v(2) == -11 * 3**36 - 2**39 == -1651041538022804219
assert A41v(3) == -10 * 4**36 - 3**39 == -47227717383849471113227
assert A41v(4) == 43353514230196898126245331
assert A41v(3) < 0 < A41v(4)
# cross-check formatting functions against the L(39) embedded blocks
src39 = open(SRC_PATH).read()
tab39 = PC.build_NumL_a(39)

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

m_old_tab = re.search(r"(NUML39_TPOLY = \[\n.*?\n\])\n", src39, re.S)
assert fmt_table("NUML39_TPOLY", tab39) == m_old_tab.group(1), "table fmt mismatch"
m_old_A = re.search(r"def A40\(v\):\n    return \(\n(.*?)\)\n\ndef pval", src39, re.S)
assert fmt_A(tab39[40], "A40") == "def A40(v):\n    return (\n" + m_old_A.group(1) + ")", "A fmt mismatch"

NEW_TABLE = fmt_table("NUML40_TPOLY", tab40)
NEW_ADEF = fmt_A(lead, "A41")
NEW_ACS = ("# A41_CS: v^0..v^39 (published convention: v^{a-1} coefficient 0 kept\n"
           "# at the tail, 40 elements) — identical to NUML40_TPOLY[41].\n"
           "A41_CS = [" + ", ".join(str(c) for c in lead) + "]   # v^0..v^39 (v^39 coeff 0)")

# ---------------------------------------------------------- docstring -----
NEW_DOC = '''"""verify_exitL40_phase.py — CAPS cross-divisor m=4 row L(40)=(40,1), d=2 side:
the THIRTY-THIRD finite-v PHASE-TRANSITION EXIT theorem EXITL40-P. L(40)
exits for v in [2,3] with e(v) = 93, 247 and NEVER EXITS for v >= 4
(below-Phi(5) for every t >= 4). Thirty-third instance; the boundary
REPEATS at v=4 for the TWENTY-SECOND time — the 2-element finite class is
maintained twenty-two times in a row (support 33 instances, a=8..40).
TWENTY-SEVENTH CONSECUTIVE VSTAR-A HIT (v_A(a) = 4 for all a >= 18, K8310).
FRONT-EVENT YEAR (the two-year stable window a=38..39 CLOSES): v=2
ADVANCES to the 10-LEVEL front {0..9} — the k_lo=10 branch fires for the
FIRST time in the series (every-3 line 28, 31, 34, 37, 40; the G4 nest is
EXTENDED to level 9, the adapt protocol's first structural change); every
other front is KEPT: v=3 KEEPS the 6-level seed {0..5} (k_lo=6 FOURTH
firing; next every-4 advance a=41), v=4 KEEPS the 4-point seed {0,1,2,3}
(fifth year; next every-5 advance a=41), v=5 KEEPS the 3-point seed
{0,1,2} (fourth year), v=6 KEEPS {0,1} (fifth year), v=7 KEEPS {0}
(eighth year), v=8 KEEPS its seed {0} (FOURTH v=8 instance year; next
advance a=46), and v=9 STAYS EMPTY (seeding at a=41 = 4*9+5, SEED-T).
OBSERVATIONS AT a=40 (2005z claim: ALL constructor predictions CONFIRMED
by precheck_L40): the d_0 equality set KEEPS the FIVE-VALUE {4,5,6,7,8}
(fourth year) and d_0 positivity stays from v = 9; d_1 equality KEEPS
{4,5,6} (positivity from v = 7); d_2 equality KEEPS {4,5} (positivity
from v = 6); d_3 equality stays {4} (positivity from v = 5). Num(4,2) =
Num(4,3) = 0 seeds both finite single crossings from equality at t=4.
e(2) = 93 (+3 — non-glitch year; the sequence ..., 83, 86, 88, 90, 93
for a=35..40). e(3) = 247 (previous 240, +7 — the K8348 L6-PAIR period-5
law, 40 = 0 mod 5 -> +7). Final sequential ratio e(3)/e(2) = 247/93 =
2.6559 (FALLING from 2.6667). m(2) = 33 — BOTH L3 stall laws AGREE at
a=40 (the old law a-5-floor((a-22)/8) = 40-5-2 = 33 and the K8338
L3-PRIME a-5-floor((a-21)/8) = 33; the laws branch only at a = 5 mod 8
and 40 = 0 mod 8). m(3) = 37 = a-3 — SECOND YEAR on the a-3 line (the
a=38 first stall of the a-2 rule (35) ended at a=39 (36); the 2010z
K8352 offset-block model [38,55] -> -1, third year). A41(3) =
-47227717383849471113227 < 0 < A41(4) = 43353514230196898126245331
(sign flip stays at v=4). Degenerate region tv <= 38: the ALL-v tracked
set (K8323 lesson) grows by ONE point (a-2 = 38 = 2*19 COMPOSITE — the
K8334 DEGEN-GROWTH law fires; the new point is (19,2), (2,19) is invalid
t < 4) => FORTY-TWO tracked points (41 at a=39); the legacy v in {2,3,4}
subset grows to THIRTY-ONE points.

THEOREM EXITL40-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L40) = 51 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-40)C(N-1,t-1)
             - 2C(N-40,t) - (t-1)C(N-40,t-1)            (raw, 3 base levels)
    V*D* = C(N-40,t-1)*NumL40 + 51*D*,  D* = t(tv)(tv-1)...(tv-38) > 0
    NumL40 = A41(v) t^41 + ... (degree 41 in t; closed form below)
    A41(v) = 2v^3(v+1)^36 - (v+1)^39 - v^39
           = 33*v**38 + ... (machine-embedded expanded form, G2-checked)
    A41 < 0 for v in [2,3], A41 > 0 for v >= 4.  D^41 NumL40 = 41!*A41(v).

  (a) Lemma U40-up (v >= 4): d_k(v) := D^k NumL40(4,v) > 0 for k = 4..41
      and d_0, d_1, d_2, d_3 >= 0 with equality ONLY at v=4 (d_0 = d_1 =
      d_2 = d_3 = 0 — the 4-point t-deepened seed Num(4,4) = Num(5,4) =
      Num(6,4) = Num(7,4) = 0, FIFTEENTH deepened instance), at v=5 (d_0
      = d_1 = d_2 = 0, FOURTH v=5 three-point seed year, Num(4,5) =
      Num(5,5) = Num(6,5) = 0), at v=6 (d_0 = d_1 = 0 — the FIFTH v=6
      two-point seed year, seed(6) = 29), at v=7 (d_0 = 0, EIGHTH v=7
      seed instance, seed(7) = 33) and at v=8 (d_0 = 0 — the FOURTH v=8
      seed year, seed(8) = 37 = 4*8+5); D^41 = 41!*A41(v) > 0. Ascending
      induction => NumL40 non-negative and strictly increasing from t=8
      (v=4) / t=7 (v=5) / t=6 (v=6) / t=5 (v >= 7, including the kept
      v=7 and v=8 seeds) => V >= 51 => below for ALL t >= 4. NEVER EXIT.
  (b) Lemma U40-down (v in [2,3]): m(2) = 33 (BOTH L3 stall laws agree
      at a=40), m(3) = 37 = a-3 (SECOND year on the a-3 line after the
      a=38 stall exit, 2010z K8352 offset model). Descending induction
      above m; single crossings below. NumL40 >= 0 <=> [4, e_num(v)].
      Zero fronts: v=2 TAKES the 10-level {0..9} (k_lo = 10, FIRST
      firing — the every-3 advance line 28, 31, 34, 37, 40), v=3 KEEPS
      the 6-level {0..5} (k_lo = 6, fourth firing); both seed single
      crossings from equality at t=4.
  (c) Assembly: chain R(t) = C(N-40,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H40(t,v) = (tv-39)t^39 - (t+1)(t+2)^39
      >= 0; base C > 50 D* at t0 => NOT beyond; window scanned.
      below <=> [4,e(v)].
  (d) Lead structure: A41(v) = A_a(v), a=40 in the K8303 general ladder
      lead lemma (v^{a-2} coefficient a-7 = 33); hardcoded table
      cross-checked against build_NumL_a(40).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^41 constant + t^41 lead + t^0 zero; G3 U40-up (v >= 4,
with the d_0(4)/d_0(5)/d_0(6)/d_0(7)/d_0(8) = 0, d_1(4)/d_1(5)/d_1(6) = 0,
d_2(4)/d_2(5) = 0 and d_3(4) = 0 equality-seed exceptions — the kept
equality structure: FIVE-VALUE d_0 equality set fourth year, v=5
three-point seed fourth year); G4 U40-down (v in [2,3], v=2 TAKES the
10-level front k_lo=10 — the branch fires for the FIRST time in the series
(the G4 nest is EXTENDED to level 9, the adapt protocol's first structural
change), v=3 KEEPS the 6-level front k_lo=6 — fourth firing) + chain H40;
G5 assembly + phase-boundary contrast; G6 lead structure (A41 sign grid,
closed values A_a(2), A_a(3), v^{a-1}=0, v^{a-2} = a-7 = 33).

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

# B1: NUML39_TPOLY table -> NUML40_TPOLY (constructor output)
splice_regex(r"NUML39_TPOLY = \[\n.*?\n\]\n", NEW_TABLE + "\n", 1, "B1 table", re.S)

# B2: A40_CS comment block + line -> A41_CS
splice_regex(r"# A40_CS: v\^0\.\.v\^38.*?# v\^0\.\.v\^38 \(v\^38 coeff 0\)\n",
             NEW_ACS + "\n", 1, "B2 A41_CS", re.S)

# B3: def A40 -> def A41 (expanded constructor output)
splice_regex(r"def A40\(v\):\n    return \(\n.*?\)\n\ndef pval",
             NEW_ADEF + "\n\ndef pval", 1, "B3 A41 def", re.S)

# ------------------------------------------------- phase 3: comment blocks --
def splice_block(start_pat, end_pat, new, label):
    global src
    pat = re.compile("(" + start_pat + ".*?" + end_pat + ")\n", re.S)
    ms = pat.findall(src)
    assert len(ms) == 1, (label, len(ms))
    src = pat.sub(new.replace("\\", "\\\\") + "\n", src, count=1)

# C-G3: universal-positivity comment block
NEW_G3COMMENT = """    # universal positivity for v >= 4 (sound dominance bound + grid); the
    # a=40 FRONT-EVENT YEAR (the two-year stable window a=38..39 CLOSES;
    # 2005z claim, constructor precheck P3/P4 ALL PASS) for the equality
    # structure: d_0 equality set KEEPS the FIVE-VALUE
    # {4,5,6,7,8} (fourth year; v=8 KEEPS its seed, seed(8) = 37 = 4*8+5,
    # FOURTH v=8 instance year; d_0 positivity stays from v = 9); the v=5
    # front KEEPS the 3-point seed {0,1,2} (d_1(5) = d_2(5) = 0, Num(4,5)
    # = Num(5,5) = Num(6,5) = 0, FOURTH v=5 three-point seed year — d_2
    # positivity stays from v = 6); the v=4 front KEEPS the 4-point seed
    # {0,1,2,3} (d_1(4) = d_2(4) = d_3(4) = 0, Num(4,4) = Num(5,4) =
    # Num(6,4) = Num(7,4) = 0, FIFTEENTH deepened instance); v=6 KEEPS
    # {0,1} (d_1(6) = 0, FIFTH v=6 two-point seed year); v=7 KEEPS its
    # seed {0} (d_0(7) = 0, EIGHTH v=7 instance, seed(7) = 33)"""
splice_block(r"    # universal positivity for v >= 4",
             r"seed\(7\) = 33\)", NEW_G3COMMENT, "G3 comment")

# C-ASC: ascending corroboration comment block
NEW_ASCCOMMENT = """    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 keeps the DEEPENED four-point equality Num(4,4) = Num(5,4) =
    # Num(6,4) = Num(7,4) = 0 — fifteenth deepened instance: flat at
    # t=5,6,7, strictly increasing from t=8; v=5 KEEPS the three-point
    # seed Num(4,5) = Num(5,5) = Num(6,5) = 0, strictly increasing from
    # t=7; v=6 keeps the two-point seed Num(4,6) = Num(5,6) = 0,
    # strictly increasing from t=6; v=7 and v=8 (fourth year) keep
    # Num(4,v) = 0, strictly increasing from t=5)"""
splice_block(r"    # ascending corroboration:",
             r"strictly increasing from t=5\)", NEW_ASCCOMMENT, "ASC comment")

# C-G4: m(v)-structure comment block
NEW_G4COMMENT = """        # (1) m(v) structure (zero fronts at a=40 FRONT-EVENT YEAR: v=2
        # ADVANCES to the 10-LEVEL front {0,..,9} (k_lo=10 FIRST firing
        # in the series — the every-3 line 28, 31, 34, 37, 40; the G4
        # nest is EXTENDED to level 9, the adapt protocol's first
        # structural change); v=3 KEEPS the 6-level front {0,1,2,3,4,5}
        # (k_lo=6 FOURTH firing; the every-4 advance is a=41: 29, 33,
        # 37, 41); Num(4,v) = 0 for both seeds the single crossing
        # Num >= 0 on [4, e] from equality at t=4; m(3) = 37 = a-3 is
        # the SECOND year on the a-3 line — the a=38 first stall (35)
        # ended at a=39 (36) and m(3) keeps growing, 2010z K8352
        # offset model)"""
splice_block(r"        # \(1\) m\(v\) structure",
             r"2010z K8352 offset model\)", NEW_G4COMMENT, "G4 comment")

# ------------------------------------------------------ phase 4: rep list --
def rep(old, new, cnt, label):
    global src
    n = src.count(old)
    assert n == cnt, (label, n, cnt)
    src = src.replace(old, new)

R = [
    # range(41) -> range(42) MUST run before the H40_cs block splice below
    # (the new H40_cs legitimately contains `for j in range(41):`)
    ("range(41)", "range(42)", 2, "range41"),
    # below_fast block (Pascal form const a+11 = 51, N-40)
    ("# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 49 D* >= 0\ndef below_fast(t, v):\n    N = t * (v + 1)\n    return C(N - 39, t - 1) * NumL39(t, v) + 49 * Dstar(t, v) >= 0",
     "# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 50 D* >= 0\ndef below_fast(t, v):\n    N = t * (v + 1)\n    return C(N - 40, t - 1) * NumL40(t, v) + 50 * Dstar(t, v) >= 0", 1, "below_fast"),
    # H39_cs -> H40_cs block
    ("# H39(t, v) = (tv-38)t^38 - (t+1)(t+2)^38 as t-poly at fixed v (ascending)\ndef H39_cs(v):\n    h = [0]*40\n    b38 = [comb(38, j) * 2**(38 - j) for j in range(39)]   # (t+2)^38\n    for j in range(39):\n        h[j + 1] += b38[j]\n        h[j] += b38[j]\n    cs = [0]*40\n    cs[39] += v\n    cs[38] += -38\n    for j in range(40):\n        cs[j] -= h[j]\n    return cs",
     "# H40(t, v) = (tv-39)t^39 - (t+1)(t+2)^39 as t-poly at fixed v (ascending)\ndef H40_cs(v):\n    h = [0]*41\n    b39 = [comb(39, j) * 2**(39 - j) for j in range(40)]   # (t+2)^39\n    for j in range(40):\n        h[j + 1] += b39[j]\n        h[j] += b39[j]\n    cs = [0]*41\n    cs[40] += v\n    cs[39] += -39\n    for j in range(41):\n        cs[j] -= h[j]\n    return cs", 1, "H40_cs"),
    ("DEFS = (1, 39)", "DEFS = (1, 40)", 1, "DEFS"),
    ("    return (50 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)\n            - 2 * C(N - 1, t) - (t - 39) * C(N - 1, t - 1)\n            - 2 * C(N - 39, t) - (t - 1) * C(N - 39, t - 1))",
     "    return (51 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)\n            - 2 * C(N - 1, t) - (t - 40) * C(N - 1, t - 1)\n            - 2 * C(N - 40, t) - (t - 1) * C(N - 40, t - 1))", 1, "V_raw"),
    ('"""Raw 3-base-level closed form of V(L39)."""',
     '"""Raw 3-base-level closed form of V(L40)."""', 1, "V_raw doc"),
    ("# ------------------------------------------------ L(39) machinery ----------",
     "# ------------------------------------------------ L(40) machinery ----------", 1, "machinery hdr"),
    ("    for i in range(38):", "    for i in range(39):", 1, "Dstar range"),
    ('"""D^k NumL39 at t via binomial sum (k <= 40)."""',
     '"""D^k NumL40 at t via binomial sum (k <= 41)."""', 1, "dNum doc"),
    ("    for k in range(40, -1, -1):", "    for k in range(41, -1, -1):", 1, "NumL40 def range"),
    ("# D_K_CS[k] = d_k(v) = D^k NumL39(4, v) as v-polynomial, k = 0..40.",
     "# D_K_CS[k] = d_k(v) = D^k NumL40(4, v) as v-polynomial, k = 0..41.", 1, "dk comment"),
    ("E_TABLE = {2: 90, 3: 240}", "E_TABLE = {2: 93, 3: 247}", 1, "E_TABLE"),
    ("M_TABLE = {2: 32, 3: 36}", "M_TABLE = {2: 33, 3: 37}", 1, "M_TABLE"),
    ("range(0, 41)", "range(0, 42)", 1, "range0_41"),
    ("range(0, 40)", "range(0, 41)", 1, "range0_40"),
    ("range(1, 41)", "range(1, 42)", 2, "range1_41"),
    ("range(m + 1, 41)", "range(m + 1, 42)", 2, "range_m_41"),
    ("range(2, 41)", "range(2, 42)", 1, "range2_41"),
    ("range(4, 41)", "range(4, 42)", 1, "range4_41"),
    ("    for t in range(39, 50):", "    for t in range(40, 51):", 1, "pascal grid"),
    ("    built = build_NumL_a(39)", "    built = build_NumL_a(40)", 1, "built a40"),
    ("    # hardcoded table == independent constructor (build_NumL_a(39), K8303 G6)",
     "    # hardcoded table == independent constructor (build_NumL_a(40), K8303 G6)", 1, "G2 hdr comment"),
    ("            n = N - 39", "            n = N - 40", 1, "G2 n"),
    ("            assert n - t + 1 == t * v - 38, (t, w)", "            assert n - t + 1 == t * v - 39, (t, w)", 1, "G2 n-t+1"),
    ("* NumL39(t, v) + 50 * Ds", "* NumL40(t, v) + 51 * Ds", 1, "G2 rhs const"),
    ("assert pval(NUML39_TPOLY[40], v) == A40(v), v", "assert pval(NUML40_TPOLY[41], v) == A41(v), v", 1, "G2 lead pval"),
    ("assert A40(v) == 2*v**3*(v+1)**35 - (v+1)**38 - v**38, v",
     "assert A41(v) == 2*v**3*(v+1)**36 - (v+1)**39 - v**39, v", 1, "G2 lead closed"),
    ("assert dNum(4, v, 40) == 815915283247897734345611269596115894272000000000 * A40(v), v",
     "assert dNum(4, v, 41) == 33452526613163807108170062053440751665152000000000 * A41(v), v", 1, "G2 D41 const"),
    ("assert dNum(9, v, 40) == dNum(4, v, 40), v", "assert dNum(9, v, 41) == dNum(4, v, 41), v", 1, "G2 D41 t9"),
    ("    # t^40 lead: A40(v) and its structural form", "    # t^41 lead: A41(v) and its structural form", 1, "G2 lead comment"),
    ("    # D^40 constant", "    # D^41 constant", 1, "G2 D41 comment"),
    ("    # D^40 > 0 for v >= 4", "    # D^41 > 0 for v >= 4", 1, "G3 D41 comment"),
    # assert-message ordinals (a=40 bookkeeping)
    ("THIRD v=5 three-point seed year", "FOURTH v=5 three-point seed year", 2, "ord v5 3pt"),
    ("THIRD v=5 3-point seed year", "FOURTH v=5 3-point seed year", 1, "ord v5 3pt d2"),
    ("FOURTH v=6 two-point seed year", "FIFTH v=6 two-point seed year", 2, "ord v6"),
    ("SEVENTH v=7 instance", "EIGHTH v=7 instance", 1, "ord v7"),
    ("THIRD v=8 instance year", "FOURTH v=8 instance year", 1, "ord v8"),
    ("            assert V_raw(t, w) >= 50, (v, t)", "            assert V_raw(t, w) >= 51, (v, t)", 1, "G3 V>=51"),
    # G4 k_lo nest structural patch (EXTEND to level 9, k_lo=10 branch)
    ("                                        if dNum(4, v, 8) == 0:\n                                            assert v == 2, (v, 8)\n                                            k_lo = 9\n                                        else:\n                                            assert v == 2, (v, 7)\n                                            k_lo = 8",
     "                                        if dNum(4, v, 8) == 0:\n                                            if dNum(4, v, 9) == 0:\n                                                assert v == 2, (v, 9)\n                                                k_lo = 10\n                                            else:\n                                                assert v == 2, (v, 8)\n                                                k_lo = 9\n                                        else:\n                                            assert v == 2, (v, 7)\n                                            k_lo = 8", 1, "k_lo nest"),
    ("assert A40(v) < 0, v", "assert A41(v) < 0, v", 2, "A<0"),
    ("        hcs = H39_cs(v)", "        hcs = H40_cs(v)", 1, "H40_cs call"),
    ("        # (5) chain: H39 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 49 D* at t0",
     "        # (5) chain: H40 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 50 D* at t0", 1, "G4 chain comment"),
    ("        n0 = t0 * (v + 1) - 39", "        n0 = t0 * (v + 1) - 40", 1, "n0"),
    ("        assert C(n0, t0 - 1) > 49 * Dstar(t0, v), (v, t0)",
     "        assert C(n0, t0 - 1) > 50 * Dstar(t0, v), (v, t0)", 1, "C>50D*"),
    ("            n = t * (v + 1) - 39", "            n = t * (v + 1) - 40", 1, "ratio n"),
    ("            assert C(n, t) * t == C(n, t - 1) * (t * v - 38), (v, t)",
     "            assert C(n, t) * t == C(n, t - 1) * (t * v - 39), (v, t)", 1, "ratio id1"),
    ("            assert Dstar(t + 1, v) * t**38 <= Dstar(t, v) * (t + 1) * (t + 2)**38, (v, t)",
     "            assert Dstar(t + 1, v) * t**39 <= Dstar(t, v) * (t + 1) * (t + 2)**39, (v, t)", 1, "ratio id2"),
    ("            assert (t * v - 38) * t**38 >= (t + 1) * (t + 2)**38, (v, t)",
     "            assert (t * v - 39) * t**39 >= (t + 1) * (t + 2)**39, (v, t)", 1, "ratio id3"),
    ("        assert E_TABLE[v] == {2: 90, 3: 240}[v]", "        assert E_TABLE[v] == {2: 93, 3: 247}[v]", 1, "G5 E assert"),
    ("    # phase-boundary contrast: v=3 exits at 240; v=4 never exits",
     "    # phase-boundary contrast: v=3 exits at 247; v=4 never exits", 1, "G5 contrast comment"),
    ("    assert below_fast(240, 3) and not below_fast(241, 3)",
     "    assert below_fast(247, 3) and not below_fast(248, 3)", 1, "G5 contrast"),
    ("    for t in (241, 2410, 24100):", "    for t in (248, 2480, 24800):", 1, "G5 far grid"),
    ("    # A40 = A_a with a=39: structural form already asserted in G2; here the\n    # v*(39) = 4 observation grid and the universal small-v closed values.",
     "    # A41 = A_a with a=40: structural form already asserted in G2; here the\n    # v*(40) = 4 observation grid and the universal small-v closed values.", 1, "G6 comment"),
    ("    assert A40(2) == -11 * 3**35 - 2**38, A40(2)", "    assert A41(2) == -11 * 3**36 - 2**39, A41(2)", 1, "G6 A2"),
    ("    assert A40(3) == -10 * 4**35 - 3**38, A40(3)", "    assert A41(3) == -10 * 4**36 - 3**39, A41(3)", 1, "G6 A3"),
    ("    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=39: v^38 -> 0, v^37 -> 32)",
     "    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=40: v^39 -> 0, v^38 -> 33)", 1, "G6 lead comment"),
    ("    assert A40_CS[38] == 0 and A40_CS[37] == 32, A40_CS",
     "    assert A41_CS[39] == 0 and A41_CS[38] == 33, A41_CS", 1, "G6 A_CS idx"),
    ("(Same constructor as K8303 G6 / K8305-K8351 G2; independence check for a=39.)",
     "(Same constructor as K8303 G6 / K8305-K8355 G2; independence check for a=40.)", 1, "builder doc"),
    ("G2_lemma_P_L39", "G2_lemma_P_L40", 1, "gate G2 name"),
    ("G3_lemma_U39up_never_exit", "G3_lemma_U40up_never_exit", 1, "gate G3 name"),
    ("G4_lemma_U39down_finite_classes", "G4_lemma_U40down_finite_classes", 1, "gate G4 name"),
    # general name reps (LAST)
    ("NUML39_TPOLY", "NUML40_TPOLY", 10, "gen NUML40_TPOLY"),
    ("NumL39", "NumL40", 19, "gen NumL40"),
    ("A40_CS", "A41_CS", 1, "gen A41_CS"),
    ("A40", "A41", 3, "gen A41"),
]
for old, new, cnt, label in R:
    rep(old, new, cnt, label)

# ------------------------------------------------------ phase 5: audit ----
STALE = ["NumL39", "NUML39", "A40", "H39", "L39", "U39", "EXITL39",
         "range(38)", "range(39, 50)", " 49 *", "+ 49", "49 D*", "{2: 90",
         "(t - 39)", "N - 39", "(v + 1) - 39", "t * v - 38", "t**38", "(t + 2)**38",
         "3**35", "4**35", "2**38", "815915283247897734345611269596115894272000000000 *",
         "K8305-K8351", "THIRD firing", "THIRD v=", "FOURTEENTH", "TWENTY-SIXTH",
         "below_fast(240", "below_fast(241", "(241, 2410, 24100)", "exits at 240",
         "P_L39", "v^38 -> 0", "v^37 -> 32", "k = 0..40",
         "(k <= 40)", "range(40, -1", "b38", "cs[38] += -38", "cs[39] += v\n    cs[38]"]
_WRITE_BEFORE_AUDIT = True
for t in STALE:
    n = src.count(t)
    assert n == 0, ("stale token", t, n)

# positive sanity: key new tokens present
for t, c in [("NUML40_TPOLY", 13), ("NumL40", 29), ("A41", None), ("H40_cs", 2),
             ("k_lo = 10", 2), ("range(40, 51)", 1), ("33452526613163807108170062053440751665152000000000", 1),
             ("-815915283247897734345611269596115894272000000000", 1),
             ("{2: 93, 3: 247}", 2), ("{2: 33, 3: 37}", 1),
             ("below_fast(247, 3)", 1), ("(248, 2480, 24800)", 1),
             ("DEFS = (1, 40)", 1), ("build_NumL_a(40)", 3)]:
    n = src.count(t)
    if c is not None:
        assert n == c, ("new token", t, n, c)

open(DST_PATH, "w").write(src)
print("written", DST_PATH, len(src), "bytes")
import py_compile
py_compile.compile(DST_PATH, doraise=True)
print("py_compile OK")
