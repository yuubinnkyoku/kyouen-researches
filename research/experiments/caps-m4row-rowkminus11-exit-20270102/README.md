# caps-m4row-rowkminus11-exit (2027-01-02, 1115z fast lane)

Stage-2 kit for the ELEVENTH-LAST en_scan row (family row k-11) of
the caps m4 threshold program (K8490 single-scalar model): the
t11 CLOSED FORM (family law j=11 member), the EXIT LAW and
canonical census, the dominance window j=14 FIRST MEASUREMENT,
and the FAMILY LAW j=14 OUT-OF-SAMPLE VERIFICATION with the
Delta_14 staircase identity.

Status: ALL PASS, 221,333 machine checks (report in
`output/rowkminus11_exit_report.json`; stdout byte-identical
across three runs, md5 `159f0f12ce5b0ad15bc8fdbc6d49949f`,
~130 s).  Provenance: blob-SHA-pinned published T35-EXACT engine
(P0, blob `3f36104fef5db16957c966242804072d8c0546fe`), X1
extended-Newton bridge (96 points, both directions, fail-closed),
published k58/59/60 prelim anatomy tables for H9.  Stake-first:
this kit was claimed in
`research/log/2027-01-02-1115z-fast-lane-caps-m4-rowkminus11-exit-stake.md`
(stake commit 6b8124d9, published before the census computation;
the frozen tables below were recorded in the discovery phase and
the kit verified them independently, fail-closed).

## Theorem chain

**H1 (t11 closed form).**

```
t_{k-11,11} = 13(k-11)(k-1)^{k-1} / (k^{k-10} * D11(k)),
D11(k) = 13k^10 + 2(k^9 + k^8 + k^7 + k^6 + k^5 + k^4
              + k^3 + k^2 + k + 1)
```

base-free, support {0..11}, degree 11 in `a` on both sides,
`ncP[0..11] > 0`; verified `k = 12..60` at three bases per k
against the engine.  `k = 12` (row 1) is the slot boundary of
the family domain (`k = j+1 = 12`).  This is the j=11 member of
the top-threshold family law (K8519/K8521; the closed form was
published as K8529 by the 1000z lane), independently
re-verified here (`c_11 = 13, e_11 = 2`, the odd-j pattern).

**H2 (increasing chain, B0inc11 table).**  For every
`k = 25..60` there is a minimal base `B0inc11(k)` with

```
t_0 < t_1 < ... < t_11
```

at EVERY base `B >= B0inc11(k)` (verified upward: `B = 11400`
for k = 25, `B = 600` for k = 26, `B = 200` for k >= 27).
Table: **11332** (k=25, the ALL-TIME RECORD SPIKE of the
program — previous record 2519 at j=10 k=23, so the record
multiplies by 4.49 in one row — with near-AP healing: the
suffix chain grows at 27, 1142, 2274, 3406, 4539, 5671, 6803,
7935, 9067, 10200, 11332, i.e. +1115 for the first step then
+1132 x7 with two +1133 steps interspersed), **534** (k=26,
near-AP healing: the pair chain completes at 28, 62, 115, 167,
220, 272, 325, 377, 430, 482, 534 — +34 then the alternating
+53/+53/+52 pattern), 285, 199, 156, 130, 113, 101, 92, 85, 79,
75, 71, 68, 64, 59, 57, 55, 51, **50 (k=44..48, a FIVE-K MINIMUM
PLATEAU)**, then rising 51, 52, ..., to **62** (k=60).  `k =
12..24` have NO chain base among the recorded bases `k+2..1000`
(discovery scan to k+2..12000): `t_11 < t_10` at EVERY base
`k+2..200` (the j=11 reversal window, consistent with the
dominance window j=11: k >= 25).  NO closed form for
`B0inc11(k)` is claimed.  (The healing profiles are recorded
discovery facts from the pre-kit discovery phase; the kit
machine-verifies B0inc11 and the upward chain.)

**H3 (dominance windows, j=14 FIRST MEASUREMENT).**  Row k-j
top dominance `t_j > t_{j-1}` holds on the kit frame
`k = 12..60` exactly from

```
j = 11: k >= 25,  j = 12: k >= 28,  j = 13: k >= 30,
j = 14: k >= 32
```

(reversal sets {12..24}, {13..27}, {14..29}, {15..31}; sign
consistent across the two recorded bases at every k — base-free
evidence, hand proof open).  With K8505 (j=3: k>=6), K8507
(j=4: k>=9), K8518 (j=5: k>=12), K8520 (j=6: k>=14), K8522
(j=7: k>=17), K8528/K8533/K8534/K8536 (j=8/9/12/13) the
shift-law table reads

