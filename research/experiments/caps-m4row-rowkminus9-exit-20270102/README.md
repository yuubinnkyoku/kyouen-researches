# caps-m4row-rowkminus9-exit (2027-01-02, 1115z fast lane)

Stage-2 kit for the NINTH-LAST en_scan row (family row k-9) of
the caps m4 threshold program (K8490 single-scalar model): the
t9 CLOSED FORM (family law j=9 member), the EXIT LAW and
canonical census, the dominance window j=12 FIRST MEASUREMENT,
and the FAMILY LAW j=12 OUT-OF-SAMPLE VERIFICATION with the
Delta_12 staircase identity.

Status: ALL PASS, 208,560 machine checks (report in
`output/rowkminus9_exit_report.json`; stdout byte-identical
across three runs, ~46 s).  Provenance: blob-SHA-pinned
published T35-EXACT engine (P0, blob
`3f36104fef5db16957c966242804072d8c0546fe`), X1 extended-Newton
bridge (96 points, both directions, fail-closed), published
k58/59/60 prelim anatomy tables for H9.  Stake-first: this kit
was claimed in
`research/log/2027-01-02-1115z-fast-lane-caps-m4-rowkminus9-exit-stake.md`
(stake commit e57be23f, published before any census computation;
a first push attempt failed with a reference-update error
against a moving main and was retried, scope unchanged; main
re-checked before push).

## Theorem chain

**H1 (t9 closed form).**

```
t_{k-9,9} = 11(k-9)(k-1)^{k-1} / (k^{k-8} * D9(k)),
D9(k) = 11k^8 + 2(k^7 + k^6 + k^5 + k^4 + k^3 + k^2 + k + 1)
```

base-free, support {0..9}, degree 9 in `a` on both sides,
`ncP[0..9] > 0`; verified `k = 10..60` at three bases per k
against the engine.  `k = 10` (row 1) is the slot boundary of
the K8519 domain (`k = j+1 = 10`).  This is the j=9 member of
the top-threshold family law (K8519/K8521), independently
re-verified here (`c_9 = 11, e_9 = 2`, the odd-j pattern).

**H2 (increasing chain, B0inc9 table).**  For every `k = 21..60`
there is a minimal base `B0inc9(k)` with

```
t_0 < t_1 < t_2 < t_3 < t_4 < t_5 < t_6 < t_7 < t_8 < t_9
```

at EVERY base `B >= B0inc9(k)` (verified upward: `B = 1200` for
k = 21, `B = 400` for k = 22, `B = 200` for k >= 23).  Table:
**1086** (k=21, a SINGLE SPIKE — unlike the j=8 triple spike
k=19,20,21 — with near-AP healing: the suffix chain grows at
23, 143, 278, 412, 547, 682, 816, 951, 1086, i.e. +120 for the
first step then alternating +134/+135), **296** (k=22, EXACT
arithmetic-progression healing: the pair chain completes at 24,
44, 80, 116, 152, 188, 224, 260 — exactly +36 per step from 44
on), 180, 133, 108, 93, 82, 74, 69, 64, 60, 53, 50, 47, 43, 42,
**41 (k=37..39, a THREE-K MINIMUM PLATEAU)**, then rising
monotonically 42, 43, 44, ... to **62** (k=60).  `k = 10..20`
have NO chain base among the recorded bases `k+2..1000`
(discovery scan to k+2..3000): `t_9 < t_8` at EVERY base
`k+2..200` (the j=9 reversal window, consistent with the
dominance window j=9: k >= 21).  NO closed form for `B0inc9(k)`
is claimed.  (The healing profiles are recorded discovery facts
from the pre-kit discovery phase; the kit machine-verifies
B0inc9 and the upward chain.)

**H3 (dominance windows, j=12 FIRST MEASUREMENT).**  Row k-j
top dominance `t_j > t_{j-1}` holds on the kit frame
`k = 10..60` exactly from

```
j = 9: k >= 21,  j = 10: k >= 23,  j = 11: k >= 25,
j = 12: k >= 28
```

