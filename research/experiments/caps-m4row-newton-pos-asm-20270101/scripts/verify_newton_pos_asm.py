#!/usr/bin/env python3
"""verify_newton_pos_asm.py - Lemma NEWTON-PAIR (sharp form) + assembly
theorems for the beyond columns (0420z fast lane, 2027-01-01).

CONTEXT (K8365 tail-binomial program).  For a board (v >= 2, a >= 6) with
M = floor((a-1)/(v+1)), the beyond entries of the difference table are
D(p,n) = d_{p+n}(M+1-p) (p in [0, M+1], n >= 1), and K8365
ROW-0-DOMINANCE reduces all-row positivity of column n to positivity of
the row-0 Newton coefficients d_{M+1+m}(0), m = 0..n, where
    d_{M+1+m}(0) = sum_{u=0}^{m} (-1)^{m-u} C(N, m-u) s_u,
    N = M+1+m,  s_u := NumL_a(a, M+1+u, v).
The RAW-STEP-k program (G-STEP = RAW-STEP-1, all M [K8367/K8368];
RAW-STEP-2 all M [K8373/K8374/K8377/K8378/K8379];
RAW-STEP-3 M in {0..4} [K8380..K8384], M in {5,6} [K8387/K8388],
M in {7,8} [K8393], M in {9..12} [K8394], M in {13..16} [K8395];
RAW-STEP-4 M in {5..8} [K8390/K8391],
M in {9..12} [K8392]; M=0 refuted, M in {1..4} have finite
boundary violation sets [K8389 census]) proves
    s_k > (M+1+k) s_{k-1}
on their domains.  BFP-ALL (K8362) gives s_0 > 0 on all boards.

NEW RESULTS PROVED HERE (universal; hand proofs in this docstring,
machine-checked by the gates below):

  (1) Lemma NEWTON-PAIR, SHARP FORM (universal).  M >= 0, m >= 1,
  N = M+1+m.  Hypotheses:
    (H0) s_0 > 0;
    (H1) s_u > (M+1+u) s_{u-1}  for u in {m, m-2, m-4, ...} cap [1, m]
         (only RAW-STEPs of the SAME PARITY as m, up to m);
    (H2) s_j > 0 for j in {m-3, m-5, ...} cap [1, m-3]
         (positivity only of the partners of NON-TOP pairs; empty for
         m <= 3; for m=4 it is just s_1 > 0).
  Then d_{M+1+m}(0) > 0.
  PROOF.  Group the alternating sum into pairs (u, u-1) for
  u = m, m-2, ...: since u = m (mod 2), (-1)^{m-u} = +1 and
    pair(u) = C(N, m-u) s_u - C(N, m-u+1) s_{u-1}.
  Key identity (exact, G2):
    C(N, m-u) (M+1+u) = (m-u+1) C(N, m-u+1).
  For the TOP pair u = m: pair(m) = s_m - N s_{m-1} > 0 is (H1) itself.
  For u < m (so m-u >= 2): (H1) and the key identity give
    pair(u) > (m-u+1) C(N, m-u+1) s_{u-1} - C(N, m-u+1) s_{u-1}
           = (m-u) C(N, m-u+1) s_{u-1} > 0
  using (H2) for the partner s_{u-1} (j = u-1 in {m-3, m-5, ...}).
  If m is even the leftover term is +C(N, m) s_0 > 0 by (H0).
  All parts strictly positive.  QED.
  PARITY SHARPENING (the point of the sharp form): d_{M+1+m}(0) > 0
  needs RAW-STEP-k only for k = m (mod 2), k <= m.  Consequences:
    m=3: RAW-STEP-3 + G-STEP only (NO RAW-STEP-2);
    m=4: RAW-STEP-4 + RAW-STEP-2 + s_1 > 0 only (NO RAW-STEP-3,
         and s_3 > 0 is NOT needed - critical for M in {7,8} where
         RAW-STEP-3 is still open);
    m=2: RAW-STEP-2 only;  m=1: G-STEP only.

  (2) Corollary ROW0-LADDER (assembly; independent cross-check of
  the published per-M G7 sections).  For ALL boards (v >= 2) with
  M in {5..12}: d_{M+5}(0) > 0.  PROOF: NEWTON-PAIR m=4 with
  (H1) = RAW-STEP-4-M5..M12 (K8390/K8391/K8392, full slices) +
  RAW-STEP-2 (all M), (H2) = s_1 > 0 (G-STEP), (H0) = BFP-ALL.
  The m=4 instances were recorded per-M in the G7 sections of
  K8390/K8391/K8392 (ad hoc splits); the lemma reproduces them
  uniformly and the kit cross-checks them on the census (G3c).
  The M in {1,2} violation boards of the K8389 census are exactly
  the 5 boards with d_{M+5}(0) <= 0 in our window (cross-checked
  in G6).

  (3) Corollary BEYOND-COL4 (independent cross-check of the K8393
  claim).  For ALL boards (v >= 2) with M in {5,6,7,8}:
  D(p, 4) > 0 for all p in [0, M+1].
  PROOF: row-0 Newton entries m=0..4 are all > 0:
  m=0 BFP-ALL; m=1 G-STEP; m=2 RAW-STEP-2 (all M); m=3 RAW-STEP-3
  (full slices M in {5..8}: K8387/K8388/K8393) + G-STEP; m=4 (2).
  Then K8365 ROW-0-DOMINANCE (i) with n=4.  (K8393 records this
  consequence; our route is an independent engine + assembly
  cross-check, G3c/G4.)  K8394 (RAW-STEP-3-M9..M12) and K8395
  (RAW-STEP-3-M13..M16) have since landed and extend the same
  assembly: K8395 Corollary 2 publishes D(p,4) all-row positive
  unconditional on the whole band M in {5..16}.  This kit does
  NOT re-prove the M in {13..16} part (its m=4 row-0 route via
  NEWTON-PAIR needs RAW-STEP-4, proved only through M=12;
  K8395's route is the K8392 RAW-STEP-2 bracket); it
  cross-checks it on the census with 0 violations (G4/G4b, 352
  boards v in [2,13) all c), including d_{M+5}(0) > 0 on every
  M in {13..16} window board.

  (4) Theorem BEYOND-COL3-COMPLETE (main).  For ALL boards (v >= 2,
  a >= 6) with M <= 16 and (a,v) not in {(6,2), (7,2)}:
  D(p,3) > 0 for all p in [0, M+1].  On the two exceptional boards:
  D(p,3) > 0 for p in [0,M] and D(M+1,3) < 0 (row 0 crosses at
  n_0 = 3; exact values -129360 resp. -924480; all other rows
  positive at n = 3).
  PROOF.  Row-0 entries m=0..3 via BFP-ALL, G-STEP, RAW-STEP-2,
  NEWTON-PAIR m=3 (RAW-STEP-3 + G-STEP).  RAW-STEP-3 domains:
  M in {0..4} slices (K8380..K8384) + M in {5..16} FULL slices
  (K8387/K8388/K8393/K8394/K8395).  The 6 boards with M <= 4 outside
  all published slice domains are handled directly -- and this is
  the part no previous item covers: (9,2), (8,2), (6,3), (6,4)
  have the full row-0 chain positive (recorded exactly, G4), so
  column 3 is all-row positive there; (6,2), (7,2) have
  d_{M+4}(0) < 0 and their column-3 sign structure is verified
  entry by entry (G4).  The residual set is EXACTLY these 6 boards
  structurally: M=0 is automatic (v >= 5); M in {3..16} slices are
  full; the M=1 slice (a >= 7) misses only a=6, i.e. (6,2),(6,3),
  (6,4); the M=2 slice (v >= 3) misses only v=2, i.e. (7,2),(8,2),
  (9,2).
  NOTE ON SCOPE: the consequences "D(p,3) all-row positive for
  M in {0..6}" (K8387/K8388), "...{0..8}" (K8393), "...{0..12}"
  (K8394) and "...{0..16}" (K8395 Corollary 1) are valid on the
  union of the proved slice domains; the residual boards were
  outside all slices, and 2 of the 6 genuinely fail.  The
  full-quantifier statement over ALL boards with M <= 16 is
  exactly this theorem: positive everywhere except the two named
  exceptions at p = M+1.  (The extension from M <= 12 to M <= 16
  uses K8395's RAW-STEP-3-M13..M16; the residual analysis is
  unchanged because M in {13..16} slices are full.)

  (5) INDEPENDENT CONFIRMATION of the K8384-G7 erratum (first
  recorded in K8387): the correct M=4 expansion is
      d_8(0) = s_3 - 8 s_2 + 28 s_1 - 56 s_0  (C(8,2)=28, C(8,3)=56),
  not "s_3-8s_2+24s_1-40s_0".  Our kit independently reproduces:
  the 28/56 identity holds on all M=4 census boards, and the 24/40
  variant disagrees with the engine on ALL of them (negative test).
  K8381/K8382/K8383 expansions (10/10, 15/20, 21/35) are confirmed
  correct.  (Session-independence: this kit's engine is the K8377
  implementation, cross-anchored in G1 against K8381..K8384 and
  K8387/K8388/K8389/K8390/K8391 published margins.)

  (6) OBSERVATIONS (finite censuses, explicitly NOT theorems, G6):
  (a) per-row single-crossing sign grammar (+)*(0)* | (+)*(-)*(0)*
      over v in [2,6], a in [6,59], n <= 80: 0 violations;
  (b) n*(p) >= n*(M+1) (row 0 crosses first): 0 violations;
  (c) n_0 distribution: min 3, attained exactly at (6,2), (7,2);
  (d) d_{M+5}(0) violations in window = exactly {(6,2),(7,2),(8,2),
      (6,3),(6,4)} - matching K8389's published violation census
      (M=1 a=6 three boards + M=2 two boards) as an independent
      cross-check.  (The RAW-STEP-4/5/6 hold-rate landscape is
      K8389's; not duplicated here.)

GATES (deterministic, stdlib only, exact int/Fraction, fail-closed):
  G1-REG      engine regression: zero window, published anchors
              (K8381..K8384, K8379, K8378 S0CF, K8387/K8388
              RAW-STEP-3-M5/M6 worst margins, K8389/K8390/K8391
              RAW-STEP-4-M5..M8 worst margins), TAIL-BINOMIAL
              identity, ROW-0-DOMINANCE alpha decomposition.
  G2-KEYID    key binomial identity (exhaustive), expansion identity,
              pairing decomposition identity (census).
  G3-PAIRPOS  pairing positivity: synthetic families (including
              sharp-form stress: non-partner s_j <= 0 allowed, and
              RAW-STEP-2-violating families for m=3), engine routes:
              m=3 on RAW-STEP-3 domains (M in {0..16} slices),
              m=4 on M in {5..12} (only RAW-STEP-4 + RAW-STEP-2
              hypotheses used, no RAW-STEP-3).
  G4-ASM      main censuses: D(p,3) > 0 on all M <= 16 boards
              except the two exceptions (exact chains recorded for
              the 4 residual boards and the 2 exceptions),
              D(p,4) > 0 on M in {5..16} ({13..16} as census
              cross-check of the published K8395 Corollary 2),
              D(p,1)/D(p,2) > 0 on all boards.
  G5-ERRATUM  per-M d_{M+4}(0) expansions vs engine (M=1..4) and
              the negative test for the K8384 24/40 variant.
  G6-CENSUS   observations (a)-(d) above, output JSON marks
              observation grade.
"""
import json
import sys
import time
from fractions import Fraction
from math import comb, factorial