```
6, 9, 12, 14, 17, 19, 21, 23, 25, 28, 30, 32
(steps +3, +3, +2, +3, +2, +2, +2, +2, +3, +2, +2)
```

The j=14 window (onset 32) is NEW and confirms the stake's
naive +2 extrapolation.  The reversal window {15..31} has 17
elements; window growth stays +1-per-j (j=11/12/13/14 windows
have 13/15/16/17 elements).

**H4 (no-tie, hand proof + machine echo).**
`k^{N+k-11} * D11(k) = 13(k-11)(k-1)^{N+k-1}` has NO integer
solutions for `k >= 12, N >= 1`.  Full hand proof below.
Machine echo: zero solutions on `k = 12..60 x N = 1..300`.

**H5 (exit law).**  Under the chain (`k >= 25`,
`B >= B0inc11(k)`), row k-11 fails exactly on

```
N < N11*(k),   N11*(k) = min{N >= 1: k^{N+k-11} D11(k)
                            > 13(k-11)(k-1)^{N+k-1}}
```

(base-free).  At the canonical bases (`B = a0(k)-2`):
exit == N11* for ALL `k = 12..60` EXCEPT `k = 15, 16, 18`
(exit = N11*+1, band-crossing, frozen failing-slot sets
[0..9], [0..6], [0..6] at the dip points N = 6, 10, 17) AND
**k = 14 where exit = N11*+2 — the FIRST +2 EXCEPTION EVER
RECORDED in the program** (j <= 10 had only +1 exceptions): at
k = 14 the canonical thresholds are fully REVERSED (row max
`t_0`), `r` crosses `t_11` at `N11* = 2`, but the band does NOT
clear in one step — at `N11*+1 = 3` only slot 0 still fails
(count 2, failing slots [0]) — and the row max `t_0` is cleared
only at `N11*+2 = 4` (TWO-STEP band-crossing; dips {2: 9, 3: 2}
with frozen failing-slot sets [0..7] and [0]).  The +1
exception shape now reads: j=8 CONTIGUOUS {11..15}, j=9
scattered {12, 14, 15, 16} with ONE hole, j=10 scattered
{13, 14, 16, 17, 21} with FOUR holes, j=11 scattered {15, 16,
18} with THREE holes inside the block region (k = 13, 17, 19..24
clean) and the +2 point k = 14 — the first row whose exception
set contains a +2 point.  Structure modes of the canonical
group: `k = 12, 13, 17, 19..28` are full-band-jump model facts
(row max `t_0`, `r(N11*)` jumps past the whole band); `k = 29,
30, 31` are t_11-max sub-chain model facts (row max is `t_11`
but canonical < B0inc11(k), so these sit outside the chain
domain yet the exit still matches); `k = 32..60` are THEOREM
INSTANCES (canonical >= B0inc11(k), the chain holds at
canonical; theorem-instance onset shifts +2 per j: 30 for
j=10, 32 for j=11).

**H6 (count-13 census).**  At the canonical bases the failing
range has count exactly 13 for all `k = 12..60` EXCEPT:

```
canonical group (dip at N11*-1, FOUR-CLUSTER):
    k = 52 (count 10 at 140), 53 (8 at 144),
    54 (7 at 148), 55 (9 at 152)
+1 group (dip at N = N11* itself):
    k = 15 (11 at 6), 16 (8 at 10), 18 (8 at 17)
+2 group (dips at N11* AND N11*+1):
    k = 14 (9 at 2, 2 at 3)
```

The canonical dips have machine-verified band membership under
the 12-slot map `count c <=> r in (t_{11-c}, t_{12-c})`:
10 <=> (t_1, t_2), 9 <=> (t_2, t_3), 8 <=> (t_3, t_4),
7 <=> (t_4, t_5), with failing slots {2..11}, {3..11}, {4..11},
{5..11} — the j=0 slot is NOT failing at the dips (j0-late
type, and here `count == len(failslots)` with NO j=0
double-count, unlike the +1/+2 dips where `count ==
len(failslots)+1`).  NOTE: the j=8 canonical dip ks {36, 48},
the j=9 {38}, the j=10 {45} were isolated and pairwise
DISJOINT; **the j=11 dips form the FIRST CONTIGUOUS CLUSTER
{52, 53, 54, 55}** — the row-specific dip pattern breaks into a
4-point block at j=11.

**H7 (segments + 11-row staircase).**  At the canonical bases,
`k = 13..60`: on `[N11*(k), N10*(k))` the failing set is

```
{k-1: 3, k-2: 4, k-3: 5, k-4: 6, k-5: 7, k-6: 8, k-7: 9,
 k-8: 10, k-9: 11, k-10: 12}
```

