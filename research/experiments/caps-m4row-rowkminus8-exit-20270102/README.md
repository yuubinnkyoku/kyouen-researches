# caps-m4row-rowkminus8-exit (2027-01-02, 1000z fast lane)

Stage-2 kit for the EIGHTH-LAST en_scan row (family row k-8) of
the caps m4 threshold program (K8490 single-scalar model): the
t8 CLOSED FORM (family law j=8 member), the EXIT LAW and
canonical census, the dominance window j=11 FIRST MEASUREMENT,
and the FAMILY LAW j=11 OUT-OF-SAMPLE VERIFICATION with the
Delta_11 staircase identity.

Status: ALL PASS, 206,406 machine checks (report in
`output/rowkminus8_exit_report.json`; stdout byte-identical
across three runs including one fresh-cold, ~55 s).
Provenance: blob-SHA-pinned published T35-EXACT engine (P0,
blob `3f36104fef5db16957c966242804072d8c0546fe`), X1
extended-Newton bridge (96 points, both directions,
fail-closed), published k58/59/60 prelim anatomy tables for
H9.  Stake-first: this kit was claimed in
`research/log/2027-01-02-1000z-fast-lane-caps-m4-rowkminus8-stake.md`
(stake commit b1265220; main re-checked before push).

## Theorem chain

**H1 (t8 closed form).**

```
t_{k-8,8} = 5(k-8)(k-1)^{k-1} / (k^{k-7} * D8(k)),
D8(k) = 5k^7 + (k^6 + k^5 + k^4 + k^3 + k^2 + k + 1)
```

base-free, support {0..8}, degree 8 in `a` on both sides,
`ncP[0..8] > 0`; verified `k = 9..60` at three bases per k
against the engine.  `k = 9` (row 1) is the slot boundary of the
K8519 domain (`k = j+1 = 9`).  This is the j=8 member of the
top-threshold family law (K8519), independently re-verified
here (`c_8 = 5, e_8 = 1`, the even-j pattern).

**H2 (increasing chain, B0inc8 table).**  For every `k = 19..60`
there is a minimal base `B0inc8(k)` with

```
t_0 < t_1 < t_2 < t_3 < t_4 < t_5 < t_6 < t_7 < t_8
```

at EVERY base `B >= B0inc8(k)` (verified upward: `B = 1000` for
k = 19, `B = 200` for k >= 20).  Table: **546** (k=19, a SPIKE
with EXACT ARITHMETIC-PROGRESSION healing — recorded discovery
fact: the top-2 subchain `t_7 < t_8` completes at B=21, then
each further step costs exactly +77 — top-3 at 84, top-4 at
161, top-5 at 238, top-6 at 315, top-7 at 392, top-8 at 469,
complete at 546), **210** (k=20, top-2 at 22 then ~+29 per step),
**137** (k=21, top-2 at 23 then alternating +19/+18), 105, 87,
76, 68, 63, 59, 57, **55 (k=29..32, a FOUR-K MINIMUM PLATEAU)**,
then rising 56, 56, 57, 58, 60, 61, ... to **93** (k=60).
`k = 9..18` have NO chain base among the recorded bases
`k+2..1000`: `t_8 < t_7` at EVERY base `k+2..200` (the j=8
reversal window, consistent with the dominance window j=8:
k >= 19).  NO closed form for `B0inc8(k)` is claimed.  (All
three chain-onset spikes k = 19, 20, 21 exhibit the
arithmetic-healing profile; the kit machine-verifies B0inc8
and the upward chain, the healing profiles are recorded
discovery facts from the pre-kit discovery phase.)

**H3 (dominance windows, j=11 FIRST MEASUREMENT).**  Row k-j
top dominance `t_j > t_{j-1}` holds on the kit frame `k = 9..60`
exactly from

```
j = 8: k >= 19,  j = 9: k >= 21,  j = 10: k >= 23,  j = 11: k >= 25
```