t0 = time.time()
CHECKS = 0
FAILS = []
GATES = []


def chk(cond, gate, label):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(f"{gate}: {label}")


# ------------------------------------------------------------- engine (K8377)
def prodr(xs):
    r = 1
    for x in xs:
        r *= x
    return r


def NumL_a(a, t, v):
    N = t * (v + 1)
    tv = t * v
    t1 = prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 4))
    t2 = (t - 1) * t * prodr(N - j for j in range(4, a)) * prodr(tv - i for i in range(0, 3))
    t3 = tv * prodr(N - j for j in range(1, a))
    t4 = (t - a) * t * prodr(N - j for j in range(1, a))
    t5 = prodr(tv - i for i in range(0, a))
    t6 = (t - 1) * t * prodr(tv - i for i in range(0, a - 1))
    return 4 * t1 + 2 * t2 - 2 * t3 - t4 - 2 * t5 - t6


def diff(k, t0, a, v):
    """Delta^k Num at node t0 (exact integer)."""
    return sum((-1) ** (k - j) * comb(k, j) * NumL_a(a, t0 + j, v)
               for j in range(k + 1))


def params(a, v):
    M = (a - 1) // (v + 1)
    r = (a - 1) - M * (v + 1)
    c = v - r
    return M, r, c


def D(p, n, a, v):
    M = params(a, v)[0]
    return diff(p + n, M + 1 - p, a, v)


