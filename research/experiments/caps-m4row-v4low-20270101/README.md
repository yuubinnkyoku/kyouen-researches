# Kit: V4-LOW-J234 (K8403, fast lane)

Theorem (2-variable universal, three slices of the t=0 column):

> For all integers `a >= 8`, `v >= 4` and `j in {2,3,4}`:
> `d_{a+1-j}(0)|(a,v) > 0`.
>
> I.e. the t=0 column is strictly positive at `k = a-1, a-2, a-3` on
> every board with `v >= 4, a >= 8`: the first three slices below the
> band top of Conjecture LOW-DIAG-NONNEG-V4 (K8400), v >= 4 side.
> (The band top `k = a+1` slice `j = 0` is trivially positive; `j = 1`
> (`k = a`) is K8402 DA-SIGN-COMPLETE.)

## Proof architecture (per j, identical to K8402's V4-DA-POS)

Let `N_j := 2 v^2 (v+1)^5 * d_{a+1-j}(0)/(a+1-j)!` (positive
prefactor). Algebraically (closed forms of the top coefficients of
`NumL_a` in `t`, K8401 derive machinery + near-diagonal Stirling):

```
N_j = (v+1)^a P_j + v^a Q_j
```

and with positive clearing factors `L_j`:

```
Nhat_j := L_j N_j = (v+1)^a A_j - v^a B_j
A_j = v^{p_j} R_j            (p = 4, 5, 6 for j = 2, 3, 4)
B_j = FACT_j(a,v) * W_j
   FACT_2 = (a-1)(v+1)^6
   FACT_3 = (a-2)(a-1)(v-1)(v+1)^7
   FACT_4 = (a-3)(a-2)(a-1)(v-1)(v+1)^8
L_2 = 12 v (v+1),  L_3 = 24 v^2 (v+1)^2,  L_4 = 2880 v^3 (v+1)^3
```

`R_j`, `W_j` are pinned integer bivariate polynomials (kit tables).

1. **R_j > 0** for `a >= 8, v >= 4`: shifted certificate at (8,4),
   all-nonneg, const 3,296,832 / 229,090,752 / 365,832,460,800 (G3).
   Hence `A_j > 0`.
2. **TRUNC** (hand, binomial theorem, omitted terms positive):
   `(1+1/v)^a >= sum_{i<=m} C(a,i)/v^i`, `C(a,i) >= 0`.
   Hand step:
   `Nhat_j = v^a[(1+1/v)^a A_j - B_j] >= v^a[sum_{i<=m} C(a,i) A_j v^{-i} - B_j]
   = v^{a-m} G'_m`.
3. **G'_m > 0** for `a >= 8, v >= 4` (G4): with `m = 2` (j=2),
   `m = 1` (j=3, j=4),
   `G'_m = sum_{i<=m} C(a,i) A_j v^{m-i} - v^m B_j`.
   The kit constructs the pinned integer polynomial from the tables by
   exact polynomial arithmetic (`C(a,2) = a(a-1)/2` is rational, so j=2
   pins `2 v^2 G'_2`), verifies its identity against the direct TRUNC
   formula on a 12x16 grid, and checks the shifted certificate at
   (8,4): all-nonneg, const 37,818,326,784 / 497,612,160,576 /
   6,308,757,113,241,600.
4. Hence `d_{a+1-j}(0) > 0` on the whole domain.

The N-form identities are tied to the engine on grid
`a in [8,22] x v in [4,18]` plus sparse points up to (100,4), (80,12),
(60,20) (G2, exact Fractions).

## Finite evidence beyond the theorem (G5)

- `j in {2,3,4}`: `a in [6,30] x v in [4,15]` (includes the a in {6,7}
  boundary, which is outside the universal claim) plus sparse large
  points (100,4), (100,30), (60,50): all strictly positive.
- Deep census `j in {5..8}`, `a in [8,40] x v in [4,10]`: all
  non-negative; the only zeros are the structural `k = 1` zeros
  `d_1(0) = 0` (from the board identities `NumL_a(a,0,v) = 0`,
  `NumL_a(a,1,v) = 0`) at (j=8, a=8, v in {4,5,6}); at (8,7) the t=1
  board identity degenerates and `d_1(0)|(8,7) > 0`.
- This is finite evidence for the remaining slices of
  LOW-DIAG-NONNEG-V4, NOT a theorem.

## Derivation notes

- The closed forms use the near-diagonal Stirling polynomials
  `S(n+1,n) = n(n+1)/2`,
  `S(n+2,n) = n(n+1)(n+2)(3n+1)/24`,
  `S(n+3,n) = n^2(n+1)^2(n+2)(n+3)/48`,
  `S(n+4,n) = n(n+1)(n+2)(n+3)(n+4)(15n^3+30n^2+5n-2)/5760`,
  verified against the exact recurrence in G6. The G2 engine tie is the
  correctness anchor; G6 documents the derivation inputs.
- Truncation order m decreases with depth: m = 4 (j=1, K8402),
  m = 2 (j=2), m = 1 (j=3), m = 1 (j=4). Deeper slices are more
  dominated by the `(v+1)^a` term.
