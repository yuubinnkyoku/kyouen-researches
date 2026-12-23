# Diagonal-ratio identity for general rays (k, t): exact window structure,
# the winner map, and the b_0 transition

Session 0652z, 2026-12-23. Fast lane. Builds on the 0250z coset/gap analysis
(D0-D4), the 0421z coset law + s=0 symmetry note, and the 0520z ZS/minTT/
winner-map kit. All statements below are tagged [PROVED] (closed-form proof,
reproducible from this note), [COMPUTED] (finite exact/float verification over
the 604 loaded sweep records, see outputs/diag-ratio-verification.txt), or
[CONJECTURE]. Nothing here consumes verdicts or touches the 11x11 search
state; the 11x11 connection is recorded in section 8.

## 1. Setup

Ray (k, t), k even, t >= 1. N = t^2 + 1, phi = atan(1/t), eps = k*phi - pi,
s = eps/(2*phi) = n + s* with n = floor(s) (band), s* = s - n in (0, 1)
(theory range: s* in (0, 1/4)), rho = k/2 - s, u = s*/4, kappa = k mod 8 in
{0, 2, 4, 6}, kappa' = kappa/8. Exact identities used throughout:

  (I1)  k*phi = pi + eps = pi + 2*s*phi + 2*n*phi, hence rho*phi = pi/2 exactly.
  (I2)  rung r point: xa = N^k |sin(2 r phi)|, ha = N^k |cos(2 r phi)|; the four
        sign points (±xa, ±ha) lie on the circle of radius N^k.
  (I3)  folded angle a(r) = the unique value in [0, pi/2] with
        { |sin 2r phi|, |cos 2r phi| } = { sin a(r), cos a(r) }.

The candidate-window sweep (ray_sweep_gen.sweep_ray, semantics identical to
the published ktpi true-center sweep) builds a rung dictionary
  D = [1, min(20,k)] ∪ [half-20, half+20] ∪ [k-40, k] ∪ ⋃_m [round(c_m)-3, round(c_m)+3],
  c_m = (2m+1) rho / 4   (m = 0..3),
sweeps 5-consecutive windows in the top-side circular order (tp list, which
contains, per rung with |sin 2r phi| < 0.999, the two entries at
pi/2 ± a(r) plus the vertex (0, N^k)), and separately 5-consecutive windows in
angle around each diagonal target tau_m = pi/4 + m*pi/2 (cutoff
max(0.03, 7.5*phi) = 3.75 rungs in 2*phi units). W(window) = max(x-span,
y-span) over the 5 points, computed from exact integers by the sweep.

## 2. Theorem A: exact diagonal-window structure  [PROVED]

**Lemma A1 (exact angle parameterization).** For rung r and sign point
(sx*xa, sy*ha) the angle is atan2(sy*|cos 2r phi|, sx*|sin 2r phi|). Writing
2 r phi = q*(pi/2) + alpha' with alpha' in [0, pi/2), the four sign-point
angles are { alpha', pi/2 - alpha', pi/2 + alpha', pi - alpha' } (q even) resp.
{ alpha', pi - alpha', pi + alpha', 2 pi - alpha' } (q odd), each in either
order. Consequently the sign point of rung r = c_m + j (j integer, |j| <= 3.5,
so that 2 r phi = (2m+1) pi/4 + 2 j phi exactly, using (I1) and
2 c_m phi = (2m+1) rho phi / 2 = (2m+1) pi/4) nearest to target tau has signed
deviation exactly -/+ 2 j phi, i.e. signed position
p = dev/(2 phi) = ±(r - c_m), the sign depending only on the parities of m
and the target index. In particular |p| = |r - c_m|: a rung is a diagonal
candidate for some target iff it is within 3.75 of some c_m, and its four
sign points feed the four targets one each.

**Lemma A2 (coset residues).** Per target, the candidate positions form the
lattice ⋃_m (beta_m + Z) with residues (mod 1)
  beta_m ≡ kappa' - n/4 - sigma_m(2m+1) u  (mod 1),   sigma_m(2m+1) = (1, -3, 5, -7),
