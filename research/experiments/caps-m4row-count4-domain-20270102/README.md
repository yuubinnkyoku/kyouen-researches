# caps-m4row-count4-domain (2027-01-02, 0545z fast lane)

Count-4 domain for the SECOND-LAST en_scan row (family row k-2)
of the caps m4 threshold program (K8490 single-scalar model).
This closes the remaining gap left open by K8501 C5: the "count
exactly 4 on the whole failing range" observation is NOT
canonical-base-universal, and it now has an exact per-k domain.

Status: ALL PASS, 205,213 machine checks (report in
`output/count4_domain_report.json`; stdout byte-identical across
two consecutive runs).  Provenance: blob-SHA-pinned published T35
engine (blob `3f36104fef5db16957c966242804072d8c0546fe`, the same
pin as K8501; the engine was re-fetched from main after a local
environment reset and the blob re-verified identical).

## Theorem chain

**C6 (count-4 domain; per-k universal in B).** Fix `k >= 5` and
let

```
h_k(B) = S_{k-2}(B) - r(N2(k)-1) * P_{k-2}(B)
```

with the K8501 closed forms (valid for `B >= k+1`) and
`r(N) = k^(N-1)/(k-1)^N`.  At any base with the row-k-2 sign
conditions (`ncP[k-2][j] > 0` for j = 0,1,2, asserted at every
probed base), row k-2 has count EXACTLY 4 on its whole failing
range `[1, N2(k)-1]` iff `h_k(B) > 0`.  `h_k` is a quadratic in
`B` with lead `alpha_S - r(N2-1)*alpha_P = 2 alpha_P (t_2 -
r(N2-1)) > 0` (the K8501 C1 crossing), hence convex; the kit
verifies per k a constant positive second difference and a
unique in-domain sign change `B1(k)`, so:

- count-4 holds for EVERY base `B >= B1(k)` (in-domain),
- count-4 fails for `k+1 <= B < B1(k)` (the count at the top of
  the failing range drops to 1, 2 or 3).

B1 table (k = 5..45): B1(k) = k+1 (count-4 throughout the
domain) for all k EXCEPT

```
k :  6   9  14  17  18   23  24  28  31  33  35  40  44
B1: 13  44  64  28 149  702  43  64  40  68  61  52  98
```

(max 702 at k = 23; the values are erratic — no monotonicity in
k is claimed).

**C7 (exit law extension).** Row k-2 exits (first nbad = 0)
exactly at `N = N2(k)` at the canonical base `a0(k)-2` for ALL
`k = 5..45` (41/41 machine checks; K8501 G7 had 18/18 for
k = 28..45).  Exit == N2 also held at EVERY other probed base
(B1-1, B1, B1+1, B1+5, k+13, 2k+30 when in-domain).  The
universal proof is K8501 C5 (dominance domain); the small-k
canonical bases (k = 5: base 6 < B0(5) = 9; k = 6: base 8 <
B0(6) = 7 is fine) are machine facts recorded here.

**C8 (canonical count-4 census).** At the canonical base
`a0(k)-2`, count-4 on the whole failing range holds exactly for

```
k in 5..45 \\ {6, 9, 14, 18, 23}
```

The five exceptions are EXACTLY the k with `B1(k) > a0(k)-2`, and
their top-of-failing-range counts (at `N = N2(k)-1`) are

```
k=6: 1   k=9: 1   k=14: 2   k=18: 1   k=23: 1
```

(e.g. k = 23, base 69, N2 = 47: counts are 4 for N <= 45 and 1
at N = 46 — the row fails at its deepest position only, one step
before exiting).  The published K8501 G7 observation (count 4 at
canonical bases, k = 28..45, 18/18) is thereby EXPLAINED: every
k = 28..45 has B1(k) <= a0(k)-2.  The count-2 case (k = 14) is
`t_0 < r(N2-1) < t_1` (positions 1,2 fail, position 0 and the
s_0 rule do not); the count-1 cases are `t_1 <= r(N2-1) < t_2`.

## Hand proof (C6)

nbad(row k-2, N) = `[r(N) <= t_0] + [r(N) < t_1] + [r(N) < t_2]`
(positions 0,1,2 of the support-{0,1,2} row; the `s_0 <= 0` rule
contributes the `<=` term).  Count is exactly 4 on the whole
failing range iff `r(N) < t_0` for all `N <= N2-1`; `r` is
strictly increasing, so the binding instance is `N = N2-1`:
count-4 iff `r(N2-1) < t_0(B) = S(B)/P(B)` iff `h_k(B) > 0`
(`P(B) = ncP[k-2][0] > 0`).  `h_k` is quadratic with positive
lead (displayed above), so convex with at most two roots; the
kit verifies per k: `h(k+1)` sign, a single sign change at B1(k)
(no sign drops), constant positive second difference, and h
strictly increasing on [B1, B1+20].  Convexity + increase at B1
give `h > 0` on [B1, inf) and (with the single-crossing check)
`h < 0` on [k+1, B1).  The universal-in-k part is the lead
positivity (K8501 C1); the per-k part (B1, single crossing) is
machine-computed and recorded in the report.

## Kit verification

P0 provenance (t35 script blob pin + published output ALL
PASS), G1 lead positivity k=5..45 (with the alpha cross-check
against the closed forms by second differences), G2 B1(k) sign
structure k=5..45, G3 equivalence all4 ⟺ h(B) > 0 + exit == N2
at ~6 probed bases per k (engine, exact arithmetic) + ncP sign
conditions, G4 the census with the five anomalies and their
exact top counts, G5 independent reproduction of the published
K8501 G7 range (k=28..45, 18/18), G6 tamper 4/4.  205,213
checks, PASS, rerun byte-identical.

## Watch items (falsifiable)

- k >= 46: if B1(k) > a0(k)-2, the canonical en_scan table will
  show row k-2 with count < 4 at the top of its failing range
  (first check: the k=46 table, row 44, near its exit).  The B1
  series is erratic (702 at k=23), so this is a real risk, not a
  formality.
- A base-free (universal-in-k) bound on B1(k) is open: no
  monotonicity pattern is visible in the current table.

## Scope and honesty

- C6 is per-k universal in B (per-k sign structure
  machine-verified; the lead positivity is proved universally
  from K8501 C1).  C7/C8 at canonical bases are machine facts
  for k = 5..45; the universal exit law remains K8501 C5
  (dominance domain).
- All evaluations are exact (Fraction) arithmetic through the
  blob-pinned engine; no floating point.
- check.py/build.py not run (PC unreachable, scheduled task).
- 11x11 empty board UNKNOWN; verdicts NOT consumed.

## Files

- `scripts/count4_domain.py` - the verifier (P0 + G1..G6).
- `output/count4_domain_report.json` - PASS report, 205,213
  checks, with the B1 table, the census and the five anomalies.
- `MANIFEST.sha256` - SHA-256 of the two files above and this
  README.
