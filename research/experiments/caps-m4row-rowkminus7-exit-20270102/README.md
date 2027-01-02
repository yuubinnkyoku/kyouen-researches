# caps-m4row-rowkminus7-exit (2027-01-02, 1000z fast lane)

Stage-2 kit for the SEVENTH-LAST en_scan row (family row k-7) of
the caps m4 threshold program (K8490 single-scalar model): the
t7 CLOSED FORM (family law j=7 member), the EXIT LAW and
canonical census, the dominance window j=10 FIRST MEASUREMENT,
and the FAMILY LAW j=10 OUT-OF-SAMPLE VERIFICATION with the
Delta_10 staircase identity.

Status: ALL PASS, 203,837 machine checks (report in
`output/rowkminus7_exit_report.json`; stdout byte-identical
across two consecutive runs, ~52 s).  Provenance: blob-SHA-pinned
published T35-EXACT engine (P0, blob
`3f36104fef5db16957c966242804072d8c0546fe`), X1 extended-Newton
bridge (96 points, both directions, fail-closed), published
k58/59/60 prelim anatomy tables for H9.  Stake-first: this kit
was claimed at 10:06Z in
`research/log/2027-01-02-1000z-fast-lane-caps-m4-rowkminus7-stake.md`
(main checked at b82f045e, no competing kit).

## Theorem chain

**H1 (t7 closed form).**

```
t_{k-7,7} = 9(k-7)(k-1)^{k-1} / (k^{k-6} * D7(k)),
D7(k) = 9k^6 + 2(k^5 + k^4 + k^3 + k^2 + k + 1)
```

base-free, support {0..7}, degree 7 in `a` on both sides,
`ncP[0..7] > 0`; verified `k = 8..60` at three bases per k
against the engine.  `k = 8` (row 1) is a RECORDED EXTENSION of
the K8519 domain (slot k = j+1 = 8).  This is the j=7 member of
the top-threshold family law (K8519), independently re-verified
here.

**H2 (increasing chain, B0inc7 table).**  For every `k = 17..60`
there is a minimal base `B0inc7(k)` with

```
t_0 < t_1 < t_2 < t_3 < t_4 < t_5 < t_6 < t_7
```

at EVERY base `B >= B0inc7(k)` (verified upward: `B = 1000` for
k = 17, `B = 200` for k >= 18).  Table: **289** (k=17, a SPIKE
— at k=17 the chain heals STEP BY STEP from the top as B grows,
with an exactly CONSTANT step cost: the top-2 subchain
`t_6 < t_7` completes at B=19, and each further step costs
exactly +47 — top-3 at 54, top-4 at 101, top-5 at 148, top-6
at 195, top-7 at 242, complete at 289), 143, 100, 80, 68, 59,
53, 43, 39, 33, 32, 32, **31** (k=29, single minimum), then
**k+2 for EVERY k = 30..60** (32, ..., 62).  `k = 9..16` have NO
chain base among the recorded bases `k+2..1000`: `t_7 < t_6` at
EVERY base `k+2..200` (the j=7 reversal window, consistent with
the dominance window j=7: k >= 17).  NO closed form for
`B0inc7(k)` is claimed.  (Discovery sweep went to B=3000 before
freezing the table.)

**H3 (dominance windows, j=10 FIRST MEASUREMENT).**  Row k-j
top dominance `t_j > t_{j-1}` holds on the kit frame
`k = 9..60` exactly from

```
j = 7: k >= 17,  j = 8: k >= 19,  j = 9: k >= 21,  j = 10: k >= 23
```

(reversal sets {9..16}, {9..18}, {10..20}, {11..22}; sign
consistent across the two recorded bases at every k — base-free
evidence, hand proof open).  With K8505 (j=3: k>=6), K8507
(j=4: k>=9), K8518 (j=5: k>=12), K8520 (j=6: k>=14) the
shift-law table reads

```
6, 9, 12, 14, 17, 19, 21, 23   (steps +3, +3, +2, +3, +2, +2, +2)
```

The j=10 window (onset 23) is NEW (measured here for the first
time, exactly as the K8521 preregistration anticipated a j=10
round).

**H4 (no-tie, hand proof + machine echo).**
`k^{N+k-7} * D7(k) = 9(k-7)(k-1)^{N+k-1}` has NO integer
solutions for `k >= 9, N >= 1`.  Full hand proof below.  Machine
echo: zero solutions on `k = 9..60 x N = 1..300`.

**H5 (exit law).**  Under the chain (`k >= 17`,
`B >= B0inc7(k)`), row k-7 fails exactly on

```
N < N7*(k),   N7*(k) = min{N >= 1: k^{N+k-7} D7(k)
                            > 9(k-7)(k-1)^{N+k-1}}
```

