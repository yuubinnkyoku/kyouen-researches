# caps-m4row-rowkminus5-exit (2027-01-02, 0930z fast lane)

Stage-2 kit for the FIFTH-LAST en_scan row (family row k-5) of
the caps m4 threshold program (K8490 single-scalar model): the
t5 CLOSED FORM, the EXIT LAW and canonical census, the
dominance shift law, and the TOP-THRESHOLD FAMILY LAW for rows
k-j (j = 1..8) with the staircase-gap family.

Status: ALL PASS, 190,453 machine checks (report in
`output/rowkminus5_exit_report.json`; stdout byte-identical
across two consecutive runs, ~37 s).  Provenance: blob-SHA-pinned
published T35-EXACT engine (P0, blob
`3f36104fef5db16957c966242804072d8c0546fe`), X1 extended-Newton
bridge (96 points, both directions, fail-closed), published
k58/59/60 prelim tables for F9.

## Theorem chain

**F1 (t5 closed form).**

```
t_{k-5,5} = 7(k-5)(k-1)^{k-1} / (k^{k-4} * A5(k)),
A5(k) = 7k^4 + 2k^3 + 2k^2 + 2k + 2
```

base-free, support {0..5}, degree 5 in `a` on both the P and S
sides, `ncP[0..5] > 0`; verified `k = 9..60` at three bases per
k against the engine.  Machine-DERIVED by an exact rational fit
of `u5(k) = t5 * k^{k-3}/(k-1)^{k-1} = 7k(k-5)/A5(k)` on 52
points; the Lemma-E hand derivation (fifth lead coefficient)
stays OPEN.  Note `A5 = D_5` of the family law (F8).

**F2 (increasing chain, B0inc5 table).**  For every `k = 12..60`
there is a minimal base `B0inc5(k)` with

```
t_0 < t_1 < t_2 < t_3 < t_4 < t_5
```

