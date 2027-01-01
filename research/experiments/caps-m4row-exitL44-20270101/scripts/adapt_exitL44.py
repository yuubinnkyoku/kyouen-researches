#!/usr/bin/env python3
"""adapt_exitL44.py — machine-generate verify_exitL44_phase.py from
verify_exitL43_phase.py (L(43) -> L(44), a=43 -> a=44).

Protocol (same as adapt_exitL41/42/43.py): ordered replacement list, specific
reps before general reps, every rep with a measured count assert; the three
data blocks (NUML44_TPOLY table, A45_CS line, A45 def) are regenerated from
the independent constructor build_NumL_a(44) (K8303 G6 lineage) and spliced.
NO STRUCTURAL CHANGES at a=44 (the SECOND STABLE YEAR — all fronts and all
equality sets are KEPT from a=43; the event/stable alternation E,S,E,S at
a=41..44 completes the first two cycles — observation law, unproven). This
is the second "no structural change" machine transform after L(41)->L(42):
  (S0a) G4 k_lo nest: UNCHANGED (k_lo=11 stays for v=2, the k_lo=12 dead
        branch stays for the a=46 advance; no nest extension, no selector
        change — the nest is asserted present unchanged by positive
        sanity).
  (S0b) G3 equality lattice: UNCHANGED (d_0 {4..9}, d_1 {4,5,6,7},
        d_2 {4,5,6}, d_3 {4,5}, d_4 {4} all KEPT; the 16 bare equality
        asserts are untouched; only the wording counters of the first
        block advance by one year).
  (S0c) ascending corroboration: UNCHANGED (v=4 flat t=5..8, v=5 flat
        t=5..7, v=6 flat t=5..6, v=7 flat t=5, seeds v=8/v=9; strictly
        increasing from t=9/8/7/6/5 respectively).
Constructor-confirmed facts embedded below (extracted 2027-01-01, this
session, from build_NumL_a(44); NOT trusted from any handoff — the 0130z
predict_L44.py advance run was confirmed point-by-point by the fresh
claim-first precheck_L44.py, ALL PASS, zero REFUTED):
  t^1 coefficient = -44! (sign FLIPS from L(43)'s +43! — the alternating
    rule L(42) -42!, L(43) +43!, L(44) -44!)
  45! = 119622220865480194561963161495657715064383733760000000000
  A45(2) = -11*3^40 - 2^43
  A45(3) = -10*4^40 - 3^43 = -12089586453113686284139387
  A45(4) = 27207469800732510870269976611 > 0
  lead: 44 elements, v^43 coeff 0, v^42 coeff 37 (= a-7), v^0 coeff -1
  e(2) = 103, e(3) = 272, m(2) = 37, m(3) = 41
"""
import re
import importlib.util
from math import factorial

SPEC = importlib.util.spec_from_file_location("pc44", "precheck_L44.py")
PC = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PC)

SRC_PATH = "verify_exitL43_phase.py"
DST_PATH = "verify_exitL44_phase.py"

# ---------------------------------------------------------- data blocks ---
tab44 = PC.build_NumL_a(44)
assert len(tab44) == 46, len(tab44)
assert tab44[0] == [0]
assert tab44[1] == [-factorial(44), 0], tab44[1]         # t^1 = -44!
F45 = factorial(45)
assert F45 == 119622220865480194561963161495657715064383733760000000000
lead = tab44[45]
assert len(lead) == 44 and lead[43] == 0 and lead[42] == 37 and lead[0] == -1
A45v = lambda v: PC.pval(lead, v)
assert A45v(2) == -11 * 3**40 - 2**43
assert A45v(3) == -10 * 4**40 - 3**43 == -12089586453113686284139387
assert A45v(4) == 27207469800732510870269976611
assert A45v(3) < 0 < A45v(4)
# cross-check formatting functions against the L(43) embedded blocks
src43 = open(SRC_PATH).read()
tab43 = PC.build_NumL_a(43)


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


m_old_tab = re.search(r"(NUML43_TPOLY = \[\n.*?\n\])\n", src43, re.S)
assert fmt_table("NUML43_TPOLY", tab43) == m_old_tab.group(1), "table fmt mismatch"
m_old_A = re.search(r"def A44\(v\):\n    return \(\n(.*?)\)\n\ndef pval", src43, re.S)
assert fmt_A(tab43[44], "A44") == "def A44(v):\n    return (\n" + m_old_A.group(1) + ")", "A fmt mismatch"

NEW_TABLE = fmt_table("NUML44_TPOLY", tab44)
NEW_ADEF = fmt_A(lead, "A45")
NEW_ACS = ("# A45_CS: v^0..v^43 (published convention: v^{a-1} coefficient 0 kept\n"
           "# at the tail, 44 elements) — identical to NUML44_TPOLY[45].\n"
           "A45_CS = [" + ", ".join(str(c) for c in lead) + "]   # v^0..v^43 (v^43 coeff 0)")

