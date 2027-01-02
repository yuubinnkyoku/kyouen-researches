# caps-m4row-count5-domain (2027-01-02, 0630z fast lane)

Count-5 DOMAIN theorem for the third-last en_scan row (family row
k-3) of the caps m4 threshold program (K8490 single-scalar model):
the row k-3 analog of K8503's count-4 domain (B1 table), closing
the count-5 gap that the K8505 row k-3 theorem (D5b census) left
open.

Status: ALL PASS, 173,692 machine checks (report in
`output/count5_domain_report.json`; stdout byte-identical across
two consecutive runs, ~37 s).  Provenance: the verifier imports
the blob-SHA-pinned published T35 engine
(`caps-m4row-t35exact-20270102/scripts/verify_t35exact.py`, blob
`3f36104fef5db16957c966242804072d8c0546fe`), re-checks its
published output status, and cross-checks against the published
K8505 report (`caps-m4row-rowkminus3-theorem-20270102`).

## Theorem

**C9 (count-5 domain; per k universal in B).** Fix `k >= 7` and a
base `B >= B0inc(k)` where the row k-3 sign conditions hold
(`ncP[k-3][j] > 0` for `j = 0..3`; increasing chain
`t_0 < t_1 < t_2 < t_3`; both machine-verified for EVERY base
`B0inc(k) <= B <= 1500`, `k = 7..45`, 57,438 points).  Then:

```
row k-3 has count exactly 5 on the failing range [1, N3(k))
  <=>  h3_k(B) = S_{k-3}(B) - r(N3(k)-1) P_{k-3}(B) > 0
```

(STRICT: at `h3_k(B) = 0` the top step `N = N3-1` has count 4,
not 5).

**Hand proof of the equivalence.** With `ncP[j] > 0`,
`nbad(N) = #{j: r(N) < t_j} + [r(N) <= t_0]`, so count 5 at `N`
means `r(N) < t_j` for all four `j` plus the boundary indicator;
the chain makes `t_0` the minimum, so count 5 at `N` is
equivalent to `r(N) < t_0`; `r` is strictly increasing in `N`, so
the binding step is `N = N3-1`; and
`r(N3-1) < t_0 <=> h3_k(B) > 0` because
`h3_k(B) = P_{k-3}(B) (t_0 - r(N3-1))` with `P_{k-3}(B) > 0`
(grid-verified).  (For `N in [1, N3)`, `r(N) < t_3` holds by
minimality of N3, so the `j = 3` slot is always bad on the
failing range and never disturbs the count.)

**Lead positivity (universal in k).** `h3_k` is a cubic in `B`
with lead

```
alpha_S - r(N3-1) alpha_P = alpha_P (t_{k-3,3} - r(N3-1)) > 0
```

because `alpha_P > 0` and `r(N3-1) < t_{k-3,3}` by minimality of
`N3` together with the K8505 D4 no-tie lemma.  This is the row
k-3 replica of the K8503 mechanism
(`2 alpha_P (t_2 - r(N2-1)) > 0`).

**Single-crossing structure (machine, k = 7..45).** Per k the
cubic has a single in-domain sign change `B3(k)` (`k = 7, 8`:
none; `B3 = k+1`, `h3 > 0` from the domain edge `B = k+1`):

- `h3 < 0` strictly on `[k+1, B3(k))`,
- `h3(B3) > 0` (no zero at the crossing),
- `h3 > 0` on `[B3(k), 1500]`,
- `h3' > 0` on `[B3(k), inf)` by EXACT quadratic root analysis
  (the derivative `3c3 B^2 + 2c2 B + c1` is an upward parabola;
  either it has no real roots, or its larger root lies at or
  below `B3`), hence **`h3 > 0` for ALL `B >= B3(k)`**.

**Consequence.** Count-5 holds for EVERY base
`B >= max(B3(k), B0inc(k))` and fails for
`B0inc(k) <= B < B3(k)` (machine range: chain verified to
`B = 1500`; the h3 side is all `B` by the derivative argument).

**B3 table (k = 7..45).**
`8, 9, 11, 47, 16, 15, 21, 17, 20, 27, 51, 21, 23, 24, 26, 26,
27, 70, 43, 36, 33, 95, 43, 36, 64, 41, 97, 44, 89, 44, 64, 44,
52, 82, 47, 53, 67, 125, 51`.  Max 125 at k=44.  No monotonicity
pattern (compare K8503's erratic B1, max 702 at k=23).

**Canonical census.** `h3_k(a0(k)-2) < 0` EXACTLY for
`k = 10, 17, 28` (`B3(k) > a0(k)-2`), positive for every other
`k = 7..45`.  These are precisely the three canonical count-5
failures of the K8505 D5b census; the dips
`{10: {9: 2}, 17: {27: 3}, 28: {61: 3}}` are reproduced by direct
engine evaluation and match the published K8505 report fields
(g6/g9) exactly.  `k=28` is the published K8494 anomaly
`(61,25): 3`.

**Below the chain domain (recorded, no claim).** For `k = 7`
(bases 8..17, below `B0inc(7) = 18`) the chain is broken; direct
evaluation shows the equivalence `count-5 <=> h3 > 0` still holds
empirically at every probed base, with `exit == N3` everywhere
except the domain edge `B = 8` (`exit = 4 > N3 = 3`).  For `k = 8`
the chain already holds at the probed low bases.  `k = 9`'s
crossing neighborhood `B = 10` lies below `B0inc(9) = 11` but the
chain holds there too (verified), so the equivalence is fully
gated.

## Hand proofs vs machine content

- Universal (hand or symbolic-identity): the C9 equivalence (under
  the stated sign + chain conditions), lead positivity
  (`alpha_P (t_3 - r(N3-1)) > 0` via N3 minimality + K8505 D4).
- Machine-verified on recorded grids only: the single-crossing
  structure and derivative positivity (per k = 7..45, exact
  arithmetic; `B <= 1500` for the sign scan, all `B` for the
  derivative-side argument), the sign + chain conditions on
  `[B0inc, 1500]` (57,438 points), the equivalence + `exit == N3`
  at ~8 probed bases per k, the canonical census and dips, and
  the cross-check against the published K8505 report (g6/g6
  fields, exit/count5 flags for all k = 7..45).
- NOT claimed: count-5 for bases below `B0inc(k)` in general
  (chain unverified there; k=7 records show the domain edge
  `B = 8` has `exit > N3`); `B3(k)` for `k >= 46`; any
  monotonicity or closed form for `B3(k)` in k; the chain beyond
  `B = 1500` (the count-5-for-all-B claim is conditional on the
  chain, machine-recorded to 1500).
- NOT consumed here: 11x11 status UNKNOWN; verdicts not consumed.
  check.py / build.py not run (PC unreachable this session).

## Watch items (falsifiable)

- `k >= 46`: if `B3(k) > a0(k)-2`, the canonical table shows row
  k-3 with a count-5 failure (first live test: k=46 table, row
  43).  B3 is milder than B1 (max 125 vs 702 in k=7..45) but not
  monotone.
- A closed form or all-k bound for `B3(k)`: open.  The cubic's
  three coefficients are explicit rational functions of k (via
  the K8505 Taylor table + r(N3-1)), so the root structure is in
  principle analyzable symbolically.

## Files

- `scripts/count5_domain.py` - the verifier (P0 + G1..G6).
- `output/count5_domain_report.json` - PASS report, 173,692
  checks.
- `MANIFEST.sha256` - SHA-256 of the two files above and this
  README.