(reversal sets {10..20}, {11..22}, {12..24}, {13..27}; sign
consistent across the two recorded bases at every k — base-free
evidence, hand proof open; the j=12 onset k=28 was additionally
spot-checked at 7 bases for k = 26..29 in the discovery phase).
With K8505 (j=3: k>=6), K8507 (j=4: k>=9), K8518 (j=5: k>=12),
K8520 (j=6: k>=14), K8522 (j=7: k>=17), K8528/K8529 (j=8/11)
the shift-law table reads

```
6, 9, 12, 14, 17, 19, 21, 23, 25, 28
(steps +3, +3, +2, +3, +2, +2, +2, +2, +3)
```

The j=12 window (onset 28) is NEW and BREAKS the four-step +2
run: the K8529 preregistration anticipated onset 27 or 28 —
the answer is **28**.  The reversal window {13..27} has 15
elements, also breaking the +1-per-j window growth (j=9/10/11
have 11/12/13 elements).

**H4 (no-tie, hand proof + machine echo).**
`k^{N+k-9} * D9(k) = 11(k-9)(k-1)^{N+k-1}` has NO integer
solutions for `k >= 10, N >= 1`.  Full hand proof below.
Machine echo: zero solutions on `k = 10..60 x N = 1..300`.

**H5 (exit law).**  Under the chain (`k >= 21`,
`B >= B0inc9(k)`), row k-9 fails exactly on

```
N < N9*(k),   N9*(k) = min{N >= 1: k^{N+k-9} D9(k)
                            > 11(k-9)(k-1)^{N+k-1}}
```

(base-free).  At the canonical bases (`B = a0(k)-2`):
exit == N9* for ALL `k = 10..60` EXCEPT the SCATTERED set
`k = 12, 14, 15, 16` where the exit is `N9*+1`.  This is a NEW
qualitative feature: the j=8 exceptions {11..15} formed one
CONTIGUOUS block, but the j=9 exceptions are NOT contiguous —
`k = 13` is a clean `exit == N9*` hole inside the block region
(frozen failing-slot sets [0..4], [0,1], [0..3], [0..7] at the
dip points N = 2, 9, 12, 15).  At `k = 12, 14, 15, 16` the
thresholds at the canonical base are fully REVERSED (decreasing,
`t_0` max), `r` crosses `t_9` (the row MINIMUM there) at `N9*`
inside the band, and clears the row max one step later
(band-crossing structure machine-checked).  Structure modes of
the canonical group: `k = 10, 11, 13, 17..23` are full-band-jump
model facts (row max `t_0`, `r(N9*)` jumps past the whole
band); `k = 24, 25, 26` are t_9-max sub-chain model facts (row
max is `t_9` but canonical < B0inc9(k), so these sit outside
the chain domain yet the exit still matches); `k = 27..60` are
THEOREM INSTANCES (canonical >= B0inc9(k), the chain holds at
canonical; theorem-instance onset shifts +2 per j: 25 for
j=8, 27 for j=9).

**H6 (count-11 census).**  At the canonical bases the failing
range has count exactly 11 for all `k = 10..60` EXCEPT:

```
canonical group:  k = 38 (count 9 at N9*-1 = 89)
+1 group (dip at N = N9* itself):
                  k = 12 (6 at 2), 14 (3 at 9), 15 (5 at 12),
                  16 (9 at 15)
```

The single canonical dip has machine-verified band membership
under the 10-slot map `count c <=> r in (t_{9-c}, t_{10-c})`:
9 <=> (t_0, t_1), with failing slots {1..9} — the j=0 slot is
NOT failing at the dip (j0-late type).  Depth 9 is the DEEPEST
canonical dip recorded in the program (previous record: depth 8
at j=8 k=36).  NOTE: the j=8 canonical dip ks {36, 48} and the
j=9 canonical dip k {38} are DISJOINT — dip locations remain
ROW-SPECIFIC.

**H7 (segments + 9-row staircase).**  At the canonical bases,
`k = 12..60`: on `[N9*(k), N8*(k))` the failing set is

```
{k-1: 3, k-2: 4, k-3: 5, k-4: 6, k-5: 7, k-6: 8, k-7: 9,
 k-8: 10}
```

