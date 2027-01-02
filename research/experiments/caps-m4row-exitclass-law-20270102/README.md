# caps-m4row-exitclass-law (2027-01-02, 0945z fast lane, 2nd kit)

Exit CLASS LAW for the caps m4 threshold program: the adjacent-exit
trichotomy of K8526 (published as a census by the gendelta kit,
F3) is derived here in CLOSED FORM, and the gap tables are
completed for all `k >= 9`.  All statements are conditional on the
published family law closed forms (K8519/K8520/K8521, re-anchored
to the blob-pinned engine at P1) and the general no-tie lemma
(K8521); the algebra itself is hand-proved below.

Status: ALL PASS, 196,315 machine checks (report in
`output/exitclass_law_report.json`; stdout byte-identical across
two consecutive runs, ~31 s; external tamper test: a one-digit
mutation of the frozen Q_3 coefficient drives the kit to FAIL,
rc=1).  Provenance: blob-SHA-pinned published T35-EXACT engine
(P0, blob `3f36104fef5db16957c966242804072d8c0546fe`, published
output ALL PASS).

## Setup and notation

For `j = 2..6` the published exit is (inequality conventions
exactly as published: `>=` for j = 2, 3, 4, `>` for j = 5, 6):

```
N_j*(k) = min { N >= 1 :  k^(N+k-j) D_j(k)  >=  c_j (k-j) (k-1)^(N+k-1) }
```

with `D_j(k) = c_j k^(j-1) + e_j S_{j-2}(k)`, `S_m(k) = k^m + ... +
k + 1`, `c_j = j+2` (j odd) / `(j+2)/2` (j even), `e_j = 2` (j
odd) / `1` (j even) (the recorded parity pattern, published for
j = 1..9; `D_2 = 2k+1, D_3 = 5k^2+2k+2, D_4 = 3k^3+k^2+k+1,
D_5 = 7k^4+2k^3+2k^2+2k+2, D_6 = 4k^5+k^4+k^3+k^2+k+1`).
Dividing by `k^(k-j) D_j (k-1)^(k-1)`, the exit condition becomes

```
(k/(k-1))^N  >=  R_j(k),   R_j(k) = c_j (k-j) (k-1)^(k-1) / (k^(k-j) D_j(k))
```

and `R_j = k * t_{k-j,j}` is exactly the family law closed form
(K8521) times k.  Put

```
L(k) = log(k/(k-1)),   A_j(k) = log R_j(k) / L(k),
delta_j(k) = A_{j-1}(k) - A_j(k).
```

## T1 (class law — hand proof, machine echo G2)

**Theorem.**  Fix `j = 3..6`, `k >= 9` and ASSUME (i) the family
law closed forms above (machine-anchored to the engine, P1) and
(ii) the general no-tie lemma (K8521: the tie equation
`k^(N+k-j) D_j = c_j (k-j) (k-1)^(N+k-1)` has no integer
solution, so `A_j(k) notin Z`, for all `1 <= j <= k-1, k >= 3,
N >= 1` under `c_j <= j+2`).  Then

```
N_{j-1}* - N_j*  =  floor(delta_j) + 1 - [ {A_{j-1}} > {delta_j} ]
```

and in particular the adjacent-exit class (one-step / equal /
gap) is decided by the pair `(delta_j, {A_{j-1}})` alone.

*Proof.*  By (ii) `A_{j-1}, A_j notin Z`.  Write
`A_{j-1} = m + f` with `m = floor(A_{j-1}) in Z`, `0 < f < 1`,
and `delta_j = d + theta` with `d = floor(delta_j) in Z`,
`0 <= theta < 1`.  Since `A_j = A_{j-1} - delta_j =
(m - d) + (f - theta)` and `A_j notin Z`, we have `f != theta`,
and

```
ceil(A_j) = m - d + 1 - [f > theta]
```

(case `f > theta`: `0 < f - theta < 1`; case `f < theta`:
`A_j = (m-d-1) + (1 + f - theta)` with `0 < 1+f-theta < 1`, so
`ceil(A_j) = m - d`).  Also `ceil(A_{j-1}) = m + 1`.  The exit is
the ceiling: `N_j* = min{N >= 1 : (k/(k-1))^N >= R_j}`; since
`(k/(k-1))^N` is strictly increasing in N and `A_j notin Z`,
`N_j* = ceil(A_j)` (the frame's `A_j > 0` is machine-echoed in
G2 with margins — the ceil formula is checked against the exact
integer census at every `k = 9..200`).  Hence

