# caps-m4row-rowkminus6-exit (2027-01-02, 0930z fast lane)

Stage-2 kit for the SIXTH-LAST en_scan row (family row k-6) of
the caps m4 threshold program (K8490 single-scalar model): the
t6 CLOSED FORM (family law j=6 member), the EXIT LAW and
canonical census, the dominance shift-law extension (j = 6..9),
and the FAMILY LAW j=9 OUT-OF-SAMPLE VERIFICATION with the
Delta_9 staircase identity.

Status: ALL PASS, 186,978 machine checks (report in
`output/rowkminus6_exit_report.json`; stdout byte-identical
across two consecutive runs, ~37 s).  Provenance: blob-SHA-pinned
published T35-EXACT engine (P0, blob
`3f36104fef5db16957c966242804072d8c0546fe`), X1 extended-Newton
bridge (96 points, both directions, fail-closed), published
k58/59/60 prelim anatomy tables for H9.

## Theorem chain

**H1 (t6 closed form).**

```
t_{k-6,6} = 4(k-6)(k-1)^{k-1} / (k^{k-5} * D6(k)),
D6(k) = 4k^5 + k^4 + k^3 + k^2 + k + 1
```

base-free, support {0..6}, degree 6 in `a` on both sides,
`ncP[0..6] > 0`; verified `k = 9..60` at three bases per k
against the engine.  This is the j=6 member of the top-threshold
family law (K8519), independently re-verified here.

**H2 (increasing chain, B0inc6 table).**  For every `k = 14..60`
there is a minimal base `B0inc6(k)` with

```
t_0 < t_1 < t_2 < t_3 < t_4 < t_5 < t_6
```

at EVERY base `B >= B0inc6(k)` (verified upward: `B = 200` for
k >= 15, `B = 1000` for k = 14).  Table: **738** (k=14, a SPIKE —
at k=14 the chain heals STEP BY STEP from the top as B grows:
`-----+` at B=20, `----++` at B=200, `--++++` at B=500, complete
at 738), 154, 93, 70, 59, 53, 49, **47** (k=21..24, minimum
plateau), 48, ..., 108 (k=60).  `k = 9..13` have NO chain base
among the recorded bases `k+2..200`: `t_6 < t_5` throughout (the
j=6 reversal window, consistent with the dominance window
j=6: k >= 14).  NO closed form for `B0inc6(k)` is claimed.

**H3 (dominance windows, shift-law extension).**  Row k-j top
dominance `t_j > t_{j-1}` holds on the kit frame `k = 9..60`
exactly from

```
j = 6: k >= 14,   j = 7: k >= 17,   j = 8: k >= 19,   j = 9: k >= 21
```

(reversal sets {9..13}, {9..16}, {9..18}, {10..20}; sign
consistent across the two recorded bases at every k — base-free
evidence, hand proof open).  With K8505 (j=3: k>=6), K8507
(j=4: k>=9) and K8518 (j=5: k>=12) the shift-law table reads

```
6, 9, 12, 14, 17, 19, 21   (steps +3, +3, +2, +3, +2, +2)
```

The j=8 and j=9 windows are NEW (measured here for the first
time).