at every k EXCEPT the PUBLISHED row k-8 dip points
`N = N8*-1` at `k = 36, 48` (the K8528 dips land INSIDE the new
segment; row k-8 has count 8/1 there, band membership
re-verified, other rows unchanged).  NO new exceptions — the
new row k-9 canonical dip (k = 38) sits one step BELOW the
segment at `N9*-1` and does not disturb it.  The 9-row
staircase of exits `N9* <= N8* <= N7* <= N6* <= N5* <= N4* <=
N3 <= N2 <= NEXP` holds at every `k = 10..60`.  Two NEW
equalities/gaps outside the K8531 census band (which started
at k = 12): `N9*(10) = N8*(10) = 1` (an equality BELOW the
band), and the segment lengths `N8* - N9* = 3` at `k = 12, 16`
are EXACTLY the K8531 j=9 double-gap set {12, 16} — independent
concordance of the closed-form route (K8531) and the engine
census (this kit).  The new staircase step `t_{k-9,9} <
t_{k-8,8}` is machine-verified as the exact staircase-gap
family polynomial (Delta_9 identity, positive by the hand
argument below for all `k >= 2`).

**H8 (family law j=12, OUT-OF-SAMPLE VERIFICATION).**

```
t_{k-12,12} = 7(k-12)(k-1)^{k-1} / (k^{k-11} D12(k)),
D12(k) = 7k^11 + (k^10 + k^9 + ... + k + 1)
```

(`c_12 = 7, e_12 = 1`, the even-j pattern preregistered in
K8529 as UNVERIFIED) verified against the engine on the FULL
slot domain `k = 13..60` (three bases per k; first fit at
k = 13): **CONFIRMED**.  The staircase polynomial

```
Delta_12(k) = 13(k-11) D12(k) - 7k(k-12) D11(k)
           = 90k^11 + 24(k^10 + ... + k^2) + 38k - 143
```

EQUALS the staircase-gap family form (exact polynomial
identity, machine-checked; the Delta_8..Delta_11 identities are
re-verified too; consistent with the K8524 general-identity
hand proof), is positive on `k = 13..300`, and is hand-positive
for ALL `k >= 2` (leading term `90k^11 >= 90 * 2048 = 184320 >
143`; middle terms and `38k` nonnegative).  So GIVEN the
formula, the deepest TWELVE rows' top thresholds form a strict
staircase for every `k >= 13`.  The Delta_13 identity is
PREREGISTRATION-CONSISTENT (machine echo with the predicted
`c_13 = 15, e_13 = 2`; the t13 engine fit itself is NOT
verified).  PREREGISTERED next member (UNVERIFIED): `j = 13`
with `c_13 = 15, e_13 = 2`,
`D13 = 15k^12 + 2(k^11 + ... + 1)`, first fit k = 14.

**H9 (published-data cross-check).**  The published k58/59/60
prelim ANATOMY row k-9 exits equal `N9*` at all three k
(167, 171, 175), 3/3 — an independent path: published model
tables vs the closed form.

## Hand proofs

**D4'''''' (no-tie, j=9).**  For all `k >= 10` and `N >= 1`:

```
k^{N+k-9} D9(k) != 11(k-9)(k-1)^{N+k-1}.
```

Proof.  Suppose equality.  Fix any prime `p | k` and write
`v_p` for the p-adic valuation.  Since `p | k` and
`gcd(k, k-1) = 1`, `p` does not divide `(k-1)^{N+k-1}`.  Taking
`v_p` of both sides,

```
(N+k-9) v_p(k) + v_p(D9(k)) = v_p(11) + v_p(k-9).
```

Because `v_p(D9(k)) >= 0` (D9 is an integer), we get in any
case

```
(N+k-9) v_p(k) <= v_p(11(k-9)).
```

Running over all primes `p | k` multiplies these into

```
k^{N+k-9} | 11(k-9),   hence   k^{N+k-9} <= 11(k-9).
```

But `N >= 1` and `k >= 10` give `N+k-9 >= 2`, so
`k^{N+k-9} >= k^2`, and

```
k^2 - 11(k-9) = k^2 - 11k + 99 > 0
```

for every `k` (discriminant `121 - 396 < 0`).  So
`k^{N+k-9} >= k^2 > 11(k-9)`, contradicting the divisibility
bound.  ∎