at every k EXCEPT the PUBLISHED row k-10 dip point
`N = N10*-1` at `k = 45` (the K8535 dip lands INSIDE the new
segment; row k-10 has count 4 there, band membership
re-verified, other rows unchanged).  NO new exceptions — the
new row k-11 canonical dips (k = 52..55) sit one step BELOW the
segment at `N11*-1` and do not disturb it.  The 11-row staircase
of exits `N11* <= N10* <= N9* <= N8* <= N7* <= N6* <= N5* <=
N4* <= N3 <= N2 <= NEXP` holds at every `k = 12..60`.  The
equality `N11*(12) = N10*(12) = 1` is EXACTLY the K8531
saturation point (j=11, k=12) recorded there as outside the
class-law premises (exit saturates at `min{N>=1} = 1`); likewise
`N11*(13) = 1 < N10*(13) = 2` is the second K8531 saturation
point (j=11, k=13) — both consistent with the K8531 j=11 equal
table (all entries k > 60).  The segment lengths `N10* - N11* =
4` at `k = 14, 15` and `= 3` at `k = 16, 18` are EXACTLY the
K8531 j=11 quadruple-gap set {14, 15} and double-gap set {16,
18} — independent concordance of the closed-form route (K8531)
and the engine census (this kit), machine-checked.  The new
staircase step `t_{k-11,11} < t_{k-10,10}` is machine-verified
as the exact staircase-gap family polynomial (Delta_11
identity, positive by the hand argument below for all
`k >= 2`).

**H8 (family law j=14, OUT-OF-SAMPLE VERIFICATION).**

```
t_{k-14,14} = 8(k-14)(k-1)^{k-1} / (k^{k-13} D14(k)),
D14(k) = 8k^13 + (k^12 + k^11 + ... + k + 1)
```

(`c_14 = 8, e_14 = 1`, the even-j pattern preregistered in
K8536 as UNVERIFIED) verified against the engine on the FULL
slot domain `k = 15..60` (three bases per k; first fit at
k = 15): **CONFIRMED**.  The staircase polynomial

```
Delta_14(k) = 7(k-13) D14(k) - 8k(k-14) D13(k)
           = 119k^13 + 28(k^12 + ... + k^2) + 44k - 195
```

EQUALS the staircase-gap family form (exact polynomial
identity, machine-checked; the Delta_10..Delta_13 identities
are re-verified too; consistent with the K8524 general-identity
hand proof), is positive on `k = 15..300`, and is hand-positive
for ALL `k >= 2` (leading term `119k^13 >= 119 * 8192 > 195`;
middle terms and `44k` nonnegative).  So GIVEN the formula, the
deepest FOURTEEN rows' top thresholds form a strict staircase
for every `k >= 15`.  The Delta_15 identity is
PREREGISTRATION-CONSISTENT (machine echo with the predicted
`c_15 = 17, e_15 = 2`; the t15 engine fit itself is NOT
verified).  PREREGISTERED next member (UNVERIFIED): `j = 15`
with `c_15 = 17, e_15 = 2`,
`D15 = 17k^14 + 2(k^13 + ... + 1)`, first fit k = 16.

**H9 (published-data cross-check).**  The published k58/59/60
prelim ANATOMY row k-11 exits equal `N11*` at all three k
(165, 169, 173), 3/3 — an independent path: published model
tables vs the closed form.

## Hand proofs

**D4'''''''' (no-tie, j=11).**  For all `k >= 12` and `N >= 1`:

```
k^{N+k-11} D11(k) != 13(k-11)(k-1)^{N+k-1}.
```

Proof.  Suppose equality.  Fix any prime `p | k` and write
`v_p` for the p-adic valuation.  Since `p | k` and
`gcd(k, k-1) = 1`, `p` does not divide `(k-1)^{N+k-1}`.  Taking
`v_p` of both sides,

```
(N+k-11) v_p(k) + v_p(D11(k)) = v_p(13) + v_p(k-11).
```

Because `v_p(D11(k)) >= 0` (D11 is an integer), we get in any
case

```
(N+k-11) v_p(k) <= v_p(13(k-11)).
```

Running over all primes `p | k` multiplies these into

```
k^{N+k-11} | 13(k-11),   hence   k^{N+k-11} <= 13(k-11).
```

But `N >= 1` and `k >= 12` give `N+k-11 >= 2`, so
`k^{N+k-11} >= k^2`, and

```
k^2 - 13(k-11) = k^2 - 13k + 143 > 0
```

for every `k` (discriminant `169 - 572 < 0`).  So
`k^{N+k-11} >= k^2 > 13(k-11)`, contradicting the divisibility
bound.  ∎

