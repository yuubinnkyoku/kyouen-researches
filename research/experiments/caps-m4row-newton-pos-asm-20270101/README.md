# caps-m4row-newton-pos-asm-20270101

Lemma NEWTON-PAIR (sharp form) and the beyond-column assembly
(K8398, fast lane).  This kit states and proves the GENERAL
assembly lemma that converts RAW-STEP-k slices into row-0 Newton
positivity, gives the complete all-boards classification of the
third beyond column through M <= 16 (with exactly two named
exceptions), and independently cross-checks the published
assembly claims of K8390/K8391/K8392/K8393 and the D(p,4)
band claim of K8395 Corollary 2 on an independent engine.

Notation as in K8365/K8384/K8387: s_u = NumL_a(a, M+1+u, v),
M = floor((a-1)/(v+1)), r = (a-1) mod (v+1), c = v-r,
D(p,n) = d_{p+n}(M+1-p), and
    d_{M+1+m}(0) = sum_{u=0}^{m} (-1)^{m-u} C(M+1+m, m-u) s_u
is the row-0 Newton entry (K8365 TAIL-BINOMIAL).

## (1) Lemma NEWTON-PAIR, sharp form (universal; hand proof in the
## script docstring, machine-checked here)

M >= 0, m >= 1, N = M+1+m.  Hypotheses:

    (H0) s_0 > 0;
    (H1) s_u > (M+1+u) s_{u-1}  for u in {m, m-2, m-4, ...} cap [1,m]
         (only RAW-STEPs with the SAME PARITY as m, up to m);
    (H2) s_j > 0 for j in {m-3, m-5, ...} cap [1, m-3]
         (positivity only of the partners of NON-TOP pairs; empty
         for m <= 3; for m=4 it is just s_1 > 0).

Then d_{M+1+m}(0) > 0.  Proof: group the alternating sum into
pairs (u, u-1), u = m, m-2, ...; since u = m (mod 2) every pair
carries sign +1; the exact identity
C(N, m-u)(M+1+u) = (m-u+1) C(N, m-u+1)
turns (H1) into pair(u) > (m-u) C(N, m-u+1) s_{u-1} >= 0, strict
(the top pair u=m is (H1) itself; u<m has m-u >= 2 and (H2));
an even m leaves +C(N,m) s_0 > 0 by (H0).

PARITY SHARPENING: d_{M+1+m}(0) > 0 needs RAW-STEP-k only for
k = m (mod 2), k <= m:

    m=1: G-STEP only;          m=2: RAW-STEP-2 only;
    m=3: RAW-STEP-3 + G-STEP only (NO RAW-STEP-2);
    m=4: RAW-STEP-4 + RAW-STEP-2 + s_1 > 0 only (NO RAW-STEP-3,
         and s_3 > 0 is NOT needed -- the reason the K8392 row-0
         order-4 entries are unconditional on M in {9..12} even
         before RAW-STEP-3-M9..M12 landed);
    m=5: RAW-STEP-5 + RAW-STEP-3 + G-STEP + s_2 > 0 (NO RAW-STEP-4).

This generalizes the per-M ad hoc G7 assemblies of K8381..K8384
(m=3, whose auxiliary inequalities s_1>s_0, 3s_1>4s_0, 3s_1>5s_0
are all implied by G-STEP -- the "conditional" records were
unconditional from the start), K8387/K8388/K8393 (m=3) and
K8390/K8391/K8392 (m=4).  Every FUTURE RAW-STEP-k slice converts
automatically (e.g. column 4 on M in {9..12} followed
mechanically once K8394 landed; the 0415z lane's all-M
B=0-region scope claim will likewise convert on arrival).

## (2) Corollary ROW0-LADDER (independent cross-check of the
## published per-M G7 sections)

For ALL boards (v >= 2, all c) with M in {5..12}: d_{M+5}(0) > 0.
NEWTON-PAIR m=4 with (H1) = RAW-STEP-4-M5..M12 (K8390/K8391/K8392,
full slices) + RAW-STEP-2 (all M), (H2) = s_1 > 0 (G-STEP),
(H0) = BFP-ALL (K8362).  The instances were recorded per-M in the
G7 sections of K8390/K8391/K8392; this kit reproduces them
uniformly through the lemma and cross-checks on the census (G3c,
485 boards).  The M in {1,2} violation boards of the K8389 census
are exactly the 5 boards with d_{M+5}(0) <= 0 in our window
(cross-checked in G6).