This is the valuation-form sharpening of the K8521 general
no-tie lemma, applied verbatim to j=9.  The general lemma's
first inequality `(j+2)(k-j) <= (k+2)^2/4` is, for j=9, exactly
`(k-20)^2 >= 0` (equality at k=20), so the K8521 route also
covers j=9.

**E2 assembly (exit law, universal under the recorded
hypotheses).**  Identical in structure to K8518/K8520/K8522/
K8528 E2: support (positions `10..k-1` have `ncP = ncS = 0`,
never bad; positions `0..9` have `ncP > 0`, grid-verified),
chain (machine: B0inc9 table), `r(N) = k^{N-1}/(k-1)^N`
strictly increasing, `nbad(N) = 0` iff `r(N) >= t_9` (the j=0
double-count is harmless since `r >= t_9 > t_0` in the chain),
clearing denominators gives the H4 comparison, the ratio
multiplies by `k/(k-1) > 1` per step, and D4'''''' upgrades
minimality's `<=` to `<`.  Hence row k-9 fails exactly on
`N < N9*(k)`.  ∎

**Staircase step Delta_9.**  `t_{k-9,9} < t_{k-8,8}` iff
`Delta_9(k) > 0` where

```
Delta_9(k) = 5(k-8) D_9 - 11k(k-9) D_8
```

which by the machine identity (K8524 general form) equals the
staircase-gap family form
`54k^8 + 18(k^7 + ... + k^2) + 29k - 80`, hand-positive for all
`k >= 2` by the K8519 component 5 family argument (leading
term `[9(12)/2]k^8 = 54k^8 >= 54 * 256 > 80`; middle terms
nonnegative, `29k > 0`).  So `N9* <= N8*` universally where
both exits exist.  ∎

**Delta_12 positivity.**  Same family argument with j=12:
leading term `90k^11 >= 90 * 2048 = 184320 > 143 = j^2 - 1` at
`k >= 2`; middle sum `24(k^10+...+k^2) >= 0`; `38k > 0`.  ∎

## Hand proofs vs machine content

- Universal (hand): D4'''''' no-tie; the exit-law assembly (given
  the recorded support shape and chain table); the staircase
  steps Delta_9 and Delta_12 (all k >= 2, given the family
  formula); monotonicity of r and of the exit-comparison ratio.
- Machine-verified on recorded grids (fail-closed, P0
  blob-pinned engine, X1 bridge): the t9 closed form (k=10..60,
  3 bases each), the B0inc9 table and upward chain (k=21..60;
  B=1200 for the k=21 spike, B=400 for k=22, B=200 otherwise),
  the k=10..20 reversal at all recorded bases k+2..200 plus
  chain absence on k+2..1000, the dominance windows j=9,10,11,12
  (two bases per k), canonical exits (46 in the N9* group + the
  SCATTERED k={12,14,15,16} band-crossing set with frozen
  failing-slot sets + the k=10,11,13,17..23 full-band-jump /
  k=24..26 t_9-max sub-chain structure), the count-11 census
  with the five dips and band membership, the segments
  (k=12..60, exceptions exactly the two published K8528 dip
  points), the 9-row staircase (k=10..60), the family law j=12
  on the full slot domain (k=13..60), the Delta_8..Delta_12
  polynomial identities (plus the Delta_13
  preregistration-consistency echo), Delta_12 positivity on
  k=13..300, the H9 anatomy cross-check (3/3), tamper detection
  6/6.
- NOT claimed: a base-free hand proof of the dominance windows;
  a closed form for B0inc9(k) beyond the table; the spike
  healing profiles beyond the recorded discovery facts; the
  count-11 domain threshold B9(k) (single-crossing analysis
  open); the exit law outside the chain domain (k=10..26
  canonical exits are model facts); the family law beyond
  k = 60 or for j >= 13 (c_13 = 15, e_13 = 2 is the next
  PREDICTION, unverified); 11x11 status UNKNOWN; verdicts not
  consumed.  check.py / build.py not run (PC unreachable this
  session).

## Files

- `scripts/rowkminus9_exit.py` - the verifier (P0 + X1 + G1..G8).
- `output/rowkminus9_exit_report.json` - PASS report, 208,560
  checks.
- `MANIFEST.sha256` - SHA-256 of the two files above and this
  README.