# ---------------------------------------------------------- docstring -----
NEW_DOC = '''"""verify_exitL44_phase.py — CAPS cross-divisor m=4 row L(44)=(44,1), d=2 side:
the THIRTY-SEVENTH finite-v PHASE-TRANSITION EXIT theorem EXITL44-P. L(44)
exits for v in [2,3] with e(v) = 103, 272 and NEVER EXITS for v >= 4
(below-Phi(5) for every t >= 4). Thirty-seventh instance; the boundary
REPEATS at v=4 for the TWENTY-SIXTH time — the 2-element finite class is
maintained twenty-six times in a row (support 37 instances, a=8..44).
THIRTY-FIRST CONSECUTIVE VSTAR-A HIT (v_A(a) = 4 for all a >= 18, K8310;
the lead side is UNIVERSALLY PROVED by VSTAR-A-LEAD-COMPLETE, ad7f4f1b —
the b-side run here extends the observation to 31).
SECOND STABLE YEAR (ALL fronts and ALL equality sets are KEPT from a=43;
the event/stable alternation E,S,E,S at a=41..44 completes the first two
cycles — observation law, unproven; both stable years still grow the
degenerate region, so stability is a front-event concept only): v=2 KEEPS
the 11-LEVEL front {0..10} (k_lo=11, SECOND year after the FOURTH firing
at a=43; the every-3 line 34, 37, 40, 43; next advance a=46 — the k_lo=12
dead branch stays); v=3 KEEPS the 7-LEVEL front {0..6} (k_lo=7 FOURTH
year; the every-4 line 29, 33, 37, 41, next advance a=45); v=4 KEEPS the
5-POINT deepened seed {0,1,2,3,4} (NINETEENTH deepened instance, FOURTH
year of the FIRST 5-point seed; d_4 equality FOURTH year); v=5 KEEPS
{0,1,2,3} (SECOND v=5 four-point year); v=6 KEEPS {0,1,2} (SECOND v=6
three-point year); v=7 KEEPS {0,1} (FOURTH v=7 two-point instance; the
every-8 line 33, 41, next advance a=49); v=8 KEEPS its seed {0} (EIGHTH
v=8 instance year, seed(8) = 37 = 4*8+5; next advance a=46); v=9 KEEPS
its seed {0} (FOURTH v=9 instance year, seed(9) = 41 = 4*9+5); v=10
KEEPS the EMPTY front (seed(10) = 45 = 4*10+5, SEED-T; sowing due at
a=45); v=11 is on the POSITIVE side, untracked (d_0(4,11) > 0, seed(11)
= 49 = 4*11+5).
OBSERVATIONS AT a=44 (0130z advance computation 76587260: ALL targets
CONFIRMED by the fresh claim-first precheck_L44, zero REFUTED): the d_0
equality set KEEPS the SIX-VALUE {4,5,6,7,8,9} (positivity from v = 10);
d_1 equality KEEPS {4,5,6,7} (positivity from v = 8); d_2 equality KEEPS
{4,5,6} (positivity from v = 7); d_3 equality KEEPS {4,5} (positivity
from v = 6); d_4 equality KEEPS {4} (positivity from v = 5).
Num(4,2) = Num(4,3) = 0 seeds both finite single crossings from
equality at t=4. e(2) = 103 (+3 — the +3/+2 alternation from a=40 holds
FIVE consecutive terms: 40:+3, 41:+2, 42:+3, 43:+2, 44:+3; next +2 =
105 predicted at a=45, observation law unproven). e(3) = 272 (previous
266, +6 — EXACTLY the K8348/K8352 closed form e(3)(a) = 260 +
32*floor((a-43)/5) + r(a mod 5), r = {3: 6, 4: 12, 0: 19, 1: 25, 2: 32};
r(4) = 12 — the FOURTH consecutive out-of-sample hit). Final sequential
ratio e(3)/e(2) = 272/103 = 2.6408 (FALLING from 2.6600). m(2) = 37 —
ALL THREE laws AGREE at a=44 = 4 mod 8 (the old law
a-5-floor((a-22)/8) = 44-5-2 = 37, the K8338 L3-PRIME
a-5-floor((a-21)/8) = 37 and the a-7 straight line = 37, matching the
0112z adjudication advance computation cc747fb8; the laws branch at
a = 5 mod 8 and the next branch a=45 is where the adjudication says the
OLD law wins and L3-PRIME fails). m(3) = 41 = a-3 — SEVENTH year on the
a-3 line (the 2010z K8352 offset-block model [38,55] -> -1).
A45(3) = -12089586453113686284139387 < 0 < A45(4) =
27207469800732510870269976611 (sign flip stays at v=4). Degenerate
region tv <= 42: the ALL-v tracked set (K8323 lesson) GROWS to
FIFTY-TWO points with the 4-POINT GROWTH (21,2),(14,3),(7,6),(6,7)
exactly as the K8334 DEGEN-GROWTH law predicts for the composite
a-2 = 42 = 2*3*7 (growth only on composite a-2; the next prime year is
a=45 with a-2 = 43); the legacy v in {2,3,4} subset grows to
THIRTY-SIX points (+2: (21,2),(14,3)).

THEOREM EXITL44-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L44) = 55 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-44)C(N-1,t-1)
             - 2C(N-44,t) - (t-1)C(N-44,t-1)            (raw, 3 base levels)
    V*D* = C(N-44,t-1)*NumL44 + 55*D*,  D* = t(tv)(tv-1)...(tv-42) > 0
    NumL44 = A45(v) t^45 + ... (degree 45 in t; closed form below)
    A45(v) = 2v^3(v+1)^40 - (v+1)^43 - v^43
           = 37*v**42 + ... (machine-embedded expanded form, G2-checked)
    A45 < 0 for v in [2,3], A45 > 0 for v >= 4.  D^45 NumL44 = 45!*A45(v).

  (a) Lemma U44-up (v >= 4): d_k(v) := D^k NumL44(4,v) > 0 for k =
      5..45 and d_0, d_1, d_2, d_3, d_4 >= 0 with equality ONLY at
      v=4 (d_0 = d_1 = d_2 = d_3 = d_4 = 0 — the 5-point t-deepened
      seed Num(4,4) = Num(5,4) = Num(6,4) = Num(7,4) = Num(8,4) = 0,
      NINETEENTH deepened instance, FOURTH year of the FIRST 5-point
      seed), at v=5 (d_0 = d_1 = d_2 = d_3 = 0 — the SECOND v=5
      four-point year, Num(4,5) = Num(5,5) = Num(6,5) = Num(7,5) =
      0), at v=6 (d_0 = d_1 = d_2 = 0 — the SECOND v=6 three-point
      year, Num(4,6) = Num(5,6) = Num(6,6) = 0), at v=7 (d_0 = d_1 =
      0 — the FOURTH v=7 two-point instance, seed(7) = 33), at v=8
      (d_0 = 0 — the EIGHTH v=8 seed year, seed(8) = 37 = 4*8+5) and
      at v=9 (d_0 = 0 — the FOURTH v=9 seed year, seed(9) = 41 =
      4*9+5); D^45 = 45!*A45(v) > 0. Ascending induction => NumL44
      non-negative and strictly increasing from t=9 (v=4) / t=8
      (v=5) / t=7 (v=6) / t=6 (v=7) / t=5 (v >= 8, including the
      kept v=8 and v=9 seeds) => V >= 55 => below for ALL t >= 4.
      NEVER EXIT.
  (b) Lemma U44-down (v in [2,3]): m(2) = 37 (ALL THREE laws agree at
      a=44 = 4 mod 8; next branch a=45 — the 0112z adjudication
      cc747fb8 says the OLD law wins and L3-PRIME fails there),
      m(3) = 41 = a-3 (SEVENTH year on the a-3 line, 2010z K8352
      offset model). Descending induction above m; single crossings
      below. NumL44 >= 0 <=> [4, e_num(v)]. Zero fronts: v=2 KEEPS
      the 11-level {0..10} (k_lo = 11, SECOND year; next every-3
      advance a=46), v=3 KEEPS the 7-level {0..6} (k_lo = 7, FOURTH
      year — the every-4 advance line 29, 33, 37, 41, next a=45);
      both seed single crossings from equality at t=4.
  (c) Assembly: chain R(t) = C(N-44,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H44(t,v) = (tv-43)t^43 - (t+1)(t+2)^43
      >= 0; base C > 54 D* at t0 => NOT beyond; window scanned.
      below <=> [4,e(v)].
  (d) Lead structure: A45(v) = A_a(v), a=44 in the K8303 general ladder
      lead lemma (v^{a-2} coefficient a-7 = 37); hardcoded table
      cross-checked against build_NumL_a(44).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^45 constant + t^45 lead + t^0 zero; G3 U44-up (v >= 4,
with the d_0(4)/d_0(5)/d_0(6)/d_0(7)/d_0(8)/d_0(9) = 0,
d_1(4)/d_1(5)/d_1(6)/d_1(7) = 0, d_2(4)/d_2(5)/d_2(6) = 0, d_3(4)/d_3(5) = 0
and d_4(4) = 0 equality-seed exceptions — the SECOND STABLE YEAR: every
equality set is KEPT from a=43); G4 U44-down (v in [2,3], v=2 KEEPS the
11-level front k_lo=11 — SECOND year (the k_lo=12 dead branch stays for the
a=46 advance), v=3 KEEPS the 7-level front k_lo=7 — FOURTH year) + chain
H44; G5 assembly + phase-boundary contrast; G6 lead structure (A45 sign
grid, closed values A_a(2), A_a(3), v^{a-1}=0, v^{a-2} = a-7 = 37).

Standard library only. Exact integer arithmetic throughout.
Conventions (K8069/K8086/K8287): t >= 4, w >= 4, N = t(w-1),
below <=> B < Phi(5) <=> V >= 1 (proposition delta_5).
"""'''