## (3) Corollary BEYOND-COL4 (independent cross-check of the
## K8393 claim; band extension cross-checked)

For ALL boards (v >= 2, all c) with M in {5..12}: D(p,4) > 0
for every p in [0, M+1].  Row-0 Newton entries m=0..4 all > 0
(m=0 BFP-ALL; m=1 G-STEP; m=2 RAW-STEP-2 all M; m=3 RAW-STEP-3
full slices M in {5..8}: K8387/K8388/K8393, + G-STEP; m=4 (2)),
then K8365 ROW-0-DOMINANCE(i) with n=4.  K8393 records this
consequence; our route is an independent engine + assembly
cross-check (G3c/G4, 325 boards).  K8394 (RAW-STEP-3-M9..M12) and
K8395 (RAW-STEP-3-M13..M16) extend the same assembly; K8395
Corollary 2 publishes D(p,4) all-row positive unconditional on
the whole band M in {5..16}.  The M in {13..16} part is NOT
re-proved here (its m=4 row-0 entry routes through the K8392
RAW-STEP-2 bracket, not NEWTON-PAIR); this kit cross-checks it
on the census with 0 violations (G4/G4b, 352 boards, v in
[2,13) all c), including d_{M+5}(0) > 0 on every M in {13..16}
window board.

## (4) Theorem BEYOND-COL3-COMPLETE (main; NEW on main)

For ALL boards (v >= 2, a >= 6) with M <= 16 and (a,v) not in
{(6,2), (7,2)}: D(p,3) > 0 for all p in [0, M+1].  On the two
exceptional boards: D(p,3) > 0 for p in [0,M] and D(M+1,3) < 0
(row 0 crosses at n_0 = 3; D(M+1,3) = -129360 resp. -924480;
every other row is positive at n = 3; the row-0 chains are
[384, 30528, 139008, -129360] resp.
[168480, 2640384, 7728480, -924480]).

Proof: row-0 entries m=0..3 via BFP-ALL, G-STEP, RAW-STEP-2,
NEWTON-PAIR m=3 (RAW-STEP-3 + G-STEP only).  RAW-STEP-3 domains:
M in {0..4} slices (K8380..K8384) + FULL slices M in {5..16}
(K8387/K8388/K8393/K8394/K8395).  The 6 boards with M <= 4 lying
OUTSIDE all published slice domains are handled directly -- and
this is the part no previous item covers: (9,2), (8,2), (6,3),
(6,4) have the full row-0 chain positive (exact values recorded
and pinned in G4), so column 3 is all-row positive there; (6,2),
(7,2) have d_{M+4}(0) < 0 and their column-3 sign structure is
verified entry by entry.  The residual set is EXACTLY these 6
boards structurally: M=0 is automatic (v >= 5); M in {3..16}
slices are full; the M=1 slice (a >= 7) misses only a=6, i.e.
(6,2),(6,3),(6,4); the M=2 slice (v >= 3) misses only v=2, i.e.
(7,2),(8,2),(9,2).  (The extension from M <= 12 to M <= 16 uses
K8395's RAW-STEP-3-M13..M16; the residual analysis is unchanged
because the M in {13..16} slices are full.)

SCOPE NOTE: the consequences "D(p,3) all-row positive for
M in {0..8}" (K8387/K8388/K8393), "...{0..12}" (K8394) and
"...{0..16}" (K8395 Corollary 1) are valid on the union of the
proved slice domains; the residual boards above were outside
every slice, and 2 of the 6 genuinely fail at p = M+1.  The
full-quantifier statement over ALL boards with M <= 16 is
exactly this theorem: positive everywhere except the two named
exceptions.  The two exceptions are the ONLY boards in the
window where any row-0 Newton entry of order <= 3 is negative,
and they coincide with the n_0 = 3 minimum of the crossing
census (G6).

## (5) Independent confirmation of the K8384-G7 erratum

The K8384-G7 erratum (first recorded in K8387, which also updated
the K8384 item) states the correct M=4 row-0 identity
    d_8(0) = s_3 - 8*s_2 + 28*s_1 - 56*s_0
