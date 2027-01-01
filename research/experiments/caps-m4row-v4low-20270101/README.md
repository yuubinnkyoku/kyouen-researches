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