(reversal sets {9..18}, {10..20}, {11..22}, {12..24}; sign
consistent across the two recorded bases at every k — base-free
evidence, hand proof open).  With K8505 (j=3: k>=6), K8507
(j=4: k>=9), K8518 (j=5: k>=12), K8520 (j=6: k>=14), K8522
(j=7: k>=17) the shift-law table reads

```
6, 9, 12, 14, 17, 19, 21, 23, 25   (steps +3, +3, +2, +3, +2, +2, +2, +2)
```

The j=11 window (onset 25) is NEW (measured here for the first
time; the K8523 preregistration anticipated onset 25 or 26 —
onset 25 confirmed).

**H4 (no-tie, hand proof + machine echo).**
`k^{N+k-8} * D8(k) = 5(k-8)(k-1)^{N+k-1}` has NO integer
solutions for `k >= 9, N >= 1`.  Full hand proof below.  Machine
echo: zero solutions on `k = 9..60 x N = 1..300`.

**H5 (exit law).**  Under the chain (`k >= 19`,
`B >= B0inc8(k)`), row k-8 fails exactly on

```
N < N8*(k),   N8*(k) = min{N >= 1: k^{N+k-8} D8(k)
                            > 5(k-8)(k-1)^{N+k-1}}
```

(base-free).  At the canonical bases (`B = a0(k)-2`):
exit == N8* for ALL `k = 9..60` EXCEPT the CONTIGUOUS block
`k = 11, 12, 13, 14, 15` where the exit is `N8*+1`.  This is a
NEW qualitative feature: the j=7 exceptions {10, 11, 15} were
scattered, but the j=8 exceptions form one contiguous block
with monotonically growing failing sets (frozen failing-slot
sets [0..2], [0..4], [0..5], [0..6], [0..7] at the dip points
N = 2, 5, 8, 11, 14).  At `k = 11..15` the thresholds at the
canonical base are fully REVERSED (decreasing, `t_0` max), `r`
crosses `t_8` (the row MINIMUM there) at `N8*` inside the band,
and clears the row max one step later (band-crossing structure
machine-checked).  Structure modes of the canonical group:
`k = 9, 10, 16..21` are full-band-jump model facts (row max
`t_0`, `r(N8*)` jumps past the whole band); `k = 22, 23, 24`
are t_8-max sub-chain model facts (row max is `t_8` but
canonical < B0inc8(k), so these sit outside the chain domain
yet the exit still matches); `k = 25..60` are THEOREM
INSTANCES (canonical >= B0inc8(k), the chain holds at
canonical).

**H6 (count-10 census).**  At the canonical bases the failing
range has count exactly 10 for all `k = 9..60` EXCEPT single
LAST-STEP dips:

```
canonical group:  k = 36 (count 8 at N8*-1 = 83),
                  k = 48 (1 at 128)
+1 block (dip at N = N8* itself):
                  k = 11 (4 at 2), 12 (6 at 5), 13 (7 at 8),
                  14 (8 at 11), 15 (9 at 14)
```

The two canonical dips sit at TWO different depths (8 / 1)
with machine-verified band membership under the 9-slot map
`count c <=> r in (t_{8-c}, t_{9-c})`: 8 <=> (t_0,t_1),
1 <=> (t_7,t_8).  The k=36 dip (count 8 at the last step) is
the DEEPEST canonical dip recorded in any row so far (j=6:
max depth 6, j=7: max depth 5).  NOTE: the j=7 dip ks {43, 49,
60} and the j=8 canonical dip ks {36, 48} are DISJOINT — dip
locations remain ROW-SPECIFIC.

**H7 (segments + 8-row staircase).**  At the canonical bases,
`k = 12..60`: on `[N8*(k), N7*(k))` the failing set is

```
{k-1: 3, k-2: 4, k-3: 5, k-4: 6, k-5: 7, k-6: 8, k-7: 9}
```

