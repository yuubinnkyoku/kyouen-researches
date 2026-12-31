"""adapt_exitL39.py — machine transformation of verify_exitL38_phase.py into
verify_exitL39_phase.py (L(38) kit lineage). Every replacement is count-
asserted; the NUML39_TPOLY table, A40_CS line and A40 function are embedded
from the constructor build_NumL_a(39) output (zero hand transcription).

Lesson orderings applied:
  - the G2 D^39 constant (39!) is replaced BEFORE the new table is embedded
    (the new table's t^1 coefficient is +39!, the same digits — lesson 3
    of the 1915z session, confirmed for L(39) by the TP[1] assert below;
    note the sign differs from L(38)'s -38! t^1 coefficient);
  - range(0, 40) -> range(0, 41) is done BEFORE range(0, 39) -> range(0, 40)
    (lesson 2: order-dependent overlapping replacements).
  - the generic "A39(" -> "A40(" rename happens BEFORE the specific G2/G6
    reps, so those reps use the POST-rename old strings.
"""
import sys
from math import comb

SRC = "/home/user/work/exitL38/verify_exitL38_phase.py"
DST = "/home/user/work/exitL38/verify_exitL39_phase.py"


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


TP = build_NumL_a(39)
assert len(TP) == 41, len(TP)

F39 = 1
for i in range(1, 40):
    F39 *= i
F40 = 1
for i in range(1, 41):
    F40 *= i

# lesson-3 confirmation: the new table's t^1 coefficient is +39! (same
# digits as the OLD G2 constant line; the sign differs from L(38)'s -38!)
# — hence the constant rep must run BEFORE the table is embedded.
assert TP[1] == [F39, 0], (TP[1], F39)

# ---- machine-generated blocks -------------------------------------------
table_lines = ["NUML39_TPOLY = ["]
for k, row in enumerate(TP):
    table_lines.append("    %s,  # t^%d" % (repr(row), k))
table_lines.append("]")
TABLE_BLOCK = "\n".join(table_lines)

A40_CS = TP[40]
CS_COMMENT = ("# A40_CS: v^0..v^38 (published convention: v^{a-1} coefficient 0 kept\n"
              "# at the tail, 39 elements) — identical to NUML39_TPOLY[40].")
CS_LINE = "A40_CS = %s   # v^0..v^38 (v^38 coeff 0)" % (repr(A40_CS),)

# expanded A40 function (v^38 coefficient is 0 -> terms v^37 down to v^0)
terms = [(p, A40_CS[p]) for p in range(37, -1, -1) if A40_CS[p] != 0]
fn = ["def A40(v):", "    return ("]
chunk = []
for idx, (power, c) in enumerate(terms):
    chunk.append("(%d)*v**%d" % (c, power))
    if len(chunk) == 6:
        fn.append("            " + " + ".join(chunk) + " +")
        chunk = []
if chunk:
    fn.append("            " + " + ".join(chunk) + ")")
A40_FN = "\n".join(fn)