at EVERY base `B >= B0inc5(k)` (verified through `B = 200`;
table: 161 (k=12), 79, 56, 42, 29, 22, 20 (k=18, the minimum),
then `k+2` exactly for all `k = 18..60`, reaching 62 at k=60).
`k = 9..11` have NO chain base among the recorded bases
`k+2..200`: `t_5 < t_4` at every one of them (the one-row-deeper
analogue of the K8507 D3' reversal window).  NO closed form for
`B0inc5(k)` is claimed beyond reading the table.

**F3 (dominance windows, shift law).**  Row k-j top dominance
`t_j > t_{j-1}` holds on the kit frame `k = 9..60` exactly from

```
j = 5: k >= 12,   j = 6: k >= 14,   j = 7: k >= 17
```

(reversal sets {9,10,11}, {9..13}, {9..16}; sign consistent
across the two recorded bases at every k — base-free evidence,
the Wronskian-style hand proof stays open).  With K8505 (j=3:
k>=6) and K8507 D3' (j=4: k>=9) the shift-law table reads
6, 9, 12, 14, 17: the j=6 step is +2, not +3.

**F4 (no-tie, hand proof D4'' + machine echo).**
`k^{N+k-5} * A5(k) = 7(k-5)(k-1)^{N+k-1}` has NO integer
solutions for `k >= 9, N >= 1`.  Full hand proof below.  Machine
echo: zero solutions on `k = 9..60 x N = 1..300`.

**F5 (exit law).**  Under the chain (`k >= 12`,
`B >= B0inc5(k)`), row k-5 fails exactly on

```
N < N5*(k),   N5*(k) = min{N >= 1: k^{N+k-5} A5(k)
                            > 7(k-5)(k-1)^{N+k-1}}
```

(base-free).  At the canonical bases (`B = a0(k)-2`):
exit == N5* for ALL `k = 11..60` (50/50; `k = 16..60` are
theorem instances, canonical >= B0inc5(k); `k = 11..15` are
recorded model facts — at k=11 the row max is `t_0` and
`r(N5*)` jumps past the whole threshold band, machine-checked).
At `k = 9, 10` the exit is `N5*+1` (`r` crosses `t_5` at `N5*`
inside the band and clears the row max `t_0` one step later;
band-crossing structure machine-checked).

**F6 (count-7 census).**  At the canonical bases the failing
range has count exactly 7 for all `k = 12..60` EXCEPT single
LAST-STEP dips at `N = N5*-1`:

```
k = 31 (count 4), 35 (3), 44 (4), 51 (3), 59 (4)
```

machine-verified band membership: count 4 ⟺ `r(N5*-1)` in
`(t_1, t_2)`, count 3 ⟺ `r(N5*-1)` in `(t_2, t_3)`.

**F7 (segments + 5-row staircase).**  At the canonical bases,
`k = 12..60`: on `[N5*(k), N4*(k))` the failing set is

```
{k-1: 3, k-2: 4, k-3: 5, k-4: 6}
```

at every k EXCEPT the row k-4 dip points `N = N4*-1` at
`k = 24, 28` (the PUBLISHED K8508 dips) and `k = 52, 58` (NEW
instances of the same phenomenon, `r(N4*-1)` in `(t_2, t_3)` of
row k-4), where row k-4 has count 2.  The 5-row staircase of
exits `N5* <= N4* <= N3 <= N2 <= NEXP` holds at every
`k = 12..60`.  The new staircase STEP `t_{k-5,5} < t_{k-4,4}` is
hand-proved for ALL `k >= 1` (Delta_5 below), so
`N5* <= N4*` is universal wherever both exits exist.

**F8 (top-threshold family law, j = 1..8).**

```
t_{k-j,j} = c_j (k-j) (k-1)^{k-1} / (k^{k-j+1} D_j(k)),
D_j(k) = c_j k^{j-1} + e_j (k^{j-2} + ... + k + 1),
c_j = j+2 (odd j >= 3), (j+2)/2 (even j);  e_j = 2 (odd), 1 (even)
```

(j = 1 is the degenerate anchor: `c_1 = 1, e_1 = 0, D_1 = 1`,
giving `mu_k = (k-1)^k/k^k` exactly.)  j = 2..5 reproduce the
PUBLISHED closed forms (K8501 / K8505 / K8507 / F1) exactly;
j = 6, 7, 8 were obtained as OUT-OF-SAMPLE PREDICTIONS of the
c/e pattern and are verified against the engine on the FULL
slot domain `k = j+1..60` (three bases per k for k >= 9, sub-9
domain scan included).  The adjacent-row staircase polynomials

```
Delta_j(k) = c_{j-1}(k-j+1) D_j(k) - c_j k (k-j) D_{j-1}(k)
```

are recorded for j = 2..8 (ascending coefficients in the
report), positive on `k = j+1..200`, and EQUAL the
staircase-gap family

```
Delta_j(k) = [j(j+3)/2] k^{j-1} + 2j (k^{j-2} + ... + k^2)
             + (3j+2) k - (j^2 - 1)      (j = 3..8; j = 2: 3k-1)
```

(machine-checked polynomial identity per j), which is
hand-positive for ALL `k >= 2` (proof below).  So the top
thresholds of the deepest eight rows form a STRICT staircase
`t_{k-8,8} < ... < t_{k-1,1} = mu_k` for every `k >= 9` —
universal given the family formula, which is engine-verified to
k = 60.

**F9 (published-data cross-check).**  The published k58/59/60
prelim kit row k-5 exits (rows_k_minus convention: first N
where the count departs from the staircase count 7) equal
`N5*` at k = 58, 60 and `N5*-1` at k = 59 — where the published
convention lands exactly on the F6 dip point `{175: 4}`.  The
published anatomy exits (first nbad = 0) equal `N5*` at all
three k (171, 176, 180).  Independent path: published model
tables vs the closed form.

## Hand proofs

**D4'' (no-tie).**  For all `k >= 9` (indeed `k >= 6`) and
`N >= 1`:

```
k^{N+k-5} A5(k) != 7(k-5)(k-1)^{N+k-1}.
```

Proof.  Suppose equality.  Since `gcd(k, k-1) = 1`, also
`gcd(k^{N+k-5}, (k-1)^{N+k-1}) = 1`, so `k^{N+k-5}` divides the
remaining factor `7(k-5)` (Euclid).  Hence
`k^{N+k-5} <= 7(k-5)`.  But `N >= 1` and `k >= 9` give
`N+k-5 >= 5 >= 2`, so `k^{N+k-5} >= k^2`, and

```
k^2 - 7(k-5) = k^2 - 7k + 35 > 0
```

for every integer k (discriminant `49 - 140 < 0`, positive
leading coefficient).  So `k^{N+k-5} >= k^2 > 7(k-5)`,
contradicting the divisibility bound.  ∎

**E2 assembly (exit law, universal under the recorded
hypotheses).**  Assume the support shape (positions `6..k-1`
have `ncP = ncS = 0`, so `s_j = 0`, never bad; positions
`0..5` have `ncP > 0` — grid-verified machine fact), the chain
`t_0 < ... < t_5` (machine: the B0inc5 table), and `r(N) =
k^{N-1}/(k-1)^N` (strictly increasing: `r(N+1)/r(N) =
k/(k-1) > 1`).  Then `nbad(N) = 0` iff `r(N) >= t_j` for all
j, iff `r(N) >= t_5` (chain); the `j = 0` double-count slot is
harmless because `r >= t_5 > t_0` forces `s_0 > 0`.  Clearing
denominators, `r(N) >= t_5` iff `k^{N+k-5} A5(k) >=
7(k-5)(k-1)^{N+k-1}`, and the ratio of the two sides multiplies
by `k/(k-1) > 1` each step, so the passing set is a tail and by
D4'' the first passing N is exactly `N5*` (minimality gives
`<=` on the failing side, D4'' upgrades it to `<`).  Hence row
k-5 fails exactly on `N < N5*(k)`.  ∎

**Staircase step Delta_5.**  `t_{k-5,5} < t_{k-4,4}` iff
`Delta_5(k) > 0` where (with `D_5 = A5`, `D_4 = 3k^3+k^2+k+1`)

```
Delta_5(k) = 3(k-4) D_5 - 7k(k-5) D_4
           = 20k^4 + 10k^3 + 10k^2 + 17k - 24.
```

For `k >= 1` every monomial is minimized at k = 1, so
`Delta_5(k) >= Delta_5(1) = 20+10+10+17-24 = 33 > 0`.  ∎
(Universal: the step holds for ALL k >= 1, in particular
wherever both rows exist.)

**Staircase-gap family positivity.**  For j >= 3 and k >= 2:

```
Delta_j(k) = [j(j+3)/2] k^{j-1} + 2j SUM_{i=2}^{j-2} k^i
             + (3j+2) k - (j^2 - 1) > 0.
```

Proof: the leading term is at least `[j(j+3)/2] k^2 >=
2j(j+3) = 2j^2 + 6j` (using `j-1 >= 2` and `k >= 2`), and
`2j^2 + 6j > j^2 - 1` iff `j^2 + 6j + 1 > 0`, true for all
j >= 1; the middle sum is >= 0 and `(3j+2)k > 0`.  For j = 2,
`Delta_2 = 3k-1 > 0` for k >= 1.  ∎  So GIVEN the family
formula F8, the eight-row top-threshold staircase is strict
for every k >= 9; the formula itself is engine-verified only to
k = 60 (and j = 2..5 are the published, independently derived
forms).

## Hand proofs vs machine content

- Universal (hand): D4'' no-tie; the E2 exit-law assembly
  (given the recorded support shape and chain table); the
  staircase steps Delta_5 (all k >= 1) and the staircase-gap
  family positivity (all j >= 3, k >= 2, given the formula);
  monotonicity of r and of the exit-comparison ratio; the
  anchor case j = 1 of the family law.
- Machine-verified on recorded grids (fail-closed, P0
  blob-pinned engine, X1 bridge): the t5 closed form (k=9..60,
  3 bases each), the B0inc5 table and upward chain (k=12..60
  to B=200), the k=9..11 reversal at all recorded bases, the
  dominance windows j=5,6,7 (two bases per k), canonical exits
  (50/50 for k=11..60, plus the k=9,10 band-crossing facts),
  the count-7 census with the five dips and band membership,
  segments (k=12..60, exceptions {24,28,52,58}), the family
  law j=6,7,8 on the full slot domain (k=j+1..60), the
  polynomial identity Delta_j = staircase-gap family (j=2..8),
  Delta_j positivity on k=j+1..200, the F9 prelim cross-check,
  tamper detection 6/6.
- NOT claimed: the Lemma-E hand derivation of t5 (machine
  fit + verification only); a closed form for B0inc5(k) beyond
  the table; a base-free hand proof of the dominance windows
  (two-base sign consistency only); the count-7 domain
  threshold B5(k) (single-crossing analysis open); the exit law
  outside the chain domain (k=9,10,11 exits are model facts);
  the family law for j >= 9 (c_9 = 11, e_9 = 2 is a PREDICTION,
  unverified); 11x11 status UNKNOWN; verdicts not consumed.
  check.py / build.py not run (PC unreachable this session).

## Files

- `scripts/rowkminus5_exit.py` - the verifier (P0 + X1 + G1..G8).
- `output/rowkminus5_exit_report.json` - PASS report, 190,453
  checks.
- `MANIFEST.sha256` - SHA-256 of the two files above and this
  README.