(base-free).  At the canonical bases (`B = a0(k)-2`):
exit == N7* for ALL `k = 9..60` EXCEPT `k = 10, 11, 15` where
the exit is `N7*+1`.  Structure modes of the canonical group:
`k = 9..19` are full-band-jump model facts (row max `t_0`,
`r(N7*)` jumps past the whole band); `k = 20, 21` are
t_7-max sub-chain model facts (row max is `t_7` but canonical
< B0inc7(k), so these sit outside the chain domain yet the exit
still matches); `k = 22..60` are THEOREM INSTANCES (canonical
>= B0inc7(k), the chain holds at canonical).  At `k = 10, 11,
15` the thresholds at the canonical base are fully REVERSED
(decreasing, `t_0` max), `r` crosses `t_7` (the row MINIMUM
there) at `N7*` inside the band, and clears the row max one
step later (band-crossing structure machine-checked; the dip
count at `N = N7*` is the number of failing TOP slots plus the
j=0 double-count, frozen failing-slot sets {0,1} / {0} /
{0,1}).

**H6 (count-9 census).**  At the canonical bases the failing
range has count exactly 9 for all `k = 9..60` EXCEPT single
LAST-STEP dips:

```
canonical group:  k = 43 (count 5 at N7*-1 = 110),
                  k = 49 (3 at 133), k = 60 (1 at 177)
+1 group (dip at N = N7* itself):
                  k = 10 (3 at 2), k = 11 (2 at 5), k = 15 (3 at 16)
```

The three canonical dips sit at THREE different depths
(5 / 3 / 1) with machine-verified band membership under the
8-slot map `count c <=> r in (t_{7-c}, t_{8-c})`: 5 <=> (t_2,t_3),
3 <=> (t_4,t_5), 1 <=> (t_6,t_7).  NOTE: the j=6 dip ks
{37, 40, 50, 59, 60} and the j=7 dip ks {43, 49, 60} share only
k=60 — the dip locations are ROW-SPECIFIC, and k=60 is so far
the only k that dips in both rows.

**H7 (segments + 7-row staircase).**  At the canonical bases,
`k = 12..60`: on `[N7*(k), N6*(k))` the failing set is

```
{k-1: 3, k-2: 4, k-3: 5, k-4: 6, k-5: 7, k-6: 8}
```

at every k EXCEPT the PUBLISHED row k-6 dip points
`N = N6*-1` at `k = 37, 40, 50, 59, 60` (the K8520 dips land
INSIDE the new segment; row k-6 has count 5/2/4/1/6 there, band
membership re-verified, other rows unchanged).  NO new
exceptions — the new row k-7 dips (k = 43, 49, 60) sit one step
BELOW the segment at `N7*-1` and do not disturb it.  The 7-row
staircase of exits `N7* <= N6* <= N5* <= N4* <= N3 <= N2 <= NEXP`
holds at every `k = 9..60`.  The new staircase step
`t_{k-7,7} < t_{k-6,6}` is machine-verified as the exact
staircase-gap family polynomial (Delta_7 identity, positive by
the hand argument below for all `k >= 2`).

**H8 (family law j=10, OUT-OF-SAMPLE VERIFICATION).**

```
t_{k-10,10} = 6(k-10)(k-1)^{k-1} / (k^{k-9} D10(k)),
D10(k) = 6k^9 + (k^8 + k^7 + ... + 1)
```

(`c_10 = 6, e_10 = 1`, the even-j pattern preregistered in
K8521) verified against the engine on the FULL slot domain
`k = 11..60` (three bases per k; first fit at k = 11).  The
staircase polynomial

```
Delta_10(k) = 11(k-9) D10(k) - 6k(k-10) D9(k)
           = 65k^9 + 20(k^8 + ... + k^2) + 32k - 99
```

EQUALS the staircase-gap family form (exact polynomial
identity, machine-checked; the Delta_7/8/9 identities are
re-verified too), is positive on `k = 11..300`, and is
hand-positive for ALL `k >= 2` (leading term
`65k^9 >= 65 * 512 = 33280 > 99`; middle terms and `32k`
nonnegative).  So GIVEN the formula, the deepest TEN rows' top
thresholds form a strict staircase for every `k >= 11`.
PREREGISTERED next member (UNVERIFIED): `j = 11` with
`c_11 = 13, e_11 = 2`, `D11 = 13k^10 + 2(k^9 + ... + 1)`,
first fit k = 12.

**H9 (published-data cross-check).**  The published k58/59/60
prelim ANATOMY row k-7 exits equal `N7*` at all three k
(169, 173, 178), 3/3 — an independent path: published model
tables vs the closed form.

## Hand proofs