# --------------------------------------------- phase 1: splices ----------
src = src43
i = src.index('"""verify_exitL43_phase.py')
j = src.index('"""', i + 10) + 3
assert src[i:j].count('"""') == 2
src = src[:i] + NEW_DOC + src[j:]


def splice_regex(pat_str, new, cnt, label, flags=0):
    global src
    pat = re.compile("(" + pat_str + ")", flags)
    ms = pat.findall(src)
    assert len(ms) == cnt, (label, len(ms), cnt)
    src = pat.sub(new.replace("\\", "\\\\") + "\n", src, count=cnt)


# B1: NUML43_TPOLY table -> NUML44_TPOLY
splice_regex(r"NUML43_TPOLY = \[\n.*?\n\]", NEW_TABLE, 1, "B1 table", re.S)

# B2: A44_CS comment block + line -> A45_CS
splice_regex(r"# A44_CS: v\^0\.\.v\^42.*?# v\^0\.\.v\^42 \(v\^42 coeff 0\)",
             NEW_ACS, 1, "B2 A45_CS", re.S)

# B3: def A44 -> def A45 (expanded constructor output; the pattern ends
# at the def's closing paren newline, so "def pval" is untouched)
splice_regex(r"def A44\(v\):\n    return \(\n.*?\)\n",
             NEW_ADEF, 1, "B3 A45 def", re.S)

