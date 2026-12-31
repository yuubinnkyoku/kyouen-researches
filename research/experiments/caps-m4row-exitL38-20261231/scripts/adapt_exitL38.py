"""adapt_exitL38.py — machine transformation of verify_exitL37_phase.py into
verify_exitL38_phase.py (L(37) kit lineage). Every replacement is count-
asserted; the NUML38_TPOLY table, A39_CS line and A39 function are embedded
from the constructor build_NumL_a(38) output (zero hand transcription).

Lesson orderings applied:
  - the G2 D^38 constant (38!) is replaced BEFORE the new table is embedded
    (the new table's t^1 coefficient is -38!, which contains the same
    digits — lesson 3 of the 1915z session);
  - range(0, 39) -> range(0, 40) is done BEFORE range(0, 38) -> range(0, 39)
    (lesson 2: order-dependent overlapping replacements).
"""
import sys
from math import comb

SRC = "/home/user/work/exitL38/src/verify_exitL37_phase.py"
DST = "/home/user/work/exitL38/verify_exitL38_phase.py"


def vadd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]


def vmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


def vscale(a, c):
    return [c * x for x in a]


def build_NumL_a(a):
    def lin(c1, c0, j):
        return [[-j], [c1, c0]]

    def NL(j):
        return lin(1, 1, j)

    def TV(i):
        return lin(0, 1, i)

    T1 = [[0], [1]]
    Tm1 = [[-1], [1]]
    Tma = [[-a], [1]]

    def prod(factors):
        r = [[1]]
        for f in factors:
            new = [[0]] * (len(r) + len(f) - 1)
            for i in range(len(new)):
                new[i] = [0]
            for i, x in enumerate(r):
                for jj, y in enumerate(f):
                    new[i + jj] = vadd(new[i + jj], vmul(x, y))
            r = new
        return r

    t1 = prod([NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 4)])
    t2 = prod([Tm1, T1] + [NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 3)])
    t3 = prod([TV(0)] + [NL(j) for j in range(1, a)])
    t4 = prod([Tma, T1] + [NL(j) for j in range(1, a)])
    t5 = prod([TV(a - 1)] + [TV(i) for i in range(0, a - 1)])
    t6 = prod([Tm1, T1] + [TV(i) for i in range(0, a - 1)])

    def tadd(p, q):
        n = max(len(p), len(q))
        r = []
        for i in range(n):
            r.append(vadd(p[i] if i < len(p) else [0], q[i] if i < len(q) else [0]))
        return r

    def tscale(p, c):
        return [vscale(x, c) for x in p]

    num = tadd(tadd(tscale(t1, 4), tscale(t2, 2)),
               tadd(tadd(tscale(t3, -2), tscale(t4, -1)),
                    tadd(tscale(t5, -2), tscale(t6, -1))))
    while len(num) > 1 and all(x == 0 for x in num[-1]):
        num.pop()
    return num


TP = build_NumL_a(38)
assert len(TP) == 40, len(TP)

# ---- machine-generated blocks -------------------------------------------
table_lines = ["NUML38_TPOLY = ["]
for k, row in enumerate(TP):
    table_lines.append("    %s,  # t^%d" % (repr(row), k))
table_lines.append("]")
TABLE_BLOCK = "\n".join(table_lines)

A39_CS = TP[39]
CS_COMMENT = ("# A39_CS: v^0..v^37 (published convention: v^{a-1} coefficient 0 kept\n"
              "# at the tail, 38 elements) — identical to NUML38_TPOLY[39].")
CS_LINE = "A39_CS = %s   # v^0..v^37 (v^37 coeff 0)" % (repr(A39_CS),)

# expanded A39 function (v^37 coefficient is 0 -> terms v^36 down to v^0)
terms = [(p, A39_CS[p]) for p in range(36, -1, -1) if A39_CS[p] != 0]
fn = ["def A39(v):", "    return ("]
chunk = []
for idx, (power, c) in enumerate(terms):
    chunk.append("(%d)*v**%d" % (c, power))
    if len(chunk) == 6:
        fn.append("            " + " + ".join(chunk) + " +")
        chunk = []
if chunk:
    fn.append("            " + " + ".join(chunk) + ")")
A39_FN = "\n".join(fn)

F39 = 1
for i in range(1, 40):
    F39 *= i

