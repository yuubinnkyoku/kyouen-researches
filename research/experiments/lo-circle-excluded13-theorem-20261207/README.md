# Excluded-1/3 theorem: tangent dichotomy for half-integer-centre lattice circles

Experiment date: 2026-12-07. Lane: fast lane (K1829 follow-up).
Status: theorems PROVED below (human-written proofs in this README); machine
verification of every hypothesis and conclusion over the K1828 population
plus an out-of-sample extension, by two independent implementations
(`scripts/excl3_theorem_test.js`, `scripts/excl3_theorem_indep.py`), all
fail-closed, 0 violations.

## Context

K1828 observed that in the bounded population Pop(m; Q=8, R2=100) all 70
m=8 "lo" circles (centre denominator q <= 2) never realise window counts 5
and 7 for window sizes n in [20,32]. K1829 proved the count-7 half in
general: for any finite point set, a containment window realises count m-1
iff a unique extreme point exists, and the 70 circles have none. K1829
explicitly left the count-5 half (exclusion of exactly 3 points) as an
open empirical observation, suspecting a "parity structure of cut classes".

This experiment closes that open problem and generalises it:

* the count-5 hole is governed by the SAME structural mechanism as the
  count-7 hole (tangent points), not a separate parity phenomenon;
* for m=8 lo circles the mechanism is UNCONDITIONAL: no lo circle with
  m = 8 has a tangent point, at any radius (Theorem A), so counts 7 and 5
  are impossible for EVERY axis-parallel rectangle, every size, every
  position - not just n in [20,32] and not just Pop(m;8,100).

## Setting and definitions

A *complete lattice circle* is the set P of ALL lattice points (x, y) in
Z^2 on a circle C with centre (cx, cy) and radius r > 0. We write m = |P|.
The circle is *lo* if (cx, cy) in (1/2 Z)^2 (equivalently: the centre has
exact common denominator q <= 2), *hi* otherwise (q >= 3).

A *tangent point* of P is a point t in P which is a geometric extreme of
the circle itself: (t.x - cx)^2 = r^2 or (t.y - cy)^2 = r^2. (So t is the
leftmost/rightmost/topmost/bottommost point of the geometric circle, and is
itself a lattice point.)

An *x-class* (resp. *y-class*) is the set of points of P with a fixed
x-value (resp. y-value).

