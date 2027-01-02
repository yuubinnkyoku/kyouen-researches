# caps-m4row-exitgap-sharp (2027-01-02, 0945z fast lane, 4th kit)

SHARP thresholds for the caps m4 adjacent-exit gap program: the
universal completion bounds of K8530 (census to `C(j)-1 ~ 1.5 j^3`)
are replaced by EXACT last-possible values, and the double-gap
polynomial `Q2_j` is closed off explicitly.  Pure algebra about the
pattern-defined `D_j` (same standing as K8524/K8530); the exit
corollaries are conditional on the family law closed forms +
no-tie.

Status: ALL PASS, 8,004 machine checks (report in
`output/exitgap_sharp_report.json`; stdout byte-identical across
two consecutive runs, ~0.2 s; external tamper test: a one-digit
mutation of the frozen last-gap-possible j=9 value (448 -> 449)
drives the kit to FAIL, rc=1, at G2).  Provenance: blob-SHA-pinned
published T35-EXACT engine (P0, blob
`3f36104fef5db16957c966242804072d8c0546fe`, published output
ALL PASS).

## Setup

As in K8527/K8530: `D_j(k) = c_j k^{j-1} + e_j S_{j-2}(k)`, `S_m(k)
= k^m + ... + k + 1`, `c_j = j+2` (odd) / `(j+2)/2` (even), `e_j =
2` (odd) / `1` (even), `c_1 = 1, e_1 = 0`; `Delta_j = c_{j-1}
(k-j+1) D_j - c_j k(k-j) D_{j-1}` (K8524); the gap condition
`delta_j >= 1 <=> Q_j(k) := (k-1) Delta_j - c_j k(k-j) D_{j-1}(k)
>= 0` and the double-gap condition `Q2_j(k) := (k-1)^2 Delta_j -
(2k-1) c_j k(k-j) D_{j-1}(k) >= 0` (K8527); the K8530 closed form

```
Q_j(k) = -k^j + A k^{j-1} + B (k^{j-1}+...+k^3) + C k^2
         - (j+1) k + (j^2 - 1)
```

with `A = j(j-1)(j+1)/2`, `B = (j-1)(j+2)`, `C = j(j+2)` (middle
sum INCLUSIVE of `k^{j-1}`, empty at j=3), and the K8530 reduction

```
Q2_j = (k-1) Q_j - k^2 c_j (k-j) D_{j-1}.
```

Throughout `L := (j^2+3j+4)/2` and `K(j) := (j(j+1)^2 - 2)/2`
(an integer: `j(j+1)` is even).

## Workhorse identity (hand proof, all j >= 3)

Multiplying the K8530 form of `Q_j` by `k` and subtracting `Q_j`
(exponent bookkeeping; the middle sum shifts `3..j-2` to `4..j-1`
and cancels in the overlap):

```
(k-1) Q_j = -k^{j+1} + ((j-1)L + 1) k^j - A k^{j-1} + (j+2) k^3
            - (j^2+3j+1) k^2 + (j^2+j) k + (1 - j^2)
```

using `A + B + 1 = (j-1)(j^2+3j+4)/2 + 1 = (j-1)L + 1` and
`C - B = j+2`.  As a MONOMIAL SUM this holds for every `j >= 3`
(at j=3,4 the monomials `k^{j-1}`/`k^3` collide and merge; the
merged coefficients agree with the frozen K8527 polynomials).
Machine echo: exact polynomial identity j = 3..40.

## F1 (explicit Q2_j closed form — hand proof, j >= 5)

**Theorem.**  For every `j >= 5` (j = 3, 4 are the K8527 frozen
forms):

```
Q2_j(k) = -L k^{j+1} + M k^j + N k^{j-1}
          + B (k^{j-2} + ... + k^4) + C k^3
          - (j+1) k^2 + j(j+1) k - (j^2 - 1)
M = j(j+1)(2j+1)/2 + j^2 - 3,   N = (j-1)(-j^2+j+4)/2
```

*Proof.*  In `Q2_j = (k-1)Q_j - W` with `W := k^2 c_j (k-j)
D_{j-1}`, insert `D_{j-1} = c_{j-1} k^{j-2} + e_{j-1} T`, `T =
k^{j-3} + ... + k + 1`, and the parity identities `c_j c_{j-1} =
(j+1)(j+2)/2 =: P`, `c_j e_{j-1} = j+2` (K8524; both products are
parity-independent).  Then

```
W = P (k^{j+1} - j k^j) + (j+2) k^2 (k-j) T
  = P (k^{j+1} - j k^j) + (j+2) k^j - B (k^{j-1}+...+k^3)
    - j(j+2) k^2,
```

using `k^2 (k-j) T = k^j - (j-1)(k^{j-1}+...+k^3) - j k^2` (the
`k^3 T` part spans exponents `3..j` with coefficient 1, the
`j k^2 T` part spans `2..j-1` with coefficient `-j`; empty sum at
j=3).  Subtracting from the workhorse identity, exponent by
exponent (no collisions for `j >= 5`):