This is the valuation-form sharpening of the K8521 general
no-tie lemma, applied verbatim to j=11.  The general lemma's
first inequality `(j+2)(k-j) <= (k+2)^2/4` is, for j=11,
exactly `(k-24)^2 >= 0` (equality at k=24), so the K8521 route
also covers j=11.

**E2 assembly (exit law, universal under the recorded
hypotheses).**  Identical in structure to K8518/K8520/K8522/
K8528/K8533/K8535 E2: support (positions `12..k-1` have
`ncP = ncS = 0`, never bad; positions `0..11` have `ncP > 0`,
grid-verified), chain (machine: B0inc11 table),
`r(N) = k^{N-1}/(k-1)^N` strictly increasing,
`nbad(N) = 0` iff `r(N) >= t_11` (the j=0 double-count is
harmless since `r >= t_11 > t_0` in the chain), clearing
denominators gives the H4 comparison, the ratio multiplies by
`k/(k-1) > 1` per step, and D4'''''''' upgrades minimality's
`<=` to `<`.  Hence row k-11 fails exactly on `N < N11*(k)`.  ∎

**Staircase step Delta_11.**  `t_{k-11,11} < t_{k-10,10}` iff
`Delta_11(k) > 0` where

```
Delta_11(k) = 6(k-10) D_11 - 13k(k-11) D_10
```

which by the machine identity (K8524 general form) equals the
staircase-gap family form
`91k^10 + 22(k^9 + ... + k^2) + 35k - 120`, hand-positive for
all `k >= 2` by the K8519 component 5 family argument (leading
term `[11(14)/2]k^10 = 77k^10 >= 77 * 1024 = 78848 > 120`;
middle terms nonnegative, `35k > 0`).  So `N11* <= N10*`
universally where both exits exist.  ∎

**Delta_14 positivity.**  Same family argument with j=14:
leading term `119k^13 >= 119 * 8192 = 974848 > 195 = j^2 - 1`
at `k >= 2`; middle sum `28(k^12+...+k^2) >= 0`; `44k > 0`.  ∎

## Hand proofs vs machine content

- Universal (hand): D4'''''''' no-tie; the exit-law assembly (given
  the recorded support shape and chain table); the staircase
  steps Delta_11 and Delta_14 (all k >= 2, given the family
  formula); monotonicity of r and of the exit-comparison ratio.
- Machine-verified on recorded grids (fail-closed, P0
  blob-pinned engine, X1 bridge): the t11 closed form (k=12..60,
  3 bases each), the B0inc11 table and upward chain (k=25..60;
  B=11400 for the k=25 record spike, B=600 for k=26, B=200
  otherwise), the k=12..24 reversal at all recorded bases
  k+2..200 plus chain absence on k+2..1000, the dominance
  windows j=11,12,13,14 (two bases per k), canonical exits
  (46 in the N11* group + the scattered k={15,16,18}
  band-crossing set with frozen failing-slot sets + the
  FIRST-EVER +2 exception k=14 with its two-step band-crossing
  and dips {2:9, 3:2} + the k=12,13,17,19..28 full-band-jump /
  k=29..31 t_11-max sub-chain structure), the count-13 census
  with the FOUR-CLUSTER canonical dips {52,53,54,55} and band
  membership, the segments (k=13..60, exception exactly the
  published K8535 dip point k=45), the 11-row staircase
  (k=12..60) with the K8531 saturation-point equalities and
  the K8531 j=11 gap-set concordance (machine-checked), the
  family law j=14 on the full slot domain (k=15..60), the
  Delta_10..Delta_14 polynomial identities (plus the Delta_15
  preregistration-consistency echo), Delta_14 positivity on
  k=15..300, the H9 anatomy cross-check (3/3), tamper detection
  6/6.
- NOT claimed: a base-free hand proof of the dominance windows;
  a closed form for B0inc11(k) beyond the table; the spike
  healing profiles beyond the recorded discovery facts (no
  exact-AP chain at j=11 — both k=25 and k=26 are near-AP
  only); a theory of the +2 exception (why k=14 needs two
  steps to clear the band); a theory of the contiguous
  canonical-dip cluster {52..55}; the count-13 domain threshold
  B11(k) (single-crossing analysis open); the exit law outside
  the chain domain (k=12..31 canonical exits are model facts);
  the family law beyond k = 60 or for j >= 15 (c_15 = 17,
  e_15 = 2 is the next PREDICTION, unverified); 11x11 status
  UNKNOWN; verdicts not consumed.  check.py / build.py not run
  (PC unreachable this session).

## Files

- `scripts/rowkminus11_exit.py` - the verifier (P0 + X1 + G1..G8).
- `output/rowkminus11_exit_report.json` - PASS report, 221,333
  checks.
- `MANIFEST.sha256` - SHA-256 of the two files above and this
  README.