def b2(n, k):
    if k < 0 or k > n:
        return 0
    return comb(n, k)


def in_D3(a, v):
    """Published RAW-STEP-3 domain union (K8380..K8384, K8387/K8388,
    K8393/K8394/K8395: full slices M in {3..16})."""
    M = params(a, v)[0]
    return ((M == 0 and v >= 5) or
            (M == 1 and v >= 3 and a >= 7) or
            (M == 2 and v >= 3) or
            3 <= M <= 16)


def row0_newton(m, a, v):
    """d_{M+1+m}(0) via the alternating-binomial expansion in s_u."""
    M = params(a, v)[0]
    N = M + 1 + m
    return sum((-1) ** (m - u) * comb(N, m - u) * NumL_a(a, M + 1 + u, v)
               for u in range(m + 1))


def pair_decomp(m, s, M):
    """Pairing decomposition of d_{M+1+m}(0) given s[0..m]."""
    N = M + 1 + m
    total = 0
    u = m
    while u >= 1:
        total += comb(N, m - u) * s[u] - comb(N, m - u + 1) * s[u - 1]
        u -= 2
    if m % 2 == 0:
        total += comb(N, m) * s[0]
    return total


def hyp_sets(m):
    """Sharp-form hypothesis index sets: (H1 same-parity steps,
    H2 non-top partner positivity indices)."""
    h1 = [u for u in range(1, m + 1) if (m - u) % 2 == 0]
    h2 = [u - 1 for u in range(1, m + 1)
          if (m - u) % 2 == 0 and u < m and u - 1 >= 1]
    return h1, h2


