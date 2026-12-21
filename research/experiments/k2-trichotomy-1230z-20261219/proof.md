# Theorem k2map: the universal k=2 winner map over real t > 1

Session: 2026-12-19 1230z fast lane (s11). Claim:
`research/claims/2026-12-19-1230z-k2trichotomy-claim.md` (K2670 next-task (a)).
Status: **[PROVED]** (machine-checked universal proof over all real t > 1;
independent closed-form validation at 852 exact rational points, 0 mismatches).

## Model

k=2 ladder (Tka, K2649). Ten points, with (rung 0 through 2):

- rung 0: `(0, +-H0)`, `H0 = (t^2+1)^2`
- rung 1: `(+-x1, +-h1)`, `x1 = 2t^3+2t`, `h1 = t^4-1`
- rung 2: `(+-x2, +-h2)`, `x2 = 4t^3-4t`, `h2 = |t^4-6t^2+1|`

(h2's absolute value flips its branch at `alpha = 1+sqrt(2)`, the root of
`t^4-6t^2+1`.) For a 5-point subset S let `W(S)` be the max of its x-span and
y-span, and `D(S)` the same in the 45-degree frame `u = x-y`, `v = x+y`.
`W(t) = min_S W(S)`, `D(t) = min_S D(S)` over all `C(10,5) = 252` subsets,
and `failure := (W = D)`.

## Theorem k2map [PROVED]

For all real t > 1, with `r1 = (2+sqrt(7))/3`,
`t4 =` the root in `(alpha, 4)` of `t^4-3t^3-2t^2+t+1`,
`t5 =` the root in `(sqrt(3), alpha)` of `t^4-t^3-9t^2+3t+1`,
`t6 =` the root in `(alpha, 2+sqrt(3))` of `2t^4+t^3-9t^2-3t+1`:

```
W(t) = x1+x2          on (1, r1)          = 6t^3-2t
     = H0+h2          on (r1, sqrt(3))
     = H0+h1          on (sqrt(3), alpha)
     = x1+x2          on (alpha, t4)
     = H0+h2          on (t4, 2+sqrt(5))
     = 2*x2           on (2+sqrt(5), inf)  = 8t^3-8t

D(t) = x1+x2-h1+h2    on (1, sqrt(3))
     = x1+h1+x2-h2    on (sqrt(3), t5)
     = 2*(x2+h2)      on (t5, t6)
     = x1+h1+x2-h2    on (t6, 2+sqrt(3))
     = 2*x2           on (2+sqrt(3), inf)

failure (W = D)  <=>  t >= 2+sqrt(5);   and W < D on (1, 2+sqrt(5)).
```

All pieces are continuous at their switch points (h1 = h2 at sqrt(3);
H0 = x2 and h1 = x1 at alpha; x1+x2 = H0+h2 at r1 and t4; H0+h2 = 2x2 at
2+sqrt(5), which is K2670's exact crossing algebra
`A^2-4AB-B^2 = 0`). The winner subsets of every piece are recorded exactly
in `outputs/k2walk.json` (`winners_W`, `winners_D` per interval).

### Corollary 1 (Theorem F, re-derived)

The k=2 failure set is exactly `[2+sqrt(5), inf)`: at `t = 2+sqrt(5)` the
staircase piece `H0+h2` crosses the pair-structure value `2x2`, and from
there on `W = D = 2x2`. This re-derives Theorem F's threshold by a method
independent of both the original proof and K2670's grid verification.

### Corollary 2 (gap region, made universal)

On `[2+sqrt(3), 2+sqrt(5))` the D-winner is already the pair structure
(`D = 2x2`) but the staircase still wins W (`W = H0+h2 < 2x2`): the
"structure-tie without failure" gap region of K2670 is now a theorem, with
exact endpoints.

### Corollary 3 (K2670 k=2 structural account: domain corrected)

K2670's formulas are exactly valid on the following domains and false
outside them (checked by fresh exact brute force at Farey points with
q <= 40, see README):

- `W = min(2x2, max(x1+x2, H0+h2))`: **valid on `[alpha, inf)`**
  (7831/7831 points agree on [alpha, 12)); **invalid on `(1, alpha)`**
  (1958/1958 points disagree; the true W there uses the pieces
  `x1+x2`, `H0+h2`, `H0+h1`, the last of which is absent from K2670's
  staircase). Example: at t = 2 the formula gives 44, the true W is
  `H0+h1 = 40`.
- `D = 2x2` (t >= 2+sqrt(3)) and `(x1+h1)+max(x1-h1, x2-h2)` below:
  **valid on `(sqrt(3), t5) u (t6, 2+sqrt(3)) u [2+sqrt(3), inf)`**
  (0 mismatches); **invalid on `(1, sqrt(3))`** (580/580; true D =
  `x1+x2-h1+h2`) **and on `(t5, t6)`** (398/398; true D = `2(x2+h2)`).

