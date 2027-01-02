# caps-m4row-rowkminus3-theorem (2027-01-02, 0630z fast lane)

Universal closed-form theorem for the THIRD-LAST en_scan row
(family row k-3) of the caps m4 threshold program (K8490
single-scalar model).  One level deeper than the K8501 row k-2
theorem; completes the third step of the en_scan tail.

Status: ALL PASS, 20,146 machine checks (report in
`output/rowkminus3_report.json`; stdout byte-identical across two
consecutive runs, ~6 s).  Provenance: the verifier imports the
blob-SHA-pinned published T35 engine
(`caps-m4row-t35exact-20270102/scripts/verify_t35exact.py`,
blob `3f36104fef5db16957c966242804072d8c0546fe`) and re-checks its
published output status.

## Theorem chain

**Lemma C (third lead law).** For all integers `t >= 3`,
`a >= t+1`: the `x^{t-3}` coefficient of the T-FACTOR quotient
`Q_t(a, x)` is

```
c_{t-3}(a) = t^{t-2} (t-1)(t-2)
             (8a^3 - 24a^2 t + (21t^2 + 21t - 20) a
              - 129t^2 + 591t - 876) / 24
```

(cubic in `a`).  Machine-verified at 258 grid points
(`t = 3..45`, six `a` per `t` including the boundary `a = t+1`
and the `a = 5` common-root degeneracy where it applies) against
the pinned engine's full polynomial division (exact integer /
Fraction arithmetic, no floating point).

**Theorem ROW-KMINUS3.** For all integers `k >= 4`, `a >= k+1`,
with the same P/S conventions as K8500/K8501 (mult power =
divisor = k-1; `P_i` / `S_i` are the s-coefficient families of
`R_k` and `R'_{k-1} = (s+1)-shifted Q_{k-1}`):

```
P_{k-3}(a) = (k-1)^2 c_{k-3}(a)
           + (k-1)(k-2)(a-k+1) c_{k-2}(a)
           + C(k-1,2)(a-k+1)^2 c_{k-1}(a)

S_{k-3}(a) = (k-1)^3 d_{k-4}(a)
           + (k-1)^2 (1 + (k-3)(a-k+1)) d_{k-3}(a)
           + (k-1)(a-k+1)((k-2) + C(k-2,2)(a-k+1)) d_{k-2}(a)
```

where `c_j` are the top coefficients of `Q_k` (Lemma A of K8500,
Lemma B of K8501, Lemma C here at `t = k`) and `d_j` those of
`Q_{k-1}` (the same three lemmas at `t = k-1`).  Both are cubic
in `a`.  Proof is pure substitution into the extraction
identities (the `s^{k-3}` coefficient of `R_k` receives
contributions from `j = k-3, k-2, k-1`; that of `R'_{k-1}` from
the `s^{k-3}` and `s^{k-4}` slots of the shifted sum).  Verified
at 168 points (`k = 4..45`) against the engine adapters.

**Full Taylor table** (standard coefficients; all eight
machine-fitted and verified `k = 5..45` in G3t):

```
P_{k-3} = aP a^3 + bP a^2 + gP a + dP with
  aP = k^{k-2}(k-1)(k-2)(5k^2+2k+2)/6
  bP = -k^k (k-1)(k-2)(k+14)/2
  gP = k^{k-2}(k-1)(k-2)(-3k^4+39k^3+667k^2-683k-20)/24
  dP = k^{k-2}(k-1)(k-2)(39k^4-231k^3-531k^2+1599k-876)/24
S_{k-3} = aS a^3 + bS a^2 + gS a + dS with
  aS = 5(k-1)^k (k-2)(k-3)/6
  bS = -(k-1)^k (k-2)(k^2+11k-46)/2
  gS = (k-1)^k (k-2)(-3k^3+48k^2+559k-2412)/24
  dS = (k-1)^k (k-2)(39k^3-348k^2+21k+2784)/24
```

**D1 (base-free top threshold).** A cubic family's Newton
position-3 coefficient is `6*alpha` (third finite difference),
base-free, so

```
t_{k-3,3} = aS/aP = 5(k-1)^{k-1}(k-3) / (k^{k-2}(5k^2+2k+2))
```

is base-free, and `t_{k-3,3} < mu_k = ((k-1)/k)^k` for ALL
`k >= 4` because the ratio is `5k^2(k-3)/((k-1)(5k^2+2k+2))` and
`5k^2(k-3) < (k-1)(5k^2+2k+2)` iff `12k^2 > 2`.  Row k-3's
deepest position sits strictly below the row k-1 tie line at
every k (verified k = 4..45 at six bases each; the inequality is
hand-proved for all k).