**D4'''' (no-tie, j=7).**  For all `k >= 9` and `N >= 1`:

```
k^{N+k-7} D7(k) != 9(k-7)(k-1)^{N+k-1}.
```

Proof.  Suppose equality.  Fix any prime `p | k` and write
`v_p` for the p-adic valuation.  Since `p | k` and
`gcd(k, k-1) = 1`, `p` does not divide `(k-1)^{N+k-1}`.  Taking
`v_p` of both sides,

```
(N+k-7) v_p(k) + v_p(D7(k)) = v_p(9) + v_p(k-7).
```

Because `v_p(D7(k)) >= 0` (D7 is an integer) and `v_p(9) = 0`
for `p != 3`, we get in any case

```
(N+k-7) v_p(k) <= v_p(9(k-7)).
```

Running over all primes `p | k` (for which `v_p(9(k-7))` is
just the p-part of `9(k-7)`) multiplies these into

```
k^{N+k-7} | 9(k-7),   hence   k^{N+k-7} <= 9(k-7).
```

But `N >= 1` and `k >= 9` give `N+k-7 >= 3`, so
`k^{N+k-7} >= k^3`, and

```
k^3 - 9(k-7) = k^3 - 9k + 63 > 0
```

for `k >= 9` (at k=9 it is 711, and `3k^2 - 9 > 0` for
`k >= 2`, so the left side increases).  So
`k^{N+k-7} >= k^3 > 9(k-7)`, contradicting the divisibility
bound.  ∎

This is a sharpening of the K8521 general no-tie lemma (which
already covers j=7 via `c_7 = 9 <= j+2` and the cruder bound
`k^{N+k-j} >= k^2`); the valuation form above avoids the
lemma's absorption of `D_j` into the coprime split and works
verbatim for every family row with `c_j (k-j) < k^3`.

**E2 assembly (exit law, universal under the recorded
hypotheses).**  Identical in structure to K8518/K8520 E2:
support (positions `8..k-1` have `ncP = ncS = 0`, never bad;
positions `0..7` have `ncP > 0`, grid-verified), chain
(machine: B0inc7 table), `r(N) = k^{N-1}/(k-1)^N` strictly
increasing, `nbad(N) = 0` iff `r(N) >= t_7` (the j=0
double-count is harmless since `r >= t_7 > t_0` in the chain),
clearing denominators gives the H4 comparison, the ratio
multiplies by `k/(k-1) > 1` per step, and D4'''' upgrades
minimality's `<=` to `<`.  Hence row k-7 fails exactly on
`N < N7*(k)`.  ∎

**Staircase step Delta_7.**  `t_{k-7,7} < t_{k-6,6}` iff
`Delta_7(k) > 0` where

```
Delta_7(k) = 4(k-6) D_7 - 9k(k-7) D_6
```

which by the machine identity equals the staircase-gap family
form `35k^6 + 14(k^5 + ... + k^2) + 23k - 48`, hand-positive
for all `k >= 2` by the K8519 component 5 family argument
(leading term `[7(10)/2]k^6 = 35k^6 >= 35 * 64 > 48`; middle
terms nonnegative, `23k > 0`).  So `N7* <= N6*` universally
where both exits exist.  ∎

**Delta_10 positivity.**  Same family argument with j=10:
leading term `65k^9 >= 65 * 512 = 33280 > 99 = j^2 - 1` at
`k >= 2`; middle sum `20(k^8+...+k^2) >= 0`; `32k > 0`.  ∎

## Hand proofs vs machine content

- Universal (hand): D4'''' no-tie; the exit-law assembly (given
  the recorded support shape and chain table); the staircase
  steps Delta_7 and Delta_10 (all k >= 2, given the family
  formula); monotonicity of r and of the exit-comparison ratio.
- Machine-verified on recorded grids (fail-closed, P0
  blob-pinned engine, X1 bridge): the t7 closed form (k=8..60,
  3 bases each), the B0inc7 table and upward chain (k=17..60;
  B=1000 for the k=17 spike, B=200 otherwise), the k=9..16
  reversal at all recorded bases k+2..200 plus chain absence on
  k+2..1000, the dominance windows j=7,8,9,10 (two bases per
  k), canonical exits (49 in the N7* group + the k=10,11,15
  band-crossing facts with frozen failing-slot sets + the
  k=9..19 full-band-jump / k=20,21 row-max structure), the
  count-9 census with the six dips and band membership, the
  segments (k=12..60, exceptions exactly the five published
  K8520 dip points), the 7-row staircase (k=9..60), the family
  law j=10 on the full slot domain (k=11..60), the Delta_10,
  Delta_9, Delta_8, Delta_7 polynomial identities, Delta_10
  positivity on k=11..300, the H9 anatomy cross-check (3/3),
  tamper detection 6/6.
- NOT claimed: a base-free hand proof of the dominance windows;
  a closed form for B0inc7(k) beyond the table; the count-9
  domain threshold B7(k) (single-crossing analysis open); the
  exit law outside the chain domain (k=9..21 canonical exits
  are model facts); the family law beyond k = 60 or for
  j >= 11 (c_11 = 13, e_11 = 2 is the next PREDICTION,
  unverified); 11x11 status UNKNOWN; verdicts not consumed.
  check.py / build.py not run (PC unreachable this session).

## Files

- `scripts/rowkminus7_exit.py` - the verifier (P0 + X1 + G1..G8).
- `output/rowkminus7_exit_report.json` - PASS report, 203,837
  checks.
- `MANIFEST.sha256` - SHA-256 of the two files above and this
  README.