NEW_DOCSTRING = '''"""verify_exitL39_phase.py — CAPS cross-divisor m=4 row L(39)=(39,1), d=2 side:
the THIRTY-SECOND finite-v PHASE-TRANSITION EXIT theorem EXITL39-P. L(39)
exits for v in [2,3] with e(v) = 90, 240 and NEVER EXITS for v >= 4
(below-Phi(5) for every t >= 4). Thirty-second instance; the boundary
REPEATS at v=4 for the TWENTY-FIRST time — the 2-element finite class is
maintained twenty-one times in a row (support 32 instances, a=8..39).
TWENTY-SIXTH CONSECUTIVE VSTAR-A HIT (v_A(a) = 4 for all a >= 18, K8310).
STABLE YEAR, SECOND CONSECUTIVE (a=38..39, the first stable pair since
a=23..24 — NO front events): every front is KEPT: v=2 KEEPS the 9-level
seed {0..8} (the k_lo=9 branch fires for the THIRD time; the next
every-3 advance is a=40), v=3 KEEPS the 6-level seed {0..5} (k_lo=6
THIRD firing; next every-4 advance a=41), v=4 KEEPS the 4-point seed
{0,1,2,3} (fourth year; next every-5 advance a=41), v=5 KEEPS the
3-point seed {0,1,2} (third year), v=6 KEEPS {0,1} (fourth year), v=7
KEEPS {0} (seventh year), v=8 KEEPS its seed {0} (THIRD v=8 instance
year; next advance a=46), and v=9 STAYS EMPTY (seeding at a=41 = 4*9+5,
SEED-T). OBSERVATIONS AT a=39 (2005z claim: ALL constructor predictions
CONFIRMED by precheck_L39): the d_0 equality set KEEPS the FIVE-VALUE
{4,5,6,7,8} (third year) and d_0 positivity stays from v = 9; d_1
equality KEEPS {4,5,6} (positivity from v = 7); d_2 equality KEEPS
{4,5} (positivity from v = 6); d_3 equality stays {4} (positivity from
v = 5). Num(4,2) = Num(4,3) = 0 seeds both finite single crossings from
equality at t=4. e(2) = 90 (+3 — NON-GLITCH year: the +3 increment
returns after the a=38 glitch endpoint; the sequence ..., 81, 83, 86,
88, 90 for a=34..39). e(3) = 240 (previous 234, +6 — the K8348 L6-PAIR
period-5 law, 39 = 4 mod 5 -> +6; the a=38 transition-band +7
ALTERNATION resolves back into the periodic regime). Final sequential
ratio e(3)/e(2) = 240/90 = 2.6667 (RISING from 2.6591). m(2) = 32 —
BOTH L3 stall laws AGREE at a=39 (the old law a-5-floor((a-22)/8) =
39-5-2 = 32 and the K8338 L3-PRIME a-5-floor((a-21)/8) = 32; the laws
branch only at a = 5 mod 8 and 39 = 7 mod 8). **m(3) = 36 = a-3 —
STALL EXIT: the a=38 FIRST STALL of the a-2 rule (m(3) = 35) ends after
a single year and m(3) RESUMES GROWTH, now on the a-3 line (the 2010z
K8352 offset-block model [38,55] -> -1, second year).** A40(3) =
-11807267058891786026329 < 0 < A40(4) = 8655591273294196760565239
(sign flip stays at v=4). Degenerate region tv <= 37: the ALL-v tracked
set (K8323 lesson) grows by ZERO points (a-2 = 37 PRIME, K8334
DEGEN-GROWTH) => FORTY-ONE tracked points KEPT (41 at a=38); the legacy
v in {2,3,4} subset stays THIRTY points.

THEOREM EXITL39-P (universal, hand proof + machine corroboration).
For q >= 4 (t = q-1 >= 4), w >= 4 (v = w-2 >= 2), N = t(w-1):
    V(L39) = 50 + 4C(N-4,t) + 2(t-1)C(N-4,t-1) - 2C(N-1,t) - (t-39)C(N-1,t-1)
             - 2C(N-39,t) - (t-1)C(N-39,t-1)            (raw, 3 base levels)
    V*D* = C(N-39,t-1)*NumL39 + 50*D*,  D* = t(tv)(tv-1)...(tv-37) > 0
    NumL39 = A40(v) t^40 + ... (degree 40 in t; closed form below)
    A40(v) = 2v^3(v+1)^35 - (v+1)^38 - v^38
           = 32*v**37 + ... (machine-embedded expanded form, G2-checked)
    A40 < 0 for v in [2,3], A40 > 0 for v >= 4.  D^40 NumL39 = 40!*A40(v).

  (a) Lemma U39-up (v >= 4): d_k(v) := D^k NumL39(4,v) > 0 for k = 4..40
      and d_0, d_1, d_2, d_3 >= 0 with equality ONLY at v=4 (d_0 = d_1 =
      d_2 = d_3 = 0 — the 4-point t-deepened seed Num(4,4) = Num(5,4) =
      Num(6,4) = Num(7,4) = 0, FOURTEENTH deepened instance), at v=5 (d_0
      = d_1 = d_2 = 0, THIRD v=5 three-point seed year, Num(4,5) =
      Num(5,5) = Num(6,5) = 0), at v=6 (d_0 = d_1 = 0 — the FOURTH v=6
      two-point seed year, seed(6) = 29), at v=7 (d_0 = 0, SEVENTH v=7
      seed instance, seed(7) = 33) and at v=8 (d_0 = 0 — the THIRD v=8
      seed year, seed(8) = 37 = 4*8+5); D^40 = 40!*A40(v) > 0. Ascending
      induction => NumL39 non-negative and strictly increasing from t=8
      (v=4) / t=7 (v=5) / t=6 (v=6) / t=5 (v >= 7, including the kept
      v=7 and v=8 seeds) => V >= 50 => below for ALL t >= 4. NEVER EXIT.
  (b) Lemma U39-down (v in [2,3]): m(2) = 32 (BOTH L3 stall laws agree
      at a=39), m(3) = 36 = a-3 (the STALL EXIT: the a=38 first stall
      (35) ends and m(3) resumes growth on the a-3 line, 2010z K8352
      offset model). Descending induction above m; single crossings
      below. NumL39 >= 0 <=> [4, e_num(v)]. Zero fronts: v=2 KEEPS the
      9-level {0..8} (k_lo = 9, THIRD firing), v=3 KEEPS the 6-level
      {0..5} (k_lo = 6, third firing); both seed single crossings from
      equality at t=4.
  (c) Assembly: chain R(t) = C(N-39,t-1)/D*(t,v) non-decreasing from
      t0(v) = max(e+1, nb_H) via H39(t,v) = (tv-38)t^38 - (t+1)(t+2)^38
      >= 0; base C > 49 D* at t0 => NOT beyond; window scanned.
      below <=> [4,e(v)].
  (d) Lead structure: A40(v) = A_a(v), a=39 in the K8303 general ladder
      lead lemma (v^{a-2} coefficient a-7 = 32); hardcoded table
      cross-checked against build_NumL_a(39).

Gates: G1 engine regression; G2 Pascal identity + closed form (hardcoded ==
constructor) + D^40 constant + t^40 lead + t^0 zero; G3 U39-up (v >= 4,
with the d_0(4)/d_0(5)/d_0(6)/d_0(7)/d_0(8) = 0, d_1(4)/d_1(5)/d_1(6) = 0,
d_2(4)/d_2(5) = 0 and d_3(4) = 0 equality-seed exceptions — the stable-year
KEPT structure: FIVE-VALUE d_0 equality set third year, v=5 three-point
seed third year); G4 U39-down (v in [2,3], v=2 KEEPS the 9-level front
k_lo=9 — the branch fires for the THIRD time in the series, v=3 KEEPS the
6-level front k_lo=6 — third firing) + chain H39; G5 assembly +
phase-boundary contrast; G6 lead structure (A40 sign grid, closed values
A_a(2), A_a(3), v^{a-1}=0, v^{a-2} = a-7 = 32).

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

    # 2. G2 D^39 constant line — BEFORE table embedding (lesson 3: the new
    #    table's t^1 coefficient is +39!, the same digits)
    src = rep(src,
              "assert dNum(4, v, 39) == 20397882081197443358640281739902897356800000000 * A39(v), v",
              "assert dNum(4, v, 40) == %d * A39(v), v" % F40, 1)
    src = rep(src, "assert dNum(9, v, 39) == dNum(4, v, 39), v",
              "assert dNum(9, v, 40) == dNum(4, v, 40), v", 1)

    # 3. table block + A39_CS comment/line (slice-based; removes the old
    #    table AND both stale A39_CS comment lines down to the assignment)
    t0 = src.index("NUML38_TPOLY = [")
    t1 = src.index("A39_CS = ")
    src = src[:t0] + TABLE_BLOCK + "\n" + CS_COMMENT + "\n" + src[t1:]
    c0 = src.index("A39_CS = ")
    c1 = src.index("\n", c0)
    src = src[:c0] + CS_LINE + src[c1:]

    # 4. A39 function block (slice from 'def A39(v):' to 'def pval')
    f0 = src.index("def A39(v):")
    f1 = src.index("def pval")
    src = src[:f0] + A40_FN + "\n\n" + src[f1:]

    # 5. V_raw block
    src = rep(src,
              '''def V_raw(t, w):
    """Raw 3-base-level closed form of V(L38)."""
    N = t * (w - 1)
    return (49 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 38) * C(N - 1, t - 1)
            - 2 * C(N - 38, t) - (t - 1) * C(N - 38, t - 1))''',
              '''def V_raw(t, w):
    """Raw 3-base-level closed form of V(L39)."""
    N = t * (w - 1)
    return (50 + 4 * C(N - 4, t) + 2 * (t - 1) * C(N - 4, t - 1)
            - 2 * C(N - 1, t) - (t - 39) * C(N - 1, t - 1)
            - 2 * C(N - 39, t) - (t - 1) * C(N - 39, t - 1))''', 1)

    # 6. H38_cs block (with its comment line)
    src = rep(src,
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
    return cs''',
              '''# H39(t, v) = (tv-38)t^38 - (t+1)(t+2)^38 as t-poly at fixed v (ascending)
def H39_cs(v):
    h = [0]*40
    b38 = [comb(38, j) * 2**(38 - j) for j in range(39)]   # (t+2)^38
    for j in range(39):
        h[j + 1] += b38[j]
        h[j] += b38[j]
    cs = [0]*40
    cs[39] += v
    cs[38] += -38
    for j in range(40):
        cs[j] -= h[j]
    return cs''', 1)

    # 7. global renames
    src = rep(src, "NUML38_TPOLY", "NUML39_TPOLY", src.count("NUML38_TPOLY"))
    src = rep(src, "NumL38", "NumL39", src.count("NumL38"))
    src = rep(src, "A39_CS", "A40_CS", src.count("A39_CS"))
    src = rep(src, "A39", "A40", src.count("A39"))
    src = rep(src, "H38", "H39", src.count("H38"))

    # 8. DEFS and structural constants
    src = rep(src, "DEFS = (1, 38)", "DEFS = (1, 39)", 1)
    src = rep(src, "range(39, -1, -1)", "range(40, -1, -1)", 1)
    src = rep(src, "for i in range(37):", "for i in range(38):", 1)
    src = rep(src, "(k <= 39)", "(k <= 40)", 1)
    src = rep(src, "k = 0..37.", "k = 0..40.", 1)

    # 9. range updates — ORDER: range(0, 40)->41 BEFORE range(0, 39)->40
    src = rep(src, "for k in range(40)", "for k in range(41)", 2)
    src = rep(src, "range(0, 40)", "range(0, 41)", 1)
    src = rep(src, "range(1, 40)", "range(1, 41)", 2)
    src = rep(src, "range(m + 1, 40)", "range(m + 1, 41)", 2)
    src = rep(src, "range(0, 39)", "range(0, 40)", 1)
    src = rep(src, "range(38, 50)", "range(39, 50)", 1)

    # 10. G2 details (post-rename old strings)
    src = rep(src, "built = build_NumL_a(38)", "built = build_NumL_a(39)", 1)
    src = rep(src, "# hardcoded table == independent constructor (build_NumL_a(38), K8303 G6)",
              "# hardcoded table == independent constructor (build_NumL_a(39), K8303 G6)", 1)
    src = rep(src, "n = N - 38", "n = N - 39", 1)
    src = rep(src, "n - t + 1 == t * v - 37", "n - t + 1 == t * v - 38", 1)
    src = rep(src, "+ 49 * Ds", "+ 50 * Ds", 1)
    src = rep(src, "# t^39 lead: A40(v) and its structural form",
              "# t^40 lead: A40(v) and its structural form", 1)
    src = rep(src, "pval(NUML39_TPOLY[39], v) == A40(v)",
              "pval(NUML39_TPOLY[40], v) == A40(v)", 1)
    src = rep(src, "A40(v) == 2*v**3*(v+1)**34 - (v+1)**37 - v**37",
              "A40(v) == 2*v**3*(v+1)**35 - (v+1)**38 - v**38", 1)
    src = rep(src, "# D^39 constant", "# D^40 constant", 1)

    # 11. below_fast / chain constants
    src = rep(src, "# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 48 D* >= 0",
              "# below(t, v) via the Pascal form: V >= 1 <=> C*Num + 49 D* >= 0", 1)
    src = rep(src, "C(N - 38, t - 1)", "C(N - 39, t - 1)", 1)
    src = rep(src, "48 * Dstar", "49 * Dstar", 2)
    src = rep(src, "C > 47 D* at t0", "C > 49 D* at t0", 1)
    src = rep(src, "t * v - 37", "t * v - 38", 2)  # 3rd occurrence consumed by the G2 rep above
    src = rep(src, "n0 = t0 * (v + 1) - 38", "n0 = t0 * (v + 1) - 39", 1)
    src = rep(src, "n = t * (v + 1) - 38", "n = t * (v + 1) - 39", 1)
    src = rep(src, "t**37 <= Dstar(t, v) * (t + 1) * (t + 2)**37",
              "t**38 <= Dstar(t, v) * (t + 1) * (t + 2)**38", 1)
    src = rep(src, "(t * v - 38) * t**37 >= (t + 1) * (t + 2)**37",
              "(t * v - 38) * t**38 >= (t + 1) * (t + 2)**38", 1)

    # 12. E_TABLE and M_TABLE (m(2)=32 both L3 laws, m(3)=36 STALL EXIT)
    src = rep(src, "{2: 88, 3: 234}", "{2: 90, 3: 240}", 2)
    src = rep(src, "{2: 31, 3: 35}", "{2: 32, 3: 36}", 1)

    # 13. G3 V-level constant and comments
    src = rep(src, ">= 49", ">= 50", src.count(">= 49"))
    src = rep(src,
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
    # seed {0} (d_0(7) = 0, SIXTH v=7 instance, seed(7) = 33)''',
              '''    # universal positivity for v >= 4 (sound dominance bound + grid); the
    # a=39 STABLE YEAR, SECOND CONSECUTIVE (a=38..39, first pair since
    # a=23..24) for the equality structure (2005z claim, constructor
    # precheck P3/P4 ALL PASS): d_0 equality set KEEPS the FIVE-VALUE
    # {4,5,6,7,8} (third year; v=8 KEEPS its seed, seed(8) = 37 = 4*8+5,
    # THIRD v=8 instance year; d_0 positivity stays from v = 9); the v=5
    # front KEEPS the 3-point seed {0,1,2} (d_1(5) = d_2(5) = 0, Num(4,5)
    # = Num(5,5) = Num(6,5) = 0, THIRD v=5 three-point seed year — d_2
    # positivity stays from v = 6); the v=4 front KEEPS the 4-point seed
    # {0,1,2,3} (d_1(4) = d_2(4) = d_3(4) = 0, Num(4,4) = Num(5,4) =
    # Num(6,4) = Num(7,4) = 0, FOURTEENTH deepened instance); v=6 KEEPS
    # {0,1} (d_1(6) = 0, FOURTH v=6 two-point seed year); v=7 KEEPS its
    # seed {0} (d_0(7) = 0, SEVENTH v=7 instance, seed(7) = 33)''', 1)
    src = rep(src, "SECOND v=5 three-point seed year", "THIRD v=5 three-point seed year", 2)
    src = rep(src, "THIRD v=6 two-point seed year", "FOURTH v=6 two-point seed year", 2)
    src = rep(src, "SIXTH v=7 instance", "SEVENTH v=7 instance", 1)
    src = rep(src, "SECOND v=8 instance year", "THIRD v=8 instance year", 1)
    src = rep(src, "SECOND v=5 3-point seed year", "THIRD v=5 3-point seed year", 1)
    src = rep(src,
              '''    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 keeps the DEEPENED four-point equality Num(4,4) = Num(5,4) =
    # Num(6,4) = Num(7,4) = 0 — thirteenth deepened instance: flat at
    # t=5,6,7, strictly increasing from t=8; v=5 KEEPS the three-point
    # seed Num(4,5) = Num(5,5) = Num(6,5) = 0, strictly increasing from
    # t=7; v=6 keeps the two-point seed Num(4,6) = Num(5,6) = 0,
    # strictly increasing from t=6; v=7 and v=8 (second year) keep
    # Num(4,v) = 0, strictly increasing from t=5)''',
              '''    # ascending corroboration: Num non-negative and increasing on [4, 300]
    # (v=4 keeps the DEEPENED four-point equality Num(4,4) = Num(5,4) =
    # Num(6,4) = Num(7,4) = 0 — fourteenth deepened instance: flat at
    # t=5,6,7, strictly increasing from t=8; v=5 KEEPS the three-point
    # seed Num(4,5) = Num(5,5) = Num(6,5) = 0, strictly increasing from
    # t=7; v=6 keeps the two-point seed Num(4,6) = Num(5,6) = 0,
    # strictly increasing from t=6; v=7 and v=8 (third year) keep
    # Num(4,v) = 0, strictly increasing from t=5)''', 1)

    # 14. G4 comment
    src = rep(src,
              '''        # (1) m(v) structure (zero fronts at a=38 STABLE YEAR: v=2 KEEPS
        # the 9-LEVEL front {0,1,2,3,4,5,6,7,8} (k_lo=9 SECOND firing; the
        # next every-3 advance is a=40: 28, 31, 34, 37, 40); v=3 KEEPS
        # the 6-level front {0,1,2,3,4,5} (k_lo=6 second firing; the next
        # every-4 advance is a=41: 29, 33, 37, 41); Num(4,v) = 0 for both
        # seeds the single crossing Num >= 0 on [4, e] from equality at
        # t=4; m(3) = 35 is the a-2 rule's FIRST STALL — the 1915z
        # handoff prediction 36 = a-2 was REFUTED by the constructor)''',
              '''        # (1) m(v) structure (zero fronts at a=39 STABLE YEAR, SECOND
        # CONSECUTIVE: v=2 KEEPS the 9-LEVEL front {0,1,2,3,4,5,6,7,8}
        # (k_lo=9 THIRD firing; the next every-3 advance is a=40: 28,
        # 31, 34, 37, 40); v=3 KEEPS the 6-level front {0,1,2,3,4,5}
        # (k_lo=6 THIRD firing; the every-4 advance is a=41: 29, 33,
        # 37, 41); Num(4,v) = 0 for both seeds the single crossing
        # Num >= 0 on [4, e] from equality at t=4; m(3) = 36 = a-3 is
        # the STALL EXIT — the a=38 first stall (35) ends and m(3)
        # resumes growth on the a-3 line, 2010z K8352 offset model)''', 1)

    # 15. G5 phase boundary
    src = rep(src, "below_fast(234, 3) and not below_fast(235, 3)",
              "below_fast(240, 3) and not below_fast(241, 3)", 1)
    src = rep(src, "(235, 2350, 23500)", "(241, 2410, 24100)", 1)
    src = rep(src, "# phase-boundary contrast: v=3 exits at 234; v=4 never exits",
              "# phase-boundary contrast: v=3 exits at 240; v=4 never exits", 1)

    # 16. G6
    src = rep(src,
              "    # A40 = A_a with a=38: structural form already asserted in G2; here the\n    # v*(38) = 4 observation grid and the universal small-v closed values.",
              "    # A40 = A_a with a=39: structural form already asserted in G2; here the\n    # v*(39) = 4 observation grid and the universal small-v closed values.", 1)
    src = rep(src, "A40(2) == -11 * 3**34 - 2**37, A40(2)",
              "A40(2) == -11 * 3**35 - 2**38, A40(2)", 1)
    src = rep(src, "A40(3) == -10 * 4**34 - 3**37, A40(3)",
              "A40(3) == -10 * 4**35 - 3**38, A40(3)", 1)
    src = rep(src, "A40_CS[37] == 0 and A40_CS[36] == 31, A40_CS",
              "A40_CS[38] == 0 and A40_CS[37] == 32, A40_CS", 1)
    src = rep(src, "# v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=38: v^37 -> 0, v^36 -> 31)",
              "# v^{a-1} coefficient 0 and v^{a-2} coefficient a-7 (a=39: v^38 -> 0, v^37 -> 32)", 1)

    # 17. constructor docstring + section header
    src = rep(src, "K8305-K8350 G2; independence check for a=38.)",
              "K8305-K8351 G2; independence check for a=39.)", 1)
    src = rep(src, "# ------------------------------------------------ L(38) machinery ----------",
              "# ------------------------------------------------ L(39) machinery ----------", 1)
    src = rep(src, "G2_lemma_P_L38", "G2_lemma_P_L39", 1)
    src = rep(src, "U38up", "U39up", 1)
    src = rep(src, "U38down", "U39down", 1)

    # 18. stale D^39 comment
    src = rep(src, "# D^39 > 0 for v >= 4", "# D^40 > 0 for v >= 4", 1)

    with open(DST, "w") as f:
        f.write(src)

    # post-checks: no stale identifiers
    leftovers = []
    for stale in ("NumL38", "NUML38", "A39", "H38", "L38", "U38", "exitL38",
                  "(1, 38)", "48 D*", "47 D*", "t * v - 37", "{2: 88"):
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