**D2 (support law at i = k-3).** `ncP[k-3]` and `ncS[k-3]` have
support exactly `{0,1,2,3}` at EVERY base (a cubic has 4 Newton
positions): verified at 252 (k, base) points, `k = 4..45`.  The
universal `(k+1)-i` support law now has machine instances at
`i = k-1` (K8500), `k-2` (K8501) and `k-3` (here).

**D3 (dominance).**
- `t3 > t2` is BASE-FREE: `ncS[3]ncP[2] - ncS[2]ncP[3] = 12 W`
  with the Wronskian

  ```
  W = aS*bP - aP*bS
    = k^{k-2}(k-1)^{k+1}(k-2)^2 (k^3+2k^2-35k-46)/6
  ```

  (the `3 aS aP B` cross terms cancel), so with `ncP[3], ncP[2] >
  0` (grid-verified) `t3 > t2` iff `k^3+2k^2-35k-46 > 0`.  The
  cubic is strictly increasing for `k >= 3` (derivative
  `3k^2+4k-35 > 0`) with a single real root in `(5,6)` (value
  `-46` at k=5, `+32` at k=6), hence **`t3 > t2` iff `k >= 6`**.
  Machine-verified in BOTH directions at 4 bases for every
  `k = 4..45` (k=5 shows `t3 < t2` at every base; k>=6 shows
  `t3 > t2` at every base), together with the Wronskian identity
  itself (7064 G4 checks).
- `t2 > t1` and `t1 > t0` are base-dependent:
  `ncS[2]ncP[1] - ncS[1]ncP[2] = 2(3W B^2 + 3(aS gP - aP gS) B +
  (bS gP - bP gS))` is a quadratic in `B` with positive leading
  coefficient `3W` (k >= 6), and the `t1 > t0` difference is
  degree-4-led in `B` with leading coefficient `W > 0`; both
  therefore hold from some base upward.  Machine-verified: the
  full increasing chain `t0 < t1 < t2 < t3` holds from
  `B0inc(k)` upward for every `k = 6..45` (B0inc table in the
  report; `B0inc(k) = k+2` for `k >= 8`, `18` at k=7, `56` at
  k=6), checked at every base from `B0inc(k)` to 199.  **k = 5 is
  REVERSED** (`t0 > t1 > t2 > t3` at every base in 7..59,
  recorded): the row k-2 decreasing order and the row k-3
  increasing order are both k=5-special in opposite ways.

**D4 (no-tie).** `r(N) = t_{k-3,3}` iff

```
k^{N+k-3} (5k^2+2k+2) = 5(k-3)(k-1)^{N+k-1}      (*)
```

has NO integer solutions (`k >= 4, N >= 1`).  Hand proof, all
cases.  `gcd(k, 5k^2+2k+2) = gcd(k, 2) = 1` for odd `k`, so for
any ODD prime `p | k`: `v_p(LHS) = (N+k-3) v_p(k)` exactly.
  - If `p not in {3,5}`: `p | k` and `p | 5(k-3)` would force
    `p | 3` (from `p | k`, `p | k-3`) or `p = 5`; both excluded,
    and `p ∤ (k-1)`; so `v_p(RHS) = 0 < v_p(LHS)`.
    Contradiction.  So every odd prime divisor of `k` is 3 or 5.
  - `p = 3 | k`: `3 ∤ 5k^2+2k+2` (it is `2 mod 3`), so
    `(N+k-3) v_3(k) = v_3(k-3)`.  But `v_3(k-3) <= log_3(k-3) <
    k-2 <= (N+k-3) v_3(k)`.  Contradiction.
  - `p = 5 | k`: `5 ∤ 5k^2+2k+2` (it is `2 mod 5`), so
    `(N+k-3) v_5(k) = 1 + v_5(k-3) <= 1 + log_5(k-3) < k-2`.
    Contradiction.
  - Hence `k = 2^alpha`.  Then `k-3` and `k-1` are odd and
    `5k^2+2k+2 ≡ 2 (mod 8)` (alpha >= 2 since k >= 4), so
    `v_2(LHS) = alpha(N+k-3)+1 >= 2` while `v_2(RHS) = 0`.
    Contradiction.  No solutions.  (k = 4 is the alpha = 2
    boundary and is covered.)  Machine-checked around `N3(k)`
    for all `k = 4..45`, including the crossing inequalities
    `r(N3-1) < t3 < r(N3)`.

**D5 (exit law).** Under the increasing chain (k >= 6,
`B >= B0inc(k)`), row k-3 fails exactly on

```
N < N3(k),   N3(k) = min{N >= 1: k^{N+k-3}(5k^2+2k+2) >=
                          5(k-3)(k-1)^{N+k-1}}
```