# ------------------------------------------------- phase 3: comment blocks --
def splice_block(start_pat, end_pat, new, label):
    global src
    pat = re.compile("(" + start_pat + ".*?" + end_pat + ")\n", re.S)
    ms = pat.findall(src)
    assert len(ms) == 1, (label, len(ms))
    src = pat.sub(new.replace("\\", "\\\\") + "\n", src, count=1)


# C-G3: universal-positivity comment block
NEW_G3COMMENT = """    # universal positivity for v >= 4 (sound dominance bound + grid); the
    # a=44 SECOND STABLE YEAR (0130z advance computation 76587260,
    # fresh claim-first precheck_L44 ALL PASS) for the equality
    # structure — EVERY front and EVERY equality set is KEPT from
    # a=43 (the event/stable alternation E,S,E,S at a=41..44): d_0
    # equality set KEEPS the SIX-VALUE {4,5,6,7,8,9} (v=9 KEEPS its
    # seed {0}, FOURTH v=9 instance year, seed(9) = 41 = 4*9+5,
    # SEED-T; d_0 positivity from v = 10); d_1 equality KEEPS
    # {4,5,6,7} (positivity from v = 8); the v=5 front KEEPS the
    # 4-point seed {0,1,2,3} (d_1(5) = d_2(5) = d_3(5) = 0, Num(4,5) =
    # Num(5,5) = Num(6,5) = Num(7,5) = 0, SECOND v=5 four-point year —
    # d_3 positivity from v = 6); the v=6 front KEEPS the 3-point seed
    # {0,1,2} (d_1(6) = d_2(6) = 0, Num(4,6) = Num(5,6) = Num(6,6) =
    # 0, SECOND v=6 three-point year — d_2 positivity from v = 7); the
    # v=4 front KEEPS the 5-point seed {0,1,2,3,4} (d_1(4) = d_2(4) =
    # d_3(4) = d_4(4) = 0, Num(4,4) = Num(5,4) = Num(6,4) = Num(7,4) =
    # Num(8,4) = 0, NINETEENTH deepened instance, FOURTH year of the
    # FIRST 5-point seed; d_4 equality FOURTH year, positivity from
    # v = 5); v=7 KEEPS {0,1} (d_1(7) = 0, FOURTH v=7 two-point
    # instance); v=8 KEEPS its seed {0} (d_0(8) = 0, EIGHTH v=8
    # instance, seed(8) = 37)"""
splice_block(r"    # universal positivity for v >= 4",
             r"seed\(8\) = 37\)", NEW_G3COMMENT, "G3 comment")

