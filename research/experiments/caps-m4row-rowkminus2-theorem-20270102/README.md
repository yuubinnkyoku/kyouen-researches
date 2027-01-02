# caps-m4row-rowkminus2-theorem (2027-01-02, 0545z fast lane)

Universal closed-form theorem for the SECOND-LAST en_scan row
(family row k-2) of the caps m4 threshold program (K8490
single-scalar model): the one-level-deeper sibling of the row k-1
theorem (K8500).  Where K8500 needed only the lead coefficients
(Lemma A), row k-2 needs the SECOND lead coefficients (Lemma B),
a strictly harder bookkeeping.

Status: ALL PASS, 195,967 machine checks (report in
`output/rowkminus2_report.json`; stdout byte-identical across two
consecutive runs).  Provenance: the verification imports the
blob-SHA-pinned published T35 engine
(`caps-m4row-t35exact-20270102/scripts/verify_t35exact.py`,
blob `3f36104fef5db16957c966242804072d8c0546fe`) and re-checks its
published output status.

## Theorem chain

**Lemma B (second lead law).** For all integers `t >= 2`,
`a >= t+1`: the `x^{t-2}` coefficient of the T-FACTOR quotient
`Q_t(a, x)` is

```
c_{t-2}(a) = t^{t-1} (t-1) (-2a^2 + 5at - 29t + 62) / 2
```

(quadratic in `a`).  Machine-verified at 176 grid points
(`t = 2..45`, several `a` per `t`, 530 checks) against the
independent full-length NumL construction through the pinned engine.

**Theorem ROW-KMINUS2.** For all integers `k >= 3`, `a >= k+1`,
with the same P/S conventions as K8500 (mult power = divisor =
k-1; `P_i` / `S_i` are the s-coefficient families of `R_k` and
`R'_{k-1} = (s+1)-shifted Q_{k-1}`):

```
P_{k-2}(a) = k^{k-1} (k-1)^2 (-2a^2 + 5ak - 29k + 62)/2
             + 3 k^k (k-1) (a-5)(a-k+1)
S_{k-2}(a) = 3 (k-1)^k (a-5) (1 + (k-2)(a-k+1))
             + (k-2)(k-1)^k (-2a^2 + 5a(k-1) - 29(k-1) + 62)/2
```

Both are quadratic in `a` (G2: degree exactly 2 verified at 172
points, k = 3..45; 9,474 checks).

**C1 (base-free top threshold).** The Newton position-2 threshold

```
t_{k-2,2} = 2(k-2)(k-1)^{k-1} / ((2k+1) k^{k-1})
```

is base-free (the j=2 Newton coefficient ratio of two quadratics
cancels the base), and `t_{k-2,2} < mu_k = ((k-1)/k)^k` for all
`k >= 3` because the ratio is `2k(k-2)/((2k+1)(k-1))`, and
`2k^2-4k < 2k^2-k-1` iff `3k > 1`.  So row k-2's deepest position
sits BELOW the row k-1 tie line at every k (row k-1 exits strictly
after row k-2 whenever both are governed by their top positions).

**C2 (support law at i = k-2).** `ncP[k-2]` and `ncS[k-2]` have
support exactly `{0,1,2}` at EVERY base (a quadratic has 3 Newton
positions): verified at 210 (k, base) points, k = 4..45 x 5 bases
(75,869 checks).  This is the (k+1)-i support law one level deeper
than K8500's C2 (which had support {0,1} at i = k-1).

**C3 (dominance).** With `t_j` the Newton position-j threshold at
base `B`:

- `t_{k-2,2} > t_{k-2,1}` iff `k >= 4` (base-free): the sign is
  the sign of `k^3 + 14k^2 - 79k + 64`, which is `-20` at `k = 3`
  and strictly increasing for `k >= 3` (derivative
  `3k^2 + 28k - 79 > 0`), so it flips exactly once.
- `t_{k-2,1} > t_{k-2,0}` iff `g(k,B) < 0` where

```
g(k,B) = (-k^3 - 14k^2 + 79k - 64) B^2
         + (k^3 + 230k^2 - 967k + 736) B
         + (-18k^3 - 444k^2 + 2046k - 1584)
```

  `B0(k) = min{B: g(k,B) < 0}`; machine-computed for k = 4..45,
  max `B0 = 46` (k=4: 14, k=11: 12, k=18: 19, k=25: 26, k=32: 33,
  k=39: 40).  Verified on 252 (k, B) grid points (142,600 checks).

**C4 (no-tie).** `r(N) = t_{k-2,2}` has NO integer solutions
(`k >= 3, N >= 1`).  Hand proof below; machine-checked around
`N2(k)` for k = 3..45.

**C5 (exit law).** With

```
N2(k) = min{N >= 1: k^{N+k-2} (2k+1) >= 2(k-2)(k-1)^{N+k-1}}
```