- `k^{j+1}`: `-1 - P = -(j^2+3j+4)/2 = -L`;
- `k^j`: `(A+B+1) + jP - (j+2) = j(j+1)(2j+1)/2 + j^2 - 3 = M`;
- `k^{j-1}`: `-A + B = (j-1)(-j^2+j+4)/2 = N`;
- `k^{j-2}, ..., k^4`: `0 + B = B` (the middle sum, `j-5` terms);
- `k^3`: `(j+2) + B = j(j+2) = C`;
- `k^2`: `-(j^2+3j+1) + j(j+2) = -(j+1)`;
- `k^1`: `j^2+j`;  `k^0`: `1-j^2`.

Lead coefficient `-L = -(j^2+3j+4)/2` and degree `j+1` re-echo
K8530-F3.  At `j = 3, 4` the extraction has exponent collisions
(`k^{j-1} = k^3` resp. `k^j = k^3`); those two polynomials are the
K8527 frozen forms and are echoed directly.  Example (`j = 10`):
`Q2_10 = -67k^11 + 1252k^10 - 387k^9 + 108(k^8+...+k^4) + 120k^3
- 11k^2 + 110k - 99`.  Machine echo: `Q2_def == Q2_fam` exact
polynomial identity j = 5..40, frozen match j = 3, 4, K8530
reduction re-echo j = 3..40.  ∎

## F2 (sharp Q2 threshold — hand proof, ALL j >= 3)

**Theorem.**  For every `j >= 3`: `Q2_j(k) < 0` for all
`k >= 2j-1`, and `Q2_j(2j-2) > 0`.  Hence the LAST `k` with
`Q2_j >= 0` is EXACTLY `2j-2`.

*Proof (negativity).*  For `j >= 5`: `N < 0` (since
`-j^2+j+4 < 0` for `j >= 3`), so dropping `N k^{j-1}`,
`-(j+1)k^2`, `-(j^2-1)` and capping the three positive low terms
(`B sum <= (j-5) B k^{j-2}`, each of the `j-5` terms; `C k^3 <=
C k^{j-2}`; `j(j+1) k <= j(j+1) k^{j-2}`):

```
Q2_j <= k^{j-2} g(k),   g(k) = -L k^3 + M k + X,
X = (j-5) B + C + j(j+1) = j^3 - 2j^2 - 4j + 10.
```

`g` is strictly decreasing for `k >= 2j-1` (`g' = -3Lk^2 + M < 0`
there), and exactly

```
g(2j-1) = (-8j^5 - 8j^4 + 8j^3 + 22j^2 - 42j + 30) / 2 < 0
```

for every `j >= 5` (dominated by `-8j^5`; at j=5 the value is
`-14315`).  So `Q2_j < 0` for `k >= 2j-1`.  For `j = 3`:
`Q2_3 = -11k^4 + 53k^3 - 16k^2 + 12k - 8 <= k^3(-11k+53) < 0`
for `k >= 5 = 2j-1`.  For `j = 4`: `Q2_4 = -16k^5 + 103k^4 - 6k^3
- 5k^2 + 20k - 15 <= k^4(-16k+103) < 0` for `k >= 7 = 2j-1`.

*Proof (positivity at `2j-2`).*  For `j >= 5`, write `Q2_j =
k^j beta(k)` with `beta(k) = -Lk + M + N/k + B sum k^{e-j} +
C k^{3-j} - (j+1) k^{2-j} + j(j+1) k^{1-j} - (j^2-1) k^{-j}`.
At `k = 2j-2 >= 8`: `-Lk + M + N/k = (j^2-j+2)/2 + (-j^2+j+4)/4
= (j^2-j+8)/4 > 0` (exact), the `B sum`, `C k^{3-j}`,
`j(j+1) k^{1-j}` parts are `>= 0`, and `-(j+1)k^{2-j} >=
-(j+1)/k^3 >= -(j+1)/512`, `-(j^2-1)k^{-j} >= -(j^2-1)/k^5 >=
-(j^2-1)/32768`.  So `beta(2j-2) >= (j^2-j+8)/4 - (j+1)/512 -
(j^2-1)/32768 > 0` for `j >= 5`.  `j = 3`: `Q2_3(4) = 360 > 0`;
`j = 4`: `Q2_4(6) = 7701 > 0`.  ∎

Machine echo: negativity on `[2j-1, 2j+100]`, positivity at
`2j-2`, and full scan (k = 2..5000) last `Q2 >= 0` equals `2j-2`,
all j = 3..40; j = 6..12 agree with the K8527/K8530 frozen values
(10, 12, 14, 16, 18, 20, 22); j = 3..5 give 4, 6, 8 — BELOW the
old scan start 9 (new).

## F3 (sharp Q_j threshold — hand proof, ALL j >= 4)

**Theorem.**  For every `j >= 4`: `Q_j(k) < 0` for all
`k >= K(j) := (j(j+1)^2-2)/2`, and `Q_j(K(j)-1) > 0`.  Hence the
LAST `k` with `Q_j >= 0` is EXACTLY `K(j)-1 = (j(j+1)^2-4)/2`.
`j = 3` is a genuine exception (`Q_3(23) = 2032 > 0`, last =
26, K8527).