So "k=2 complete structural account" of K2670 is complete only for
`t >= alpha` on the W side and fails on two bounded sub-intervals on the
D side; Theorem k2map is the corrected complete account on all of (1, inf).

## Proof method (machine-checked, all-exact)

K2652-style complete critical decomposition, three levels:

1. **Level 1 (order constancy).** All 64 distinct pairwise differences of
   the 10 points' coordinate polynomials in the four frames x, y, u, v are
   root-isolated over the two h2-branch regions A = (1, alpha) and
   B = (alpha, inf) by Sturm chains (integer arithmetic, proper
   `-rem` sign convention, squarefree parts, open-interval endpoint
   handling). Interior roots: `sigma_1` (root of `t^4+4t^3-6t^2-4t+1`,
   the K2652 constant) and `sqrt(3)` in A; `2+sqrt(3)` and `tau` (root of
   `t^4-4t^3-6t^2+4t+1`) in B. Between consecutive roots the coordinate
   order in every frame is constant.

2. **Level 2 (winner comparisons).** On each order-constant interval all
   252 subsets are grouped into span-polynomial classes (100 classes in
   region A, 96-100 in region B). Candidate winner classes are found on a
   float grid (self-healing: any mismatch adds the true winner class and
   retries, up to 15 rounds). The critical set is the union of roots of:
   candidate switch polynomials (`x-y` / `u-v` span differences), all
   class-vs-candidate-piece differences (4 per pair, both frames), and
   W-candidate-piece vs D-candidate-piece differences (failure
   crossings). Every root is isolated to width 1e-12 by exact Sturm
   bisection; overlapping isolations are merged by gcd tests.

3. **Level 3 (verification).** On every final open sub-interval (29 in
   region A + 14 in region B), at an exact rational sample point, W and D
   are brute-forced over all 252 subsets (exact Fractions) and must equal
   the claim `min over candidates of max(piece1, piece2)`. Since every
   class-vs-candidate-piece difference is rootless on the sub-interval,
   the sample equality lifts to the whole sub-interval (for any class c,
   `x_c - aW` or `y_c - aW` is rootless and nonnegative at the sample, so
   `V_c >= aW` throughout; similarly for D). Continuity of W and D
   extends the map to the critical points, where failure is decided
   exactly by a gcd(claimW - claimD, critical poly) root-in-bracket test,
   asserted equal from both adjacent intervals. The boundary
   `alpha = 1+sqrt(2)` is handled by exact isolation of `t^2-2t-1` and a
   both-side gcd test (failure False at alpha).

Every assertion in the walk passed on the run that produced
`outputs/k2walk.json`: 43 sub-interval samples brute-verified, all
critical both-side failure tests agree, all candidate-covering checks
hold. The walk is deterministic (two runs byte-identical).

## Independent validation [COMPUTED]

`scripts/k2validate.py` is a fresh implementation (no shared code with the
walk): it rebuilds the 10 points from the closed forms, brute-forces W and
D over all 252 subsets with exact Fractions, and compares against the
closed-form piece map of Theorem k2map at 852 exact rational points
(integers 2..300 plus all Farey p/q with 2 <= q <= 16 in (1, 8)):
**0 mismatches** in W, in D, and in the failure predicate
`t >= 2+sqrt(5)`. In particular the integer failure list t = 5..300
(296 points) matches the K2670 census exactly, and the walk's samples are
consistent with all previously published spot values (t = 5: W = D = 960;
t = 2: W = 40, D = 52; t = 3/2: W = 69/4, D = 165/8; t = 11/10:
W = x1+x2).

## Epistemic status

- Theorem k2map: **[PROVED]**, universal over real t > 1, by the
  machine-checked decomposition above. The proof obligations are exact
  root isolation (Sturm), exact finite enumeration at rational samples,
  sign-constancy lifting, and continuity; all four are machine-executed
  with integer/Fraction arithmetic, no floating-point steps enter the
  proof (floats are used only for candidate discovery, which the
  verification layer is allowed to reject and retry).
- Corollaries 1-2: [PROVED] as immediate consequences.
- Corollary 3: the domain classification of the K2670 formulas is
  [COMPUTED] on the Farey q <= 40 grid (finite), but the VALIDITY part
  on each domain follows from Theorem k2map [PROVED]; the invalidity
  examples (t = 2 etc.) are exact single counterexamples [COMPUTED].
- The 12-class symmetry reduction mentioned in the claim plan was not
  needed: the walk handles all 252 subsets through 100/96 span classes
  directly.
- Sparse-failure (k >= 3) questions are untouched by this theorem; the
  (T1)(T2) census extension (K2670 next-task (b)) is NOT done here and
  remains open.
- Repo gates: check.py / build.py were not applicable to this kit's
  artifacts (no board/verdict files); the K-item front matter follows
  SCHEMA.md (kind: proposition, status: proved).