```
N_{j-1}* - N_j* = (m+1) - (m-d+1-[f>theta])
                = d + 1 - [f > theta].   QED
```

*Machine echo (fail-closed):* G2 checks the prediction against
the exact integer census (`Nstar`, integer arithmetic only) at
`j = 3..6, k = 9..200`: FULL match, float margins `>= 1e-6`
(one near-boundary case within 100x margin), and
`N_j* = ceil(A_j)` echoed everywhere.

**Trichotomy dictionary** (immediate from the theorem):

```
one-step  <=>  d=1, f>theta   or  d=0, f<theta
equal     <=>  d=0, f>theta   (delta_j < 1)
gap       <=>  d=1, f<theta   or  d=2, f>theta
```

so every class forces `delta_j < 2` (gap needs `d <= 2`), gap
forces `delta_j >= 1`, and a double gap (`difference >= 3`)
forces `delta_j >= 2`.

## T2 (gap finiteness — hand proof + machine echo G3)

`delta_j >= 1` is an EXACT polynomial condition: with
`Delta_j = c_{j-1}(k-j+1) D_j - c_j k(k-j) D_{j-1}` (the K8524
staircase-gap numerator, hand-proved positive for all `j >= 3,
k >= 2`),

```
delta_j >= 1  <=>  log(1 + Delta_j/(k c_j (k-j) D_{j-1})) >= log(k/(k-1))
             <=>  Q_j(k) := (k-1) Delta_j - c_j k (k-j) D_{j-1}(k) >= 0
```

(the G1 exact rational identity
`R_{j-1}/R_j = 1 + Delta_j/(k c_j (k-j) D_{j-1})` is machine-
verified in rational arithmetic at `j = 3..6, k = 9..200`).

```
Q_3 = -k^3 + 27k^2 - 4k + 8
Q_4 = -k^4 + 48k^3 + 24k^2 - 5k + 15
Q_5 = -k^5 + 88k^4 + 28k^3 + 35k^2 - 6k + 24
Q_6 = -k^6 + 145k^5 + 40k^4 + 40k^3 + 48k^2 - 7k + 35
```

*Hand proofs of the thresholds:*

- `Q_3 < 0` for `k >= 27`: `Q_3 = -k^2(k-27) - 4k + 8` and
  `-k^2(k-27) <= 0`, `-4k+8 < 0` for `k >= 3`.
- `Q_4 < 0` for `k >= 49`: `Q_4 = -k^3(k-48) + 24k^2 - 5k + 15`,
  and for `k >= 49`, `-k^3(k-48) <= -k^3` while
  `24k^2 - 5k + 15 <= 39k^2 < k^3`, so `Q_4 < -k^3 + 39k^2 =
  k^2(39-k) < 0`.
- `Q_5 < 0` for `k >= 89`: `Q_5 = -k^4(k-88) + 28k^3 + 35k^2 -
  6k + 24`, and for `k >= 89`, `-k^4(k-88) <= -k^4` while
  `28k^3 + 35k^2 - 6k + 24 <= 87k^3 < k^4`, so
  `Q_5 <= -k^4 + 87k^3 = k^3(87-k) < 0`.
- `Q_6 < 0` for `k >= 164`: `Q_6 = -k^5(k-145) + 40k^4 + 40k^3 +
  48k^2 - 7k + 35`, and for `k >= 164`, `-k^5(k-145) <= -19k^5`
  while the rest is `<= 163k^4`, so `Q_6 <= k^4(163-19k) < 0`.

*Machine echo:* exact coefficient freeze, `Q_j < 0` echoed on
`k = threshold..5000`, exact last gap-possible `k` = 26, 48, 88,
145 (scan `9..20000`; the stretch between last-possible and the
hand threshold is checked explicitly), so beyond the recorded
tables no `delta_j >= 1` ever occurs.  Combined with the T1
dictionary (gap forces `delta_j >= 1`), the K8526 gap tables are
COMPLETE for all `k >= 9`:

```
j=3: {9, 14, 18, 23}
j=4: {10, 17}
j=5: {9, 10, 11, 13, 16, 24, 28, 33, 52, 58}
j=6: {9, 10, 11, 12, 14, 15, 25, 31, 35, 44, 51}
```

(machine census `k = 9..200` agrees exactly; the gendelta kit's
`k = 9..60` census is the subset).

## T3 (no double gaps — hand proof + machine echo G4)

