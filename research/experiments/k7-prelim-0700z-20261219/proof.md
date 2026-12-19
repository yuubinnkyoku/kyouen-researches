# k=7 (m = p^7 u) prelim — T7a / COLLAPSE7 / C7 / CC7 / Farey battery / exact exchange identification

Session: s11 fast lane 0700z, 2026-12-19. Kit: `k7-prelim-0700z-20261219`.
Generalizes the k=6 prelim (K2655, kit `k6-prelim-0511z-20261219`) and the
k=6 bounds/cot addenda (K2657) to k = 7. All exact computation is Python
int / Fraction; float arithmetic is discovery-only and is labeled as such.

## 0. Model and ground truth

- Class: m = p^7 u, p = A^2+B^2 prime 1 mod 4, A > B >= 1, gcd(A,B) = 1,
  opposite parity, u odd product of 3 mod 4 primes (K2649 Tka family).
- Model: z_j = (t-i)^(14-j)(t+i)^j (j = 0..7), rung r = 7-j, H_r = Re z_j,
  x_r = Im z_j. Points: rung 0 = (0, +-H_0) (2 points), rungs 1..7 =
  (+-x_r, +-H_r) (4 points each). NPTS = 30 = 4k+2 (Tka, K2649).
- W = min over 5-subsets of max(xspan, yspan);
  D = min over 5-subsets of max(uspan, vspan), u = x-y, v = x+y;
  gap = D - W; failure = (W = D). Winner size is the game-fixed 5.

## 1. Extreme-pair W/D decomposition (exact, new for this kit)

W = min over x-extreme pairs (i,j), X_i <= X_j, of
max(X_j - X_i, minyspan(band_ij)), band_ij = {p : X_i <= X_p <= X_j},
minyspan = min over 5 consecutive points of the band in y-order.
Proof of equivalence (2 lines): if S is optimal with x-extremes i,j, then
yspan(S) >= minyspan(band_ij), so W >= RHS; conversely any 5-subset T of
the band has xspan(T) <= X_j - X_i, so W <= max(X_j-X_i, yspan(T)), and
min over T gives W <= RHS. D is the same in the 45-degree frame.
This removes the C(30,5) = 142,506 enumeration (O(n^3) bands/windows
instead); it is exact for float AND integer inputs (identical code path).

Validation (mode `validate`, k7validate.json):
- float spots t in {1.05, 1.3, 1.9, 2.7, 3.7, 8.2, 30}: extreme-pair ==
  full C(30,5) enumeration to 1e-9 relative (7/7).
- exact integer spots t in {3/2, 7/3, 23/7}: extreme-pair == full
  enumeration EXACTLY (3/3).
- k=6 published anchor (K2655): p=13, t=3/2 -> W = 2,636,400,
  D = 3,787,368 reproduced exactly by the k=6 model through the same
  extreme-pair code (independent re-derivation of a published value).

## 2. Theorem T7a (machine check; structure theorem is K2649 Tka, universal)

The k=7 class point set is 30 points = rung 0 (2) + rungs 1..7 (4 each);
the t-normalized model matches the Z[i]-class integer point set
{(Re,Im) i^s (A+iB)^j (A-iB)^(14-j) u} (mod-4 filter) as SETS in 8/8
cases (p in {5,13,17,29,41,37}, u in {1,3}); for the 6 u=1 cases the
exact integer W/D of ALL C(30,5) = 142,506 subsets (brute, integer
layout) equals the extreme-pair W/D on the integer layout and on the
model layout (three-way, 6/6). CALIBRATE OK 8/8. This extends the Tka
machine check from k <= 6 (K2655) to k = 7. The theorem itself
(|B| = 4k+2, rung k+1, class representatives) is universally hand-proved
in K2649; no new mathematics is claimed here, only the k=7 instance.

## 3. Theorem COLLAPSE7 (exact, universal over real t > 1)

**W(t) = D(t) = 0 iff t = sqrt(3).**

Proof structure (same as the k=6 COLLAPSE theorem, K2655 addendum):
1. (Hand lemma, k-agnostic) two model points coincide only if their
   angles coincide mod 2pi; rung r occupies angles +-2rphi, pi+-2rphi
   (rung 0: {0, pi}), phi = arctan(1/t) in (0, pi/4). Coincidence of
   rungs a < b forces 2(a+b)phi = m pi or 2(b-a)phi = m pi, i.e. phi is
   a lattice value m/(2s) pi, s = a+b or b-a. Off lattice, all 30 points
   are distinct (float spots 3/3 support).
2. W = 0 iff some 5-subset has zero x-span AND zero y-span iff 5 points
   coincide (points on a circle); D = 0 iff 5 points coincide (u,v)
   invert to (x,y). So W = D = 0 iff max point multiplicity >= 5.
3. (Machine, exact integer arithmetic) enumeration over ALL 28 lattice
   phi values of the k=7 rung pairs: angle units are integers (units of
   pi/den), so the multiplicity census is exact. max multiplicity >= 5
   ONLY at phi = pi/6 (t = sqrt(3)). Runner-up: phi = pi/8 (t = 1+sqrt2)
   has max multiplicity 4.
