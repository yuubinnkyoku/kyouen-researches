# caps-m4row-rowkminus10-exit (2027-01-02, 1115z fast lane)

Stage-2 kit for the TENTH-LAST en_scan row (family row k-10) of
the caps m4 threshold program (K8490 single-scalar model): the
t10 CLOSED FORM (family law j=10 member), the EXIT LAW and
canonical census, the dominance window j=13 FIRST MEASUREMENT,
and the FAMILY LAW j=13 OUT-OF-SAMPLE VERIFICATION with the
Delta_13 staircase identity.

Status: ALL PASS, 210,674 machine checks (report in
`output/rowkminus10_exit_report.json`; stdout byte-identical
across three runs, ~90 s).  Provenance: blob-SHA-pinned
published T35-EXACT engine (P0, blob
`3f36104fef5db16957c966242804072d8c0546fe`), X1 extended-Newton
bridge (96 points, both directions, fail-closed), published
k58/59/60 prelim anatomy tables for H9.  Stake-first: this kit
was claimed in
`research/log/2027-01-02-1115z-fast-lane-caps-m4-rowkminus10-exit-stake.md`
(stake commit cb43d2b6, published before the census computation;
the frozen tables below were recorded in the discovery phase and
the kit verified them independently, fail-closed).

## Theorem chain

**H1 (t10 closed form).**

```
t_{k-10,10} = 6(k-10)(k-1)^{k-1} / (k^{k-9} * D10(k)),
D10(k) = 6k^9 + (k^8 + k^7 + k^6 + k^5 + k^4 + k^3 + k^2
              + k + 1)
```

base-free, support {0..10}, degree 10 in `a` on both sides,
`ncP[0..10] > 0`; verified `k = 11..60` at three bases per k
against the engine.  `k = 11` (row 1) is the slot boundary of
the K8519 domain (`k = j+1 = 11`).  This is the j=10 member of
the top-threshold family law (K8519/K8521), independently
re-verified here (`c_10 = 6, e_10 = 1`, the even-j pattern).

**H2 (increasing chain, B0inc10 table).**  For every
`k = 23..60` there is a minimal base `B0inc10(k)` with

```
t_0 < t_1 < ... < t_10
```

at EVERY base `B >= B0inc10(k)` (verified upward: `B = 2600`
for k = 23, `B = 450` for k = 24, `B = 200` for k >= 25).
Table: **2519** (k=23, the ALL-TIME RECORD SPIKE of the
program — previous record 1086 at j=9 k=21 — with near-AP
healing: the suffix chain grows at 25, 288, 567, 846, 1125,
1404, 1682, 1961, 2240, 2519, i.e. +263 for the first step then
+279 x4, one +278, +279 x3), **404** (k=24, near-AP healing:
the pair chain completes at 26, 53, 97, 141, 185, 228, 272,
316, 360, 404 — +27 then +44 x3, one +43, +44 x4; unlike the
j=9 k=22 EXACT +36 progression, BOTH j=10 healing chains are
only near-AP), 229, 165, 131, 111, 97, 87, 80, 75, 70, 67, 65,
63, **62 (k=37..40, a FOUR-K MINIMUM PLATEAU)**, then rising
63, 64, 64, 65, ... to **86** (k=60).  `k = 11..22` have NO
chain base among the recorded bases `k+2..1000` (discovery scan
to k+2..3000): `t_10 < t_9` at EVERY base `k+2..200` (the j=10
reversal window, consistent with the dominance window j=10:
k >= 23).  NO closed form for `B0inc10(k)` is claimed.  (The
healing profiles are recorded discovery facts from the pre-kit
discovery phase; the kit machine-verifies B0inc10 and the
upward chain.)

**H3 (dominance windows, j=13 FIRST MEASUREMENT).**  Row k-j
top dominance `t_j > t_{j-1}` holds on the kit frame
`k = 11..60` exactly from

```
j = 10: k >= 23,  j = 11: k >= 25,  j = 12: k >= 28,
j = 13: k >= 30
```

(reversal sets {11..22}, {12..24}, {13..27}, {14..29}; sign
consistent across the two recorded bases at every k — base-free
evidence, hand proof open).  With K8505 (j=3: k>=6), K8507
(j=4: k>=9), K8518 (j=5: k>=12), K8520 (j=6: k>=14), K8522
(j=7: k>=17), K8528/K8529/K8533/K8534 (j=8/9/12/13) the
shift-law table reads