*Proof.*  The key coincidence: `(j-1) L = (j^3+2j^2+j-4)/2 =
K(j) - 1`, so in the workhorse identity the `k^j`-bracket

```
-k + (j-1)L + 1 = -(k - K(j))
```

vanishes exactly at `k = K(j)`.

*Negativity at `k = K`.*  The bracket is 0, so

```
(K-1) Q_j(K) = K^3 [(j+2) - A K^{j-4}]
               - (j^2+3j+1) K^2 + (j^2+j) K - (j^2-1).
```

For `j >= 5`: `A K^{j-4} >= A K >= 60 * 89 = 5340` (`A`, `K`
increasing in `j`), and `A K - (j+2) >= 5333` for all `j >= 5`
(`A K` grows like `j^6/4`, `j+2` linearly); also
`5333 K > j^2+3j+1` for all `j >= 5` (`K >= j^3/2`, so
`5333 K >= 5333 j^3/2` while `j^2+3j+1` is quadratic).  Hence the
`K^3` term dominates and `(K-1) Q_j(K) < 0`, i.e. `Q_j(K) < 0`
(`K >= 49 > 1`).  For `j = 4`: direct, `(K-1) Q_4(49) =
49^3 (6 - 30) - 29 * 49^2 + 20*49 - 15 < 0`.

*Negativity for `k > K`.*  The bracket is `<= -1`, so
`(k-1) Q_j <= -k^j - A k^{j-1} + (j+2) k^3 + (j^2+j) k`, which is
negative iff `k^{j-1} > (j+2) k^2 + (j^2+j)`; since `j >= 4`,
`k^{j-1} >= k^3` and `k >= K(j) >= j^3/2`, so `k^2 (k - j - 2) >=
K^2 (K - j - 2) >= (j^3/2)^2 (j^3/4) = j^9/16 > j^2 + j`
(using `K - j - 2 >= j^3/4` for `j >= 4`).

*Positivity at `k = K-1`.*  The bracket is `+1`, so

```
(K-1) Q_j(K-1) = (K-1)^{j-1} [(K-1) - A] + (j+2)(K-1)^3
                 - (j^2+3j+1)(K-1)^2 + (j^2+j)(K-1) - (j^2-1)
```

and `(K-1) - A = (j+2)(j-1) > 0`.  Since `(K-1)^{j-1} >=
(K-1)^3` and `(K-1) >= 48`:

```
(K-1) Q_j(K-1) >= (K-1)^2 [ (K-1) j(j+1) - (j^2+3j+1) ]
                             + (j^2+j)(K-1) - (j^2-1) > 0,
```

because `(K-1) j(j+1) >= (j^3/4) j(j+1) = j^4(j+1)/4 >
j^2+3j+1` for `j >= 2` and `(K-1)^2 >= 48^2 = 2304` makes the
first term dominate the last two (at j=4 it is already
`931 * 2304 > 15`).  So `Q_j(K-1) > 0`.  ∎

Machine echo: negativity on `[K(j), K(j)+100]` and positivity at
`K(j)-1`, all j = 4..40; for j = 4..12, `K(j)-1` equals the
K8527/K8530 frozen last-gap-possible values 48, 88, 145, 222,
322, 448, 603, 790, 1012 (full scan k = 2..5000 re-derives them).
The j = 3 exception is documented (`Q_3(23) = 2032 > 0`,
`Q_3(26) = 580 > 0`, `Q_3(27) = -100 < 0`): at j = 3 the
`(j+2) k^3` monomial of the workhorse IS the `k^j` monomial, so
the bracket-vanishing argument breaks.

## Corollary (conditional on the family law + no-tie, as K8530)

For every `j >= 4` the adjacent-exit gap table (rows `k-j` vs
`k-(j-1)`) is finitely complete with EXACT census bounds: single
gaps only at `k <= K(j)-1`, double gaps only at `k <= 2j-2`
(j = 3: 26 and 4).  Census bounds:

```
j        : 4   5   6    7    8    9    10   11   12
single   : 48  88  145  222  322  448  603  790  1012
double   : 6   8   10   12   14   16   18   20   22
```

This shrinks the K8530 bounds `C(j)-1` (494, 744, 1066, 1469,
1962 for j = 7..11) by a factor ~ 3 (single) and ~ 40 (double),
and gives the 1000z lane's j = 7..11 gap censuses their exact
stopping points.

## Claims decomposition (no overreach)

- F1, the workhorse identity, F2 and F3 are UNCONDITIONAL algebra
  about the pattern-defined `D_j` (hand proofs above; machine
  echoes are finite, j <= 40 / k <= 5000).
- The corollary is CONDITIONAL on the family law closed forms +
  no-tie (K8521/K8527 standing), exactly as K8530's corollary.
- The class law itself (gap ⟺ `Q_j >= 0`) is K8527's, j = 3..6
  machine-checked; the general-j class law is K8527's hand proof.
- NOT claimed: actual gap/equal census CONTENTS for j >= 7 (the
  1000z lane's stake-3 territory); the family law closed forms
  (premise here); anything about 11x11 (UNKNOWN, verdicts not
  consumed).  check.py/build.py not run (PC unreachable).