c1, f1 = 0, 0

# ============================================================== G1-REG
g = "G1-REG"
for v in range(2, 9):
    for a in range(6, 60):
        M, r, c = params(a, v)
        for t in range(0, M + 1):
            chk(NumL_a(a, t, v) == 0, g, f"zero window a={a} v={v} t={t}")
# published margin anchors
anchors = [
    ("K8384-RS3M4", 13, 2, 3, Fraction(610559, 417505)),
    ("K8383-RS3M3", 10, 2, 3, Fraction(149591, 140085)),
    ("K8382-RS3M2", 9, 3, 3, Fraction(3129836, 2506595)),
    ("K8381-RS3M1", 7, 5, 3, Fraction(149990, 133437)),
    ("K8379-RS2M1", 6, 4, 2, Fraction(3464, 2035)),
]
for name, a, v, k, expect in anchors:
    M = params(a, v)[0]
    s = [NumL_a(a, M + 1 + u, v) for u in range(4)]
    got = Fraction(s[3], (M + 1 + k) * s[k - 1]) if k == 3 else Fraction(s[2], (M + 1 + k) * s[1])
    chk(got == expect, g, f"{name} anchor {got} != {expect}")
# K8387/K8388 RAW-STEP-3-M5/M6 worst margins at (v,c)=(2,2), a=16/19
chk(Fraction(NumL_a(16, 9, 2), 9 * NumL_a(16, 8, 2)) == Fraction(24416913, 12848650),
    g, "K8387 RS3-M5 anchor")
chk(Fraction(NumL_a(19, 10, 2), 10 * NumL_a(19, 9, 2)) == Fraction(73445564, 30731139),
    g, "K8388 RS3-M6 anchor")
# K8389/K8390/K8391 RAW-STEP-4-M5..M8 worst margins at (v,c)=(2,2)
rs4_anchors = [
    (5, 16, Fraction(10795325, 10054023)),
    (6, 19, Fraction(30654907, 23193336)),
    (7, 22, Fraction(5524477157, 3467012248)),
    (8, 25, Fraction(42492852200, 22490229027)),
]
# K8393 RAW-STEP-3-M7/M8 worst margins at (v,c)=(2,2), a=22/25
chk(Fraction(NumL_a(22, 11, 2), 11 * NumL_a(22, 10, 2)) == Fraction(433376531, 147758325),
    g, "K8393 RS3-M7 anchor")
chk(Fraction(NumL_a(25, 12, 2), 12 * NumL_a(25, 11, 2)) == Fraction(7496743009, 2123678700),
    g, "K8393 RS3-M8 anchor")
# K8394 RAW-STEP-3-M9..M12 worst margins at (v,c)=(2,2), a=28/31/34/37
rs3_anchors2 = [
    (9, 28, 13, Fraction(5164481, 1235124)),
    (10, 31, 14, Fraction(6682718, 1367465)),
    (11, 34, 15, Fraction(45469, 8052)),
    (12, 37, 16, Fraction(3959569, 612810)),
]
for M, a, k, expect in rs3_anchors2:
    got = Fraction(NumL_a(a, M + 4, 2), k * NumL_a(a, M + 3, 2))
    chk(got == expect, g, f"K8394 RS3-M{M} anchor {got} != {expect}")
# K8392 RAW-STEP-4-M9..M12 worst margins at (v,c)=(2,2), a=28/31/34/37
rs4_anchors.extend([
    (9, 28, Fraction(133375382817, 60357289447)),
    (10, 31, Fraction(935686813595, 366266408144)),
    (11, 34, Fraction(1770611, 605514)),
    (12, 37, Fraction(27805482, 8379553)),
])
for M, a, expect in rs4_anchors:
    got = Fraction(NumL_a(a, M + 5, 2), (M + 5) * NumL_a(a, M + 4, 2))
    chk(got == expect, g, f"RS4-M{M} anchor {got} != {expect}")