up to a global reflection beta -> -beta. Proof: the residue of family m for
target 0 is ± c_m mod 1 (Lemma A1); c_m = (2m+1)k/8 - (2m+1)s/4; using
k ≡ kappa (mod 8) (so (2m+1)k/8 ≡ (2m+1)kappa/8 ≡ kappa/8 (mod 1) because
(2m+1)kappa/8 - kappa/8 = m*kappa/2 is an integer for even kappa) and
s = n + s* (so (2m+1)s/4 ≡ (2m+1)n/4 + (2m+1)u, and (2m+1)n/4 ≡ n/4 (mod 1))
gives the four residues kappa' - n/4 + {-u, +3u, -5u, +7u}. Targets 0 and 2
share the rung set and the residue set; targets 1 and 3 carry the reflected
set (beta -> -beta), by the parity dependence of the sign in Lemma A1.

**Lemma A3 (gap structure, span-1 windows).** For u in (0, 1/16)
(equivalently s* in (0, 1/4)) the sorted residues are
{3u, 7u, 1-5u, 1-u} with cyclic gaps (4u, 1-12u, 4u, 4u) = (s*, 1-3s*, s*, s*).
Hence the merged position lattice has exactly 4 points per unit interval and
any 5 consecutive points span exactly 1 (this is D2 of the 0250z note, now
with an explicit residue proof).

**Lemma A4 (reflection invariance).** mu(beta) = |frac_bar(beta + 1/2)| with
frac_bar the fold to (-1/2, 1/2] satisfies mu(-beta) = mu(beta), because
frac_bar(-(beta - 1/2)) = -frac_bar(beta - 1/2) and beta - 1/2 ≡ beta + 1/2
(mod 1). So mu, its argmin, and all window quantities below are independent
of the target and of the sign convention.

**Theorem A (best diagonal window).** Define
  mu = min_m |frac_bar(beta_m + 1/2)|,  m* = argmin (up to ties).
Every 5-consecutive candidate window is a translate (by an integer) of one of
4 span-1 windows whose midpoint deviation is abar = phi*(p_first + p_last) =
2 phi * (± mu_m); |abar| is minimized exactly by the coset m with mu_m = mu.
For any 5 points within an angle span < pi around a diagonal, with span
Delta_alpha and midpoint deviation abar from the nearest diagonal,
  (D3)  W = 2 N^k sin(Delta_alpha / 2) * sin(pi/4 + |abar|)   exactly,
because x and y are monotone in the angle over the span, so
x-span = 2 N^k sin(mid) sin(Delta_alpha/2), y-span = 2 N^k |cos(mid)| sin(...),
and max(|sin(tau+abar)|, |cos(tau+abar)|) = sin(pi/4 + |abar|) for every
diagonal tau. Therefore the best diagonal window is the min-mu span-1 window
and
  (A)  W_best_diag = 2 N^k sin(phi) * sin(pi/4 + 2 phi |mu|)   exactly,
with winner-window rungs read off the coset lattice in O(1). All competing
span-1 windows lose by the factor sin(pi/4 + 2 phi mu_m) >= sin(pi/4 + 2 phi mu)
with equality only on mu-ties; windows of span > 1 do not exist in the merged
lattice (Lemma A3).

[COMPUTED] Part 2 of the verification: over 564 records with s* in (0, 0.25),
t >= 13, full families: winner span == 1 (max dev 1.3e-11, float noise of the
recorded s), |abar| == 2 phi mu (max dev 9.4e-16), first-point family == m*
(564/564, ties accepted). Part 1: a float replica of the sweep's diagonal
logic reproduces the recorded exact-integer Wdiag on 604/604 records (max rel
dev 1.0e-11); window identity 314 exact + 290 reflection ties (same rung set,
mirrored target, equal W), 0 real mismatches.

## 3. The minTT lemma  [PROVED]

**Lemma B (minTT).** For s* in (0, 1/4) and band n in [0, 6]:
  (B)  minTT = 2 N^k sin(4 s* phi)   exactly,
i.e. the second-smallest |x| over the rung dictionary is attained at rung
k - 2n, and the smallest at rung half - n. Proof: |x(r)| = N^k sin(a(r)) by
(I2)/(I3); a(half - n) = |2(half-n)phi - pi| = |eps - 2n phi| = 2 s* phi and
a(k - 2n) = |2(k-2n)phi - 2 pi| = |2 eps - 4n phi| = 4 s* phi. Every other
dictionary rung has a(r) >= min(2(1-s*)phi, (2-4s*)phi, (4n-4s*)phi, 2phi,
(4n+2s*)phi, ...) > 4 s* phi in the stated range (case check over the three
axis blocks and the four c_m families; the c_m families have a >= pi/4 - 7 phi
>> 4 s* phi). Both rungs lie in the dictionary for n <= 6 (20 >= 3n, 40 >= 2n).