# C-ASC: ascending corroboration comment block
NEW_ASCCOMMENT = """    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 KEEPS the DEEPENED five-point equality Num(4,4) = Num(5,4) =
    # Num(6,4) = Num(7,4) = Num(8,4) = 0 — nineteenth deepened instance,
    # FOURTH year of the FIRST 5-point seed: flat at t=5,6,7,8, strictly
    # increasing from t=9; v=5 KEEPS the four-point seed Num(4,5) =
    # Num(5,5) = Num(6,5) = Num(7,5) = 0, strictly increasing from t=8;
    # v=6 KEEPS the three-point seed Num(4,6) = Num(5,6) = Num(6,6) = 0,
    # strictly increasing from t=7; v=7 KEEPS the two-point seed Num(4,7)
    # = Num(5,7) = 0, strictly increasing from t=6; v=8 (eighth year)
    # and v=9 (fourth year) keep Num(4,v) = 0, strictly increasing from
    # t=5)"""
splice_block(r"    # ascending corroboration:",
             r"increasing from t=5\)", NEW_ASCCOMMENT, "ASC comment")

# C-G4: m(v)-structure comment block
NEW_G4COMMENT = """        # (1) m(v) structure (zero fronts at a=44, the SECOND
        # STABLE YEAR — every front and every equality set is KEPT
        # from a=43, the event/stable alternation E,S,E,S at a=41..44:
        # v=2 KEEPS the 11-LEVEL front {0,..,10} (k_lo=11 SECOND
        # year after the FOURTH firing at a=43 — the every-3 line
        # 34, 37, 40, 43; the k_lo=12 dead branch stays for the a=46
        # advance); v=3 KEEPS the 7-LEVEL front {0,1,2,3,4,5,6}
        # (k_lo=7 FOURTH year — the every-4 line 29, 33, 37, 41,
        # next advance a=45); Num(4,v) = 0 for both seeds the single
        # crossing Num >= 0 on [4, e] from equality at t=4; m(3) =
        # 41 = a-3 is the SEVENTH year on the a-3 line (2010z K8352
        # offset model)"""
splice_block(r"        # \(1\) m\(v\) structure",
             r"offset model\)", NEW_G4COMMENT, "G4 comment")

# ------------------------------------------- phase 4: no structural changes --
# a=44 is a stable year: the G4 k_lo nest (levels 0..11 + k_lo=12 dead
# branch), the G3 positivity-start selectors (d_1 from 8, d_2 from 7,
# d_3 from 6, d_4 from 5) and the ascending-corroboration elifs are all
# UNCHANGED from a=43 — verified by the STALE audit + positive sanity
# below (k_lo = 12 dead branch present, selectors present, elif
# structure present).

# S4a: G3 equality-assert wording block (16 asserts; ONLY the wording
# counters advance — the stable-year KEPT pattern)
G3FIRST_OLD = '''    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 5-point deepened seed {0,1,2,3,4} KEPT, EIGHTEENTH deepened instance, THIRD year)"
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
G3FIRST_NEW = '''    assert pval(D_K_CS[0], 4) == 0, "d0(4) must be 0 (v=4 5-point deepened seed {0,1,2,3,4} KEPT, NINETEENTH deepened instance, FOURTH year)"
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

# ------------------------------------------------------ phase 5: rep list --
def rep(old, new, cnt, label):
    global src
    n = src.count(old)
    assert n == cnt, (label, n, cnt)
    src = src.replace(old, new)


