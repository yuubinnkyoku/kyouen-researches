# caps-m4row-t15exact-xcheck-20270101 (K8457)

INDEPENDENT CROSS-VERIFICATION of Theorem T15-EXACT (K8451,
published by the 1445z lane at commit 7819dbf2, 2027-01-01
15:06:11Z).  The 1500z lane derived T15-EXACT concurrently and
independently (from the K8450 k=15 peek forecast, before fetching
the 1445z publication) and generated this fully independent
verification kit.  Cross-check results:

1. The published K8451 kit
   (research/experiments/caps-m4row-t15exact-20270101/) was
   fetched and re-executed by this lane: script sha256
   65cde5d9f8aca4d6112ab7eb99f35578d93fc7318b818b2d861e1cc19322da8a
   matches its MANIFEST, and its output reproduces byte-exactly
   (all_pass true, 88,532 checks, md5
   bc5c32659aa54198a4b5e221260bcc5b).
2. Every shared mathematical pin agrees between the two
   independently derived kits: all d15 exception values
   (d15(16,1), d15(16,2), d15(17,1), d15(18,1), d15(19,1)),
   the k=16 peek pins (d16(17,1), d16(17,2), d16(18,1),
   d16(18,2), d16(19,1), d16(19,2), d16(20,1), d16(20,2)),
   Q15 lead 3*15^15*(a-5), a0(15)=40, TT-POS-T15 uniform base 17,
   exception (16,15) at s_min=14, w(16)=3.
3. This lane's own kit (below) passes all its gates
   independently: 89,324 checks, md5
   5c6a28b27ad660439efedfea33b30358.

Two lanes, two kits, one theorem: double independent
derivation with full pin agreement.

---

Theorem T15-EXACT: complete zero set of d_15(0)|(a,v). Fast lane,
2027-01-01 (1500z session).  Second k with a THREE-row near-diagonal
exception band - and the FIRST k whose band width was known in
advance (the K8450 k=15 peek, now proved).

## Theorem T15-EXACT (universal, hand proof)

    (1) For all integers a >= 16, v >= 0:
        d_15(0)|(a,v) = 0  <=>  0 <= v <= (a-16)//15.
        For a >= 19 the value is strictly positive outside that band.
    (2) a = 16 exception (exception row 1, a=k+1 shape, 11th
        consecutive proven instance):
        d_15(0)|(16,0) = 0;  d_15(0)|(16,1) = -36227164699934208000;
        d_15(0)|(16,2) = -7721807769630130176000;  d_15(0)|(16,v) > 0
        for v >= 3.
    (3) a = 17 exception (exception row 2, a=k+2 shape, 7th
        consecutive proven instance after k=10,11,12,13,14,15->14):
        d_15(0)|(17,0) = 0;  d_15(0)|(17,1) =
        -887169141124890624000 < 0;  d_15(0)|(17,v) > 0 for v >= 2.
    (4) a = 18 exception (exception row 3, a=k+3 shape, SECOND
        negative a=k+3 row after k=14):
        d_15(0)|(18,0) = 0;  d_15(0)|(18,1) =
        -7477225293617823744000 < 0;  d_15(0)|(18,v) > 0 for v >= 2.
        The a=k+4 row is CLEAN: d_15(19,1) =
        305482708351018598400000 > 0 (pinned in G5).  At k=15 the
        near-diagonal exception band is exactly the THREE rows
        a=k+1, a=k+2, a=k+3 - the second k with a three-row band,
        exactly as the K8450 k=15 peek forecast.

This extends the t=0 column to k = 15: with K8409 (k=2), K8411
(k=3), K8413 (k=4), K8414 (k=5), K8418 (k=6), K8420 (k=7), K8424
(k=8), K8426 (k=9), K8428 (k=10), K8431 (k=11), K8433 (k=12),
K8437 (k=13), K8450 (k=14), the column is now exactly resolved
for all k <= 15.  The a=k+1 row keeps its two-negative-point shape
(11th consecutive proven instance) and the a=k+2 row its single
negative point at v=1 (7th consecutive instance).  The a=k+3 row
is NEGATIVE for the second consecutive k (d_15(18,1) < 0),
confirming the K8437 BANDWIDTH law w(15) = 3 (finite census w=3
for k in [14,17]) as a second proved instance.