A double gap (`difference >= 3`) forces `delta_j >= 2`, i.e. the
EXACT condition

```
Q2_j(k) := (k-1)^2 Delta_j - (2k-1) k c_j (k-j) D_{j-1}(k) >= 0
```

```
Q2_3 = -11k^4 + 53k^3 - 16k^2 + 12k - 8
Q2_4 = -16k^5 + 103k^4 - 6k^3 - 5k^2 + 20k - 15
Q2_5 = -22k^6 + 187k^5 - 32k^4 + 35k^3 - 6k^2 + 30k - 24
Q2_6 = -29k^7 + 306k^6 - 65k^5 + 40k^4 + 48k^3 - 7k^2 + 42k - 35
```

*Hand proofs:* `Q2_3 < 0` for `k >= 5` (`-11k^4+53k^3 =
-k^3(11k-53) <= -2k^3`, rest `< 12k`); `Q2_4 < 0` for `k >= 7`
(`-k^4(16k-103) <= -9k^4`, rest `<= 20k`); `Q2_5 < 0` for
`k >= 9` (`-k^5(22k-187) <= -11k^5`, rest `<= 65k^3 < 11k^5`);
`Q2_6 < 0` for `k >= 11` (`-k^6(29k-306) <= -13k^6`, rest
`<= 130k^4 < 13k^6` for `k >= 4`).

*Machine:* the only `Q2_j >= 0` cases on `k = 9..20000` are
`(j=6, k in {9, 10})`, and at both, `{A_5} > {delta_6}` with
margins 0.066 and 0.898 — by the T1 dictionary these give
difference exactly 2 (ordinary gaps, consistent with the j=6
gap table), never `>= 3`.  So the trichotomy is EXACTLY
three-valued for ALL `k >= 9, j = 3..6` (hand-complete,
conditional on the closed forms + no-tie).

## T4 (equal table extension — data)

Equal (`N_{j-1}* = N_j*`) requires `delta_j < 1` and
`{A_{j-1}} > {delta_j}`; unlike gaps this does NOT finitely
complete (`delta_j -> 0` as `k -> infinity`, so new equals may
appear at any k).  Recorded (closed-form census, `k = 9..200`):

```
j=3: {52, 58, 97, 123, 129, 138, 160, 198}
j=4: {102, 111, 139, 159, 169, 176, 186}
j=5: {158}
j=6: {}
```

The `k = 9..60` part extends the gendelta F3 census (which had
only j=3: {52, 58}); beyond `k = 60` this is a closed-form model
extension (engine-anchored only to k = 60, P1).

## Claim decomposition

- Machine-verified on recorded grids (fail-closed, blob-pinned
  engine): P0 provenance (published engine blob + published
  output ALL PASS); P1 the family law premises re-anchored to
  the engine (degree exactly j, support, base-free top ratio at
  base k+12, every `k = 9..60, j = 3..6`); G1 the exact rational
  ratio identity + Delta_j definition/family-form agreement
  (`k = 9..200`); G2 the class law echo vs the exact integer
  census + margins + the ceil formula (`k = 9..200`); G3 the Q_j
  coefficient freeze, threshold echoes, exact last gap-possible
  (scan to 20000); G4 the complete gap/equal tables + census
  (`k = 9..200`), the Q2_j freeze, threshold echoes, the
  `(6,9)/(6,10)` exclusion margins; G5 tamper 6/6; external
  tamper 1/1.
- Hand-proved (this README): T1 the class law identity (given
  the closed forms + no-tie); T2 the four Q_j negativity
  thresholds; T3 the four Q2_j negativity thresholds; the
  trichotomy dictionary.
- NOT claimed: the family law closed forms themselves beyond
  the machine anchor (k > 60, or j >= 10; j=10 is the 1000z
  lane's staked verification); the no-tie lemma unconditionally
  (it is conditional on `c_j <= j+2`); the equal tables beyond
  k = 200 (not finitely completing — new equals may occur);
  `A_j > 0` beyond the machine-echoed frame; j >= 7 adjacent
  exits (the 1000z lane's territory); any claim about 11x11
  (status UNKNOWN); verdicts not consumed; check.py / build.py
  not run (PC unreachable this session).

## Files

- `scripts/exitclass_law.py` - the verifier (P0 + P1 + G1..G5).
- `output/exitclass_law_report.json` - PASS report, 196,315
  checks.
- `MANIFEST.sha256` - SHA-256 of the two files above and this
  README.