R = [
    # below_fast block (Pascal form const a+11 = 55, N-44)
    ("# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 53 D* >= 0\ndef below_fast(t, v):\n    N = t * (v + 1)\n    return C(N - 43, t - 1) * NumL43(t, v) + 53 * Dstar(t, v) >= 0",
     "# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 54 D* >= 0\ndef below_fast(t, v):\n    N = t * (v + 1)\n    return C(N - 44, t - 1) * NumL44(t, v) + 54 * Dstar(t, v) >= 0", 1, "below_fast"),
    # H43_cs -> H44_cs block
    ("# H43(t, v) = (tv-42)t^42 - (t+1)(t+2)^42 as t-poly at fixed v (ascending)\ndef H43_cs(v):\n    h = [0]*44\n    b42 = [comb(42, j) * 2**(42 - j) for j in range(43)]   # (t+2)^42\n    for j in range(43):\n        h[j + 1] += b42[j]\n        h[j] += b42[j]\n    cs = [0]*44\n    cs[43] += v\n    cs[42] += -42\n    for j in range(44):\n        cs[j] -= h[j]\n    return cs",
     "# H44(t, v) = (tv-43)t^43 - (t+1)(t+2)^43 as t-poly at fixed v (ascending)\ndef H44_cs(v):\n    h = [0]*45\n    b43 = [comb(43, j) * 2**(43 - j) for j in range(44)]   # (t+2)^43\n    for j in range(44):\n        h[j + 1] += b43[j]\n        h[j] += b43[j]\n    cs = [0]*45\n    cs[44] += v\n    cs[43] += -43\n    for j in range(45):\n        cs[j] -= h[j]\n    return cs", 1, "H44_cs"),
    ("DEFS = (1, 43)", "DEFS = (1, 44)", 1, "DEFS"),
    ("    return (54 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)\n            - 2 * C(N - 1, t) - (t - 43) * C(N - 1, t - 1)\n            - 2 * C(N - 43, t) - (t - 1) * C(N - 43, t - 1))",
     "    return (55 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)\n            - 2 * C(N - 1, t) - (t - 44) * C(N - 1, t - 1)\n            - 2 * C(N - 44, t) - (t - 1) * C(N - 44, t - 1))", 1, "V_raw"),
    ('"""Raw 3-base-level closed form of V(L43)."""',
     '"""Raw 3-base-level closed form of V(L44)."""', 1, "V_raw doc"),
    ("# ------------------------------------------------ L(43) machinery ----------",
     "# ------------------------------------------------ L(44) machinery ----------", 1, "machinery hdr"),
    ("    for i in range(42):", "    for i in range(43):", 1, "Dstar range"),
    ('"""D^k NumL43 at t via binomial sum (k <= 44)."""',
     '"""D^k NumL44 at t via binomial sum (k <= 45)."""', 1, "dNum doc"),
    ("    for k in range(44, -1, -1):", "    for k in range(45, -1, -1):", 1, "NumL44 def range"),
    ("# D_K_CS[k] = d_k(v) = D^k NumL43(4, v) as v-polynomial, k = 0..44.",
     "# D_K_CS[k] = d_k(v) = D^k NumL44(4, v) as v-polynomial, k = 0..45.", 1, "dk comment"),
    ("E_TABLE = {2: 100, 3: 266}", "E_TABLE = {2: 103, 3: 272}", 1, "E_TABLE"),
    ("M_TABLE = {2: 36, 3: 40}", "M_TABLE = {2: 37, 3: 41}", 1, "M_TABLE"),
    ("for k in range(0, 45):", "for k in range(0, 46):", 1, "range0_46"),
    ("for v in range(2, 45):", "for v in range(2, 46):", 1, "range2_46"),
    ("for v in range(4, 45):", "for v in range(4, 46):", 1, "range4_46"),
    ("for k in range(1, 45):", "for k in range(1, 46):", 2, "range1_46 bound+grid"),
    ("    for k in range(0, 44):", "    for k in range(0, 45):", 1, "step identity"),
    ("for k in range(45):", "for k in range(46):", 1, "range46 loop"),
    ("for k in range(45)]", "for k in range(46)]", 1, "range46 cs_t"),
    ("    for t in range(43, 54):", "    for t in range(44, 55):", 1, "pascal grid"),
    ("range(m + 1, 45):", "range(m + 1, 46):", 2, "range_m_46"),
    ("    built = build_NumL_a(43)", "    built = build_NumL_a(44)", 1, "built a44"),
    ("    # hardcoded table == independent constructor (build_NumL_a(43), K8303 G6)",
     "    # hardcoded table == independent constructor (build_NumL_a(44), K8303 G6)", 1, "G2 hdr comment"),
    ("            n = N - 43", "            n = N - 44", 1, "G2 n"),
    ("            assert n - t + 1 == t * v - 42, (t, w)", "            assert n - t + 1 == t * v - 43, (t, w)", 1, "G2 n-t+1"),
    ("* NumL43(t, v) + 54 * Ds", "* NumL44(t, v) + 55 * Ds", 1, "G2 rhs const"),
    ("assert pval(NUML43_TPOLY[44], v) == A44(v), v", "assert pval(NUML44_TPOLY[45], v) == A45(v), v", 1, "G2 lead pval"),
    ("assert A44(v) == 2*v**3*(v+1)**39 - (v+1)**42 - v**42, v",
     "assert A45(v) == 2*v**3*(v+1)**40 - (v+1)**43 - v**43, v", 1, "G2 lead closed"),
    ("assert dNum(4, v, 44) == 2658271574788448768043625811014615890319638528000000000 * A44(v), v",
     "assert dNum(4, v, 45) == 119622220865480194561963161495657715064383733760000000000 * A45(v), v", 1, "G2 D45 const"),
    ("assert dNum(9, v, 44) == dNum(4, v, 44), v", "assert dNum(9, v, 45) == dNum(4, v, 45), v", 1, "G2 D45 t9"),
    ("    # t^44 lead: A44(v) and its structural form", "    # t^45 lead: A45(v) and its structural form", 1, "G2 lead comment"),
    ("    # D^44 constant", "    # D^45 constant", 1, "G2 D45 comment"),
    ("    # D^44 > 0 for v >= 4", "    # D^45 > 0 for v >= 4", 1, "G3 D45 comment"),
    ("nbA = positive_forall_ge(A44_CS, 4)", "nbA = positive_forall_ge(A45_CS, 4)", 1, "nbA"),
    ('BOUNDS["up_A44_nb"] = nbA', 'BOUNDS["up_A45_nb"] = nbA', 1, "up_A45_nb"),
    ("            assert V_raw(t, w) >= 54, (v, t)", "            assert V_raw(t, w) >= 55, (v, t)", 1, "G3 V>=55"),
    ("assert A44(v) < 0, v", "assert A45(v) < 0, v", 2, "A<0"),
    ("assert A44(v) > 0, v", "assert A45(v) > 0, v", 2, "A>0"),
    ("        hcs = H43_cs(v)", "        hcs = H44_cs(v)", 1, "H44_cs call"),
    ("        # (5) chain: H43 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 53 D* at t0",
     "        # (5) chain: H44 >= 0 for t >= nb_H; t0 = max(e+1, nb_H); C > 54 D* at t0", 1, "G4 chain comment"),
    ("        n0 = t0 * (v + 1) - 43", "        n0 = t0 * (v + 1) - 44", 1, "n0"),
    ("        assert C(n0, t0 - 1) > 53 * Dstar(t0, v), (v, t0)",
     "        assert C(n0, t0 - 1) > 54 * Dstar(t0, v), (v, t0)", 1, "C>54D*"),
    ("            n = t * (v + 1) - 43", "            n = t * (v + 1) - 44", 1, "ratio n"),
    ("            assert C(n, t) * t == C(n, t - 1) * (t * v - 42), (v, t)",
     "            assert C(n, t) * t == C(n, t - 1) * (t * v - 43), (v, t)", 1, "ratio id1"),
    ("            assert Dstar(t + 1, v) * t**42 <= Dstar(t, v) * (t + 1) * (t + 2)**42, (v, t)",
     "            assert Dstar(t + 1, v) * t**43 <= Dstar(t, v) * (t + 1) * (t + 2)**43, (v, t)", 1, "ratio id2"),
    ("            assert (t * v - 42) * t**42 >= (t + 1) * (t + 2)**42, (v, t)",
     "            assert (t * v - 43) * t**43 >= (t + 1) * (t + 2)**43, (v, t)", 1, "ratio id3"),
    ("        assert E_TABLE[v] == {2: 100, 3: 266}[v]", "        assert E_TABLE[v] == {2: 103, 3: 272}[v]", 1, "G5 E assert"),
    ("    # phase-boundary contrast: v=3 exits at 266; v=4 never exits",
     "    # phase-boundary contrast: v=3 exits at 272; v=4 never exits", 1, "G5 contrast comment"),
    ("    assert below_fast(266, 3) and not below_fast(267, 3)",
     "    assert below_fast(272, 3) and not below_fast(273, 3)", 1, "G5 contrast"),
    ("    for t in (267, 2670, 26700):", "    for t in (273, 2730, 27300):", 1, "G5 far grid"),
    ("    # A44 = A_a with a=43: structural form already asserted in G2; here the\n    # v*(43) = 4 observation grid and the universal small-v closed values.",
     "    # A45 = A_a with a=44: structural form already asserted in G2; here the\n    # v*(44) = 4 observation grid and the universal small-v closed values.", 1, "G6 comment"),
    ("    assert A44(2) == -11 * 3**39 - 2**42, A44(2)", "    assert A45(2) == -11 * 3**40 - 2**43, A45(2)", 1, "G6 A2"),
    ("    assert A44(3) == -10 * 4**39 - 3**42, A44(3)", "    assert A45(3) == -10 * 4**40 - 3**43, A45(3)", 1, "G6 A3"),
    ("    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=43: v^42 -> 0, v^41 -> 36)",
     "    # v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=44: v^43 -> 0, v^42 -> 37)", 1, "G6 lead comment"),
    ("    assert A44_CS[42] == 0 and A44_CS[41] == 36, A44_CS",
     "    assert A45_CS[43] == 0 and A45_CS[42] == 37, A45_CS", 1, "G6 A_CS idx"),
    ("(Same constructor as K8303 G6 / K8305-K8371 G2; independence check for a=43.)",
     "(Same constructor as K8303 G6 / K8305-K8372 G2; independence check for a=44.)", 1, "builder doc"),
    ("G2_lemma_P_L43", "G2_lemma_P_L44", 1, "gate G2 name"),
    ("G3_lemma_U43up_never_exit", "G3_lemma_U44up_never_exit", 1, "gate G3 name"),
    ("G4_lemma_U43down_finite_classes", "G4_lemma_U44down_finite_classes", 1, "gate G4 name"),
    # general name reps (LAST; remaining occurrences measured after all
    # specific reps: NUML43_TPOLY 10 = raw 13 minus B1 table def 1, B2
    # comment 1 and the G2-lead specific 1; NumL43 24 = rest 28 minus
    # dNum-doc 1, dk-comment 1, below_fast 1 and the G2-rhs 1.
    # A44/A44_CS/H43 fully consumed above — verified by STALE audit)
    ("NUML43_TPOLY", "NUML44_TPOLY", 10, "gen NUML44_TPOLY"),
    ("NumL43", "NumL44", 24, "gen NumL44"),
]
rep(G3FIRST_OLD, G3FIRST_NEW, 1, "S4a G3 first block wording")
for old, new, cnt, label in R:
    rep(old, new, cnt, label)