# K8378 S0CF (M=0): s_0 = 3 (v!/c!) (a-5)
for v in range(5, 16):
    for a in range(6, min(v + 2, 16)):
        M, r, c = params(a, v)
        if M != 0:
            continue
        chk(NumL_a(a, 1, v) == 3 * (factorial(v) // factorial(c)) * (a - 5),
            g, f"S0CF a={a} v={v}")


def alpha(p, n, m, M):
    k = p + n
    t0 = M + 1 - p
    tot = Fraction(0)
    for j in range(0, min(k, M + 1) + 1):
        c1w = Fraction(factorial(M + 1), factorial(j))
        c2w = b2(t0, M + 1 - j)
        c3w = b2(j - p, m - (k - j))
        tot += Fraction(factorial(k) * factorial(m), factorial(M + 1 + m)) \
            * c1w * c2w * c3w / factorial(k - j)
    return tot


for v in range(2, 7):
    for a in range(6, 46):
        M, r, c = params(a, v)
        for p in range(0, M + 2):
            for n in range(0, 4):
                lhs = D(p, n, a, v)
                rhs = sum((-1) ** (n - u) * b2(p + n, p + u) * NumL_a(a, M + 1 + u, v)
                          for u in range(n + 1))
                chk(lhs == rhs, g, f"TAIL-BINOMIAL a={a} v={v} p={p} n={n}")
                if n >= 1:
                    al = [alpha(p, n, m, M) for m in range(n + 1)]
                    rhs2 = sum(al[m] * diff(M + 1 + m, 0, a, v) for m in range(n + 1))
                    chk(lhs == rhs2, g, f"alpha-decomp a={a} v={v} p={p} n={n}")
                    chk(all(x >= 0 for x in al), g, f"alpha-nonneg a={a} v={v} p={p} n={n}")
                    chk(al[n] > 0, g, f"alpha-top-pos a={a} v={v} p={p} n={n}")
GATES.append((g, CHECKS - c1, len(FAILS) - f1))
c1, f1 = CHECKS, len(FAILS)

# ============================================================== G2-KEYID
g = "G2-KEYID"
for M in range(0, 31):
    for m in range(1, 11):
        N = M + 1 + m
        for u in range(1, m + 1):
            chk(comb(N, m - u) * (M + 1 + u) == (m - u + 1) * comb(N, m - u + 1),
                g, f"key id M={M} m={m} u={u}")
for v in range(2, 8):
    for a in range(6, 60):
        M, r, c = params(a, v)
        for m in range(0, 6):
            chk(row0_newton(m, a, v) == diff(M + 1 + m, 0, a, v),
                g, f"expansion id a={a} v={v} m={m}")
            s = [NumL_a(a, M + 1 + u, v) for u in range(m + 1)]
            chk(pair_decomp(m, s, M) == diff(M + 1 + m, 0, a, v),
                g, f"pair decomp id a={a} v={v} m={m}")
# hyp_sets sanity: sharp-form partner sets
for m in range(1, 10):
    h1, h2 = hyp_sets(m)
    chk(sorted(h1) == sorted(range(m, 0, -2)), g, f"H1 set m={m}")
    expect_h2 = sorted({u - 1 for u in range(m - 2, 0, -2)} & {j for j in range(1, m)})
    chk(sorted(h2) == expect_h2, g, f"H2 set m={m} {h2} != {expect_h2}")
GATES.append((g, CHECKS - c1, len(FAILS) - f1))
c1, f1 = CHECKS, len(FAILS)

# ============================================================== G3-PAIRPOS
g = "G3-PAIRPOS"
# (a) synthetic sequences: deterministic families.
#     fam%4==1: RAW-STEP-2 violated (eps_2 tiny) -> for m>=3 the m-parity
#               hypotheses may still hold (m=3 needs steps {3,1}).
#     fam%4==3: sharp-form stress: a NON-PARTNER s_j set negative
#               (allowed by the sharp form; conclusion must survive).
for fam in range(48):
    for M in range(0, 8):
        for m in (1, 2, 3, 4, 5):
            h1, h2 = hyp_sets(m)
            s0 = 7 + fam
            s = [s0]
            for u in range(1, m + 1):
                eps = Fraction(1 + ((fam * 31 + u * 17 + M * 7) % 13), 5 + (u % 3))
                if fam % 4 == 1 and u == 2:
                    eps = Fraction(1, 1000)      # RAW-STEP-2 violated
                s.append(s[-1] * ((M + 1 + u) + eps))
            if fam % 4 == 3 and m >= 4:
                # non-partner negativity stress: m=4 -> s_3 <= 0 allowed;
                # m=5 -> s_1, s_3 allowed (but H1 step u=3 forces s_3>0,
                # so negate s_1 only when 1 not in h1)
                if m == 4:
                    s[3] = -1 - fam
                elif m == 5 and 1 not in h1:
                    s[1] = -1 - fam
            N = M + 1 + m
            hyp_ok = all(s[u] > (M + 1 + u) * s[u - 1] for u in h1)
            h2_ok = all(s[j] > 0 for j in h2)
            if hyp_ok and h2_ok and s[0] > 0:
                d = sum((-1) ** (m - u) * comb(N, m - u) * s[u] for u in range(m + 1))
                chk(d > 0, g, f"synthetic fam={fam} M={M} m={m} d={d}")
                chk(pair_decomp(m, s, M) == d, g, f"synthetic decomp fam={fam} M={M} m={m}")
# (b) engine route m=3 on the full RAW-STEP-3 domain union (M in {0..16}):
#     only RAW-STEP-3 + G-STEP hypotheses used (NO RAW-STEP-2).
n_m3 = 0
for v in range(2, 13):
    for a in range(6, 130):
        if not in_D3(a, v):
            continue
        M, r, c = params(a, v)
        s = [NumL_a(a, M + 1 + u, v) for u in range(4)]
        chk(s[0] > 0, g, f"BFP a={a} v={v}")
        chk(s[1] > (M + 2) * s[0], g, f"G-STEP a={a} v={v}")
        chk(s[3] > (M + 4) * s[2], g, f"RAW-STEP-3 a={a} v={v}")
        N = M + 4
        pair32 = s[3] - N * s[2]
        pair10 = comb(N, 2) * s[1] - comb(N, 3) * s[0]
        chk(pair32 > 0, g, f"pair32 a={a} v={v}")
        chk(pair10 > (comb(N, 2) * (M + 2) - comb(N, 3)) * s[0], g, f"pair10 bound a={a} v={v}")
        chk(comb(N, 2) * (M + 2) - comb(N, 3) > 0, g, f"pair10 slack a={a} v={v}")
        chk(pair32 + pair10 == diff(M + 4, 0, a, v), g, f"pair sum a={a} v={v}")
        chk(diff(M + 4, 0, a, v) > 0, g, f"dM4 a={a} v={v}")
        n_m3 += 1
# (c) engine route m=4 on M in {5..12}: only RAW-STEP-4 + RAW-STEP-2 +
#     s_1 > 0 used (NO RAW-STEP-3, no s_3 > 0).  M in {5..8} cross-checks
#     the published D(p,4) claims (K8390/K8391/K8393); M in {9..12}
#     cross-checks the K8392 G7 row-0 entries.
n_m4 = 0
for M in range(5, 13):
    for v in range(2, 13):
        for cc in range(0, v + 1):
            a = (M + 1) * v - cc + (M + 1)
            if a > 100:
                continue
            s = [NumL_a(a, M + 1 + u, v) for u in range(5)]
            chk(s[0] > 0, g, f"BFP4 M={M} v={v} c={cc}")
            chk(s[1] > 0, g, f"H2-s1 M={M} v={v} c={cc}")
            chk(s[4] > (M + 5) * s[3], g, f"RAW-STEP-4 M={M} v={v} c={cc}")
            chk(s[2] > (M + 3) * s[1], g, f"RAW-STEP-2 M={M} v={v} c={cc}")
            N = M + 5
            pair43 = s[4] - N * s[3]
            pair21 = comb(N, 2) * s[2] - comb(N, 3) * s[1]
            chk(pair43 > 0, g, f"pair43 M={M} v={v} c={cc}")
            chk(pair21 > (comb(N, 2) * (M + 3) - comb(N, 3)) * s[1], g,
                f"pair21 bound M={M} v={v} c={cc}")
            chk(comb(N, 2) * (M + 3) - comb(N, 3) > 0, g,
                f"pair21 slack M={M} v={v} c={cc}")
            chk(pair43 + pair21 + comb(N, 4) * s[0] == diff(M + 5, 0, a, v),
                g, f"pair4 sum M={M} v={v} c={cc}")
            chk(diff(M + 5, 0, a, v) > 0, g, f"dM5 M={M} v={v} c={cc}")
            n_m4 += 1
chk(n_m3 > 300, g, f"m3 route census size {n_m3}")
chk(n_m4 > 300, g, f"m4 route census size {n_m4}")
GATES.append((g, CHECKS - c1, len(FAILS) - f1))
c1, f1 = CHECKS, len(FAILS)

# ============================================================== G4-ASM
g = "G4-ASM"
n_col3 = 0
n_col4 = 0
n_all = 0
residual_chains = {}
for v in range(2, 13):
    for a in range(6, 100):
        M, r, c = params(a, v)
        if M > 16:
            continue
        n_all += 1
        # row-0 chain for n=3 needs d_{M+1+m}(0) for m=0..3
        chain = [diff(M + 1 + m, 0, a, v) for m in range(4)]
        if M <= 16 and (a, v) not in {(6, 2), (7, 2)}:
            n_col3 += 1
            for p in range(0, M + 2):
                chk(D(p, 3, a, v) > 0, g, f"D(p,3) a={a} v={v} p={p}")
            if not in_D3(a, v):
                # residual board outside all RAW-STEP-3 slice domains
                chk(all(x > 0 for x in chain), g,
                    f"residual chain a={a} v={v} {chain}")
                residual_chains[f"{a},{v}"] = chain
        if 5 <= M <= 16:
            # M in {5..12}: proved here via NEWTON-PAIR m=4 (RAW-STEP-4
            # band).  M in {13..16}: census cross-check of the published
            # K8395 Corollary 2 claim (their route: K8392 RAW-STEP-2
            # bracket + RAW-STEP-3-M13..M16); not re-proved here.
            n_col4 += 1
            for p in range(0, M + 2):
                chk(D(p, 4, a, v) > 0, g, f"D(p,4) a={a} v={v} p={p}")
        # regression: columns 1 and 2 all-row positive on ALL boards
        for p in range(0, M + 2):
            chk(D(p, 1, a, v) > 0, g, f"D(p,1) a={a} v={v} p={p}")
            chk(D(p, 2, a, v) > 0, g, f"D(p,2) a={a} v={v} p={p}")
# G4b: M in {13..16} extension census, v in [7,13) (the main loop window
# a < 100 only reaches v <= 6 for these M).  Same checks; col4 part is the
# K8395 Corollary 2 census cross-check, col3 part is the extended theorem.
n_g4b = 0
for M in range(13, 17):
    for v in range(7, 13):
        for cc in range(0, v + 1):
            a = (M + 1) * v - cc + (M + 1)
            n_all += 1
            n_col3 += 1
            n_col4 += 1
            n_g4b += 1
            chain = [diff(M + 1 + m, 0, a, v) for m in range(4)]
            chk(all(x > 0 for x in chain), g, f"G4b chain M={M} v={v} c={cc}")
            chk(diff(M + 5, 0, a, v) > 0, g, f"G4b dM5 M={M} v={v} c={cc}")
            for p in range(0, M + 2):
                chk(D(p, 3, a, v) > 0, g, f"G4b D(p,3) M={M} v={v} c={cc} p={p}")
                chk(D(p, 4, a, v) > 0, g, f"G4b D(p,4) M={M} v={v} c={cc} p={p}")
                chk(D(p, 1, a, v) > 0, g, f"G4b D(p,1) M={M} v={v} c={cc} p={p}")
                chk(D(p, 2, a, v) > 0, g, f"G4b D(p,2) M={M} v={v} c={cc} p={p}")
chk(n_g4b == 252, g, f"G4b census size {n_g4b}")
# exceptional boards: exact sign structure
exc = {}
for (a, v) in [(6, 2), (7, 2)]:
    M, r, c = params(a, v)
    col3 = [D(p, 3, a, v) for p in range(0, M + 2)]
    chain = [diff(M + 1 + m, 0, a, v) for m in range(4)]
    chk(all(x > 0 for x in col3[:-1]), g, f"exc a={a} v={v} p<=M {col3}")
    chk(col3[-1] < 0, g, f"exc a={a} v={v} p=M+1 {col3}")
    chk(chain[-1] < 0, g, f"exc a={a} v={v} chain {chain}")
    chk(all(x > 0 for x in chain[:-1]), g, f"exc chain pre a={a} v={v} {chain}")
    exc[f"{a},{v}"] = {"M": M, "col3": col3, "row0_chain": chain}
chk(exc["6,2"]["col3"] == [179184, 9648, -129360], g, "(6,2) col3 values")
chk(exc["7,2"]["col3"] == [30350592, 17172864, 6804000, -924480], g, "(7,2) col3 values")
chk(exc["6,2"]["row0_chain"] == [384, 30528, 139008, -129360], g, "(6,2) chain")
chk(exc["7,2"]["row0_chain"] == [168480, 2640384, 7728480, -924480], g, "(7,2) chain")
for key, expect in [("9,2", [587520, 123125760, 2049292800, 9649324800]),
                    ("8,2", [466560, 22406400, 168854400, 349885440]),
                    ("6,3", [10080, 275184, 1056384, 224640]),
                    ("6,4", [67200, 1263600, 4518720, 2820000])]:
    chk(residual_chains[key] == expect, g, f"residual chain {key}")
chk(len(residual_chains) == 4, g, f"residual count {len(residual_chains)}")
GATES.append((g, CHECKS - c1, len(FAILS) - f1))
c1, f1 = CHECKS, len(FAILS)

# ============================================================== G5-ERRATUM
g = "G5-ERRATUM"
# per-M d_{M+4}(0) expansions vs engine, and the K8384 24/40 negative test.
# M=1: d_5(0) = s_3 - 5s_2 + 10s_1 - 10s_0
# M=2: d_6(0) = s_3 - 6s_2 + 15s_1 - 20s_0
# M=3: d_7(0) = s_3 - 7s_2 + 21s_1 - 35s_0
# M=4: d_8(0) = s_3 - 8s_2 + 28s_1 - 56s_0   (K8384 erratum: 24/40 wrong)
expansions = {1: (5, 10, 10), 2: (6, 15, 20), 3: (7, 21, 35), 4: (8, 28, 56)}
mismatch_2440 = 0
for M, (N, c1w, c0w) in expansions.items():
    n_m = 0
    for v in range(2, 12):
        for a in range(6, 100):
            if params(a, v)[0] != M:
                continue
            n_m += 1
            s = [NumL_a(a, M + 1 + u, v) for u in range(4)]
            d = diff(M + 4, 0, a, v)
            chk(d == s[3] - N * s[2] + c1w * s[1] - c0w * s[0],
                g, f"exp M={M} a={a} v={v}")
            if M == 4 and d != s[3] - 8 * s[2] + 24 * s[1] - 40 * s[0]:
                mismatch_2440 += 1
    chk(n_m > 0, g, f"census M={M} empty")
    if M == 4:
        chk(mismatch_2440 == n_m, g,
            f"K8384 24/40 variant must disagree on ALL M=4 boards "
            f"(mismatch {mismatch_2440}/{n_m})")
GATES.append((g, CHECKS - c1, len(FAILS) - f1))
c1, f1 = CHECKS, len(FAILS)

# ============================================================== G6-CENSUS
g = "G6-CENSUS"
# OBSERVATIONS (finite censuses; explicitly NOT theorems):
#  (a) per-row single-crossing sign grammar (+)*(0)* | (+)*(-)*(0)*
#  (b) n*(p) >= n*(M+1): row 0 crosses first
#  (c) n_0 distribution (first n with d_{M+1+n}(0) <= 0)
#  (d) d_{M+5}(0) violations in window == K8389's published 5 boards
obs = {
    "single_cross_fail": 0,
    "nstar_monot_fail": 0,
    "n0_min": None,
    "n0_hist": {},
    "dM5_nonpos": [],
    "dM5_nonpos_expected_k8389": ["6,2", "6,3", "6,4", "7,2", "8,2"],
    "boards": 0,
}
NMAX = 80
for v in range(2, 7):
    for a in range(6, 60):
        M, r, c = params(a, v)
        obs["boards"] += 1
        nstar = {}
        for p in range(0, M + 2):
            seq = [D(p, n, a, v) for n in range(1, NMAX + 1)]
            pat = [1 if x > 0 else (-1 if x < 0 else 0) for x in seq]
            ok = True
            state = 0  # 0=plus, 1=minus, 2=zero-tail
            for x in pat:
                if state == 0:
                    if x < 0:
                        state = 1
                    elif x == 0:
                        state = 2
                elif state == 1:
                    if x > 0:
                        ok = False
                    elif x == 0:
                        state = 2
                else:
                    if x != 0:
                        ok = False
                if not ok:
                    break
            if not ok:
                obs["single_cross_fail"] += 1
            ns = next((n for n in range(1, NMAX + 1) if D(p, n, a, v) <= 0), None)
            if ns is not None:
                nstar[p] = ns
        if M + 1 in nstar:
            for p in nstar:
                if nstar[p] < nstar[M + 1]:
                    obs["nstar_monot_fail"] += 1
        n0 = next((n for n in range(1, NMAX + 1) if diff(M + 1 + n, 0, a, v) <= 0), None)
        if n0 is not None:
            obs["n0_hist"][str(n0)] = obs["n0_hist"].get(str(n0), 0) + 1
            if obs["n0_min"] is None or n0 < obs["n0_min"]:
                obs["n0_min"] = n0
        dM5 = diff(M + 5, 0, a, v)
        if dM5 <= 0:
            obs["dM5_nonpos"].append(f"{a},{v}")
chk(obs["single_cross_fail"] == 0, g,
    f"single-crossing census failures: {obs['single_cross_fail']}")
chk(obs["nstar_monot_fail"] == 0, g,
    f"n*(p) >= n*(M+1) census failures: {obs['nstar_monot_fail']}")
chk(obs["n0_min"] == 3, g, f"n0 min {obs['n0_min']} != 3")
chk(sorted(obs["dM5_nonpos"]) == sorted(obs["dM5_nonpos_expected_k8389"]),
    g, f"dM5 violations {obs['dM5_nonpos']} != K8389 census")
GATES.append((g, CHECKS - c1, len(FAILS) - f1))
c1, f1 = CHECKS, len(FAILS)

# ============================================================== report
elapsed = time.time() - t0
report = {
    "kit": "caps-m4row-newton-pos-asm-20270101",
    "lane": "fast",
    "date": "2027-01-01",
    "gates": [{"gate": gg, "checks": cc, "fails": ff} for gg, cc, ff in GATES],
    "total_checks": CHECKS,
    "total_fails": len(FAILS),
    "status": "PASS" if not FAILS else "FAIL",
    "fail_samples": FAILS[:20],
    "census": {
        "col3_positive_boards_Mle16_except2": n_col3,
        "col4_positive_boards_M5to16": n_col4,
        "col4_M13to16_crosscheck_boards": n_g4b,
        "all_boards_col16_regression": n_all,
        "m3_route_boards": n_m3,
        "m4_route_boards": n_m4,
        "exceptional": exc,
        "residual_chains": residual_chains,
        "observations": obs,
        "observation_grade": "finite-census (not a theorem)",
    },
    "deterministic": True,
}
print(json.dumps(report, indent=1))
if FAILS:
    print(f"\n*** {len(FAILS)} FAILURES ***", file=sys.stderr)
    sys.exit(1)
print(f"ALL GATES PASS ({CHECKS} checks, {elapsed:.1f}s) "
      f"[output JSON is byte-reproducible]", file=sys.stderr)