[COMPUTED] recorded minTT_over_m vs 2 sin(4 s* phi): max rel dev 7.9e-9, with
the top deviations exactly on the tiny-s* (s* ~ 1e-5) 710x226 records where
the recorded s itself carries ~1e-8 relative float noise; for s* >= 1e-3 the
deviation is <= ~1e-11.

## 4. The D_n identity  [PROVED] (upgrades the 0520z 230/230 verification)

**Lemma C (D_n window).** For band n in [1, 6] and s* in (0, 1/4), the five
rungs {2n, half-3n, half+n, k-4n, k} have folded angles
  a in { (4n-4s*)phi, (4n-2s*)phi, 4n phi, (4n+2s*)phi, (4n+4s*)phi },
an arithmetic progression with step 2 s* phi centered at 4n phi
(a(2n) = 4n phi; a(half-3n) = (4n-2s*)phi; a(half+n) = (4n+2s*)phi;
a(k-4n) = (4n-4s*)phi; a(k) = (4n+4s*)phi, each by the same fold computation
as in Lemma B). Their five top-side entries at pi/2 - a are consecutive in
the tp list (the nearest other folded angles are >= (2-8s*)phi away on both
sides), so they form a valid window with
  x-span = 2 N^k cos(4n phi) sin(4 s* phi),
  y-span = 2 N^k sin(4n phi) sin(4 s* phi),
  (C)  W(D_n) = minTT * max(cos 4n phi, sin 4n phi) = minTT * cos(4n phi)
       in the regime (4n + 4s*) phi <= pi/2 and 4n phi <= pi/4
       (satisfied by all loaded records; t >= 13 with n <= 3, or t >= 422).
Combined with Lemma B this proves the exact identity W(D_n)/minTT =
cos(4n phi) that the 0520z kit had verified 230/230; the present verification
re-confirms it bit-exactly (float64 equality of recorded shadow_ratio and
cos(4n phi)) on all 236 records where D_n is the shadow winner.

## 5. Top-side subsumption and the band-0 winner map  [PROVED + COMPUTED]