NEW_DOCSTRING = '''"""verify_exitL38_phase.py — CAPS cross-divisor m=4 row L(38)=(38,1), d=2 side:
the THIRTY-FIRST finite-v PHASE-TRANSITION EXIT theorem EXITL38-P. L(38)
exits for v in [2,3] with e(v) = 88, 234 and NEVER EXITS for v >= 4
(below-Phi(5) for every t >= 4). Thirty-first instance; the boundary
REPEATS at v=4 for the TWENTIETH time — the 2-element finite class is
maintained twenty times in a row (support 31 instances, a=8..38).
TWENTY-FIFTH CONSECUTIVE VSTAR-A HIT (v_A(a) = 4 for all a >= 18, K8310).
STABLE YEAR (NO front events — the first fully stable year since a=35):
every front is KEPT: v=2 KEEPS the 9-level seed {0..8} (the k_lo=9
branch fires for the SECOND time; the next every-3 advance is a=40),
v=3 KEEPS the 6-level seed {0..5} (k_lo=6 second firing; next every-4
advance a=41), v=4 KEEPS the 4-point seed {0,1,2,3} (third year; next
every-5 advance a=41), v=5 KEEPS the 3-point seed {0,1,2} (second
year), v=6 KEEPS {0,1} (third year), v=7 KEEPS {0} (sixth year), v=8
KEEPS its seed {0} (SECOND v=8 instance year; next advance a=46), and
v=9 STAYS EMPTY (seeding at a=41 = 4*9+5, SEED-T). OBSERVATIONS AT a=38
(2005z claim: all constructor predictions CONFIRMED by precheck_L38
EXCEPT the 1915z handoff m(3) prediction — see below): the d_0 equality
set KEEPS the FIVE-VALUE {4,5,6,7,8} (second year) and d_0 positivity
stays from v = 9; d_1 equality KEEPS {4,5,6} (positivity from v = 7);
d_2 equality KEEPS {4,5} (positivity from v = 6); d_3 equality stays
{4} (positivity from v = 5). Num(4,2) = Num(4,3) = 0 seeds both finite
single crossings from equality at t=4. e(2) = 88 (+2 — GLITCH YEAR, the
K8325 L5 even-chain 28..38 ENDPOINT; the sequence ..., 78, 81, 83, 86,
88 for a=33..38). e(3) = 234 (previous 227, +7 — the K8348 L6-PAIR
transition-band ALTERNATION, the even +7; note 38 = 3 mod 5, so the
periodic-5 regime (+6) DISAGREES inside the transition band a=38..42
and resolves only from a=43). Final sequential ratio e(3)/e(2) =
234/88 = 2.6591 (RE-RISING from 2.6395). m(2) = 31 — BOTH L3 stall
laws AGREE at a=38 (the old law a-5-floor((a-22)/8) = 38-5-2 = 31 and
the K8338 L3-PRIME a-5-floor((a-21)/8) = 31; the laws branch only at
a = 5 mod 8 and 38 = 6 mod 8) — a stall year. **m(3) = 35 — THE 1915z
HANDOFF PREDICTION m(3) = 36 = a-2 IS REFUTED BY THE CONSTRUCTOR: the
a-2 rule STALLS at a=38 after EIGHTEEN consecutive instances (m(3)
stays 35, one below a-2 = 36) — the FIRST STALL of the m(3) a-2 rule
in the series, discovered by the precheck before adaptation.**
A39(3) = -2951929335699419255923 < 0 < A39(4) = 1727340361472543635942091
(sign flip stays at v=4). Degenerate region tv <= 36: the ALL-v tracked
set (K8323 lesson) GROWS by FIVE points (4,9),(6,6),(9,4),(12,3),(18,2)
— a-2 = 36 = 2^2*3^2 (the growth pattern by a-2: 28 -> 3, 29 -> 0,
30 -> 4, 31 -> 0, 32 -> 3, 33 -> 1, 34 -> 1, 35 -> 2, 36 -> 5 — the
a-2 factorization law continues) => FORTY-ONE tracked points (36 at
a=37); the legacy v in {2,3,4} subset grows to THIRTY points.

THEOREM EXITL38-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L38) = 49 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-38)C(N-1,t-1)
             - 2C(N-38,t) - (t-1)C(N-38,t-1)            (raw, 3 base levels)
    V*D* = C(N-38,t-1)*NumL38 + 49*D*,  D* = t(tv)(tv-1)...(tv-36) > 0
    NumL38 = A39(v) t^39 + ... (degree 39 in t; closed form below)
    A39(v) = 2v^3(v+1)^34 - (v+1)^37 - v^37
           = 31*v**36 + ... (machine-embedded expanded form, G2-checked)
    A39 < 0 for v in [2,3], A39 > 0 for v >= 4.  D^39 NumL38 = 39!*A39(v).

  (a) Lemma U38-up (v >= 4): d_k(v) := D^k NumL38(4,v) > 0 for k = 4..39
      and d_0, d_1, d_2, d_3 >= 0 with equality ONLY at v=4 (d_0 = d_1 =
      d_2 = d_3 = 0 — the 4-point t-deepened seed Num(4,4) = Num(5,4) =
      Num(6,4) = Num(7,4) = 0, THIRTEENTH deepened instance), at v=5 (d_0
      = d_1 = d_2 = 0, fourteenth d_0 seed + SECOND v=5 three-point seed
      year, Num(4,5) = Num(5,5) = Num(6,5) = 0), at v=6 (d_0 = d_1 = 0 —
      the THIRD v=6 two-point seed year, seed(6) = 29), at v=7 (d_0 = 0,
      SIXTH v=7 seed instance, seed(7) = 33) and at v=8 (d_0 = 0 — the
      SECOND v=8 seed year, seed(8) = 37 = 4*8+5); D^39 = 39!*A39(v) >
      0. Ascending induction => NumL38 non-negative and strictly
      increasing from t=8 (v=4) / t=7 (v=5) / t=6 (v=6) / t=5 (v >= 7,
      including the kept v=7 and v=8 seeds) => V >= 49 => below for ALL
      t >= 4. NEVER EXIT.
  (b) Lemma U38-down (v in [2,3]): m(2) = 31 (BOTH L3 stall laws agree
      at a=38 — a stall year), m(3) = 35 (the a-2 rule's FIRST STALL:
      the 1915z handoff predicted 36 = a-2 and the constructor REFUTED
      it; m(3) stays at the a=37 value). Descending induction above m;
      single crossings below. NumL38 >= 0 <=> [4, e_num(v)]. Zero
      fronts: v=2 KEEPS the 9-level {0..8} (k_lo = 9, second firing),
      v=3 KEEPS the 6-level {0..5} (k_lo = 6, second firing); both seed
      single crossings from equality at t=4.
  (c) Assembly: chain R(t) = C(N-38,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H38(t,v) = (tv-37)t^37 - (t+1)(t+2)^37
      >= 0; base C > 48 D* at t0 => NOT beyond; window scanned.
      below <=> [4,e(v)].
  (d) Lead structure: A39(v) = A_a(v), a=38 in the K8303 general ladder
      lead lemma (v^{a-2} coefficient a-7 = 31); hardcoded table
      cross-checked against build_NumL_a(38).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^39 constant + t^39 lead + t^0 zero; G3 U38-up (v >= 4,
with the d_0(4)/d_0(5)/d_0(6)/d_0(7)/d_0(8) = 0, d_1(4)/d_1(5)/d_1(6) = 0,
d_2(4)/d_2(5) = 0 and d_3(4) = 0 equality-seed exceptions — the stable-year
KEPT structure: FIVE-VALUE d_0 equality set second year, v=5 three-point
seed second year); G4 U38-down (v in [2,3], v=2 KEEPS the 9-level front
k_lo=9 — the branch fires for the SECOND time in the series, v=3 KEEPS the
6-level front k_lo=6 — second firing) + chain H38; G5 assembly +
phase-boundary contrast; G6 lead structure (A39 sign grid, closed values
A_a(2), A_a(3), v^{a-1}=0, v^{a-2} = a-7 = 31).

Standard library only. Exact integer arithmetic throughout.
Conventions (K8069/K8086/K8287): t >= 4, w >= 4, N = t(w-1),
below <=> B < Phi(5) <=> V >= 1 (proposition delta_5).
"""'''