at every k EXCEPT the PUBLISHED row k-7 dip points
`N = N7*-1` at `k = 43, 49, 60` (the K8522 dips land INSIDE the
new segment; row k-7 has count 5/3/1 there, band membership
re-verified, other rows unchanged).  NO new exceptions — the
new row k-8 canonical dips (k = 36, 48) sit one step BELOW the
segment at `N8*-1` and do not disturb it.  The 8-row staircase
of exits `N8* <= N7* <= N6* <= N5* <= N4* <= N3 <= N2 <= NEXP`
holds at every `k = 9..60`.  The new staircase step
`t_{k-8,8} < t_{k-7,7}` is machine-verified as the exact
staircase-gap family polynomial (Delta_8 identity, positive by
the hand argument below for all `k >= 2`).

**H8 (family law j=11, OUT-OF-SAMPLE VERIFICATION).**

```
t_{k-11,11} = 13(k-11)(k-1)^{k-1} / (k^{k-10} D11(k)),
D11(k) = 13k^10 + 2(k^9 + k^8 + ... + 1)
```

(`c_11 = 13, e_11 = 2`, the odd-j pattern preregistered in
K8523) verified against the engine on the FULL slot domain
`k = 12..60` (three bases per k; first fit at k = 12).  The
staircase polynomial

```
Delta_11(k) = 6(k-10) D11(k) - 13k(k-11) D10(k)
           = 77k^10 + 22(k^9 + ... + k^2) + 35k - 120
```

EQUALS the staircase-gap family form (exact polynomial
identity, machine-checked; the Delta_7/8/9/10 identities are
re-verified too; consistent with the K8524 general-identity
hand proof), is positive on `k = 12..300`, and is hand-positive
for ALL `k >= 2` (leading term `77k^10 >= 77 * 1024 = 78848 >
120`; middle terms and `35k` nonnegative).  So GIVEN the
formula, the deepest ELEVEN rows' top thresholds form a strict
staircase for every `k >= 12`.  PREREGISTERED next member
(UNVERIFIED): `j = 12` with `c_12 = 7, e_12 = 1`,
`D12 = 7k^11 + (k^10 + ... + 1)`, first fit k = 13.

**H9 (published-data cross-check).**  The published k58/59/60
prelim ANATOMY row k-8 exits equal `N8*` at all three k
(168, 172, 176), 3/3 — an independent path: published model
tables vs the closed form.

## Hand proofs

**D4''''' (no-tie, j=8).**  For all `k >= 9` and `N >= 1`:

```
k^{N+k-8} D8(k) != 5(k-8)(k-1)^{N+k-1}.
```

Proof.  Suppose equality.  Fix any prime `p | k` and write
`v_p` for the p-adic valuation.  Since `p | k` and
`gcd(k, k-1) = 1`, `p` does not divide `(k-1)^{N+k-1}`.  Taking
`v_p` of both sides,

```
(N+k-8) v_p(k) + v_p(D8(k)) = v_p(5) + v_p(k-8).
```

Because `v_p(D8(k)) >= 0` (D8 is an integer), we get in any
case

```
(N+k-8) v_p(k) <= v_p(5(k-8)).
```

Running over all primes `p | k` multiplies these into

```
k^{N+k-8} | 5(k-8),   hence   k^{N+k-8} <= 5(k-8).
```

But `N >= 1` and `k >= 9` give `N+k-8 >= 2`, so
`k^{N+k-8} >= k^2`, and

```
k^2 - 5(k-8) = k^2 - 5k + 40 > 0
```

for every `k` (discriminant `25 - 160 < 0`).  So
`k^{N+k-8} >= k^2 > 5(k-8)`, contradicting the divisibility
bound.  ∎

This is the valuation-form sharpening of the K8521 general
no-tie lemma, applied verbatim to j=8 (the cruder K8521 bound
`k^{N+k-j} >= k^2 > c_j(k-j)` also already covers j=8 via
`k^2 - 5k + 40 > 0`).

**E2 assembly (exit law, universal under the recorded
hypotheses).**  Identical in structure to K8518/K8520/K8522 E2:
support (positions `9..k-1` have `ncP = ncS = 0`, never bad;
positions `0..8` have `ncP > 0`, grid-verified), chain
(machine: B0inc8 table), `r(N) = k^{N-1}/(k-1)^N` strictly
increasing, `nbad(N) = 0` iff `r(N) >= t_8` (the j=0
double-count is harmless since `r >= t_8 > t_0` in the chain),
clearing denominators gives the H4 comparison, the ratio
multiplies by `k/(k-1) > 1` per step, and D4''''' upgrades
minimality's `<=` to `<`.  Hence row k-8 fails exactly on
`N < N8*(k)`.  ∎

