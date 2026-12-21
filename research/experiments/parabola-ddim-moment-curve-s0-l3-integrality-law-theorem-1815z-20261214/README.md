# L3 INTEGRALITY-LAW-THEOREM: the K2351 integrality law alpha^2*e+ in Z is NOT an independent arithmetic condition -- it is a COROLLARY of the canonical scaling. Universal theorem with a constructive proof, machine-verified on all EIGHT published instances. Settles K2351 next-task (c) AFFIRMATIVELY

Kit: `parabola-ddim-moment-curve-s0-l3-integrality-law-theorem-1815z-20261214`
Verifier: `scripts/integrality_law.py` -- prints
`INTEGRITYLAW_OK checks=278 failures=0`; three runs
byte-identical on stdout, stderr (empty) and the output
JSON; runtime < 1 s.

## THEOREM K (PROVED, hand proof; the verifier checks the arithmetic of the proof on all 8 instances)

Let `g(v) = const + l^T v - v^T A v` (`k >= 1`) with

- **(P1)** `const` in Z and `l` in Z^k,
- **(P2)** the form `Q(v) = v^T A v` integer-valued on
  Z^k (equivalently `A_ii` in Z and `2*A_ij` in Z -- this
  covers the half-integer form matrix of K2352),
- **(P3)** A symmetric positive definite (so
  `c := (1/2) A^{-1} l` exists) and `alpha` the MINIMAL
  positive integer with `alpha*c` in Z^k.

Then `e+ := g(c) = const + c^T A c` satisfies

```
alpha^2 * e+ = alpha^2 * g(v0) + Q(w0)  in Z
```

for EVERY integer point `v0`, where
`w0 = alpha*(v0 - c)` in Z^k.  In particular
`alpha^2 * e+` in Z.

**PROOF**: completing the square gives
`g(v) = e+ - (v-c)^T A (v-c)` for all v (an identity in v,
no integrality needed).  Multiply by `alpha^2` and evaluate
at any `v0` in Z^k: since `alpha*c` in Z^k (P3),
`w0 := alpha*(v0-c) = alpha*v0 - alpha*c` in Z^k.  Then
`alpha^2*g(v0) = alpha^2*e+ - Q(w0)`, i.e.
`alpha^2*e+ = alpha^2*g(v0) + Q(w0)`.  By (P1) `g(v0)` in Z
for integer v0, so `alpha^2*g(v0)` in Z; by (P2) `Q(w0)`
in Z; hence `alpha^2*e+` in Z.  QED.

## Consequences

- The K2351 L2 integrality law -- observed on 4 instances
  (110, 518, 6890, 946), extended by K2352 (1710) and
  K2353 (96, 78, 2238) -- is a THEOREM, not an empirical
  regularity: no future instance can ever violate it.
  K2351 next-task (c) is settled AFFIRMATIVELY: the
  integrality is forced by the canonical scaling (the
  alpha-definition), not an independent condition.
- `e+` is rational with denominator dividing `alpha^2`
  (in lowest terms possibly smaller: 110/1, 259/2 vs
  alpha^2 = 4, 689/10 vs 100, 473/8 vs 16, 342/5 vs 25,
  32/3 vs 9, 13/6 and 373/6 vs 36).
- The proof is CONSTRUCTIVE: `alpha^2*e+` can be computed
  as `alpha^2*g(v0) + Q(w0)` at any convenient lattice
  point, e.g. `v0 = 0`.

## The eight instances (all machine-verified: premises, derivation, constructive identity, and record cross-checks)

1. **K2338-corner-gap** (k=3):
   `g = 110 - [b^2+(d-1)^2+(f-2)^2+(b+d+f-3)^2]`;
   A = I+J, l = (6,8,10), const = 96, c = (0,1,2),
   alpha = 1, e+ = 110, alpha^2*e+ = 110.
2. **K2344-OL-visibility** (k=3): `4V = 518 - Q(w)`,
   w = (2b+1, 2e-2, 2f-4), M = [[6,2,2],[2,2,1],[2,1,2]];
   A = M, l = (6,6,8), const = 120, c = (-1/2,1,2),
   alpha = 2, e+ = 259/2, alpha^2*e+ = 518.
3. **K2344-window-Gfun** (k=2): `100*G = 6890 - w^T M w`,
   w = (10b+7, 10e-13), M = [[3,2],[2,3]]; A = M, l = (1,5),
   const = 66, c = (-7/10,13/10), alpha = 10, e+ = 689/10,
   alpha^2*e+ = 6890.
4. **K2341-window-Gfun** (k=2): `16*G = 946 - w^T M w`,
   w = (4b-1, 4e-7), M = [[3,1],[1,1]]; A = M, l = (5,4),
   const = 55, c = (1/4,7/4), alpha = 4, e+ = 473/8,
   alpha^2*e+ = 946.
5. **K2340-window-G** (k=2): `25*G = 1710 - w^T M w`,
   w = (5b+6, 5d-4), M = [[1,3/2],[3/2,6]] (the series'
   HALF-INTEGER form -- P2 holds since 2*M_12 = 3 in Z);
   A = M, l = (0,6), const = 66, c = (-6/5,4/5), alpha = 5,
   e+ = 342/5, alpha^2*e+ = 1710.
6. **F1-hole h** (k=1): h = -6e^2+4e+10; A = [6], l = (4),
   const = 10, c = 1/3, alpha = 3, e+ = 32/3,
   alpha^2*e+ = 96.
7. **F1-prefix g** (k=1): g = -6e^2+10e-2; A = [6], l = (10),
   const = -2, c = 5/6, alpha = 6, e+ = 13/6,
   alpha^2*e+ = 78.
8. **F3-prefix f** (k=1): f = -6b^2-14b+54; A = [6],
   l = (-14), const = 54, c = -7/6, alpha = 6, e+ = 373/6,
   alpha^2*e+ = 2238.

For every instance the verifier checks: the published form
(path 1) equals `const + l^T v - v^T A v` (path 2) on a
grid; the premises P1/P2 (including `Q(v)` in Z on a grid);
`c = (1/2)A^{-1}l` by exact Gaussian elimination (Fractions);
`alpha*c` in Z^k and alpha's MINIMALITY; `e+` by BOTH
formulas (`const + c^T A c` and `const + l^T c / 2`); the
constructive identity `alpha^2*e+ = alpha^2*g(v0) + Q(w0)`
with all three terms integral, at FIVE lattice points per
instance; the denominator corollary; and the cross-checks
against the pinned published records (the ep4-log.json
instance array for the first four, k40ge-log.json for
K2352, k1ve-log.json for the three k=1 rows) -- alpha,
e+, alpha^2*e+, center, and N = alpha^2 all match.

## Protocol

Zero import; exact integer/Fraction arithmetic throughout
(NO floats at all).  Deterministic; run three times,
byte-identical.  Final line `INTEGRITYLAW_OK`.

Epistemic state: 11x11 empty board UNKNOWN; verdicts not
consumed; check.py/build.py not run (no repo checkout,
fast-lane convention); user's computer unreachable
(scheduled task).