**H4 (no-tie, hand proof D4''' + machine echo).**
`k^{N+k-6} * D6(k) = 4(k-6)(k-1)^{N+k-1}` has NO integer
solutions for `k >= 9, N >= 1`.  Full hand proof below.  Machine
echo: zero solutions on `k = 9..60 x N = 1..300`.

**H5 (exit law).**  Under the chain (`k >= 14`,
`B >= B0inc6(k)`), row k-6 fails exactly on

```
N < N6*(k),   N6*(k) = min{N >= 1: k^{N+k-6} D6(k)
                            > 4(k-6)(k-1)^{N+k-1}}
```

(base-free).  At the canonical bases (`B = a0(k)-2`):
exit == N6* for ALL `k = 12..60` (49/49; `k = 19..60` are
theorem instances, canonical >= B0inc6(k); `k = 12..18` are
recorded model facts — at `k = 12..16` the row max is `t_0` and
`r(N6*)` jumps past the whole band, at `k = 17, 18` the row max
is `t_6` but canonical < B0inc6(k), so these are outside the
chain domain yet the exit still matches).  At `k = 9, 10, 11`
the exit is `N6*+1` (`r` crosses `t_6` at `N6*` inside the band
and clears the row max one step later; band-crossing structure
machine-checked).

**H6 (count-8 census).**  At the canonical bases the failing
range has count exactly 8 for all `k = 12..60` EXCEPT single
LAST-STEP dips at `N = N6*-1`:

```
k = 37 (count 5), 40 (2), 50 (4), 59 (1), 60 (6)
```

FIVE dips at FIVE DIFFERENT depths (row k-5 had only depths 3
and 4), and `k = 59, 60` are CONSECUTIVE — both new phenomena.
Machine-verified band membership:

```
count 5 <=> r in (t_1,t_2),  4 <=> (t_2,t_3),  2 <=> (t_4,t_5),
count 1 <=> r in (t_5,t_6),  6 <=> (t_0,t_1)
```

(count 1 means only the top slot is bad; count 6 means the six
slots t_1..t_6 are bad but r stays above t_0, so the j=0
double-count does not fire.)

**H7 (segments + 6-row staircase).**  At the canonical bases,
`k = 12..60`: on `[N6*(k), N5*(k))` the failing set is

```
{k-1: 3, k-2: 4, k-3: 5, k-4: 6, k-5: 7}
```

at every k EXCEPT the PUBLISHED row k-5 dip points
`N = N5*-1` at `k = 31, 35, 44, 51, 59` (the K8518 dips land
INSIDE the new segment; row k-5 has count 4/3/4/3/4 there, band
membership re-verified, other rows unchanged).  NO new
exceptions.  The 6-row staircase of exits
`N6* <= N5* <= N4* <= N3 <= N2 <= NEXP` holds at every
`k = 9..60`.  The new staircase step `t_{k-6,6} < t_{k-5,5}` is
hand-proved for ALL `k >= 2` (`Delta_6 > 0`, K8519 component
5), so `N6* <= N5*` is universal wherever both exits exist.

**H8 (family law j=9, OUT-OF-SAMPLE VERIFICATION).**

```
t_{k-9,9} = 11(k-9)(k-1)^{k-1} / (k^{k-8} D9(k)),
D9(k) = 11k^8 + 2(k^7 + ... + 1)
```

(`c_9 = 11, e_9 = 2`, the odd-j pattern predicted in K8519)
verified against the engine on the FULL slot domain
`k = 10..60` (three bases per k; first fit at k = 10).  The
staircase polynomial

```
Delta_9(k) = 5(k-7) D9(k) - 11k(k-9) D8(k)
          = 54k^8 + 18(k^7 + ... + k^2) + 29k - 80
```

EQUALS the staircase-gap family form (exact polynomial
identity, machine-checked; the Delta_6 identity is re-verified
too), is positive on `k = 10..200`, and is hand-positive for
ALL `k >= 2` (K8519 component 5 covers j = 9).  So GIVEN the
formula, the deepest NINE rows' top thresholds form a strict
staircase `t_{k-9,9} < ... < t_{k-1,1} = mu_k` for every
`k >= 10` — the formula itself is engine-verified to k = 60.

**H9 (published-data cross-check).**  The published k58/59/60
prelim ANATOMY row k-6 exits equal `N6*` at all three k
(170, 175, 179), 3/3 — an independent path: published model
tables vs the closed form.  (The anatomy convention is the true
first-pass exit; at k = 59 the row k-6 dip {174: 1} sits one
step below the anatomy exit 175 = N6*.)

## Hand proofs

**D4''' (no-tie).**  For all `k >= 9` (indeed `k >= 7`) and
`N >= 1`:

```
k^{N+k-6} D6(k) != 4(k-6)(k-1)^{N+k-1}.
```

Proof.  Suppose equality.  Since `gcd(k, k-1) = 1`, also
`gcd(k^{N+k-6}, (k-1)^{N+k-1}) = 1`, so `k^{N+k-6}` divides the
remaining factor `4(k-6)` (Euclid).  Hence
`k^{N+k-6} <= 4(k-6)`.  But `N >= 1` and `k >= 9` give
`N+k-6 >= 4 >= 2`, so `k^{N+k-6} >= k^2`, and

```
k^2 - 4(k-6) = k^2 - 4k + 24 > 0
```

for every integer k (discriminant `16 - 96 < 0`, positive
leading coefficient).  So `k^{N+k-6} >= k^2 > 4(k-6)`,
contradicting the divisibility bound.  ∎

**General no-tie lemma (conditional on the family formula).**
The same argument covers EVERY family row at once.  Let
`1 <= j <= k-1`, `k >= 3`, `N >= 1`, and suppose the family
formula `t_{k-j,j} = c_j(k-j)(k-1)^{k-1}/(k^{k-j+1} D_j(k))`
holds with `c_j <= j+2` (true for the whole recorded pattern:
`c_j = j+2` for odd `j >= 3`, `(j+2)/2` for even j, and
`c_1 = 1, c_2 = 2`).  Then the tie equation
`k^{N+k-j} D_j(k) = c_j(k-j)(k-1)^{N+k-1}` has NO integer
solutions: Euclid gives `k^{N+k-j} | c_j(k-j)`, hence
`k^{N+k-j} <= c_j(k-j) <= (j+2)(k-j)`, whose maximum over
`1 <= j <= k-1` is at most the real max `(k+2)^2/4 < k^2`
(since `3k^2 - 4k - 4 > 0` for `k >= 3`), while
`k^{N+k-j} >= k^{N+1} >= k^2`.  Contradiction.  ∎  So under the
family law, EVERY row's exit comparison is tie-free on the whole
recorded domain; the kit's fail-closed member is j=6 above
(and j=5 in K8518, j=4 in K8507).

**E2 assembly (exit law, universal under the recorded
hypotheses).**  Identical in structure to K8518 E2: support
(positions `7..k-1` have `ncP = ncS = 0`, never bad; positions
`0..6` have `ncP > 0`, grid-verified), chain (machine: B0inc6
table), `r(N) = k^{N-1}/(k-1)^N` strictly increasing,
`nbad(N) = 0` iff `r(N) >= t_6` (the j=0 double-count is
harmless since `r >= t_6 > t_0`), clearing denominators gives
the H4 comparison, the ratio multiplies by `k/(k-1) > 1` per
step, and D4''' upgrades minimality's `<=` to `<`.  Hence row
k-6 fails exactly on `N < N6*(k)`.  ∎

**Staircase step Delta_6.**  `t_{k-6,6} < t_{k-5,5}` iff
`Delta_6(k) > 0` where

```
Delta_6(k) = 4(k-5) D_6 - 7k(k-6) D_5
           = 27k^5 + 12k^4 + 12k^3 + 12k^2 + 20k - 35,
```

hand-positive for all `k >= 2` by the K8519 staircase-gap
family argument (leading term `27k^5 >= 27k^2 >= 108 > 35` at
`k >= 2`... precisely: `[j(j+3)/2]k^{j-1} >= 2j(j+3) > j^2-1`
with j=6: `54k^5 >= 54·32 > 35`; middle terms and `(3j+2)k`
nonnegative).  So `N6* <= N5*` universally where both exits
exist.  ∎

**Delta_9 positivity.**  Same family argument with j=9:
leading term `54k^8 >= [9·12/2]k^2 >= 2·9·12 = 216 > 80 =
j^2-1` for `k >= 2`; middle sum `18(k^7+...+k^2) >= 0`;
`(3·9+2)k > 0`.  ∎

## Hand proofs vs machine content

- Universal (hand): D4''' no-tie; the exit-law assembly (given
  the recorded support shape and chain table); the staircase
  steps Delta_6 and Delta_9 (all k >= 2, given the family
  formula); monotonicity of r and of the exit-comparison ratio.
- Machine-verified on recorded grids (fail-closed, P0
  blob-pinned engine, X1 bridge): the t6 closed form (k=9..60,
  3 bases each), the B0inc6 table and upward chain (k=14..60;
  B=1000 for the k=14 spike, B=200 otherwise), the k=9..13
  reversal at all recorded bases, the dominance windows
  j=6,7,8,9 (two bases per k), canonical exits (49/49 for
  k=12..60 plus the k=9,10,11 band-crossing facts and the
  k=12..16 full-band-jump / k=17,18 row-max structure), the
  count-8 census with the five dips and band membership, the
  segments (k=12..60, exceptions exactly the five published
  K8518 dip points), the 6-row staircase (k=9..60), the family
  law j=9 on the full slot domain (k=10..60), the Delta_9 and
  Delta_6 polynomial identities, Delta_9 positivity on
  k=10..200, the H9 anatomy cross-check (3/3), tamper
  detection 6/6.
- NOT claimed: a base-free hand proof of the dominance windows;
  a closed form for B0inc6(k) beyond the table; the count-8
  domain threshold B6(k) (single-crossing analysis open); the
  exit law outside the chain domain (k=9..11 canonical exits
  are model facts); the family law beyond k = 60 or for
  j >= 10 (c_10 = 6, e_10 = 1 is the next PREDICTION,
  unverified); 11x11 status UNKNOWN; verdicts not consumed.
  check.py / build.py not run (PC unreachable this session).

## Files

- `scripts/rowkminus6_exit.py` - the verifier (P0 + X1 + G1..G8).
- `output/rowkminus6_exit_report.json` - PASS report, 186,978
  checks.
- `MANIFEST.sha256` - SHA-256 of the two files above and this
  README.