**Staircase step Delta_8.**  `t_{k-8,8} < t_{k-7,7}` iff
`Delta_8(k) > 0` where

```
Delta_8(k) = 9(k-7) D_8 - 5k(k-8) D_7
```

which by the machine identity (K8524 general form) equals the
staircase-gap family form
`44k^7 + 16(k^6 + ... + k^2) + 26k - 63`, hand-positive for all
`k >= 2` by the K8519 component 5 family argument (leading
term `[8(11)/2]k^7 = 44k^7 >= 44 * 128 > 63`; middle terms
nonnegative, `26k > 0`).  So `N8* <= N7*` universally where
both exits exist.  ∎

**Delta_11 positivity.**  Same family argument with j=11:
leading term `77k^10 >= 77 * 1024 = 78848 > 120 = j^2 - 1` at
`k >= 2`; middle sum `22(k^9+...+k^2) >= 0`; `35k > 0`.  ∎

## Hand proofs vs machine content

- Universal (hand): D4''''' no-tie; the exit-law assembly (given
  the recorded support shape and chain table); the staircase
  steps Delta_8 and Delta_11 (all k >= 2, given the family
  formula); monotonicity of r and of the exit-comparison ratio.
- Machine-verified on recorded grids (fail-closed, P0
  blob-pinned engine, X1 bridge): the t8 closed form (k=9..60,
  3 bases each), the B0inc8 table and upward chain (k=19..60;
  B=1000 for the k=19 spike, B=200 otherwise), the k=9..18
  reversal at all recorded bases k+2..200 plus chain absence on
  k+2..1000, the dominance windows j=8,9,10,11 (two bases per
  k), canonical exits (49 in the N8* group + the CONTIGUOUS
  k=11..15 band-crossing block with frozen failing-slot sets +
  the k=9,10,16..21 full-band-jump / k=22..24 t_8-max
  sub-chain structure), the count-10 census with the seven dips
  and band membership, the segments (k=12..60, exceptions
  exactly the three published K8522 dip points), the 8-row
  staircase (k=9..60), the family law j=11 on the full slot
  domain (k=12..60), the Delta_11, Delta_10, Delta_9, Delta_8,
  Delta_7 polynomial identities, Delta_11 positivity on
  k=12..300, the H9 anatomy cross-check (3/3), tamper
  detection 6/6.
- NOT claimed: a base-free hand proof of the dominance windows;
  a closed form for B0inc8(k) beyond the table; the spike
  healing profiles beyond the recorded discovery facts; the
  count-10 domain threshold B8(k) (single-crossing analysis
  open); the exit law outside the chain domain (k=9..24
  canonical exits are model facts); the family law beyond
  k = 60 or for j >= 12 (c_12 = 7, e_12 = 1 is the next
  PREDICTION, unverified); 11x11 status UNKNOWN; verdicts not
  consumed.  check.py / build.py not run (PC unreachable this
  session).

## Files

- `scripts/rowkminus8_exit.py` - the verifier (P0 + X1 + G1..G8).
- `output/rowkminus8_exit_report.json` - PASS report, 206,406
  checks.
- `MANIFEST.sha256` - SHA-256 of the two files above and this
  README.