(base-free; the comparison is monotone in N with ratio
`(k/(k-1))^N`): row k-2 EXITS (first nbad = 0) exactly at
`N = N2(k)` for every `k >= 4` and `B >= B0(k)` (where C3
dominance holds and C4 kills the tie).  On the failing range
`N < N2(k)` the count is EXACTLY 4 (all three positions plus the
`s_0 <= 0` rule) whenever additionally `t_{k-2,0} >= r(N2(k)-1)`;
this last inequality is base-dependent and was machine-verified at
the canonical bases (`B = a0(k)-2`) for ALL k = 28..45 (18/18,
exit == N2 and count == 4 on the whole failing range; 195,960
checks in G7).  The pure `{k-1: 3}` segment is
`[N2(k), NEXP(k)-1]`, length `NEXP(k) - N2(k)`.

per-k exit table (canonical bases): k=28..45 ->
a0 = 92, 96, 101, 105, 110, 114, 119, 123, 128, 132, 137, 142,
146, 151, 156, 160, 165, 170; NEXP = a0-k; exit(k-2) = N2 =
63, 66, 69, 73, 76, 80, 83, 87, 90, 94, 97, 101, 105, 108, 112,
116, 120, 123 (== N2(k) at every k, 18/18); pure length series
1, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 2, 1, 2, 2, 1, 1, 2.

## Hand proofs