def rep(src, old, new, count):
    n = src.count(old)
    assert n == count, ("count mismatch", old[:70], n, count)
    return src.replace(old, new)


def main():
    src = open(SRC).read()

    # 1. docstring replacement (between the first two triple-quotes)
    i0 = src.index('"""')
    i1 = src.index('"""', i0 + 3) + 3
    src = NEW_DOCSTRING + src[i1:]

    # 2. G2 D^38 constant line — BEFORE table embedding (lesson 3: the new
    #    table's t^1 coefficient is -38!, same digits)
    src = rep(src,
              "assert dNum(4, v, 38) == 523022617466601111760007224100074291200000000 * A38(v), v",
              "assert dNum(4, v, 39) == %d * A39(v), v" % F39, 1)
    src = rep(src, "assert dNum(9, v, 38) == dNum(4, v, 38), v",
              "assert dNum(9, v, 39) == dNum(4, v, 39), v", 1)

    # 3. table block + A38_CS comment/line (slice-based)
    t0 = src.index("NUML37_TPOLY = [")
    t1 = src.index("# A38_CS:")
    src = src[:t0] + TABLE_BLOCK + "\n" + CS_COMMENT + "\n" + src[t1:]
    c0 = src.index("A38_CS = ")
    c1 = src.index("\n", c0)
    src = src[:c0] + CS_LINE + src[c1:]

    # 4. A38 function block (slice from 'def A38(v):' to 'def pval')
    f0 = src.index("def A38(v):")
    f1 = src.index("def pval")
    src = src[:f0] + A39_FN + "\n\n" + src[f1:]

    # 5. V_raw block
    src = rep(src,
              '''def V_raw(t, w):
    """Raw 3-base-level closed form of V(L37)."""
    N = t * (w - 1)
    return (48 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 37) * C(N - 1, t - 1)
            - 2 * C(N - 37, t) - (t - 1) * C(N - 37, t - 1))''',
              '''def V_raw(t, w):
    """Raw 3-base-level closed form of V(L38)."""
    N = t * (w - 1)
    return (49 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 38) * C(N - 1, t - 1)
            - 2 * C(N - 38, t) - (t - 1) * C(N - 38, t - 1))''', 1)

    # 6. H37_cs block (with its comment line)
    src = rep(src,
              '''# H37(t, v) = (tv-36)t^36 - (t+1)(t+2)^36 as t-poly at fixed v (ascending)
def H37_cs(v):
    h = [0]*38
    b36 = [comb(36, j) * 2**(36 - j) for j in range(37)]   # (t+2)^36
    for j in range(37):
        h[j + 1] += b36[j]
        h[j] += b36[j]
    cs = [0]*38
    cs[37] += v
    cs[36] += -36
    for j in range(38):
        cs[j] -= h[j]
    return cs''',
              '''# H38(t, v) = (tv-37)t^37 - (t+1)(t+2)^37 as t-poly at fixed v (ascending)
def H38_cs(v):
    h = [0]*39
    b37 = [comb(37, j) * 2**(37 - j) for j in range(38)]   # (t+2)^37
    for j in range(38):
        h[j + 1] += b37[j]
        h[j] += b37[j]
    cs = [0]*39
    cs[38] += v
    cs[37] += -37
    for j in range(39):
        cs[j] -= h[j]
    return cs''', 1)

    # 7. global renames
    src = rep(src, "NUML37_TPOLY", "NUML38_TPOLY", src.count("NUML37_TPOLY"))
    src = rep(src, "NumL37", "NumL38", src.count("NumL37"))
    src = rep(src, "A38_CS", "A39_CS", src.count("A38_CS"))
    src = rep(src, "A38", "A39", src.count("A38"))
    src = rep(src, "H37", "H38", src.count("H37"))

    # 8. DEFS and structural constants
    src = rep(src, "DEFS = (1, 37)", "DEFS = (1, 38)", 1)
    src = rep(src, "range(38, -1, -1)", "range(39, -1, -1)", 1)
    src = rep(src, "for i in range(36):", "for i in range(37):", 1)
    src = rep(src, "(k <= 38)", "(k <= 39)", 1)
    src = rep(src, "k = 0..36.", "k = 0..37.", 1)

    # 9. range updates — ORDER: range(0, 39)->40 BEFORE range(0, 38)->39
    src = rep(src, "for k in range(39)", "for k in range(40)", 2)
    src = rep(src, "range(0, 39)", "range(0, 40)", 1)
    src = rep(src, "range(1, 39)", "range(1, 40)", 2)
    src = rep(src, "range(m + 1, 39)", "range(m + 1, 40)", 2)
    src = rep(src, "range(0, 38)", "range(0, 39)", 1)
    src = rep(src, "range(37, 50)", "range(38, 50)", 1)

    # 10. G2 details
    src = rep(src, "built = build_NumL_a(37)", "built = build_NumL_a(38)", 1)
    src = rep(src, "# hardcoded table == independent constructor (build_NumL_a(37), K8303 G6)",
              "# hardcoded table == independent constructor (build_NumL_a(38), K8303 G6)", 1)
    src = rep(src, "n = N - 37", "n = N - 38", 1)
    src = rep(src, "n - t + 1 == t * v - 36", "n - t + 1 == t * v - 37", 1)
    src = rep(src, "+ 48 * Ds", "+ 49 * Ds", 1)
    src = rep(src, "# t^38 lead: A39(v) and its structural form",
              "# t^39 lead: A39(v) and its structural form", 1)
    src = rep(src, "pval(NUML38_TPOLY[38], v) == A39(v)", "pval(NUML38_TPOLY[39], v) == A39(v)", 1)
    src = rep(src, "A39(v) == 2*v**3*(v+1)**33 - (v+1)**36 - v**36",
              "A39(v) == 2*v**3*(v+1)**34 - (v+1)**37 - v**37", 1)
    src = rep(src, "# D^38 constant", "# D^39 constant", 1)

    # 11. below_fast / chain constants
    src = rep(src, "C(N - 37, t - 1)", "C(N - 38, t - 1)", 1)
    src = rep(src, "47 * Dstar", "48 * Dstar", 2)
    src = rep(src, "C*Num + 47 D*", "C*Num + 48 D*", 1)
    src = rep(src, "t * v - 36", "t * v - 37", 2)
    src = rep(src, "n0 = t0 * (v + 1) - 37", "n0 = t0 * (v + 1) - 38", 1)
    src = rep(src, "n = t * (v + 1) - 37", "n = t * (v + 1) - 38", 1)
    src = rep(src, "t**36 <= Dstar(t, v) * (t + 1) * (t + 2)**36",
              "t**37 <= Dstar(t, v) * (t + 1) * (t + 2)**37", 1)
    src = rep(src, "(t * v - 37) * t**36 >= (t + 1) * (t + 2)**36",
              "(t * v - 37) * t**37 >= (t + 1) * (t + 2)**37", 1)

    # 12. E_TABLE (M_TABLE values are UNCHANGED: m(2)=31, m(3)=35 — the
    #     a-2 rule stall keeps m(3) at the a=37 value)
    src = rep(src, "{2: 86, 3: 227}", "{2: 88, 3: 234}", 2)

    # 13. G3 V-level constant and comments
    src = rep(src, ">= 48", ">= 49", src.count(">= 48"))
    src = rep(src,
              '''    # universal positivity for v >= 4 (sound dominance bound + grid); the
    # a=37 QUADRUPLE-ADVANCE YEAR for the equality structure (1915z claim,
    # constructor precheck P3/P4 ALL PASS): d_0 equality set EXTENDS to
    # the FIVE-VALUE {4,5,6,7,8} (v=8 NEWLY SEEDED, seed(8) = 37 = 4*8+5,
    # FIRST v=8 instance; d_0 positivity moves to v = 9); the v=5 front
    # ADVANCES to the 3-point seed {0,1,2} (d_1(5) = d_2(5) = 0, Num(4,5)
    # = Num(5,5) = Num(6,5) = 0, FIRST v=5 three-point seed year — d_2
    # positivity moves to v = 6); the v=4 front KEEPS the 4-point seed
    # {0,1,2,3} (d_1(4) = d_2(4) = d_3(4) = 0, Num(4,4) = Num(5,4) =
    # Num(6,4) = Num(7,4) = 0, TWELFTH deepened instance); v=6 KEEPS
    # {0,1} (d_1(6) = 0, SECOND v=6 two-point seed year); v=7 KEEPS its
    # seed {0} (d_0(7) = 0, FIFTH v=7 instance, seed(7) = 33)''',
              '''    # universal positivity for v >= 4 (sound dominance bound + grid); the
    # a=38 STABLE YEAR for the equality structure (2005z claim, constructor
    # precheck P3/P4 ALL PASS): d_0 equality set KEEPS the FIVE-VALUE
    # {4,5,6,7,8} (second year; v=8 KEEPS its seed, seed(8) = 37 = 4*8+5,
    # SECOND v=8 instance year; d_0 positivity stays from v = 9); the v=5
    # front KEEPS the 3-point seed {0,1,2} (d_1(5) = d_2(5) = 0, Num(4,5)
    # = Num(5,5) = Num(6,5) = 0, SECOND v=5 three-point seed year — d_2
    # positivity stays from v = 6); the v=4 front KEEPS the 4-point seed
    # {0,1,2,3} (d_1(4) = d_2(4) = d_3(4) = 0, Num(4,4) = Num(5,4) =
    # Num(6,4) = Num(7,4) = 0, THIRTEENTH deepened instance); v=6 KEEPS
    # {0,1} (d_1(6) = 0, THIRD v=6 two-point seed year); v=7 KEEPS its
    # seed {0} (d_0(7) = 0, SIXTH v=7 instance, seed(7) = 33)''', 1)
    src = rep(src, '"d0(5) must be 0 (v=5 front {0,1,2}, FIRST v=5 three-point seed year)"',
              '"d0(5) must be 0 (v=5 front {0,1,2}, SECOND v=5 three-point seed year)"', 1)
    src = rep(src, '"d0(6) must be 0 (v=6 front {0,1}, SECOND v=6 two-point seed year)"',
              '"d0(6) must be 0 (v=6 front {0,1}, THIRD v=6 two-point seed year)"', 1)
    src = rep(src, '"d0(7) must be 0 (v=7 seed {0}, FIFTH v=7 instance: seed(7)=33)"',
              '"d0(7) must be 0 (v=7 seed {0}, SIXTH v=7 instance: seed(7)=33)"', 1)
    src = rep(src, '"d0(8) must be 0 (v=8 NEWLY SEEDED {0}, FIRST v=8 instance: seed(8)=37=4*8+5)"',
              '"d0(8) must be 0 (v=8 KEEPS its seed {0}, SECOND v=8 instance year: seed(8)=37=4*8+5)"', 1)
    src = rep(src, '"d1(5) must be 0 (v=5 front {0,1,2}, FIRST v=5 three-point seed year)"',
              '"d1(5) must be 0 (v=5 front {0,1,2}, SECOND v=5 three-point seed year)"', 1)
    src = rep(src, '"d1(6) must be 0 (v=6 front {0,1}, SECOND v=6 two-point seed year)"',
              '"d1(6) must be 0 (v=6 front {0,1}, THIRD v=6 two-point seed year)"', 1)
    src = rep(src, '"d2(5) must be 0 (v=5 front {0,1,2}, FIRST v=5 3-point seed, second t-deepening)"',
              '"d2(5) must be 0 (v=5 front {0,1,2}, SECOND v=5 3-point seed year, second t-deepening)"', 1)
    src = rep(src,
              '''    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 keeps the DEEPENED four-point equality Num(4,4) = Num(5,4) =
    # Num(6,4) = Num(7,4) = 0 — twelfth deepened instance: flat at
    # t=5,6,7, strictly increasing from t=8; v=5 ADVANCES to the
    # three-point seed Num(4,5) = Num(5,5) = Num(6,5) = 0, strictly
    # increasing from t=7; v=6 keeps the two-point seed Num(4,6) =
    # Num(5,6) = 0, strictly increasing from t=6; v=7 and the NEWLY
    # SEEDED v=8 keep Num(4,v) = 0, strictly increasing from t=5)''',
              '''    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 keeps the DEEPENED four-point equality Num(4,4) = Num(5,4) =
    # Num(6,4) = Num(7,4) = 0 — thirteenth deepened instance: flat at
    # t=5,6,7, strictly increasing from t=8; v=5 KEEPS the three-point
    # seed Num(4,5) = Num(5,5) = Num(6,5) = 0, strictly increasing from
    # t=7; v=6 keeps the two-point seed Num(4,6) = Num(5,6) = 0,
    # strictly increasing from t=6; v=7 and v=8 (second year) keep
    # Num(4,v) = 0, strictly increasing from t=5)''', 1)

    # 14. G4 comment
    src = rep(src,
              '''        # (1) m(v) structure (zero fronts at a=37: v=2 ADVANCES to the
        # 9-LEVEL front {0,1,2,3,4,5,6,7,8} (FIRST 9-level instance; the
        # every-3 advance rule FIRES at a=37: 28, 31, 34, 37); v=3 ADVANCES
        # to the 6-level front {0,1,2,3,4,5} (FIRST 6-level instance; the
        # every-4 advance rule FIRES at a=37: 29, 33, 37); Num(4,v)
        # = 0 for both seeds the single crossing Num >= 0 on [4, e] from
        # equality at t=4)''',
              '''        # (1) m(v) structure (zero fronts at a=38 STABLE YEAR: v=2 KEEPS
        # the 9-LEVEL front {0,1,2,3,4,5,6,7,8} (k_lo=9 SECOND firing; the
        # next every-3 advance is a=40: 28, 31, 34, 37, 40); v=3 KEEPS
        # the 6-level front {0,1,2,3,4,5} (k_lo=6 second firing; the next
        # every-4 advance is a=41: 29, 33, 37, 41); Num(4,v) = 0 for both
        # seeds the single crossing Num >= 0 on [4, e] from equality at
        # t=4; m(3) = 35 is the a-2 rule's FIRST STALL — the 1915z
        # handoff prediction 36 = a-2 was REFUTED by the constructor)''', 1)

    # 15. G5 phase boundary
    src = rep(src, "below_fast(227, 3) and not below_fast(228, 3)",
              "below_fast(234, 3) and not below_fast(235, 3)", 1)
    src = rep(src, "(228, 2280, 22800)", "(235, 2350, 23500)", 1)
    src = rep(src, "# phase-boundary contrast: v=3 exits at 227; v=4 never exits",
              "# phase-boundary contrast: v=3 exits at 234; v=4 never exits", 1)

    # 16. G6
    src = rep(src,
              "    # A39 = A_a with a=37: structural form already asserted in G2; here the\n    # v*(37) = 4 observation grid and the universal small-v closed values.",
              "    # A39 = A_a with a=38: structural form already asserted in G2; here the\n    # v*(38) = 4 observation grid and the universal small-v closed values.", 1)
    src = rep(src, "-11 * 3**33 - 2**37", "-11 * 3**34 - 2**37", 1) if "3**33 - 2**37" in src else src
    src = rep(src, "A39(2) == -11 * 3**33 - 2**36, A39(2)",
              "A39(2) == -11 * 3**34 - 2**37, A39(2)", 1)
    src = rep(src, "A39(3) == -10 * 4**33 - 3**36, A39(3)",
              "A39(3) == -10 * 4**34 - 3**37, A39(3)", 1)
    src = rep(src, "A39_CS[36] == 0 and A39_CS[35] == 30, A39_CS",
              "A39_CS[37] == 0 and A39_CS[36] == 31, A39_CS", 1)
    src = rep(src, "# v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=37: v^36 -> 0, v^35 -> 30)",
              "# v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=38: v^37 -> 0, v^36 -> 31)", 1)

    # 17. constructor docstring + section header
    src = rep(src, "K8305-K8345 G2; independence check for a=37.)",
              "K8305-K8350 G2; independence check for a=38.)", 1)
    src = rep(src, "# ------------------------------------------------ L(36) machinery ----------",
              "# ------------------------------------------------ L(38) machinery ----------", 1)
    src = rep(src, "G2_lemma_P_L37", "G2_lemma_P_L38", 1)
    src = rep(src, "U37up", "U38up", 1)
    src = rep(src, "U37down", "U38down", 1)

    # 18. stale D^37 comment if present
    if "# D^37 > 0 for v >= 4" in src:
        src = rep(src, "# D^37 > 0 for v >= 4", "# D^39 > 0 for v >= 4", 1)

    with open(DST, "w") as f:
        f.write(src)

    # post-checks: no stale identifiers
    leftovers = []
    for stale in ("NumL37", "NUML37", "A38", "H37", "L37", "U37", "exitL37", "(1, 37)"):
        for ln in src.split("\n"):
            if stale in ln:
                leftovers.append((stale, ln.strip()[:120]))
    if leftovers:
        for stale, ln in leftovers:
            print("LEFTOVER", stale, ":", ln, file=sys.stderr)
        sys.exit(1)
    print("adapted OK ->", DST, len(src), "bytes")


if __name__ == "__main__":
    main()