4. (Machine, exact Q(sqrt3)) at t = sqrt3 the 30 points collapse to 6
   distinct points, each of multiplicity 5: (0,+-R) with rungs {0,3,6}
   and 4 diagonal classes with rungs {1,2,4,5,7}. Direct Z[sqrt3]
   arithmetic; W = D = 0 confirmed. (k=6 had multiplicity 4 on the
   diagonal classes; k=7 is the first k where ALL collapse classes have
   multiplicity 5.)
5. Boundary t = 1 (phi = pi/4, outside the open domain): multiplicity 8
   at (+-R, 0) (rungs {1,3,5,7}), 7 at (0, +-R) (rungs {0,2,4,6}).

**New phenomenon (k=7-specific): sqrt(3) is an ISOLATED failure point.**
For k <= 6 the collapse point (k=6: sqrt3) lay INSIDE a failure interval
(W = D = 2|x_6| > 0 on a whole interval, collapsing to 0 at sqrt3). For
k = 7, sqrt(3) = 1.7320... lies strictly between failure intervals 1
(ends 1.3189...) and 2 (starts 2.1701...): the float map shows a sharp
V in W (W(1.73) = 172.7 vs 2|x_7| ~ 2.8e4) with gap = D - W > 0 on both
sides, and EXACT rational spot checks t in {26/15, 173/100, 97/56,
69/40, 7/4, 13/8} all have gap > 0 (exact integers). So the failure set
of the k=7 model (real t) is: 3 intervals (float-estimated, section 4)
PLUS the isolated point sqrt(3) (exact). This is the first isolated
failure point in the k-ladder. For rational t (the actual integer
problem) sqrt(3) is irrelevant (irrational, Olmsted), so all RATIONAL
failures live in the 3 intervals (battery-consistent, section 6).

## 4. Conjecture C7 (float discovery, NOT Sturm-certified)

Failure (D = W) occurs exactly on 3 intervals (bisection endpoints,
width ~1e-16; float only):

- Interval 1: (1.285447943, 1.318922190). Value 2|x_5| -> 2|x_7|,
  exchange at cot(5 pi/24) (section 5). Does NOT touch t = 1.
- Interval 2: (2.170120561, 2.200321031). Value 2|x_4| -> 2|x_7|,
  exchange at cot(3 pi/22).
- Interval 3: (3.971526550, 4.161670571). Value 2|x_7| -> 2|x_6|,
  exchange at cot(pi/13). Contains t = 4 (p = 17 calibration case,
  W = D = 233,186,704 exact).
- Plus the isolated point sqrt(3) (exact, section 3).

First k with THREE failure intervals (k=4: 2, touching t=1; k=5: 2;
k=6: 2). t = 50..10000 probes non-failure. Winner structure at failure
points: the W-winner x-extreme pair is the horizontal pair
{(-x_r, H_r), (+x_r, H_r)} of the value rung r (float inspection).
Boundaries are float-only; Sturm certification of the 6 boundaries
(crossing polynomials, k7bounds analog of K2657) is the next task.

## 5. Exact exchange identification (mode `exchcot`, k7exchcot.json)

The 3 failure-value exchange points are exactly identified (this is
stronger than the k=6 prelim stage, which had float 1e-12 only; the
k=6 exact identification came one session later):

- E1: the unique root in (1.303225 +/- 1e-6) of x_7 - x_5
  = -2 Re((t+i)^12) Im((t+i)^2) (TIE factorization machine-verified);
  Sturm: exactly 1 root of x_7 - x_5 and 0 roots of x_7 + x_5 in the
  bracket; the elementary factor Re((t+i)^12) has exactly 1 root there
  and NO rational roots; by the cot lemma (K2656/K2657, k-agnostic:
  (cot th + i) = e^{i th}/sin th, so Re((t+i)^n) = cos(n th)/sin^n th)
  the roots of Re((t+i)^12) in (1, inf) are exactly cot((2m+1) pi/24),
  m = 0,1,2; the bracket selects cot(5 pi/24) = 1.303225372841...
  (float match 0.0). E1 = cot(5 pi/24).
- E2: unique root of x_7 - x_4 = -2 Re((t+i)^11) Im((t+i)^3) in
  (2.189695 +/- 1e-6); elementary Re((t+i)^11); E2 = cot(3 pi/22)
  = 2.189694562990... (float diff 4.4e-16).
- E3: unique root of x_6 + x_7 = -2 t Im((t+i)^13) in
  (4.057159 +/- 1e-6); elementary Im((t+i)^13); roots are cot(m pi/13);
  E3 = cot(pi/13) = 4.057159485638... (float diff 0.0).

All three exchange points are irrational (rational root test on the
elementary factors: no rational roots at all). The remaining float
content of the identification is only WHICH cot value lies in the
1e-6-wide bracket (float error ~1e-15, negligible); uniqueness in the
bracket and the lemma are exact.