(C(8,2)=28, C(8,3)=56), not "s_3-8*s_2+24*s_1-40*s_0".  This kit
INDEPENDENTLY reproduces both directions on the M=4 census:
the 28/56 identity holds on every board, and the 24/40 variant
disagrees with the engine on ALL of them (negative test, G5).
The K8381/K8382/K8383 expansions (10/10, 15/20, 21/35) are
confirmed correct.  The engine here is the K8377 implementation,
cross-anchored in G1 against 19 published margins (K8381..K8384,
K8379, K8387/K8388, K8393, K8394, K8389/K8390/K8391, K8392), so the
confirmation is engine-independent of the K8387 kit.

## (6) Observations (finite censuses, NOT theorems; G6 output
## marks the grade)

- Single-crossing sign grammar per row, (+)*(0)* | (+)*(-)*(0)*
  (zeros only as the polynomial-degree tail; "no crossing" is a
  valid outcome), over v in [2,6], a in [6,59], n <= 80:
  0 violations in 2,294 board-rows (270 boards).
- n*(p) >= n*(M+1) (row 0 crosses first): 0 violations.
- n_0 distribution: minimum 3, attained exactly at (6,2),(7,2);
  loose growth n_0 ~ a/2+1 at v=2.
- d_{M+5}(0) violations in the window are exactly K8389's
  published five boards (independent cross-check).
The RAW-STEP-4/5/6 hold-rate landscape is K8389's result and is
not duplicated here.

## KIT

scripts/verify_newton_pos_asm.py -- stdlib only, exact
integer/Fraction arithmetic, fail-closed, deterministic (a
re-run reproduces the output JSON byte-exactly; only elapsed
time varies, reported on stderr).  6 gates, 89,473 checks,
0 failures, ALL GATES PASS (~182 s):

  G1-REG    20,681  zero window, 19 published margin anchors
                    (K8381..K8384, K8379, K8378 S0CF, K8387/K8388
                    RS3-M5/M6, K8393 RS3-M7/M8, K8394 RS3-M9..M12,
                    K8389/K8390/K8391 RS4-M5..M8, K8392
                    RS4-M9..M12), TAIL-BINOMIAL
                    identity, ROW-0-DOMINANCE alpha decomposition
                    (alpha >= 0, alpha top > 0)
  G2-KEYID   5,611  key binomial identity (exhaustive M<=30,
                    m<=10), expansion identity, pairing
                    decomposition identity, sharp-form hypothesis
                    index sets
  G3-PAIRPOS 17,311 synthetic pairing families (incl.
                    RAW-STEP-2-violating families for m=3 and
                    sharp-form stress with a non-partner s_j < 0),
                    engine route m=3 on the full RAW-STEP-3 domain
                    union M in {0..16} (1,138 boards; only
                    RAW-STEP-3 + G-STEP used), engine route m=4
                    on M in {5..12} (485 boards; only RAW-STEP-4 +
                    RAW-STEP-2 + s_1 > 0 used, NO RAW-STEP-3,
                    no s_3 > 0)
  G4-ASM    45,564  D(p,3) > 0 on all M <= 16 boards except the two
                    exceptions (1,191 boards), residual chains
                    pinned, exception sign structure pinned,
                    D(p,4) > 0 on M in {5..16} (808 boards; the
                    M in {13..16} part is the census cross-check
                    of the published K8395 Corollary 2, incl.
                    d_{M+5}(0) > 0 on all 252 G4b boards),
                    D(p,1)/D(p,2) > 0 regression on all boards in
                    window
  G5-ERRATUM   302  per-M d_{M+4}(0) expansions vs engine
                    (M=1: 10/10, M=2: 15/20, M=3: 21/35,
                    M=4: 28/56) + negative test: the K8384 24/40
                    variant disagrees on ALL M=4 boards
  G6-CENSUS      4  observation gates (single crossing, n*
                    monotonicity, n_0 min, d_{M+5}(0) cross-check
                    vs K8389)

Run: python3 scripts/verify_newton_pos_asm.py
(stdout: the JSON record; stderr: pass/fail line).
Output record: output/newton_pos_asm_verification.json.

check.py / build.py not run (PC unreachable in this session).
The 11x11 empty board remains UNKNOWN; no verdicts consumed; all
rows adoption-pending scratch; WIN/LOSS adjudication is the chain
owner's exclusive prerogative.
