# L3 ELLIPSOID-PARAM4: the PARAMETRIC unification of the four ellipsoid instances (K2347/K2348/K2349/K2350): the canonical-scaling law N = alpha^2, the parametric pipeline, and the spectral table with the recorded lambda_min = 1 streak break

Kit: `parabola-ddim-moment-curve-s0-l3-ellipsoid-parametric-unify-1815z-20261214`
Verifier: `scripts/ellipsoid_param4.py` -- prints
`ELLIPSOIDPARAM4_OK checks=99 failures=0`; three runs
byte-identical on stdout, stderr (empty) and the output JSON;
runtime < 2 s.

## The four instances, one pipeline

The four published ellipsoid instances all have the shape

```
g(v) = const + l^T v - v^T A v,   v in Z^k,
A symmetric integer positive definite (k = 3 or 2),
```

and this kit runs the SAME parametric code path on all four
(zero import; the per-instance first-principles proofs live in
the four pinned kits):

1. `c = (1/2) A^{-1} l` -- the rational center (exact
   Fractions);
2. `alpha` = the MINIMAL integer with `alpha*c in Z^k` (the lcm
   of the center denominators; minimality machine-checked
   against every prime divisor);
3. `e+ = const + c^T A c` -- the real maximum;
4. **the canonical-scaling law `N = alpha^2`**: the published
   identity scale equals `alpha^2` in every instance, and the
   w-coordinate matrix is `A` itself (`M = A`): with
   `w = alpha*(v - c)`, `N*g(v) = alpha^2*e+ - w^T A w`;
5. **the integrality law**: `alpha^2*e+` is an INTEGER in every
   instance (110, 518, 6890, 946) -- the nontrivial arithmetic
   fact that makes the integer identity possible;
6. `lambda_lower = det(A)/trace(A)^(k-1) <= lambda_min(A)`
   (every other eigenvalue is at most the trace), giving the
   rigorous box `|w_i| <= B = isqrt(floor(alpha^2*e+/
   lambda_lower))` and the COMPLETE enumeration of
   `S = {v : g(v) >= 0} = {w : w^T A w <= alpha^2*e+}` with the
   parity `w = -alpha*c (mod alpha)` and two independent
   membership paths.

## INSTANCE TABLE (inputs and results, all machine-checked)

| instance | k | A | c | alpha | N | alpha^2*e+ | eig | lambda_min |
|---|---|---|---|---|---|---|---|---|
| K2338 corner gap (K2347) | 3 | I+J | (0,1,2) | 1 | 1 | 110 | {4,1,1} | 1 |
| K2344-OL visibility (K2348) | 3 | [[6,2,2],[2,2,1],[2,1,2]] | (-1/2,1,2) | 2 | 4 | 518 | {1,(9+-sqrt41)/2} | 1 |
| K2344 window Gfun (K2349) | 2 | [[3,2],[2,3]] | (-7/10,13/10) | 10 | 100 | 6890 | {1,5} | 1 |
| K2341 window Gfun (K2350) | 2 | [[3,1],[1,1]] | (1/4,7/4) | 4 | 16 | 946 | {2-sqrt2,2+sqrt2} | 2-sqrt2 != 1 |

Cross-instance results (all re-derived here and equal to the
published records):

- superlevel sizes **2491 / 1990 / 95 / 133**;
- g=0 shell counts **144 / 108 / EMPTY / 4** -- and the shell
  POINT SETS are byte-equal to the pinned per-kit JSON records
  (144, 108 and 4 points; the K2349 shell is empty);
- lattice maxima **110 (UNIQUE at c) / 128 (EXACTLY 6 points) /
  68 (EXACTLY 3) / 59 (UNIQUE at (0,2))**, maximizer sets
  byte-equal to the pinned records;
- real-vs-lattice gaps **0 / 3/2 / 9/10 / 1/8** (L5: the K2341
  instance is the TIGHTEST of the series);
- the two 2-D wedge intersections are RE-DERIVED here
  ({b >= e+1, e >= 1}: exactly 4 and exactly 6 pairs); the two
  3-D wedge counts (14, 2) are PINNED tie-ins from their own
  kits (their wedge definitions are stated there and are not
  re-derived here -- disclosed).

## The cross-instance laws (this kit's new content)

- **L1 (N = alpha^2)**: the published identity scales are
  exactly the squares of the minimal center denominators
  (1, 2, 10, 4 -> 1, 4, 100, 16), and `M = A` in every instance:
  the completing-the-square never changes the form, it only
  shifts and rescales the coordinates.  The four published
  identities are therefore one parametric theorem with four
  instantiations.
- **L2 (integrality)**: `alpha^2*e+ in Z` in every instance --
  per instance a nontrivial arithmetic fact (why should 100 *
  689/10 or 16 * 473/8 be an integer?  because the lattice
  arithmetic forces it), now recorded as data.
- **L3 (spectral table)**: `lambda_min = 1, 1, 1, 2-sqrt2` --
  the three-instance streak is broken by the fourth instance
  (K2350); `lambda_min` is NOT a family invariant, and the
  streak break is now a row of a machine-checked table rather
  than an anecdote.
- **L4 (parity law)**: `w = -alpha*c (mod alpha)` holds on ALL
  of S in every instance (the structural reason the enumeration
  is a sublattice sweep, not a full box sweep).

## Protocol

Zero import from the published verifiers; the four published
kit output JSONs (gap-log.json, olg-log.json, gfe-log.json,
k41ge-log.json) are sha256-pinned and provide the expected
records.  Exact integer/Fraction arithmetic throughout (no
floats anywhere).  Deterministic; run twice, byte-identical.
Final line `ELLIPSOIDPARAM4_OK`.

Epistemic state: 11x11 empty board UNKNOWN; verdicts not
consumed; check.py/build.py not run (no repo checkout,
fast-lane convention); user's computer unreachable (scheduled
task).