```
6, 9, 12, 14, 17, 19, 21, 23, 25, 28, 30
(steps +3, +3, +2, +3, +2, +2, +2, +2, +3, +2)
```

The j=13 window (onset 30) is NEW and returns to the +2 step
after the j=12 break (+3).  The reversal window {14..29} has 16
elements, RESTORING the +1-per-j window growth (j=10/11/12/13
have 12/13/15/16 elements; the j=12 window remains the unique
+2-growth point).

**H4 (no-tie, hand proof + machine echo).**
`k^{N+k-10} * D10(k) = 6(k-10)(k-1)^{N+k-1}` has NO integer
solutions for `k >= 11, N >= 1`.  Full hand proof below.
Machine echo: zero solutions on `k = 11..60 x N = 1..300`.

**H5 (exit law).**  Under the chain (`k >= 23`,
`B >= B0inc10(k)`), row k-10 fails exactly on

```
N < N10*(k),   N10*(k) = min{N >= 1: k^{N+k-10} D10(k)
                            > 6(k-10)(k-1)^{N+k-1}}
```

(base-free).  At the canonical bases (`B = a0(k)-2`):
exit == N10* for ALL `k = 11..60` EXCEPT the SCATTERED set
`k = 13, 14, 16, 17, 21` where the exit is `N10*+1`.  The +1
exception shape now reads: j=8 CONTIGUOUS block {11..15}, j=9
scattered {12, 14, 15, 16} with ONE hole (k=13), j=10 scattered
{13, 14, 16, 17, 21} with FOUR holes (k = 15, 18, 19, 20, 22
are clean `exit == N10*` inside the block region; frozen
failing-slot sets [0..5], [0..4], [0,1], [0..7], [0..6] at the
dip points N = 2, 6, 13, 16, 29).  At `k = 13, 14, 16, 17, 21`
the thresholds at the canonical base are fully REVERSED
(decreasing, `t_0` max), `r` crosses `t_10` (the row MINIMUM
there) at `N10*` inside the band, and clears the row max one
step later (band-crossing structure machine-checked).
Structure modes of the canonical group: `k = 11, 12, 15,
18..26` are full-band-jump model facts (row max `t_0`, `r(N10*)`
jumps past the whole band); `k = 27, 28, 29` are t_10-max
sub-chain model facts (row max is `t_10` but canonical <
B0inc10(k), so these sit outside the chain domain yet the exit
still matches); `k = 30..60` are THEOREM INSTANCES (canonical >=
B0inc10(k), the chain holds at canonical; theorem-instance
onset shifts +2 then +3 per j: 25 for j=8, 27 for j=9, 30 for
j=10).

**H6 (count-12 census).**  At the canonical bases the failing
range has count exactly 12 for all `k = 11..60` EXCEPT:

```
canonical group:  k = 45 (count 4 at N10*-1 = 114)
+1 group (dip at N = N10* itself):
                  k = 13 (7 at 2), 14 (6 at 6), 16 (3 at 13),
                  17 (9 at 16), 21 (8 at 29)
```

The single canonical dip has machine-verified band membership
under the 11-slot map `count c <=> r in (t_{10-c}, t_{11-c})`:
4 <=> (t_6, t_7), with failing slots {7..10} — the j=0 slot is
NOT failing at the dip (j0-late type).  NOTE: the j=8 canonical
dip ks {36, 48}, the j=9 {38}, and the j=10 {45} are pairwise
DISJOINT — dip locations remain ROW-SPECIFIC.

**H7 (segments + 10-row staircase).**  At the canonical bases,
`k = 12..60`: on `[N10*(k), N9*(k))` the failing set is

```
{k-1: 3, k-2: 4, k-3: 5, k-4: 6, k-5: 7, k-6: 8, k-7: 9,
 k-8: 10, k-9: 11}
```