# ------------------------------------------------------ phase 6: audit ----
STALE = ["NumL43", "NUML43", "A44", "H43", "L43", "U43", "EXITL43",
         "range(43, 54)", " 53 *", "+ 53", "53 D*", "{2: 100", "{2: 36",
         "(t - 43)", "N - 43", "(v + 1) - 43", "t * v - 42", "t**42",
         "(t + 2)**42", "3**39", "4**39", "2**42",
         "2658271574788448768043625811014615890319638528000000000 *",
         "K8305-K8371", "below_fast(266", "below_fast(267",
         "(267, 2670, 26700)", "exits at 266", "P_L43", "v^42 -> 0",
         "v^41 -> 36", "k = 0..44", "(k <= 44)", "range(44, -1", "b42",
         "cs[42] += -42", "cs[43] += v\n    cs[42]",
         "for i in range(42)", "CHECKS[0] += 14",
         "EIGHTEENTH", "THIRD v=9", "SEVENTH v=8", "THIRD v=7",
         "SIXTH year on the a-3", "TRIPLE FRONT-EVENT", "FOURTH firing)",
         "SEVENTEENTH", "range(1, 45)", "range(2, 45)",
         "for k in range(45)"]
for t in STALE:
    n = src.count(t)
    assert n == 0, ("stale token", t, n)

