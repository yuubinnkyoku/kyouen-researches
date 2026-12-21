# hi circles (q >= 3) have the COMPLETE window-count spectrum {0,...,m} — excluded-1 and excluded-3 are always realised (proved); the lo/hi boundary is exactly the vertical/horizontal-pair congruence

Experiment date: 2026-12-07. Lane: fast lane (queue item "hi-circle m-1/m-3
classification", the open counterpart left by K1830's lo-only scope).

Status: **THEOREM (proved, hand proof + fail-closed machine verification on
72,688 hi circles).** For every complete lattice circle with denominator
q >= 3 and gcd(a,b,q) = 1 (m >= 1 points), EVERY count 0..m is realised by
some axis-parallel rectangle. In particular count m-1 and count m-3 are
always realised (m >= 3), regardless of tangency. This closes the hi side
that K1830 explicitly left out of scope, and shows that neither the
lo-circle holes (K1830/K1828) nor the general point-set failures (K1834)
can occur on hi circles.

## Setting

Population conventions IDENTICAL to K1828/K1829/K1830: the circle is the
full set of lattice points (x,y) with (q*x-a)^2 + (q*y-b)^2 = p, centre
(a/q, b/q), q >= 1, 0 <= a,b < q, gcd(a,b,q) = 1. "lo" = q <= 2 (centre in
(1/2 Z)^2, K1830's scope), "hi" = q >= 3. Pop(.;8,100): q <= 8, p <= 100 q^2.
Out-of-sample: 100 q^2 < p <= 400 q^2. Window = any axis-parallel rectangle
with integer edges (K1830 v2 cut-quadruple semantics; the model was
validated there against brute sweeps).

## Theorem (proved)

Let P be a complete lattice circle with q >= 3, gcd(a,b,q) = 1, m = |P| >= 1.
Then:

1. **Pair congruence lemma.** Two points of P share an x-value iff they are
   (X, Y) and (X, -Y) with Y != 0, which requires BOTH Y = -b (mod q) and
   -Y = -b (mod q), i.e. 2b = 0 (mod q). Call such a pair "vertical".
   Similarly a "horizontal" pair (same y) requires 2a = 0 (mod q).
2. **Impossibility of both.** If 2a = 0 (mod q) AND 2b = 0 (mod q) with
   gcd(a,b,q) = 1, then: for odd q, q | a and q | b, so gcd >= q >= 3;
   for even q = 2u >= 4, u | a and u | b, so gcd >= u >= 2. Contradiction.
   So for q >= 3 at least one axis admits NO pairs, and every class on
   that axis is a SINGLETON (a line meets the circle in <= 2 points, and
   the size-2 case is exactly the pair).
3. **Complete spectrum.** Suppose all x-classes are singletons (the y-case
   is symmetric). Then the m points have m distinct x-values, and for every
   t in {0,...,m} the rectangle with left edge x_t + 1 (between the t-th
   and (t+1)-th x-class), right edge x_max + 1, and vertical edges outside
   the y-range excludes exactly the t lowest x-classes = exactly t points.
   So every count t is realised: the spectrum is {0,...,m}. In particular
   excluded-1 (t = m-1) and excluded-3 (t = m-3, m >= 3) are realised.
4. **Consequences.** Every hi circle has a unique extreme point (the
   singleton extreme class), so K1829's excluded-1 side is always satisfied;
   K1830's Extension E extends to ALL hi circles unconditionally (no
   tangency needed); no hi circle can be a K1834-type counterexample; the
   holes observed by K1828/K1830 are lo-only phenomena.

The lo/hi boundary is EXACTLY the pair-congruence: for q <= 2 every
gcd-1 (a,b) satisfies both congruences (q=1 trivially; q=2: (0,1),(1,0),
(1,1) all do), which is precisely why size-2 classes, tangent-free
configurations and holes exist only there. K1830's Lemma 1 lives entirely
in the "both pairs possible" world.

## Machine verification (fail-closed, single implementation + cross-checks)

`scripts/hi_census.js` enumerates the population with K1830-identical
conventions and asserts, for EVERY circle (lo and hi):

* K1829: excluded-1 realisable iff some extreme class has size 1 —
  0 violations (211 lo + 527 lo out-of-sample; all hi circles trivially
  satisfy it via the singleton axis).
* Axis theorem: if 2b != 0 (mod q) then all x-classes are singletons;
  if 2a != 0 (mod q) then all y-classes are singletons; "both pair types
  possible" never occurs for q >= 3 — 0 violations on all 72,688 hi circles.
* Complete spectrum: for every hi circle, all counts 0..m are realised —
  0 violations on all 72,688 hi circles (18,184 in Pop + 54,504
  out-of-sample; m up to 12 in the extended radius).
* Joint m-1/m-3 census: every hi circle with m >= 3 realises BOTH m-1 and
  m-3 (3,000 in Pop: 2,832 tangent-free + 168 tangent; 12,324
  out-of-sample: 12,072 + 252); m-3-without-m-1 count: 0.

Results: `output/hi_census_pop.json` (Pop(.;8,100): 18,184 hi circles —
14,320 all-x-singleton, 3,864 all-y-singleton; hi m-census {2: 15184,
3: 912, 4: 1936, 5: 24, 6: 116, 8: 12}) and `output/hi_census_out.json`
(out-of-sample: 54,504 hi circles — 43,410 + 11,094; m-census {2: 42180,
3: 2164, 4: 9020, 5: 104, 6: 740, 8: 280, 9: 8, 12: 8}).

The census reuses the cut-quadruple spectrum semantics of K1830 v2
(n-interval realizability test), re-implemented here; the re-implementation
is validated by its own CHECK0 (mode `check0`: a brute sweep over ALL
integer rectangle corner positions at point-coordinates +- 1 on a
deterministic 1-in-97 sample of 37 hi circles with m >= 3 — every
brute-swept count is contained in the quad spectrum, 0 brute-only counts,
fail-closed), and the 211/211 lo circle count matches K1830's published
population exactly.

## Scope and limits

* The theorem is a hand proof for ALL q >= 3 and all radii; the census is
  corroboration on q <= 8, r^2 <= 400 (per K1830's population conventions),
  not the proof's source.
* m = 2 hi circles realise m-1 = 1 but "m-3 = -1" is meaningless; the
  theorem's complete-spectrum claim covers them trivially ({0,1,2}).
* Square windows are NOT treated here (the rectangle spectrum is complete;
  a fortiori no rectangle hole exists, but square-window counts are a
  different question — K1833's cross remains the minimal square
  counterexample in general point sets).
* Standard 11x11 empty board, 19 roots, two-stone root {60,27}, third move
  {100,108}, all closure classes: UNKNOWN at all times; no verdict
  consumed; check.py/build.py not run (repo not fully fetched; convention
  disclosed).
* This run could not reach the user's computer (scheduled task).

## Reproduction

  node scripts/hi_census.js pop      # Pop(.;8,100), ~30 s
  node scripts/hi_census.js out      # 100 q^2 < p <= 400 q^2, ~15 s
  node scripts/hi_census.js check0   # brute-sweep model validation, ~20 s

## Relation to prior items

* K1830 (lo circle theorem): this closes the hi side K1830 declared out of
  scope, and explains the boundary: lo = "both pair congruences hold" =
  the only world where size-2 classes (and hence holes) can exist.
* K1828 (circle window kinds): the observed holes are lo-only; hi circles
  are hole-free with complete spectra.
* K1829 (unique extreme point): every hi circle has one; the equivalence
  is re-verified on all 72,688 hi + 738 lo circles (0 violations).
* K1834 (rectangle counterexamples / arbitrary gap): none of the K1834
  mechanisms can occur on hi circles — the singleton axis forces the full
  spectrum.