## 6. Exact Farey spot battery (finite support, exact integers)

1,457 points: Farey B <= 12 in (1,30] (1,334) + targeted (CC7 crossings
and k=7 collision lattice values, +-1e-6, reduced; 136) + deterministic
LCG random (3). Exact integer W/D (homogenized, extreme-pair):

- (star)_7 violations 0 (W = 2|H_i| never, i = 0..7).
- (P3)_7: maxpos = 2 (tight, same as k=6). pos=2 rung-pair census
  (10 pairs): {1,3},{1,6},{2,5},{2,6},{2,7},{3,4},{4,5},{4,7},{5,6},
  {6,7}. No pair contains i = 0 (consistent with (P0)).
- (P0)_7 violations 0 (2|H_0| > W everywhere).
- gap >= 0 violations 0.
- 17 exact rational failure points, ALL inside the 3 float intervals
  (9/7, 13/10, 2 targeted in interval 1; 11/5, 24/11, 2 targeted in
  interval 2; 4/1, 29/7, 33/8, 37/9, 41/10, 45/11, 49/12, 2 targeted in
  interval 3) and NONE outside: triple consistency (exact battery vs
  float map vs ftype structure).

## 7. CC7 crossing census (float, methodology-calibrated)

W = 2|H_i| crossings, grid (1,4] step 0.001 + (4,10] step 0.005 +
(10,30] step 0.1, per-i 45-step bisection: **32 crossings**, per-i
{1:3, 2:4, 3:5, 4:4, 5:4, 6:6, 7:6}, tangency candidates 0. CC count
progression k = 3..7: 1, 10, 19, 22, 32. Methodology calibration: the
SAME code at k = 6 reproduces the published CC6 exactly (22 crossings,
per-i {1:3, 2:2, 3:3, 4:4, 5:4, 6:6}, 0 tangency; K2655) — detection
power and false-positive rate verified before reading k=7 numbers.
g0 = (W - 2|H_0|)/W max = -1.83 < 0 (P0 float support).

## 8. ANG / TIE for k=7 (exact)

- ANG: rung directions equally spaced by 2 phi (z_{j+1}(t-i) = z_j(t+i),
  7/7 exact); all rungs on x^2+y^2 = (t^2+1)^14 (8/8 exact); float spot
  model == R(sin 2r phi, cos 2r phi) combos (4/4). Collision cot-lattice:
  36 (phi,s) rows, 28 distinct phi values (k=6 had 20).
- TIE: 196 identities (k=6 rerun as calibration + k=7, x/H +- forms,
  rung 0 included) all exact. Special forms machine-verified:
  x_6 + x_7 = -2 t Im((t+i)^13), x_5 + x_7 = -2 (t^2-1) Im((t+i)^12),
  and the k=6 published x_5 + x_6 = -2 t Im((t+i)^11).

## 9. Verification protocol

- All exact computation: Python int / Fraction. Float only in map/cc
  discovery (labeled). Deterministic: all 12 outputs byte-identical
  across 2 fresh full runs of all modes (validate, calibrate, ang, tie,
  collapse, map, cc, exchcot, farey 1-6/7-9/10-12, report).
- Cross-checks: k=6 published anchor (validate), k=6 CC6 reproduction
  (cc), k=6 TIE identities (tie), brute C(30,5) vs extreme-pair
  (validate + calibrate), exact battery vs float map (farey vs map).

## 10. Limits / disclosure

- C7 boundaries (6 numbers) are float bisection only (NOT Sturm-certified
  here). k7bounds analog (crossing polynomials, Sturm, complete W/D map
  -> C7 universal machine proof) is the next task, guided by: failure
  values 2|x_r| (r = 4..7), exchanges at the 3 certified cot points,
  collapse at sqrt3, CC7 census, TIE factorization lineage.
- (star)_7/(P3)_7/(P0)_7 have finite support only (the k <= 5 universal
  proofs of K2653 are not extended here).
- gap_min_rel = -2.5e-16 on the float map is rounding noise at W = D
  points; the exact battery has gap >= 0 with 0 violations.
- Own bugs found and fixed during the session (disclosed): Q(sqrt3)
  point construction initially used (0,-1) for the imaginary unit (that
  is -sqrt3 in Z[sqrt3] coordinates; correct is (-1,0)) — caught by
  disagreeing with the independent integer angle-unit census; the
  x_5+x_7 special identity initially written as -2t Im((t+i)^12)
  (correct: -2(t^2-1) Im((t+i)^12), since Re((t+i)^2) = t^2-1); a
  trailing-zero coefficient list crashed the Sturm chain (fixed with an
  explicit trim). All three were caught by machine cross-checks before
  any publication.
- check.py/build.py not run (no repo checkout; standing disclosure).
  Lean formalization not done. verdicts NOT consumed.
  11x11 empty board UNKNOWN (unchanged).