(base-free; the comparison is monotone in `N` with ratio
`(k/(k-1))^N` and the tie is killed by D4).  At the canonical
bases (`B = a0(k)-2`) for ALL `k = 28..45`: exit == N3, 18/18.
Count exactly 5 on the failing range for `k = 29..45` (17/17);
`k = 28` has the single dip `{61: 3}` at `N = N3-1 = 61` — this
is EXACTLY the published K8494 anomaly `(61,25): 3`, now
explained by the threshold model as `r(61) in (t_0, t_1]` (a
partial recovery one step before exit, the same mechanism class
as the K8492/K8494 dip-exit anomalies).  Cross-validated 8/8
against the published K8494 anatomy exits (`k = 28..35`, row
k-3), an independent third path (published table-level data vs
the closed-form exit law).

**D5b (canonical small-k extension, G9).** At the canonical
bases for `k = 7..27`: exit == N3, 21/21 (so with `k = 28..45`,
exit == N3 at canonical bases for ALL `k = 7..45`, 39/39).
Count-5 on the failing range fails at exactly TWO more values:
`k = 10` (single dip `{9: 2}` at `N = N3-1 = 9`, i.e.
`r(9) in (t_1, t_2)`) and `k = 17` (single dip `{27: 3}` at
`N = N3-1 = 27`, i.e. `r(27) in (t_0, t_1)`).  Together with
k=28, ALL canonical count-5 failures for `k = 7..45` are single
LAST-STEP dips at `N = N3(k)-1` — the count-5 law on the failing
range is equivalent to `r(N3-1) <= t_0(B)`, so its failure
domain is governed by the cubic `h3_k(B) = S_{k-3}(B) -
r(N3-1) P_{k-3}(B) >= 0` (the row k-3 analog of K8503's
`B1(k)` count-4 domain; open next rung).  `k = 6` is a domain
boundary: its canonical base 8 lies below `B0inc(6) = 56` (chain
not increasing) and exit = 2 > N3 = 1 there (recorded, not a
law).

**D6 (cross-row staircase).** For ALL `k >= 4`:

```
t_{k-3,3} < t_{k-2,2} < mu_k
```

The first inequality is `5k(k-3)(2k+1) < 2(k-2)(5k^2+2k+2)`,
which reduces to `9k^2+11k-8 > 0` (true for all `k >= 1`); the
second is K8501's C1 (`3k > 1`).  Hence the exit order
`N3(k) <= N2(k) <= NEXP(k)` is UNIVERSAL for the three deepest
rows — the first three steps of the K8494 staircase are now
closed-form, and the "deepest threshold of row k-m decreases
with m" mechanism is established for m = 1,2,3.

**D7 (segments).** At the canonical bases, `k = 28..45` (18/18):
on `[N3(k), N2(k))` the failing set is exactly `{k-1: 3,
k-2: 4}`; on `[N2(k), NEXP(k))` exactly `{k-1: 3}` (re-verified
with the row k-3 now excluded).  Per-k tables in the report.

## Hand proofs vs machine content

- Universal (hand or symbolic-identity proofs): the ROW-KMINUS3
  extraction (substitution), D1 (ratio + `12k^2 > 2`), the D3
  Wronskian identity and the `k >= 6` cubic sign, D4 (all p-adic
  cases), D6 (`9k^2+11k-8 > 0`).
- Lemma C's expansion is computer-algebra-assisted (sympy
  interpolation from exact engine values, then 258-point
  independent grid verification), the same evidence structure as
  K8501's Lemma B; it is NOT claimed as a by-hand e_3 bookkeeping
  derivation.  The e_3 bookkeeping route (e_3 = (e_1^3 - 3 e_1
  p_2 + 2 p_3)/6 with Faulhaber sums, plus the extra t factors
  of the degree-(a-1) terms t2/t4/t6 and the W-coefficient
  injections at x^{t-2} and x^{t-1}) is sketched but left
  unformalized.
- Machine-verified on recorded grids only: D2 support, the D3
  base-dependent chain (with B0inc table), D5 count-5 (k=29..45)
  and the k=28 dip, D5b (k=7..27 canonical bases; k=10, 17
  dips), D7 segments, ncP positivity.
- NOT claimed: the count-5 law on the failing range for k=10,
  17, 28 (recorded exceptions, all single last-step dips at
  N=N3-1; k=28 matches the published anomaly); the exit law
  inside `k <= 5` (k=5 is order-reversed; the exit is governed by
  t_0 there) and at k=6 canonical bases (below B0inc); the
  count-5 domain threshold `B3(k)` solving the cubic
  `h3_k(B) >= 0` (open; the K8503 B1(k) analog); the
  table-level first-pass law (rows k-4 and deeper remain open —
  Lemma D / x^{t-4} is the next rung).
- NOT consumed here: 11x11 status UNKNOWN; verdicts not consumed.
  check.py / build.py not run (PC unreachable this session).

## Files

- `scripts/rowkminus3_theorem.py` - the verifier (P0 + G1..G9).
- `output/rowkminus3_report.json` - PASS report, 20,146 checks.
- `MANIFEST.sha256` - SHA-256 of the two files above and this
  README.