A *window* is a half-open axis-parallel rectangle W = [wx, wx+n) x [wy, wy+n')
(population convention: squares, n = n'; all proofs below work for arbitrary
axis-parallel rectangles). The *excluded set* is E = P \ W, and

  E = L u R u D u U,  L = {p : p.x < wx},  R = {p : p.x >= wx + n},
      D = {p : p.y < wy},  U = {p : p.y >= wy + n'}.

## Lemma 1 (class structure)

For a circle with centre in (1/2 Z)^2, every x-class has size 0 or 2, except
it has size 1 exactly when the class is a tangent point (|x - cx| = r, the
single point being (x, cy), which requires cy in Z). Symmetrically for
y-classes. Consequently: if P has no tangent point then every x-class and
y-class has size exactly 2 and m is even.

*Proof.* Lattice points at abscissa c have ordinates cy + s and cy - s where
s^2 = r^2 - (c - cx)^2 >= 0. If s = 0 the class is the single point (c, cy)
(a tangent point if lattice). If s > 0 and one of the two points is lattice,
then cy + s in Z with cy in (1/2 Z) forces s in (1/2 Z), hence
cy - s = 2cy - (cy + s) in Z (2cy in Z); also c in Z by assumption. So both
points are lattice, or neither. Size 0 or 2. The reflection
sigma(x, y) = (2cx - x, 2cy - y) maps Z^2 to Z^2 and P to P (P is the
COMPLETE lattice point set of a circle invariant under sigma), so classes
pair up sigma(v) = 2cx - v with equal sizes; if no tangent point exists all
classes have size 2, and m = 2 * (#x-levels) is even. QED.

## Lemma 2 (corner lemma)

Let P be a complete lattice circle with centre in (1/2 Z)^2. If P contains
a corner of its bounding box (minx, miny), (minx, maxy), (maxx, miny) or
(maxx, maxy), then m <= 4.

*Proof.* By the reflection sigma of Lemma 1, the x-levels are symmetric
about cx: minx = cx - dx and maxx = cx + dx where dx = max |x - cx| over P;
similarly dy. Suppose s = (minx, miny) in P (other corners identical). Then
(minx - cx)^2 + (miny - cy)^2 = dx^2 + dy^2 = r^2. For any p = (x, y) in P:
|x - cx| <= dx and |y - cy| <= dy, so (x - cx)^2 <= dx^2 and
(y - cy)^2 <= dy^2; since the two terms sum to r^2 = dx^2 + dy^2, both are
equalities. Hence x in {minx, maxx} and y in {miny, maxy}: P is contained in
the 4 box corners, so m <= 4. QED.

## Theorem A (tangent parity)

If a lo circle (centre in (1/2 Z)^2) has a tangent point, then
m = 4 (mod 8) (when both centre coordinates are integers) or
m = 2 (mod 4) (when the centre coordinate orthogonal to the tangent axis is
an integer and the parallel one is a half-integer). In particular:

  no lo circle with m = 8 (equivalently m = 0 mod 8) has a tangent point,
  and no lo circle has odd m.

*Proof.* Let t in P be a tangent point; WLOG (swapping coordinates if needed)
t.x - cx = +-r, so t.y = cy in Z and t.x = cx +- r in Z.

Case 1: cx in Z (hence also cy in Z, and r = |t.x - cx| in Z). Translating
the centre to the origin, m = r_2(r^2), the number of representations of
r^2 as an ordered signed sum of two squares. The classical formula
r_2(n) = 4 * sum_{d | n} chi_4(d) with the mod-4 character chi_4 gives, for
r^2 = 2^{2k} * prod p_i^{2e_i} (odd primes p_i):
m = 4 * prod_i (sum_{j=0}^{2e_i} chi_4(p_i)^j).
For p_i = 1 (mod 4) each factor is 2e_i + 1 (odd); for p_i = 3 (mod 4) the
alternating sum of odd length equals 1. The product is odd, so m = 4 * odd
= 4 (mod 8).

Case 2: cx in Z + 1/2 (a odd, q = 2; cy in Z so b even). Then
r = |t.x - cx| in Z + 1/2; put k = 2r in Z (odd). Lattice points
correspond bijectively to (U, V) = (2x - a, 2y - b) in Z^2 with
U^2 + V^2 = k^2; U is odd (even minus odd), and since k^2 is odd, V is
automatically even (V^2 = k^2 - U^2 = 0 mod 4). The involution
(U, V) -> (V, U) bijects representations with U odd against representations
with V odd, so m = r_2(k^2) / 2 = 4 * odd / 2 = 2 * odd = 2 (mod 4).

If instead the tangent is a y-tangent, swap the roles of the coordinates
(cx in Z, cy in Z + 1/2 gives Case 2 swapped). If both centre coordinates
are half-integers, no tangent point can be lattice (t.y = cy notin Z and
t.x = cx notin Z). QED.

## Theorem A' (converse direction / tangent dichotomy)

If a lo circle has m = 2 (mod 4), then it HAS a tangent point. Equivalently:
a tangent-free lo circle has m = 0 (mod 4); and lo circles with
m = 0 (mod 8) (m = 8, 16, ...) are always tangent-free.

*Proof.* Suppose P is tangent-free. By Lemma 1 all x-classes have size 2,
so #x-levels = m/2. The reflection sigma induces the involution
v -> 2cx - v on the set of x-levels. If m/2 were odd, this involution on an
odd-size set would have a fixed level v = cx (note 2cx in Z, so the involution
is an integer map; a fixed point forces cx in Z). A nonempty level at x = cx
contains a point (cx, y) with (y - cy)^2 = r^2, i.e. a y-tangent point -
contradiction. So m/2 is even, m = 0 (mod 4). The last claim combines this
with Theorem A: m = 0 (mod 8) is neither 4 (mod 8) nor 2 (mod 4). QED.

## Theorem B (excluded 1 and 3)

Let P be a lo circle (centre in (1/2 Z)^2) with m >= 5 and no tangent point.
Then for every axis-parallel rectangle W (any size, any position):

  |P \ W| is not 1 and not 3; equivalently |P cap W| is neither m-1 nor m-3.

*Proof.* Write E = P \ W = L u R u D u U as above. Each nonempty cut is a
union of complete classes (membership is by strict value comparison), so by
Lemma 1 each nonempty cut has even size >= 2. Same-axis cuts are disjoint
(n >= 1). Put A = |L| + |R|, B = |D| + |U| (both even, 0 or >= 2) and
X = |(L u R) cap (D u U)| <= min(A, B). Then |E| = A + B - X.

|E| = 1: the excluded point lies in some cut, which contains its whole
class (>= 2 points) - contradiction.

|E| = 3: if A = 0 then X = 0 and |E| = B is even; similarly B = 0. So
A, B >= 2. Then 3 = A + B - X >= max(A, B) >= 2 forces A = B = 2 and X = 1
(the alternatives A + B - X >= max(A, B) >= 4). So exactly one x-cut is
nonempty with size 2 - a single extreme x-class - and one y-cut with size 2
- a single extreme y-class - and they share exactly one point. The shared
point has x in {minx, maxx} and y in {miny, maxy}: it is a bounding-box
corner in P. By Lemma 2, m <= 4, contradicting m >= 5. QED.

## Corollary C (the m=8 hole is unconditional)

For EVERY complete lattice circle with centre in (1/2 Z)^2 and m = 8
(equivalently: every lo circle with m = 0 mod 8, m >= 8, e.g. m = 16), and
every axis-parallel rectangle W: |P cap W| is never m-1 nor m-3. For m = 8:
counts 7 and 5 are impossible, for every window size n and every position.

*Proof.* Theorem A gives tangent-freeness (8 is not 4 mod 8 nor 2 mod 4);
Theorem B applies (m >= 5). QED.

This subsumes K1828's m=8 lo observation (n in [20,32], Pop(m;8,100)) and
generalises it to all window sizes, all rectangles, and all lo m=8 circles
of any radius. The same holds for m = 16 (hole {15, 13}), machine-verified
on the 7 population m=16 circles.

## Extension E (tangent circles realise both)

Let P be a lo circle with m >= 5 and a tangent point t. Then both m-1 and
m-3 are realised as window counts (at window size n = span + 1, where
span = max(maxx - minx, maxy - miny)).

*Proof.* WLOG t is the left tangent: t = (minx, cy), its x-class is {t}
(Lemma 1). The x-prefix sums from the left are 1 (t's class), then
1 + 2 = 3 (t plus the next level, which has size 2: for m >= 5 the second
level is not the right tangent, since two tangent levels alone give m = 2).
Cutting exactly the first (resp. first two) x-level(s) with wx = the next
level's value, wy = miny, and n = span + 1 keeps every other point inside
(the remaining points have x >= wx, y in [miny, maxy], and
wx + n - 1 >= maxx, wy + n - 1 >= maxy), so the window count is m - 1
(resp. m - 3). QED.

Together with Theorem B and K1829 (for lo circles, "unique extreme point"
is equivalent to "tangent point" by Lemma 1, machine-verified on the whole
population), this gives the three-way equivalence for lo circles, m >= 5:

  m-1 realised  <=>  m-3 realised  <=>  P has a tangent point
                 <=>  P has a unique extreme point (K1829).

## Remark D (m = 4: sharpness of the m >= 5 cutoff)

For m = 4 the corner mechanism of Lemma 2 is NOT blocked, and it fires:

* A tangent-free m = 4 lo circle has exactly 2 x-levels and 2 y-levels, all
  classes of size 2, so P is the full 2x2 grid {x1, x2} x {y1, y2} (the 4
  corners of a rectangle, concyclic as required). All 4 bounding-box corners
  are in P, and the window [x1+1, x1+n] x [y1+1, y1+n] (n large enough)
  excludes exactly the min-x class u min-y class - 3 points sharing the
  corner (x1, y1) - realising count 1 = m - 3.
* A tangent m = 4 lo circle realises count 1 via the x-prefix of size 3
  (tangent class + first regular class, Extension E pattern).

So EVERY m = 4 lo circle realises count 1, and count 3 = m - 1 exactly on
the tangent (unique-extreme) ones - the latter is K1829's lemma, and the
machine cross-tab confirms: 107 m=4 lo circles = 8 tangent (all count 1)
+ 99 tangent-free (all with corner, all count 1); the 99 are exactly
K1828's hole-{3} class. K1828's m=4 observation is thus fully explained.

## Corollary (parity structure, answering K1829's suspicion)

For lo circles the full dichotomy is: m = 2 (mod 4) <=> tangent point
exists (Theorem A' gives "<=", Theorem A gives "=>"); m = 4 (mod 8) circles
may or may not have tangents (both occur: m=4 has 8 tangent / 99
tangent-free, m=12 has 2 / 5 in the population); m = 0 (mod 8) circles
never do. Odd m never occurs for lo circles (Lemma 1 + Theorem A).
The "parity structure of cut classes" K1829 suspected is exactly this:
cut sizes are always even (Lemma 1), the only way to lose parity is a
tangent class of size 1, and the only way an odd overlap can produce an
odd exclusion is the corner mechanism, blocked for m >= 5 by Lemma 2.

## Machine verification

Two independent implementations (JS main test, Python independent
re-implementation written from this README's spec, sharing no code):

* Population: identical enumeration to K1828/K1829 (Pop(m; Q=8, R2=100)),
  full q <= 8 sweep in JS; lo slice (q <= 2) in Python.
* The complete window-count spectrum over ALL window sizes is computed by
  enumerating cut quadruples (i, j, k, l) = (left/right x-levels cut,
  bottom/top y-levels cut) with an exact integer n-interval realizability
  test (Minkowski difference of the edge intervals; x-side and y-side must
  share an n >= 1). Brute-force direct sweeps at n = 1..span+3 validate
  containment on every m in {4, 6, 8} circle (185 circles JS, 0 extras).
* All checks fail-closed; both implementations report 0 violations:
  - tangent <=> unique extreme: 211/211 lo circles (JS), same (Python);
  - lo m-census all even: {2:12, 4:107, 6:8, 8:70, 12:7, 16:7}, matching
    the published K1828 class_split_all_m lo counts exactly;
  - tangent parity (Theorem A): 0 violations; tangent m-values
    {2:12, 4:8, 6:8, 12:2} - all 2 mod 4 or 4 mod 8;
  - Theorem B hypotheses + conclusion on all 82 tangent-free m >= 5 lo
    circles (70 m=8, 5 m=12, 7 m=16): class sizes all 2, no corner in P,
    m-1 and m-3 absent from the complete spectrum - 0 violations;
  - Extension E on all 10 tangent m >= 5 lo circles (8 m=6, 2 m=12):
    m-1 and m-3 both present - 0 violations;
  - m-1 in spectrum <=> unique extreme (K1829 cross-check): 0 violations;
  - m = 4 cross-tab exactly as Remark D predicts (8 tangent / 99
    tangent-free-with-corner, all 107 realising count 1);
  - m = 8 lo at n = 32: missing counts {5, 7} for 70/70 circles, matching
    the published K1829 hole_probe2_output.json (missing_hist {"5,7": 70})
    exactly; kinds_32 = 7 for all 70; the complete spectrum over ALL n
    contains neither 5 nor 7 for any of the 70 (see
    output/m8_lo_n32_crosscheck.json);
  - hi contrast: all 12 m=8 hi circles (q >= 3) realise BOTH 5 and 7
    (their unique extremes are not tangent points - size-1 classes occur
    mid-circle for q >= 3, outside Lemma 1's scope) - the hole is genuinely
    a lo phenomenon;
  - out-of-sample (NEW lo circles, 100 < r^2 <= 400): 298 circles with
    m >= 5, of which 218 m=8 - all tangent-free, none realising 5 or 7 at
    any window size; 14 tangent circles at m in {6, 10, 12} (all
    2 mod 4 or 4 mod 8), all realising m-1 and m-3; 0 violations.

### Incident record (honest disclosure)

The first version of the JS test computed the "spectrum over all window
sizes" as brute force (n <= span) plus single-axis prefix/suffix sums,
based on the claim "two nonempty cuts force n <= span - 1". That claim is
FALSE for ADJACENT cuts (L and D: with U empty there is no upper-edge
constraint), and the script's own empirical validation sweep (CHECK0)
caught it immediately: circle (0,0) r^2=5, m=8, window [2,6] x [1,5] at
n = 5 = span+1 excludes 7 points via three cuts, realising count 1, which
the single-axis prediction misses. No theorem was affected (the proofs
never bound n), and v2 replaces the reduction with the complete cut
quadruple enumeration. Lesson: an empirical validation of a reduction
claim must be part of the harness, not an afterthought - here it was, and
it fired on the very first run.

## Files

* `scripts/excl3_theorem_test.js` - main machine test (full population,
  fail-closed, rc=1 on any violation).
* `scripts/excl3_theorem_indep.py` - independent re-implementation
  (lo slice + out-of-sample, fail-closed).
* `output/excl3_theorem_test_output.json` - main results (violations,
  censuses, per-circle m=8 lo spectra, hi contrast, out-of-sample).
* `output/excl3_theorem_indep_output.json` - independent results.
* `output/m8_lo_n32_crosscheck.json` - m=8 lo n=32 missing-set cross-check
  against the published K1829 hole probe data.

## Epistemic status

The theorems above are proved for ALL lo circles (any radius, any window
size and position, arbitrary axis-parallel rectangles); the proofs are
human-written in this README and each proof step is elementary. The machine
runs verify the hypotheses and conclusions on two declared finite
populations (Pop(m;8,100) and the lo extension to r^2 <= 400) with two
independent code bases - they are corroboration and error-detection, not
the proof of the general statements. Standard 11x11 empty-board results
(19 roots, two-stone root {60,27}, third move {100,108}, all closure
classes) remain UNKNOWN at all times; verdicts are not consumed. check.py /
build.py were not run (repo not fully checked out in this sandbox; customary
disclosure).