- j = 5 would need `e_{a-4}` (5th top coefficient), beyond the current
  sigma machinery (sig_1..sig_4); left for a later pass.

## Verifier

`scripts/verify_v4low.py` (stdlib only, no sympy, no network):

- exact integer / Fraction arithmetic; fail-closed; deterministic,
  byte-identical rerun (md5 confirmed); runtime ~0.8 s;
- output: `output/v4low_verification.json` (status "ALL PASS").

Gates: G1-REG 320, G2-NFORM 696, G3-RCERT, G4-GCERT, G5-CENSUS 918 + 924
deep, G6-STIR 80.

Tamper tests (all fail-closed, observed): R2 coeff 96→95 => G2 FAIL;
G const +1 => G4 FAIL; W4 coeff 960→961 => G2 FAIL; R const +1 => G3
FAIL; FACT_4 constant term −6→−7 => G2 FAIL.

## Relations

- extends K8402 (V4-DA-POS covers j=1; same engine, same kit
  conventions; the TRUNC + shifted-certificate method is identical);
- first three slices of Conjecture LOW-DIAG-NONNEG-V4 (K8400) on the
  v >= 4 side;
- same engine as `research/experiments/caps-m4row-leadt0-20270101`,
  `caps-m4row-stair-t0-20270101`, `caps-m4row-dasign-20270101`.

## Postscript (0730z fast lane): slice j=5 (k=a-4) — Theorem V4-LOW-J5