THRESHOLD: the out-regime certificate base is a >= 40 = a0(15),
exactly the K8422 THRESH-FLIP value floor(ln 15/ln(15/14))+1 = 40;
EIGHTH predictive consumption of K8422 THRESH-FLIP (published
bases 8/10/13/16/19/22/26/29/33/36/40 = a0(5..15), eight
consecutive predictive hits).  The certificate constant
15*14^25/15^25 = 15(14/15)^25 is exact at a = 40
(equality pinned there; exponent 25 = a0-k), and the M15 sign
scan shows negatives for a in [15,39] and none from a = 40
(probed to v < 500; first-negative drift
1,1,1,1,1,1,1,1,2,2,2,2,3,3,4,4,5,6,7,9,11,15,23,42,218).
Ninth consumption of K8419 BRACKET-DECOMP:
B15 = 105 d_13 + 910 d_12 + 4095 d_11 + 12012 d_10
    + 25025 d_9 + 38610 d_8 + 45045 d_7 + 40040 d_6
    + 27027 d_5 + 13650 d_4 + 5005 d_3 + 1260 d_2 + 195 d_1
(first bracket instance containing d_13; the d_j >= 0 re-tie
starts at a = 18 because of K8450's THREE exception rows for
d_14 (a=15,16,17) and K8437's two rows for d_13 (a=14,15) - the
two-row skip structure moved one k up again,
d_11 -> d_12 -> d_13; the theorem's use needs only a >= 40).

Component lemma TT-POS-T15 (extends K8407/K8426/K8428/K8431/K8433/
K8437/K8450 TT-POSITIVITY to t = 15, same threshold-substitution
method): for all integers a >= 16, v >= 0, NumL(15)|(a,v) = 0 iff
v <= (a-16)//15 and NumL(15) > 0 beyond.  Proof: s := 15v-(a-15);
P_15(a,s) := 15^14 Q_15(a,(a-15+s)/15) has degree 14 in s with
integer coefficients C15_i(a) (deg_a = 15-i); every C15_i has an
all-nonnegative Taylor certificate at a = 17 (positive constant
term; per-coefficient minimal bases range over {16,17}, the
uniform base 17 dominates - the same t+2 pattern as t=14's base
16), so P_15 > 0 for all integers a >= 17, s >= 0; the single
exception (a,t) = (16,15) is closed by an all-positive Taylor
certificate of P_15(16, 14+w) at s_min = 14 (v = 1 gives s = 14).
W_15 > 0 beyond the threshold.

T-FACTOR t=15 (K8423 tie-in): for t=15 the corrected lower limit
max(0,min(4-t,a-t)) = 0 always, so Q* == Q_pub; the identity
NumL(15) = W_15 Q_15 holds for all a >= 15 (machine-complete in
G1, including the t=a borderline a=15, outside the K8423 UNIV
scope t <= a-1), and fails as an identity for all a in {2..14}
(finite observation; a=14 v=0 is a coincidental single-point
match).  Q15 lead 1313681671142578125(a-5) = 3*15^15*(a-5) is the
K8417 Q-LEAD t=15 instance.

## Proof (hand, universal; d_15 = NumL(15) - 15NumL(14)
          + 105NumL(13) - 455NumL(12) + 1365NumL(11)
          - 3003NumL(10) + 5005NumL(9) - 6435NumL(8)
          + 6435NumL(7) - 5005NumL(6) + 3003NumL(5)
          - 1365NumL(4) + 455NumL(3) - 105NumL(2)
          + 15NumL(1), NumL(0) = 0;
          band15 = (a-16)//15, band14 = (a-15)//14,
          band13 = (a-14)//13)

(i) v <= band15 (a >= 16): DK-ZEROS k=15 (K8406) - all six
    summands of NumL(15) vanish; NumL(t) = 0 for t <= 14 by
    BOARD-ZEROS (band15 <= band_t for t <= 14).  ->  d_15 = 0.

(ii) band15 < v <= band14: NumL(1..14) = 0 (BOARD-ZEROS), so
     d_15 = NumL(15) > 0 by TT-POS-T15 (above).  (Nonemptiness is
     not used: (ii)/(iii) always partition {v > band15}; the
     regime is first nonempty at a = 29.)

(iii) v >= band14+1, a >= 40: K8419 BRACKET-DECOMP gives
     d_15 = M15 + B15 with M15 := NumL(15) - 15NumL(14) and
     B15 = 105 d_13 + 910 d_12 + 4095 d_11 + 12012 d_10
        + 25025 d_9 + 38610 d_8 + 45045 d_7 + 40040 d_6
        + 27027 d_5 + 13650 d_4 + 5005 d_3 + 1260 d_2
        + 195 d_1 >= 0
     by T13/T12/T11/T10/T9/T8/T7/T6/T5/T4/T3/T2/T1-EXACT
     (K8437/K8433/K8431/K8428/K8426/K8424/K8420/K8418/K8414/
     K8413/K8411/K8409/K8404) and T14-EXACT (K8450)
     (B15 = 0 for v <= band13, B15 >= 105 d_13 > 0 for
     v >= band13+1; the d_13 re-tie needs a >= 16 per K8437's
     a=14/a=15 exception rows and d_14 needs a >= 18 per
     K8450's a=15,16,17 rows, but the theorem's use needs only
     a >= 40).  PAIR-14-15 (14(15v-m) - 15(14v-m) = m >= 0)
     gives the product inequality
     W_15 * 14^(a-15) * (14v-a+15) >= 15^(a-15) * W_14, hence
     M15 >= W_14 G15_a(v) / (14^(a-15)(14v-a+15)),
     G15_a(v) := 15^(a-15) Q_15(v) - 15*14^(a-15)(14v-a+15) Q_14(v),
     using Q_15 > 0, Q_14 > 0, W_14 > 0, 14v-a+15 = s+1 >= 1
     (s := 14v-a+14 >= 0 iff v >= band14+1).  Lemma G15-POS (new,
     universal for a >= 40): with u = a-14+s = 14v,
     14^14 G15 = 15^(a-15) R15(a,s) - 15*14^(a-15) R14(a,s),
     R15 = 14^14 Q_15(a,u/14), R14 = 14^14 (s+1) Q_14(a,u/14),
     both degree 14 in s with integer coefficients P_i/S_i
     (deg_a <= 15 / <= 14).  For a >= 40, 15(14/15)^(a-15) <=
     15*14^25/15^25 (equality exactly at a=40) and S_i(a) > 0
     give c_i = 15^(a-15)P_i - 15*14^(a-15)S_i >=
     15^(a-15) E40_i/15^25, E40_i = 15^25 P_i - 15*14^25 S_i;
     S_i and E40_i have all-positive Taylor certificates at
     a = 40.

(iv) a in {19..39} (below the a0(15)=40 base): per-a complete
     polynomial identities, all-positive shift at v=1 for
     a in {19..30}; a in {31..39} have band15 = 1, zero set
     {0,1}, and need shift 2 - the structural K8431 a=25 /
     K8437 a=27..32 / K8450 a=29..35 precedent repeating on
     NINE slices (non-exception slices with nontrivial band
     below the base; the count grew 1 (K8428, a=21) -> 3
     (K8431, a=23..25) -> 4 (K8433, a=25..28) -> 6 (K8437,
     a=27..32) -> 7 (K8450, a=29..35) -> 9 (here, a=31..39)).
     24 small-a slices in total.

(v) a = 18 (exception row 3, second instance): p(w+2) all
     positive -> d_15(18,v) > 0 for v >= 2;  d_15(18,1) =
     -7477225293617823744000.

(vi) a = 17 (exception row 2): p(w+2) all positive ->
     d_15(17,v) > 0 for v >= 2;  d_15(17,1) =
     -887169141124890624000.

(vii) a = 16 (exception row 1): p(w+3) all positive ->
     d_15(16,v) > 0 for v >= 3;  d_15(16,1) =
     -36227164699934208000, d_15(16,2) = -7721807769630130176000.

Census (finite observation, corroborating): d_15 zero set matches
band15 exactly on a in [16,62) x v in [0,150] except the three
exception rows (derivation); the kit G5/G5X re-checks
a in [16,32) x v in [0,51] and a in [16,63) x v in [0,150].

## BANDWIDTH consumption and the k=16 peek (finite observation)

The K8437 BANDWIDTH census predicted w(15) = 3 (w=3 for k in
[14,17]); T15-EXACT proves the k=15 instance: the exception band
is exactly {a=16, 17, 18}, and a=19 (k+4) is clean.  The k=16
peek (G5 pins, finite observation - T16 candidate) shows the
pattern REPEATING at k=16:

    d_16(17,1) = -1534973196815106048000 < 0   (a=k+1, v=1)
    d_16(17,2) = -528505508433545330688000 < 0  (a=k+1, v=2)
    d_16(18,1) = -45120145698500640768000 < 0   (a=k+2, v=1)
    d_16(18,2) = 4367947900774335381504000 > 0
    d_16(19,1) = -591928583661016842240000 < 0  (a=k+3 NEGATIVE,
                                                 third consecutive k)
    d_16(19,2) = 4756518259316099369533440000 > 0
    d_16(20,1) = 11148676708836657070080000 > 0 (a=k+4 clean)

so w(16) = 3, matching the census w=3 for k in [14,17].
T16-EXACT will need THREE exception rows (a=17,18,19).  Finite
observation, NOT a universal claim.

## Verification

`scripts/verify_t15exact.py` (stdlib only, exact Fraction/integer
arithmetic, deterministic, fail-closed). 8 gates ALL PASS
(~13.2 s, 89,324 checks, byte-identical re-run, output md5
5c6a28b27ad660439efedfea33b30358):

- G1-REG: engine regression; T-FACTOR t in {2..15} per-a complete
  (t=15 new, a >= 15); Q15 closed form vs K8406 Q_poly(a,15)
  bivariate complete grid (deg_a 15, deg_v 14 -> 16x15); Q14
  re-tie (K8450 table vs Q_poly(a,14)); K8423 Qstar(t=15) ==
  Q_pub cross-tie.
- G2-BAND: regime (i) incl. six-summand vanishing mechanism.
- G3-TTPOS: Lemma TT-POS-T15 - s-substitution complete grid,
  Taylor certificates at a=17, exception (16,15) at s_min=14,
  full engine sign census a in [16,52) x v in [0,93), W15 > 0.
- G4-OUT: regime (iii) - PAIR-14-15, product inequality,
  s-decomposition (complete bivariate grids 16x15), P/S/E40
  identities, Taylor certificates at 40, exponential bound
  (equality pinned at a=40), main chain, B15 decomposition
  (two independent code paths) + d_j >= 0 re-tie (a >= 18: d_14
  has the K8450 a=15,16,17 exceptions), sub-ranges.
- G5-CENSUS: zero set exact match a in [16,32) x v in [0,51] +
  sparse; a=16/a=17/a=18 exception values; a=19 v=1 clean pin;
  k=16 census peek pins (T16 candidate incl. the a=k+3 negative
  again, w(16)=3).
- G5X-EXT: a in [16,63) x v in [0,150].
- G6-SMALL: a=16..39 explicit polynomials (per-a complete
  identities, shifted all-positive forms, exception values,
  a=31..39 zero set {0,1} structural pins).
- G7-DKX: DK-ZEROS cross-tie k in {1..15} + EXACT converse
  cross-tie k in {2..15} (k=15 skips a in {16,17,18}; k=14
  skips a in {16,17}, the K8450 exception rows inside the
  range).

Tamper 10/10 fail-closed: band, q15lead, p0lead, tay-e40, tay-s,
engine-t15, d1516, e40id, b15coeff, c15tt.

check.py/build.py not run (PC unreachable, scheduled task).
11x11 empty board UNKNOWN. Verdicts NOT consumed.