at every k EXCEPT the PUBLISHED row k-9 dip point
`N = N9*-1` at `k = 38` (the K8533 dip lands INSIDE the new
segment; row k-9 has count 9 there, band membership
re-verified, other rows unchanged).  NO new exceptions — the
new row k-10 canonical dip (k = 45) sits one step BELOW the
segment at `N10*-1` and does not disturb it.  The 10-row
staircase of exits `N10* <= N9* <= N8* <= N7* <= N6* <= N5* <=
N4* <= N3 <= N2 <= NEXP` holds at every `k = 11..60`.  A NEW
equality outside the K8531 census band (which started at
k = 12): `N10*(11) = N9*(11) = 1` (an equality BELOW the
band).  The segment lengths `N9* - N10* = 4` at `k = 13` and
`= 3` at `k = 14, 17` are EXACTLY the K8531 j=10 quadruple-gap
set {13} and double-gap set {14, 17} — independent concordance
of the closed-form route (K8531) and the engine census (this
kit).  The new staircase step `t_{k-10,10} < t_{k-9,9}` is
machine-verified as the exact staircase-gap family polynomial
(Delta_10 identity, positive by the hand argument below for all
`k >= 2`).

**H8 (family law j=13, OUT-OF-SAMPLE VERIFICATION).**

```
t_{k-13,13} = 15(k-13)(k-1)^{k-1} / (k^{k-12} D13(k)),
D13(k) = 15k^12 + 2(k^11 + k^10 + ... + k + 1)
```

(`c_13 = 15, e_13 = 2`, the odd-j pattern preregistered in
K8534 as UNVERIFIED) verified against the engine on the FULL
slot domain `k = 14..60` (three bases per k; first fit at
k = 14): **CONFIRMED**.  The staircase polynomial

```
Delta_13(k) = 7(k-12) D13(k) - 15k(k-13) D12(k)
           = 104k^12 + 26(k^11 + ... + k^2) + 41k - 168
```

EQUALS the staircase-gap family form (exact polynomial
identity, machine-checked; the Delta_9..Delta_12 identities are
re-verified too; consistent with the K8524 general-identity
hand proof), is positive on `k = 14..300`, and is hand-positive
for ALL `k >= 2` (leading term `104k^12 >= 104 * 4096 > 168`;
middle terms and `41k` nonnegative).  So GIVEN the formula, the
deepest THIRTEEN rows' top thresholds form a strict staircase
for every `k >= 14`.  The Delta_14 identity is
PREREGISTRATION-CONSISTENT (machine echo with the predicted
`c_14 = 8, e_14 = 1`; the t14 engine fit itself is NOT
verified).  PREREGISTERED next member (UNVERIFIED): `j = 14`
with `c_14 = 8, e_14 = 1`,
`D14 = 8k^13 + (k^12 + ... + 1)`, first fit k = 15.

**H9 (published-data cross-check).**  The published k58/59/60
prelim ANATOMY row k-10 exits equal `N10*` at all three k
(166, 170, 174), 3/3 — an independent path: published model
tables vs the closed form.

## Hand proofs

**D4''''''' (no-tie, j=10).**  For all `k >= 11` and `N >= 1`:

```
k^{N+k-10} D10(k) != 6(k-10)(k-1)^{N+k-1}.
```

Proof.  Suppose equality.  Fix any prime `p | k` and write
`v_p` for the p-adic valuation.  Since `p | k` and
`gcd(k, k-1) = 1`, `p` does not divide `(k-1)^{N+k-1}`.  Taking
`v_p` of both sides,

```
(N+k-10) v_p(k) + v_p(D10(k)) = v_p(6) + v_p(k-10).
```

Because `v_p(D10(k)) >= 0` (D10 is an integer), we get in any
case

```
(N+k-10) v_p(k) <= v_p(6(k-10)).
```

Running over all primes `p | k` multiplies these into

```
k^{N+k-10} | 6(k-10),   hence   k^{N+k-10} <= 6(k-10).
```

But `N >= 1` and `k >= 11` give `N+k-10 >= 2`, so
`k^{N+k-10} >= k^2`, and

```
k^2 - 6(k-10) = k^2 - 6k + 60 > 0
```

for every `k` (discriminant `36 - 240 < 0`).  So
`k^{N+k-10} >= k^2 > 6(k-10)`, contradicting the divisibility
bound.  ∎