# positive sanity: key new tokens present
for t, c in [("NUML44_TPOLY", 13), ("A45", None), ("H44_cs", 2),
             ("k_lo = 12", 1), ("k_lo = 11", 2), ("k_lo = 10", 1),
             ("k_lo = 8", 1), ("k_lo = 7", 2),
             ("assert v == 2, (v, 11)", 1), ("assert v == 2, (v, 10)", 1),
             ("assert v == 3, (v, 6)", 1),
             ("range(44, 55)", 1),
             ("119622220865480194561963161495657715064383733760000000000", 1),
             ("{2: 103, 3: 272}", 2), ("{2: 37, 3: 41}", 1),
             ("below_fast(272, 3)", 1), ("(273, 2730, 27300)", 1),
             ("DEFS = (1, 44)", 1), ("build_NumL_a(44)", 3),
             ("pval(D_K_CS[2], 6) == 0", None), ("pval(D_K_CS[3], 5) == 0", None),
             ("pval(D_K_CS[4], 4) == 0", 2),
             ("lo = 8", 2), ("lo = 7", 3), ("lo = 9", 2),
             ("CHECKS[0] += 16", 1),
             ("SECOND STABLE YEAR", None), ("NINETEENTH", None),
             ("EIGHTH v=8", 3), ("FOURTH v=9", 4), ("FOURTH v=7", 5),
             ("SEVENTH year on the a-3", 2),
             ("(21,2),(14,3),(7,6),(6,7)", None),
             ("VSTAR-A-LEAD-COMPLETE", 1),
             ("positive_forall_ge(D_K_CS[k], 8 if k == 1 else (7 if k == 2 else (6 if k == 3 else (5 if k == 4 else 4))))", 1),
             ("for v in range(8 if k == 1 else (7 if k == 2 else (6 if k == 3 else (5 if k == 4 else 4))), 2001)", 1),
             ("range(0, 46)", 1), ("range(1, 46)", 2),
             ("range(2, 46)", 1), ("range(4, 46)", 1),
             ("range(m + 1, 46)", 2)]:
    n = src.count(t)
    print("SANITY %-70s %s" % (t[:70], n))
    if c is not None:
        assert n == c, ("new token", t, n, c)

open(DST_PATH, "w").write(src)
print("written", DST_PATH, len(src), "bytes")
import py_compile
py_compile.compile(DST_PATH, doraise=True)
print("py_compile OK")