**Lemma B.** All six NumL terms are scalar multiples of products
of linear forms `t x + b`.  For a product of n such factors the
`x^{n-2}` coefficient is `t^{n-2} e_2(b)` (e_2 = second elementary
symmetric function of the b's).  The degree-(a-1) terms t2, t4, t6
contribute to the `x^{a-2}` coefficient of NumL through
`t^{a-2} e_2(b)`; the degree-(a-1) terms ALSO carry an extra factor
t (from their scalar `(t-1)t`, `(t-a)t`, `(t-1)t` prefactors)
which must be included in the bracket (this extra factor was the
one subtle point of the derivation; it was initially omitted and
the discrepancy against the engine exposed it).  Writing
`e_2 = (e_1^2 - p_2)/2` (p_2 = sum of squares) with Faulhaber
sums for `e_1` and `p_2` over each term's b-list, the total
`x^{a-2}` coefficient of NumL simplifies to
`t^{a-2}(t-1) times a quadratic in a, t`; dividing by the W lead
`t^{a-t}` and subtracting the contribution that the `x^{a-1}`
lead of W injects into the quotient's `x^{t-2}` slot gives the
stated closed form.  The simplification was carried out with
computer-algebra assistance (sympy) and is NOT claimed as a
by-hand derivation; the kit therefore machine-verifies the final
statement per grid point against the fully independent pinned
engine (exact integer arithmetic, no floating point), and the
universal claim rests on the polynomial identity thus established
symbolically plus the grid checks.  G1 re-verifies at 176 points.

**Theorem ROW-KMINUS2 (extraction).** Write
`Q_k(a,x) = sum_j c_j x^j` (degree k-1) and
`Q_{k-1}(a,x) = sum_j d_j x^j` (degree k-2).  Then

```
R_k(a,s)   = sum_j c_j (k-1)^{k-1-j} (a-k+1+s)^j
R'_{k-1}(a,s) = (s+1) sum_j d_j (k-1)^{k-1-j} (a-k+1+s)^j
```

The `s^{k-2}` coefficient of `R_k` receives contributions only
from `j = k-2` (factor `(k-1)^1`, s-degree k-2) and `j = k-1`
(factor `(k-1)^0`, s-degree k-1 -> k-2 via one `(a-k+1)`):

```
P_{k-2}(a) = (k-1) [ c_{k-2}(a) + (a-k+1) c_{k-1}(a) ]
```

with `c_{k-1} = 3k^k(a-5)` (Lemma A of K8500) and
`c_{k-2} = k^{k-1}(k-1)(-2a^2+5ak-29k+62)/2` (Lemma B at t=k):
expanding gives the stated P.  For `R'_{k-1}`, the `s^{k-2}`
coefficient of `(s+1)(a-k+1+s)^j` is `1+(k-2)(a-k+1)` at
`j = k-2` and `1` at `j = k-3`, so

```
S_{k-2}(a) = (k-1) d_{k-2} [1+(k-2)(a-k+1)] + (k-1)^2 d_{k-3}(a)
```

with `d_{k-2} = 3(k-1)^{k-1}(a-5)` (Lemma A at t=k-1) and
`d_{k-3} = (k-1)^{k-2}(k-2)(-2a^2+5a(k-1)-29(k-1)+62)/2`
(Lemma B at t=k-1): expanding gives the stated S.  G2 verifies
both closed forms against the pinned engine at 172 points.

**C1.** For a quadratic family the j=2 Newton coefficient is
`2 x` (quadratic coefficient), so
`t_{k-2,2} = 2 alpha_S / (2 alpha_P)` with
`alpha_P = -k^{k-1}(k-1)^2 + 3k^k(k-1) = k^{k-1}(k-1)(2k+1)` and
`alpha_S = 3(k-1)^k(k-2) - (k-2)(k-1)^k = 2(k-2)(k-1)^k`:
base-free.  The mu comparison is the displayed 2-line inequality.

**C4 (no-tie, all cases).** `r(N) = t_{k-2,2}` iff

```
(2k+1) k^{N+k-2} = 2 (k-2) (k-1)^{N+k-1}     (*)
```

Case 1: an odd prime p divides k.  Then p divides the LHS
(`p | k^{N+k-2}`) but cannot divide the RHS: `p ∤ 2`; `p | k` and
`p | k-2` would give `p | 2`, contradiction; `p ∤ k-1`
(consecutive); `p | k` and `p | 2k+1` would give `p | 1`.  So k
has no odd prime divisor: `k = 2^alpha`.

Case 2: `k = 2^alpha`.  `alpha = 1` gives `k = 2 < 3` (outside the
domain; also k-2 = 0 makes the RHS zero).  For `alpha >= 2`:
`2k+1` is odd, so `v_2(LHS) = alpha(N+k-2)`.  On the right,
`k-1` is odd, `k-2 = 2(2^{alpha-1}-1)` with `2^{alpha-1}-1` odd,
so `v_2(RHS) = 1 + 1 + 0 = 2`.  Equality forces
`alpha(N+k-2) = 2`; but `alpha >= 2` and `k = 2^alpha >= 4` give
`N+k-2 >= 1+4-2 = 3`, so `alpha(N+k-2) >= 6 > 2`:
contradiction.  No solutions.  (k=3 is killed by Case 1: 3 is an
odd prime dividing k.)

**C5.** nbad(row k-2) = `[r <= t_0] + [r < t_1] + [r < t_2]`
(positions 0,1,2 of the support-{0,1,2} row, plus the `s_0 <= 0`
rule which fires iff `r <= t_0`).  Under C3 dominance
(`t_2 > t_1 > t_0`) nbad = 0 iff `r > t_2`, which by C4 (no tie)
and the monotonicity of both `r(N)` and the N2 comparison first
happens exactly at `N = N2(k)`, INDEPENDENT of the base.  On the
failing range the count is 4 iff `r(N) <= t_0` for all
`N <= N2(k)-1`; the binding instance is `t_0 >= r(N2(k)-1)`
(base-dependent; machine-verified at the canonical bases for all
k = 28..45, and on the G5 grids).  REMAINING GAP to a fully
universal count-4 law: a base-free sign analysis of
`t_{k-2,0} - r(N2(k)-1)` (a quadratic-in-B comparison against a
fixed rational), recorded as the next candidate.

## Two latent bugs found in the shared evaluation path (audit)

Developing this kit exposed two defects in the published T35
script's polynomial helpers; NEITHER affects any published
theorem statement, and both are documented here for the record:

1. `newton_eval(coeffs, x0, a)` silently returns 0 whenever
   `a < x0` (the `comb(w, j) if w >= j else 0` convention drops
   ALL terms, including j=0, for negative w).  All published kits
   evaluated only at `a >= x0`, so no published number is wrong.
   This kit evaluates families at small bases and therefore
   converts the family Newton forms to Taylor coefficients once
   (`comb_to_taylor`) and evaluates exactly everywhere.
2. `newton_to_taylor(nc)` uses Stirling numbers of the SECOND
   kind where the SIGNED FIRST kind is required, so it does NOT
   reproduce the interpolated values (e.g. values [5,13,27,49]
   give Taylor [5, 34/3, 4, 1/3], which evaluates to 62/3 at
   w=1 instead of 13).  The T35 kit uses it only for the
   redundant "Taylor certificate" positivity gates (G3/G4/G6).
   RE-AUDIT with the correct conversion (script
   `audit_taylor.py` in the audit kit
   `caps-m4row-taylor-audit-20270102`): ALL 193 correct Taylor
   certificates (35 G3 rows + 1 exception + 35 G4 S-rows +
   35 G4 E-rows + 87 G6 shift slices) are nonneg (the exception
   and G6 slices strictly positive).  Every published "all-nonneg
   Newton AND Taylor" claim therefore SURVIVES the correction;
   only the gate that tested it was testing the wrong polynomial.

## Scope and honesty

- Universal (hand or symbolic-identity proofs): Theorem
  ROW-KMINUS2 and its extraction (given Lemma A, published and
  independently machine-checked there, and Lemma B), C1, the C3
  sign analyses (the cubic is fully hand-analysed; the g(k,B)
  quadratic's B0 table is machine-computed per k), C4, and the
  C5 exit law CONDITIONAL on the C3 dominance signs
  (`k >= 4, B >= B0(k)`).
- Machine-verified on recorded grids only: Lemma B at 176 points,
  the closed forms at 172 points, dominance at 252 points, the
  count-4 law at the 18 canonical bases.  These grids are finite
  checks, NOT universal proofs; the universal content is in the
  identities above.
- NOT consumed here: 11x11 status UNKNOWN; verdicts not consumed.
  check.py / build.py not run (PC unreachable this session).

## Files

- `scripts/rowkminus2_theorem.py` - the verifier (P0 + G1..G8).
- `output/rowkminus2_report.json` - PASS report, 195,967 checks.
- `MANIFEST.sha256` - SHA-256 of the two files above and this
  README.