This is the valuation-form sharpening of the K8521 general
no-tie lemma, applied verbatim to j=10.  The general lemma's
first inequality `(j+2)(k-j) <= (k+2)^2/4` is, for j=10,
exactly `(k-22)^2 >= 0` (equality at k=22), so the K8521 route
also covers j=10.

**E2 assembly (exit law, universal under the recorded
hypotheses).**  Identical in structure to K8518/K8520/K8522/
K8528/K8533 E2: support (positions `11..k-1` have
`ncP = ncS = 0`, never bad; positions `0..10` have `ncP > 0`,
grid-verified), chain (machine: B0inc10 table),
`r(N) = k^{N-1}/(k-1)^N` strictly increasing,
`nbad(N) = 0` iff `r(N) >= t_10` (the j=0 double-count is
harmless since `r >= t_10 > t_0` in the chain), clearing
denominators gives the H4 comparison, the ratio multiplies by
`k/(k-1) > 1` per step, and D4''''''' upgrades minimality's `<=`
to `<`.  Hence row k-10 fails exactly on `N < N10*(k)`.  ∎

**Staircase step Delta_10.**  `t_{k-10,10} < t_{k-9,9}` iff
`Delta_10(k) > 0` where

```
Delta_10(k) = 11(k-9) D_10 - 6k(k-10) D_9
```

which by the machine identity (K8524 general form) equals the
staircase-gap family form
`65k^9 + 20(k^8 + ... + k^2) + 32k - 99`, hand-positive for all
`k >= 2` by the K8519 component 5 family argument (leading
term `[10(13)/2]k^9 = 65k^9 >= 65 * 512 = 33280 > 99`; middle
terms nonnegative, `32k > 0`).  So `N10* <= N9*` universally
where both exits exist.  ∎

**Delta_13 positivity.**  Same family argument with j=13:
leading term `104k^12 >= 104 * 4096 > 168 = j^2 - 1` at
`k >= 2`; middle sum `26(k^11+...+k^2) >= 0`; `41k > 0`.  ∎

## Hand proofs vs machine content

- Universal (hand): D4''''''' no-tie; the exit-law assembly (given
  the recorded support shape and chain table); the staircase
  steps Delta_10 and Delta_13 (all k >= 2, given the family
  formula); monotonicity of r and of the exit-comparison ratio.
- Machine-verified on recorded grids (fail-closed, P0
  blob-pinned engine, X1 bridge): the t10 closed form (k=11..60,
  3 bases each), the B0inc10 table and upward chain (k=23..60;
  B=2600 for the k=23 record spike, B=450 for k=24, B=200
  otherwise), the k=11..22 reversal at all recorded bases
  k+2..200 plus chain absence on k+2..1000, the dominance
  windows j=10,11,12,13 (two bases per k), canonical exits
  (46 in the N10* group + the SCATTERED k={13,14,16,17,21}
  band-crossing set with frozen failing-slot sets + the
  k=11,12,15,18..26 full-band-jump / k=27..29 t_10-max
  sub-chain structure), the count-12 census with the six dips
  and band membership, the segments (k=12..60, exception
  exactly the published K8533 dip point k=38), the 10-row
  staircase (k=11..60), the family law j=13 on the full slot
  domain (k=14..60), the Delta_9..Delta_13 polynomial identities
  (plus the Delta_14 preregistration-consistency echo),
  Delta_13 positivity on k=14..300, the H9 anatomy cross-check
  (3/3), tamper detection 6/6.
- NOT claimed: a base-free hand proof of the dominance windows;
  a closed form for B0inc10(k) beyond the table; the spike
  healing profiles beyond the recorded discovery facts (no
  exact-AP chain at j=10 — both k=23 and k=24 are near-AP
  only); the count-12 domain threshold B10(k) (single-crossing
  analysis open); the exit law outside the chain domain
  (k=11..29 canonical exits are model facts); the family law
  beyond k = 60 or for j >= 14 (c_14 = 8, e_14 = 1 is the next
  PREDICTION, unverified); 11x11 status UNKNOWN; verdicts not
  consumed.  check.py / build.py not run (PC unreachable this
  session).

## Files

- `scripts/rowkminus10_exit.py` - the verifier (P0 + X1 + G1..G8).
- `output/rowkminus10_exit_report.json` - PASS report, 210,674
  checks.
- `MANIFEST.sha256` - SHA-256 of the two files above and this
  README.