`scripts/verify_v4low.py` extended in place (same file, same
conventions; the original j in {2,3,4} gates are unchanged and
still pass). The sigma machinery was extended to the 5th top
coefficient `e_{a-4}` (p5/s5 root-power sums of the six product
factors; s5 by Newton's identity from p1..p5), the j=5 N-form was
derived and tied to the engine, and both certificates were found.

**Theorem V4-LOW-J5 (2-variable universal)**: for all integers
`a >= 8`, `v >= 4`: `d_{a-4}(0)|(a,v) > 0`. With K8402 (j=1) and
the original theorem (j=2,3,4), the t=0 column is now strictly
positive on `k in {a-4, ..., a}` — five slices of
LOW-DIAG-NONNEG-V4 (K8400).

Structure (the j-patterns continue): `p_5 = 7` (`p_j = j+2`),
`FACT_5 = (a-4)(a-3)(a-2)(a-1)(v-1)(v+1)^9`
(`prod_{i=1}^{j-1}(a-i) * (v-1)(v+1)^{j+4}`), `L_5 = 5760 v^4
(v+1)^4`. `R_5`: 85 monomials — it carries an explicit `(a-4)`
factor, a new feature at j=5 (R_2/R_3/R_4 do not carry the
corresponding `(a-j+1)` factor; checked on the pinned tables:
R_2(1,.) sums to 300, R_3(2,.) to -3,348, R_4(3,.) to 1,735,220).
`W_5`: 38 monomials. Both pinned as integer tables.

Certificates: `R_5` shifted at (8,4): all-nonneg, 97 coefficients,
const 3,431,614,464,000. `G'_1` shifted at (8,4): all-nonneg, 190
coefficients, const 328,926,256,538,112,000. **m = 1** — M-DESCENT
continues 4 (j=1) → 2 (j=2) → 1 (j=3) → 1 (j=4) → 1 (j=5).

New/extended gates: G2 928 (four slices), G3/G4 with j=5 entries,
G5 census `j in {2..5}` (1,224 checks, includes the a in {6,7}
boundary and sparse large points, all strictly positive) + deep
census extended to `j in {6..9}` (924 checks, all non-negative;
k=0 zeros: 7 boards (j=9, a=8); k=1 zeros: 7 boards (j=8, a=8,
v in {4,5,6}; j=9, a=9, v in {4..7}) — exactly the `v <= a-2`
cases of T1-CLOSED-FORM, K8404), G6 gains `S(n+5,n) = n^2(n+1)^2
(n+2)(n+3)(n+4)(n+5)(3n^2+7n-2)/11520` (100 checks), G1 gains the
T1-CLOSED-FORM regression (779 checks; hand proof and dedicated
kit in K8404).

Verifier: ALL PASS ~0.9 s, deterministic byte-identical rerun
(md5 confirmed). Tamper tests (7, all fail-closed, observed):
R5 coeff 7741440→7741439 => G2 FAIL; W5 coeff 480→481 => G2 FAIL;
R_CONST5 +1 => G3 FAIL; G_CONST5 +1 => G4 FAIL; FACT_5 constant
term 24→25 => G2 FAIL; JM5 1→2 => G4 FAIL; T1 regression
3(a-5)→3(a-4) => G1 FAIL.

Derivation notes: the j=5 slice needed `e_{a-4}` (5th top
coefficient), beyond the sig_1..sig_4 machinery noted above as the
former blocker. The N-form engine tie was checked on 56 points
(a in {8..45} x v in {4..40} sparse) with exact Fractions before
pinning.

## Postscript 2 (0745z fast lane): slices j=6, j=7 — Theorem V4-LOW-J67

`scripts/verify_v4low.py` extended in place again (same file, same
conventions; all previously published gates for j in {2..5} are
unchanged and still pass — for j in {2..5} the new unified census
rules reduce exactly to the previous unconditional d > 0).

**Theorem V4-LOW-J67 (2-variable universal)**: for all integers
`a >= 8`, `v >= 4`: `d_{a-5}(0)|(a,v) > 0` and `d_{a-6}(0)|(a,v) > 0`.
With K8402 (j=1) and the earlier slices, the t=0 column is now
strictly positive on `k in {a-6, ..., a}` — seven slices of
LOW-DIAG-NONNEG-V4 (K8400), v >= 4 side.

Structure (j-patterns continue): `p_6 = 8`, `p_7 = 9` (`p_j = j+2`),
`FACT_6 = prod_{i=1}^{5}(a-i) * (v-1)(v+1)^10`,
`FACT_7 = prod_{i=1}^{6}(a-i) * (v-1)(v+1)^11`,
`L_6 = 1451520 v^5 (v+1)^5` (D_6 = 2903040),
`L_7 = 2903040 v^6 (v+1)^6` (D_7 = 5806080) — `L_j = (D_j/2)
v^{j-1}(v+1)^{j-1}` continues. `R_6`: 111 monomials (a-deg 12,
v-deg 9), carries an explicit `(a-5)(a-4)` factor; `R_7`: 140
monomials (a-deg 14, v-deg 10), carries `(a-6)(a-5)(a-4)`. `W_6`:
52 monomials; `W_7`: 68. All pinned as integer tables.

Certificates (both DIRECT shifts at (8,4), factors kept inside the
tables — the same gate structure as j=5, no division needed):
`R_6` shifted: all-nonneg, 128 coefficients, const
1,026,962,012,160,000. `G'_1`(j=6) shifted: all-nonneg, 250
coefficients, const 508,150,925,147,013,120,000. `R_7` shifted:
all-nonneg, 163 coefficients, const 197,522,841,600,000.
`G'_1`(j=7) shifted: all-nonneg, 318 coefficients, const
529,907,373,460,684,800,000. **m = 1 for both** — M-DESCENT
continues 4, 2, 1, 1, 1, 1, 1.

Derivation: EXP-POLY machinery (K8401) — per-v exact rational
interpolation in a (26-point solve at deg 12 for j=6, 30-point at
deg 14 for j=7), out-of-sample verified (j=6: a in [34,45],
v in [4,45]), then coefficient-wise exact v-fits. Validation: the
pinned R_5/W_5 tables were first reconstructed EXACTLY by the same
machinery (85/38 monomials, identical). Engine ties before pinning:
222/222 (j=6) and 220/220 (j=7) grid points, exact Fractions.

New/extended gates: G2 1392 (six slices), G3/G4 with j=6,7 entries
(G4 identity grid now degree-sized: 14x18 for j=6, 16x20 for j=7),
G5 unified census with the structural k-rules (k=0: board identity;
k=1: T1-CLOSED-FORM exact, K8404; k=2: T2-EXACT band, K8409;
k>=3: positive) over j in {2..7} (2,739 checks) + deep j in {8..11}
(903 checks; the only k=2 zeros are the T2-EXACT band points
(11,4),(12,4)), G6 gains S(n+6,n), S(n+7,n) (140 checks), new
G7-T2CENSUS (1,275 checks + 1,236 band-summand checks).

Near-diagonal Stirling closed forms added to G6:
`S(n+6,n) = n(n+1)...(n+6)(63n^5+315n^4+315n^3-91n^2-42n+16)/2903040`,
`S(n+7,n) = n^2(n+1)^2(n+2)...(n+7)(9n^4+54n^3+51n^2-58n+16)/5806080`,
both verified against the exact recurrence.

Verifier: ALL PASS ~2.2 s, 7 gates, deterministic byte-identical
rerun (md5 confirmed). Tamper tests (10, all fail-closed, observed):
R6 coeff +1 => G2 FAIL; W6 coeff +1 => G2 FAIL; R7 coeff +1 => G2
FAIL; R_CONST6 +1 => G3 FAIL; G_CONST7 +1 => G4 FAIL; FACT_6
constant term −120→−119 => G2 FAIL; G5 k=2 band edge +1 => G5 FAIL;
G7 band edge −1 => G7 FAIL; S(n+6,n) 63→64 => G6 FAIL; JM7 1→2 =>
G4 FAIL.

## Postscript 3 (0745z fast lane, continued): slice j=8 (k=a-7) — Theorem V4-LOW-J8

`scripts/verify_v4low.py` extended in place again (same file, same
conventions; all previously published gates for j in {2..7} are
unchanged and still pass).

**Theorem V4-LOW-J8 (2-variable universal)**: for all integers
`a >= 9`, `v >= 4`: `d_{a-7}(0)|(a,v) > 0`. With K8402 (j=1) and the
earlier slices, the t=0 column is now strictly positive on
`k in {a-7, ..., a}` — eight slices of LOW-DIAG-NONNEG-V4 (K8400),
v >= 4 side (j=8 needs `a >= 9` since its slice is `k = a-7 >= 2`;
for j in {2..7} the a = 8 row remains covered as before).

Derivation: the EXP-POLY machinery generalized to arbitrary j
(`derive_j8_main.py`: per-v 34-point exact linear solve in a at
degree 16, 42 v-values, out-of-sample at a in {50,55,60}). Before
trusting it on j=8, the j-generic code re-derived the pinned R_7/W_7
tables EXACTLY (140/68 monomials, L = 2903040, identical to the
postscript-2 tables). Engine tie 222/222 before pinning.

Structure (j-patterns continue): `p_8 = 10` (`p_j = j+2`),
`FACT_8 = prod_{i=1}^{7}(a-i) * (v-1)(v+1)^12`,
`L_8 = 696729600 v^7 (v+1)^7` (D_8 = 1393459200) —
`L_j = (D_j/2) v^{j-1} (v+1)^{j-1}` continues. `R_8`: 172 monomials
(a-deg 16, v-deg 11), carries an explicit
`(a-4)(a-5)(a-6)(a-7)` factor — the pattern "R_j carries
prod_{i=j-4}^{j-1}(a-i)" (four consecutive roots ending at j-1)
continues from R_5/R_6/R_7. `W_8`: 86 monomials (a-deg 9, v-deg 8).

**New feature — the uniform (8,4) shift breaks at j=8**: the direct
(8,4) shifts of R_8 and G'_1 have 16 / 24 negative coefficients
(first break of the pattern that held for all j in {2..7};
`cert_search_j8.py` documents the search: m in {1,2,3} at ten shift
points). But at (9,4) — exactly the natural domain boundary of the
slice, `k = a-7 >= 2 iff a >= 9` — BOTH certificates are
all-nonneg with positive constants: `R_8` shifted at (9,4): 202
coefficients, const 110,612,791,296,000,000; `G'_1`(j=8) shifted at
(9,4): 394 coefficients, const 1,452,949,481,197,928,448,000,000.
Hence `JSHIFT[8] = (9,4)` and **m = 1** — M-DESCENT continues
4, 2, 1, 1, 1, 1, 1, 1. Consistency: at a = 9 the slice is k = 2 and
the T2-EXACT band (K8409) is v <= 3, which never meets v >= 4.

New/extended gates: G2 1624 (seven slices), G3/G4 with j=8 entries
(G4 identity grid 18x22 for j=8; certificate shift points now
per-j via JSHIFT), G5 census unchanged (its deep j=8 rows,
a in [8,40] x v in [4,10], are now theorem-covered for a >= 9 and
remain ground truth at a = 8), G6/G7 unchanged.

Verifier: ALL PASS ~3.2 s, 7 gates, deterministic byte-identical
rerun (md5 confirmed). Tamper tests (8, all fail-closed, observed):
R8 coeff +1 => G2 FAIL; W8 coeff +1 => G2 FAIL; R_CONST8 +1 => G3
FAIL; G_CONST8 +1 => G4 FAIL; FACT_8 coefficient 6769→6768 => G2
FAIL; L_8 exponent (7,7)→(7,6) => G2 FAIL; dropped R8 monomial =>
G2 FAIL; JSHIFT[8] (9,4)→(8,4) => G3 FAIL (negative coefficient —
confirming the (9,4) boundary is genuinely necessary).

## Postscript 4 (0745z fast lane, continued): slice j=9 (k=a-8) — Theorem V4-LOW-J9

`scripts/verify_v4low.py` extended in place again (same file, same
conventions; all previously published gates for j in {2..8} are
unchanged and still pass). The theorem is now V4-LOW-J23456789.

**Theorem V4-LOW-J9 (2-variable universal)**: for all integers
`a >= 10`, `v >= 4`: `d_{a-8}(0)|(a,v) > 0`. With K8402 (j=1) and the
earlier slices, the t=0 column is now strictly positive on
`k in {a-8, ..., a}` — nine slices of LOW-DIAG-NONNEG-V4 (K8400) on
the v >= 4 side (j=9 needs `a >= 10` since its slice is
`k = a-8 >= 2`; for j in {2..7} the claim also holds at a = 8, and
j=8 at a = 9, as before).

Derivation: the j-generic EXP-POLY machinery (derive_j9_main.py:
per-v 38-point exact linear solve at degree 18, 42 v-values,
out-of-sample a in {50,55,60}; per-v solve cache j9_cache.json so the
run resumes after timeouts). Engine tie 222/222.

Structure (j-patterns continue): `p_9 = 11` (`p_j = j+2`),
`FACT_9 = prod_{i=1}^{8}(a-i) * (v-1)(v+1)^13`,
`L_9 = 1393459200 v^8 (v+1)^8` (`D_9 = 2786918400 = 2 D_8`), the
`L_j = (D_j/2) v^{j-1}(v+1)^{j-1}` pattern continues. `R_9`: 207
monomials (a-deg 18, v-deg 12); `W_9`: 106 monomials (a-deg 10,
v-deg 9). Both pinned as integer tables inside the verifier.

**Structural discovery — the R_j a-root law**: R_9 carries
`(a-4)(a-5)(a-6)(a-7)(a-8)` — five consecutive roots. Exact checks on
the pinned tables (as identities in v) give a-roots exactly {4} for
R_5, {4,5} for R_6, {4,5,6} for R_7, {4,5,6,7} for R_8 and
{4,5,6,7,8} for R_9, with NO a-roots for R_2/R_3/R_4. So the law is
`R_j = prod_{i=4}^{j-1}(a-i) * (rest)`, sharpening the postscript-3
"four consecutive roots ending at j-1" phrasing, which coincides with
this law only at j=8.

Certificates: at (9,4) both direct shifts have negative coefficients
(R_9: 25, G'_1: 43; consistent with T1-CLOSED-FORM — at a=9 the slice
is k=1, zero for v <= 7, and indeed both shifted constants vanish),
but at (10,4) — exactly the natural domain boundary
(k = a-8 >= 2 iff a >= 10) — BOTH certificates are all-nonneg, and
unlike j=8 the DIRECT R_9 shift already works:
`R_9` shifted (10,4): 245 coeffs, 0 negative, const
252,829,237,248,000,000; `G'_1` (m=1) shifted (10,4): 478 coeffs,
0 negative, const 14,846,197,535,487,295,488,000,000. Hence
`JSHIFT[9] = (10,4)`, m=1 (M-DESCENT 4,2,1,1,1,1,1,1,1). Consistency:
at a = 10 the slice is k = 2 and the T2-EXACT band (K8409) is v <= 3,
which never meets v >= 4.

New/extended gates: G2 1856 (eight slices), G3/G4 with j=9 entries
(G4 identity grid 20x24 for j=9; certificate shift points are
per-j via JSHIFT), G5 census unchanged (its deep j in {8..11} rows
already cover j=9; the a >= 10, v >= 4 part is now theorem-covered,
a in {8,9} remains structural ground truth), G6 gains S(n+8,n) =
n(n+1)...(n+8)(135n^7+1260n^6+3150n^5+840n^4-2345n^3+540n^2+404n-144)
/1393459200, G7 unchanged.

Verifier: ALL PASS ~5.2 s, 7 gates, deterministic byte-identical rerun
(md5 confirmed). Tamper tests (10, all fail-closed, observed):
R9 coeff +1; W9 coeff +1; JSHIFT[9] to (9,4); R_CONST[9] +1;
G_CONST[9] +1; FACT_9 exponent 13 to 12; L_9 constant +1; JM[9] to 2;
S(n+8,n) constant term -144 to -145; JP[9] to 10.

## Postscript 5 (0745z fast lane, continued 2): slice j=10 (k=a-9) — Theorem V4-LOW-J10

`scripts/verify_v4low.py` extended in place again (same file, same
conventions; all previously published gates for j in {2..9} are
unchanged and still pass). The theorem becomes **V4-LOW-J2TO10**.

**Theorem V4-LOW-J10 (2-variable universal)**: for all integers
`a >= 12`, `v >= 4`: `d_{a-9}(0)|(a,v) > 0`. The `a = 11` row of the
slice is `k = 2` and is NOT strictly positive on the `v >= 4` side:
`d_2(0)|(11,4) = 0` (T2-EXACT band `v <= (11-3)//2 = 4`), positive
for `v >= 5` (T2-EXACT, K8409). This is the FIRST slice whose
`k = 2` corner meets `v >= 4`: for `j <= 9` the T2 band on the
slice's `k = 2` row (`a = j+1`, band top `(j-2)//2`) stays `<= 3`;
at `j = 10` it reaches 4. Equivalently: strict positivity of the
slice on `v >= 4` requires `k >= ceil((j-1)/4)` (rows with
`(j-2)//k >= 4` carry structural zeros at `v = 4` by DK-ZEROS), so
the maximal universal domain of slice `j` on the `v >= 4` side
starts at `a = j - 1 + ceil((j-1)/4)` — for j=10 that is a = 12.

Derivation: the same j-generic EXP-POLY machinery
(`derive_j10_main.py`: per-v 42-point exact linear solve in a at
degree 20, 42 v-values, out-of-sample at a in {50,55,60}; per-v
solve cache `j10_cache.json`; `a_start` forced to `j-1 = 9`, the
k=0 column, since `derive_tables` hardcodes `a_start=8` which is
out of domain for j=10). Engine tie 222/222 before pinning.

Structure (j-patterns continue): `p_10 = 12`, `FACT_10 =
prod_{i=1..9}(a-i) * (v-1)(v+1)^14`, `L_10 = 183936614400 v^9
(v+1)^9` (`D_10 = 367873228800`), `A_10 = v^12 R_10` (245
monomials, a-deg 20, v-deg 13), `W_10` (128 monomials, a-deg 11,
v-deg 10). **R_10 carries the sextuple (a-4)(a-5)(a-6)(a-7)(a-8)
(a-9)** — the a-root law `prod_{i=4}^{j-1}(a-i)` is now pinned for
`j in {5..10}` (exact a-roots {4..9}, identity in v).

Certificates — NEW PHENOMENON: at the natural boundary (11,4)
(`k = a-9 >= 2 iff a >= 11`) both shifts are all-nonneg but their
constant terms are ZERO: `R_10` shifted (11,4): 291 coeffs, 0
negative, const 0; `G'_1` (m=1) shifted (11,4): 569 coeffs, 0
negative, const 0. The certificate degenerates exactly at the
T2-EXACT structural zero `d_2(0)|(11,4) = 0` (N-form forces
`R_10(11,4) = G'_1(11,4) = 0` there). The certificates therefore
sit at (12,4): `R_10` shifted (12,4): 292 coeffs, 0 negative, const
178,230,959,481,028,608,000,000; `G'_1` shifted (12,4): 570 coeffs,
0 negative, const 46,459,493,051,591,437,737,525,248,000,000.
Additionally (11,5) and (11,6) certify the a=11 row for v >= 5
(`G'_1` const 25,833,632,846,922,680,011,377,868,800,000 at
(11,5)), consistent with T2-EXACT. Hence `JSHIFT[10] = (12,4)`,
m=1 (M-DESCENT continues 4,2,1,1,1,1,1,1,1,1). Proof: R_10 > 0 for
a >= 12, v >= 4 (direct shift (12,4)); TRUNC m=1 (hand, binomial
theorem; valid since A_10 > 0 and m=1 <= a); G'_1 > 0 for
a >= 12, v >= 4 (shift (12,4)); hence `Nhat_10 >= v^{a-1} G'_1 > 0`.

New/extended gates: G2 2073 (j=10 tied on a in [9,22] x v in
[4,18] + sparse — the k=0 row a=9 is the board identity, both
sides vanish), G3/G4 with j=10 entries (G4 identity grid 22x27),
G5 census unchanged in code (its deep j in {8..11} rows already
cover j=10; the a >= 12, v >= 4 part is now theorem-covered; the
a=11 row is governed by the k=2 T2-EXACT rule including the
structural zero at (11,4) — 2 k=2 band zeros now appear in the
deep census: (11,4) and (12,4)), G6 gains S(n+9,n) =
n(n+1)...(n+9)(15n^8+180n^7+630n^6+448n^5-665n^4-100n^3+404n^2-144n)
/2786918400, G7 unchanged.

Verifier: ALL PASS ~8.0 s, 7 gates, deterministic byte-identical rerun
(md5 confirmed). Tamper tests (10, all fail-closed, observed):
R10 coeff +1; W10 coeff +1; JSHIFT[10] to (11,4); R_CONST[10] +1;
G_CONST[10] +1; FACT_10 exponent 14 to 13; L_10 constant +1; JM[10]
to 2; S(n+9,n) constant term -144 to -145; JP[10] to 11.

## Postscript 6 (0745z fast lane, continued 3): slice j=11 (k=a-10) — Theorem V4-LOW-J11

`scripts/verify_v4low.py` extended in place again (same file, same
conventions; all previously published gates for j in {2..10} are
unchanged and still pass). The theorem becomes **V4-LOW-J2TO11**.

**Theorem V4-LOW-J11 (2-variable universal)**: for all integers
`a >= 13`, `v >= 4`: `d_{a-10}(0)|(a,v) > 0`. The `a = 12` row of
the slice is `k = 2`: `d_2(0)|(12,4) = 0` (T2-EXACT band
`v <= (12-3)//2 = 4`), positive for `v >= 5` (K8409). The
slice-domain law `a >= j-1+ceil((j-1)/4)` (postscript 5) predicts
exactly this: j=11 gives `ceil(10/4) = 3`, i.e. the claim starts at
the k=3 row `a = 13`.

Derivation: the same j-generic EXP-POLY machinery
(`derive_j11_main.py`: per-v 46-point exact linear solve in a at
degree 22, 42 v-values, out-of-sample at a in {50,55,60}; per-v
solve cache `j11_cache.json`; `a_start = j-1 = 10`, the k=0
column). Engine tie 222/222 before pinning.

Structure (j-patterns continue): `p_11 = 13`, `FACT_11 =
prod_{i=1..10}(a-i) * (v-1)(v+1)^15`, `L_11 = 367873228800 v^10
(v+1)^10` (`D_11 = 735746457600 = 2*D_10` — the doubling pattern
`D_9 = 2*D_8`, broken at `D_10 = 132*D_9`, RESUMES), `A_11 = v^13
R_11` (286 monomials, a-deg 22, v-deg 14), `W_11` (152 monomials,
a-deg 12, v-deg 11). **R_11 carries the septuple
(a-4)(a-5)(a-6)(a-7)(a-8)(a-9)(a-10)** — the a-root law
`prod_{i=4}^{j-1}(a-i)` is now pinned for `j in {5..11}`.

Certificates: unlike j=10 (where the natural-boundary corner (11,4)
had all-nonneg shifts with ZERO constants), at the j=11 k=2 corner
(12,4) both shifts have NEGATIVE coefficients (R_11: 9, G'_1: 12)
with zero constants — the T2-EXACT structural zero
`d_2(0)|(12,4) = 0` degenerates the certificate in a second mode.
The certificates sit at (13,4): `R_11` shifted (13,4): 343 coeffs,
0 negative, const 1,169,606,255,214,329,856,000,000; `G'_1` (m=1)
shifted (13,4): 670 coeffs, 0 negative, const
1,323,590,982,225,251,803,676,540,928,000,000. Hence
`JSHIFT[11] = (13,4)`, m=1 (M-DESCENT continues
4,2,1,1,1,1,1,1,1,1,1). Proof: R_11 > 0 for a >= 13, v >= 4
(direct shift (13,4)); TRUNC m=1 (hand, binomial theorem; valid
since A_11 > 0 and m=1 <= a); G'_1 > 0 for a >= 13, v >= 4 (shift
(13,4)); hence `Nhat_11 >= v^{a-1} G'_1 > 0`.

New/extended gates: G2 2322 (j=11 tied on a in [10,22] x v in
[4,18] + sparse — the k=0 row a=10 is the board identity), G3/G4
with j=11 entries (G4 identity grid 24x28), G5 census unchanged in
code (its deep j in {8..11} rows already cover j=11; the a >= 13,
v >= 4 part is now theorem-covered; the a=12 row is governed by
the k=2 T2-EXACT rule including the structural zero at (12,4)),
G6 gains S(n+10,n) = n(n+1)...(n+10)(99n^9+1485n^8+6930n^7+8778n^6
-8085n^5-8195n^4+11792n^3-2068n^2-2288n+768)/367873228800, G7
unchanged.

Verifier: ALL PASS ~13.6 s, 7 gates, deterministic byte-identical
rerun (md5 confirmed). Tamper tests (10, all fail-closed, observed):
R11 coeff +1; W11 coeff +1; JSHIFT[11] to (12,4); R_CONST[11] +1;
G_CONST[11] +1; FACT_11 exponent 15 to 14; L_11 constant +1; JM[11]
to 2; S(n+10,n) constant term 768 to 769; JP[11] to 12.

## Postscript 7 (0745z fast lane, continued 4): slice j=12 (k=a-11) — Theorem V4-LOW-J12

**Theorem V4-LOW-J12 (2-variable universal).** For all integers
a >= 14, v >= 4: d_{a-11}(0)|(a,v) > 0. The a=13 row is the k=2
slice: d_2(0)|(13,4) = d_2(0)|(13,5) = 0 by T2-EXACT (band
v <= (13-3)//2 = 5), positive for v >= 6; rows a in {11,12} are
k in {0,1} (board identity / T1-CLOSED-FORM). Combined with
postscripts 1-6 the t=0 column is now universally positive on the
12 slices k in {a-11, ..., a} (v >= 4).

Derivation: same j-generic EXP-POLY machinery (derive_j12_main.py:
per-v 50-element exact linear solve in a, degree 24, 42 v-values,
out-of-sample a in {50,55,60}; per-v solve cache j12_cache.json;
a_start = j-1 = 11, the k=0 column). Engine tie 222/222. R_12: 330
monomials (a-deg 24, v-deg 15), W_12: 178 monomials (a-deg 13,
v-deg 12), L_12 = 12051526975488000 v^11 (v+1)^11, D_12 =
24103053950976000 = 32760*D_11 — the doubling D_11 = 2*D_10 breaks
again (D_9 = 2*D_8, D_10 = 132*D_9, D_11 = 2*D_10, D_12 =
32760*D_11; no clean pattern).

Structural: R_12 carries the octuple (a-4)..(a-11) — the a-root
law prod_{i=4}^{j-1}(a-i) is now pinned for j in {5..12} (8
consecutive a-roots, exact identity check over v in [4,19]).

**Slice-domain law: second verified prediction.** The law
a >= j-1+ceil((j-1)/4) (postscript 6) predicts for j=12:
ceil(11/4) = 3, a >= 14, JSHIFT[12] = (14,4) — CONFIRMED. At the
k=2 corner (13,4) both shifts have NEGATIVE coefficients (R_12:
22, G'_1: 30) with zero constants; at (13,5) G'_1 is all-nonneg
with zero constant: the certificate degeneration exactly tracks
the T2-EXACT band v <= 5 (structural zeros at BOTH (13,4) and
(13,5)).

Certificates at (14,4), m=1 (M-DESCENT continues
4,2,1,1,1,1,1,1,1,1,1,1): R_12 shifted (14,4): 398 coeffs, 0
negative, const 83,199,048,892,103,817,953,280,000,000; G'_1
shifted (14,4): 778 coeffs, 0 negative, const
402,004,343,306,127,297,089,334,662,922,240,000,000. Proof:
R_12 > 0 for a >= 14, v >= 4 (direct shift (14,4)); TRUNC m=1
(hand, binomial theorem; valid since A_12 > 0 and m=1 <= a);
G'_1 > 0 for a >= 14, v >= 4 (shift (14,4)); hence
Nhat_12 >= v^{a-1} G'_1 > 0.

New/extended gates: G2 2462 (j=12 tied on a in [11,22] x v in
[4,18] + sparse — the k=0 row a=11 is the board identity), G3/G4
with j=12 entries (G4 identity grid 26x30), G5 census deep loop
extended to j in {8..12} (the a >= 14, v >= 4 part is
theorem-covered; the a=13 row is governed by the k=2 T2-EXACT
rule including the structural zeros at (13,4) and (13,5)), G6
gains S(n+11,n) = n(n+1)...(n+11)(9n^10+165n^9+990n^8+1914n^7
-847n^6-3179n^5+2904n^4+1100n^3-2288n^2+768n)/735746457600, G7
unchanged.

Verifier: ALL PASS ~20.3 s, 7 gates, deterministic byte-identical
rerun (md5 confirmed). Tamper tests (10, all fail-closed, observed):
R12 coeff +1; W12 coeff +1; JSHIFT[12] to (13,4); R_CONST[12] +1;
G_CONST[12] +1; FACT_12 exponent 16 to 15; L_12 constant +1; JM[12]
to 2; S(n+11,n) constant term 768 to 769; JP[12] to 13.

## Postscript 8 (0745z fast lane, continued 5): slice j=13 (k=a-12) — Theorem V4-LOW-J13

**Theorem V4-LOW-J13 (2-variable universal).** For all integers
a >= 15, v >= 4: d_{a-12}(0)|(a,v) > 0. The a=14 row is the k=2
slice: d_2(0)|(14,4) = d_2(0)|(14,5) = 0 by T2-EXACT (band
v <= (14-3)//2 = 5), positive for v >= 6; rows a in {12,13,14}
below the claim are k in {0,1,2} (board identity /
T1-CLOSED-FORM / T2-EXACT). Combined with postscripts 1-7 the
t=0 column is now universally positive on the 13 slices
k in {a-12, ..., a} (v >= 4).

Derivation: same j-generic EXP-POLY machinery (derive_j13_main.py:
per-v 54-element exact linear solve in a, degree 26, 42 v-values,
out-of-sample a in {50,55,60}; per-v solve cache j13_cache.json;
a_start = j-1 = 12, the k=0 column). Engine tie 222/222. R_13:
377 monomials (a-deg 26, v-deg 16), W_13: 206 monomials (a-deg
14, v-deg 13), L_13 = 24103053950976000 v^12 (v+1)^12 = D_12,
i.e. D_13 = 2*D_12 — the doubling pattern RESUMES again
(D_9 = 2*D_8, D_10 = 132*D_9, D_11 = 2*D_10, D_12 = 32760*D_11,
D_13 = 2*D_12; alternating break/resume, no clean law).

Structural: R_13 carries the nonuple (a-4)..(a-12) — the a-root
law prod_{i=4}^{j-1}(a-i) is now pinned for j in {5..13} (9
consecutive a-roots, exact identity check over v in [4,19]).

**Slice-domain law: third verified prediction.** The law
a >= j-1+ceil((j-1)/4) predicts for j=13: ceil(12/4) = 3,
a >= 15, JSHIFT[13] = (15,4) — CONFIRMED (3 for 3). At the k=2
corner (14,4) both shifts have NEGATIVE coefficients (R_13: 37,
G'_1: 59) with zero constants; at (14,5) G'_1 has 12 negative
coefficients with zero constant: the degeneration again exactly
tracks the T2-EXACT band v <= 5 (structural zeros at BOTH (14,4)
and (14,5)), same shape as the j=12 a=13 row.

Certificates at (15,4), m=1 (M-DESCENT continues
4,2,1,1,1,1,1,1,1,1,1,1,1): R_13 shifted (15,4): 457 coeffs, 0
negative, const 179,530,991,885,129,487,482,880,000,000; G'_1
shifted (15,4): 894 coeffs, 0 negative, const
3,662,628,759,134,094,552,955,002,059,489,280,000,000. Proof:
R_13 > 0 for a >= 15, v >= 4 (direct shift (15,4)); TRUNC m=1
(hand, binomial theorem; valid since A_13 > 0 and m=1 <= a);
G'_1 > 0 for a >= 15, v >= 4 (shift (15,4)); hence
Nhat_13 >= v^{a-1} G'_1 > 0.

New/extended gates: G2 2634 (j=13 tied on a in [12,22] x v in
[4,18] + sparse — the k=0 row a=12 is the board identity), G3/G4
with j=13 entries (G4 identity grid 28x32), G5 census deep loop
extended to j in {8..13} (the a >= 15, v >= 4 part is
theorem-covered; the a=14 row is governed by the k=2 T2-EXACT
rule including the structural zeros at (14,4) and (14,5)), G6
gains S(n+12,n) = n(n+1)...(n+12)(12285n^11+270270n^10
+2027025n^9+5495490n^8+315315n^7-12882870n^6+5760755n^5
+14444430n^4-15875860n^3+2037672n^2+3327584n-1061376)
/24103053950976000, G7 unchanged.

Verifier: ALL PASS ~31.9 s, 7 gates, deterministic byte-identical
rerun (md5 confirmed). Tamper tests (10, all fail-closed, observed):
R13 coeff +1; W13 coeff +1; JSHIFT[13] to (14,4); R_CONST[13] +1;
G_CONST[13] +1; FACT_13 exponent 17 to 16; L_13 constant +1;
JM[13] to 2; S(n+12,n) constant term -1061376 to -1061375;
JP[13] to 14.