**Lemma D (tp-subsumption).** In the standard regime (t >= 13, full families,
no extra sign points), the target-0 diagonal window's five points are exactly
the five first-quadrant top-side entries of the four c_m families near pi/4
(family m's target-0 candidate is its (+xa, +ha) point by Lemma A1), and they
are consecutive in the tp list (no other rung folds within the window's angle
range). Hence the tp sweep sees the best diagonal window, and
  (D)  W_shadow <= W_diag   always.
Since the ZS window (vertex + the mu/nu cluster) is a tp window with
W = minTT exactly, the sweep's verdict clause "Wdiag < minTT" is redundant:
  verdict = NOFAIL  iff  W_shadow < minTT  iff  W_diag < minTT.
The 0520z S-window never decides anything: its first-order ratio
(1-s*)/(4s*) exceeds the diagonal ratio sqrt(2)/(8 s*) for all s* < 1/4
(equivalent to 2(1-s*) > sqrt(2)), so whenever any window beats minTT the
diagonal window already does.

**Corollary (band-0 winner map).** For band 0, s* in (0, 1/4):
W_best = min(minTT, W_best_diag), and
  FAIL-cand  iff  W_best_diag >= minTT  iff  s* <= b_0,
with b_0 the transition of Theorem B below. The winner is ZS (ratio exactly 1)
for s* < b_0 and the min-mu span-1 diagonal window for s* > b_0.

[COMPUTED] Part 3: 128/128 band-0 records match verdict = FAIL-cand iff
model Wdiag >= recorded minTT; shadow_beats == (verdict == NOFAIL) on 128/128
(Lemma D); the shadow_beats flip bracket is s* in [0.176776, 0.176790], i.e.
exactly the b_0 transition (not the S-crossover at 1/5 that the 0520z
winner-map draft suspected); ZS exact ties (shadow_ratio == 1.0): 70 records,
shadow-beats: 58.

**Corollary (bands 1..6 are always NOFAIL).** For band n in [1,6] in the
regime of Lemma C, W(D_n) = minTT cos(4n phi) < minTT, so the verdict is NOFAIL
regardless of s*. The interesting band-n question is only the winner type:
D_n for s* < s*_n, the diagonal window for s* > s*_n (Theorem B').

[COMPUTED] Part 4: 439/439 records with band n in [1,6], s* in (0, 0.25):
winner = D_n iff cos(4n phi) < ratio_diag; shadow winner rungs == D_n set
236/236; Wshadow/minTT == cos(4n phi) 236/236 bit-exact.

## 6. Theorem B: the transition expansion  [PROVED]

**Theorem B (band 0).** The FAIL boundary b_0 (unique s* with
W_best_diag = minTT) satisfies
  (B0)  b_0 = sqrt(2)/8 + c(kappa) phi + C2(kappa) phi^2 + O(phi^3),
    c(kappa)    = (sqrt(2)/4) mu0(kappa),
    C2(kappa)  = (sqrt(2)/8) ( -1/12 - 2 mu0^2 + (sqrt(2)/2) mu0 mu1 ),
  where mu0 = mu at s* = sqrt(2)/8 and mu1 = dmu/ds* there (both closed-form
  from the residue formula; the minimizing coset is locally constant).
Proof: by Theorem A and Lemma B the transition solves
  sin(pi/4 + 2 phi mu(s*)) sin(phi) = sin(4 s* phi).
Expand both sides at s* = s0 + delta, s0 = sqrt(2)/8 (from the phi^0 order),
mu = mu0 + mu1 delta, to second order in phi:
  LHS = (sqrt(2)/2) phi [ 1 + 2 mu0 phi + 2 mu1 phi delta - (2 mu0^2 + 1/6) phi^2 + O(phi^3) ],
  RHS = 4 s0 phi + 4 delta phi - (64/6) s0^3 phi^3 + O(phi^5).
Matching orders gives delta_1 = sqrt(2) mu0 / 4 = c and
delta_2 = (sqrt(2)/4)(mu1 delta_1 - mu0^2 - 1/12) + (8/3) s0^3
       = (sqrt(2)/8)( -1/12 - 2 mu0^2 + (sqrt(2)/2) mu0 mu1 ).
This corrects the 0250z D4 phi^2 coefficient (sqrt(2)/8)(8n^2 + 1/12) phi^2,
which dropped the -phi^2/6 of sin(phi) and the mu-dependence: the correct
constant term is -1/12, not +1/12, plus the -2 mu0^2 + (sqrt(2)/2) mu0 mu1
correction.

The c table (band 0), with mu0 = mu(kappa, 0, sqrt(2)/8):

  kappa | mu0                 | m* | mu1     | c = (sqrt2/4) mu0   | C2
  ------+---------------------+----+---------+---------------------+---------
    0   | 1/2 - 7 sqrt2/32    | 3  | -7/4    | (8 sqrt2 - 7)/64    | -0.06928
    2   | 7 sqrt2/32 - 1/4    | 3  | +7/4    | (7 - 4 sqrt2)/64    | -0.00299
    4   | sqrt2/32            | 0  | +1/4    | 1/64               | -0.01404
    6   | 1/4 - 5 sqrt2/32    | 2  | -5/4    | (4 sqrt2 - 5)/64   | -0.01957

All four c > 0: the FAIL band always extends past sqrt(2)/8 (b_0 > sqrt(2)/8),
confirming the 0520z heuristic b_est on the two big rays (t = 31687:
kappa = 4, c*phi = 4.93e-7 vs heuristic +0.016 phi; t = 64902: kappa = 0,
c*phi = 1.04e-6 vs heuristic +0.067 phi).

**Theorem B' (band n >= 1, winner crossover).** The winner transition s*_n
between D_n and the diagonal window solves
  sin(pi/4 + 2 phi mu) sin(phi) = cos(4n phi) sin(4 s* phi),
hence
  (Bn)  s*_n = sqrt(2)/8 + c(kappa, n mod 4) phi + C2(kappa, n) phi^2 + O(phi^3),
    c(kappa, n mod 4)   = (sqrt(2)/4) mu0(kappa, n mod 4),
    C2(kappa, n)        = (sqrt(2)/8) ( 8 n^2 - 1/12 - 2 mu0^2 + (sqrt(2)/2) mu0 mu1 ),
with mu0, mu1 evaluated at s* = sqrt(2)/8 for the residue shift -n/4. The
16-case table mu0(kappa, n mod 4) is in the verification output (Part 6); the
rows n mod 4 = 0 coincide with the band-0 table above. Note the n^2 term is
positive: higher bands cross over slightly later.

[COMPUTED] Part 5: on all 128 band-0 records the O(phi) sign of
s* - sqrt(2)/8 - c(kappa) phi predicts the verdict with 0 mismatches; the
empirical C2 brackets per kappa (from FAIL/NOFAIL residuals, valid up to
O(phi^3) and the recorded-s float noise ~3e-16/(2 phi)) all contain the
predicted C2: kappa=0: C2 in (-3.79, 5.67], pred -0.069; kappa=2: (-207.6,
2185.0], pred -0.003; kappa=4: (-227.5, 962.3], pred -0.014; kappa=6:
(-10.2, 4843.4], pred -0.020. The brackets are loose because no loaded record
falls within O(phi^2) of the transition; they are consistent, not tight.

## 7. Verification summary  [COMPUTED]

Script: scripts/diag_ratio_verify.py (float replica of the sweep's diagonal
logic + closed-form checks; exact big-integer recheck hook via
ray_sweep_gen.gpow/ipow for tight cases, none occurred: no band-0 record has
|ratio - 1| < 1e-6 at k <= 50000). Data: 604 records from six sweep outputs
(tscan-rays 174, tscan-901-1400 366, tscan-big-hits 12, sweep-16x5 20,
sweep-38x12 20, sweep-710x226 12). Results:

  P1  Wdiag model vs recorded: 604/604 (max rel dev 1.0e-11); windows:
      314 exact, 290 reflection ties, 0 real mismatch.
  P2  Theorem A window structure: 564/564 (span, abar = 2 phi mu to 9.4e-16,
      family = m*).
  P3  band-0 verdict + tp-subsumption + minTT identity + ratio identity:
      128/128 each; identities exact to float noise (see Part 3 output).
  P4  band-n winner + D_n identity: 439/439; D_n rungs 236/236;
      cos(4n phi) ratio bit-exact 236/236.
  P5  Theorem B residuals: 0 verdict mismatches; C2 brackets consistent.
  P6  mu0 16-case table (see output).
  P7  exclusions: 8 records with s < 0 (s* ~ 1, outside the theory range,
      model-only), 29 with s* in [1/4, 1) (model-only), 3 with t < 13
      (extra sign points possible; model handles them, structure checks
      excluded), 0 with band > 6.

## 8. 11x11 connection memo

For the long-lane 11x11 exhaustive search, the formulas above give an O(1)
candidate-window prediction per ray (k, t) before any big-integer work:

  - minTT = 2 N^k sin(4 s* phi) (Lemma B), ZS W = minTT, D_n W =
    minTT cos(4n phi) (Lemma C), W_best_diag = 2 N^k sin(phi)
    sin(pi/4 + 2 phi mu) with mu from the residue formula (Theorem A);
  - verdict (band 0) = FAIL-cand iff s* <= b_0 with b_0 from (B0); winner
    type (band n >= 1) from s* vs s*_n in (Bn);
  - the winning window's rungs are read off the coset lattice in O(1)
    (the min-mu span-1 window), so the exact verifier needs to evaluate
    only 3 candidate windows (ZS, D_n, min-mu diagonal) instead of the full
    sweep.

Rays with |s* - s*_n| >> phi^2 get a predicted verdict with margin; only
near-transition rays need the exact sweep. This should be recorded in the
long-lane notes as a pruning lemma; the fast lane does not run 11x11 work.

## 9. Lineage

- 0250z: D0-D4 (coset positions, span-1, W formula, first b_0 expansion with
  the now-corrected phi^2 coefficient).
- 0421z: coset law, s = 0 symmetry, 710x226 verification-ineligibility.
- 0520z: ZS lemma, minTT = 2 N^k sin(4 s* phi) (verified), winner map draft
  (S-window suspicion, superseded by Lemma D + the flip bracket at b_0),
  D_n 230/230 (now proved, Lemma C), b_est heuristic (now Theorem B).
- This note: Theorem A (exact, with residues), Lemmas B/C/D (exact),
  Theorem B/B' (O(phi^3) transition expansions), 604-record verification.
