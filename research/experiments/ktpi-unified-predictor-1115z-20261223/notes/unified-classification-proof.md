# Unified O(1) classification of general resonance rays (k, t)

1115z fast-lane session, 2026-12-23. This note unifies the vertex-side
position lattice (K3045, 0920z), the parity-free diagonal window
(Theorem A', K3046, 1015z), the six-phase minTT table (K3044, 0952z)
and the band-0 map (K3039, 0652z) into a single O(1) predictor that
returns, from the pair (k, t) alone, the exact winner window and the
FAIL-cand/NOFAIL verdict of a general resonance ray. The structural
backbone is a complete classification of the rational event points of
s* (where candidate sets or argmins can change) plus a tie
impossibility theorem showing none of them is ever hit.

Epistemic status of the ingredients (unchanged from their own notes):
the family dictionary, realization caps and product forms are PROVED
on the clean domain (K3045 Sec. 2-6); Theorem A' is PROVED for all
s* in (0,1) (K3046); the six-phase minTT table is PROVED (K3044);
odd-k NOFAIL is PROVED for s* < 1/4 (K3031 T6). New here: the event
classification (Thms 1-2, exact finite enumeration), the tie
impossibility theorem (Thm 3, proved), and the capstone corpus
verification (Thm 4, computed: 1283/1283 verdicts, 1100/1100 winners).

## 1. Setup

For integers k >= 2 and t >= 1 let phi = atan(1/t),
s = (k phi - pi)/(2 phi) = k/2 - rho with rho = pi/(2 phi),
n = floor(s), s* = s - n in [0, 1). For even k let
kappa = (k/2) mod 4, w = (kappa - n) mod 4, u = s*/4.
All candidate windows are 5-rung configurations of the dictionary of
the ray; every window has an exact width

  W = 2 N^k sin(sigma phi) cos(2 c phi)     (one-sided master formula)

with span sigma and center c in folded position units (K3045 Sec. 3).
The candidate set of the predictor is

  {ZS} u {D_n: 1 <= n <= 6, s* in (0,1/4)} u {F, E, G, J, H, H', I, Em
   per K3045 Sec. 4 existence rules} u {diag per Theorem A'},

with closed-form widths as listed in the predictor docstring
(scripts/unified_predictor.py). ZS (the vertex straddle) always exists
and attains W = minTT = 2 sin(a2(s*) phi) with the six-phase a2 table.
The verdict is FAIL-cand iff no candidate has W < minTT, i.e. iff the
argmin is ZS.

## 2. Theorem 1: vertex-side boundary completeness [PROVED]

The six phase functions a2(s) = 4s, 2-4s, 2s, 2-2s, 4s-2, 4-4s are
active on consecutive subintervals of (0,1) bounded by the phase
boundaries. Claim: the boundary set {1/4, 1/3, 1/2, 2/3, 3/4} is
complete, i.e. no further s* in (0,1) is a switching point of the
minTT envelope.

Proof: the envelope can only switch where two phase functions tie.
There are 15 pairs; each pair is a pair of linear functions, so each
ties at a single rational point. Direct enumeration (event_tables.py
P1, exact Fractions): the 5 consecutive pairs tie exactly at
{1/4, 1/3, 1/2, 2/3, 3/4}; the 10 non-consecutive pairs tie either
outside (0,1) (e.g. ph0=ph2 at s=0, ph2=ph4 at s=1) or at points
already in the boundary set (ph0=ph3 at 1/3, ph0=ph5 and ph1=ph4 at
1/2, ph2=ph5 at 2/3). Hence the union of tie points in (0,1) is
exactly {1/4, 1/3, 1/2, 2/3, 3/4}. QED.

## 3. Theorem 2: diag-side event tables [PROVED, exact]

By Theorem A' (K3046) the diagonal candidate has
W_diag = 2 N^k sin(phi) sin(pi/4 + 2 phi mu) with
mu = min_{m in 0..3} d_m(s*),
d_m(s*) = dist(A_m - (2m+1) s*/4, Z + 1/2),
A_m = frac((2m+1) w / 4), w = (kappa - n) mod 4.
Each d_m is piecewise linear in s* with rational breakpoints, so mu
is piecewise linear and its argmin can only change at rational points.
Claim: the complete event set, per w, is the following (event_tables.py
P2, exact Fraction enumeration of all breakpoints and all pairwise
solutions d_m = d_m' filtered to active argmin, plus a 60-point
sub-scan per cell confirming no unlisted switches):

  w = 0 (A_m = 0 for all m):
    2/7 dev-zero(m3), 1/3 switch(m2,m3)*, 2/5 dev-zero(m2),
    1/2 switch(m1,m2)*, 4/7 dev-max(m3), 2/3 dev-zero(m1)*,
    4/5 dev-max(m2)+switch(m1,m3), 6/7 dev-zero(m3)
  w = 1 (A_m = 1/4, 3/4, 1/4, 3/4):
    1/7 dev-zero(m3), 1/5 dev-max(m2)+switch(m1,m3), 1/3 dev-zero(m1)*,
    3/7 dev-max(m3), 1/2 switch(m1,m2)*, 3/5 dev-zero(m2),
    2/3 switch(m2,m3)*, 5/7 dev-zero(m3)
  w = 2 (A_m = 1/2 for all m):
    2/7 dev-max(m3), 2/5 dev-max(m2), 1/2 switch(m0,m3)*,
    4/7 dev-zero(m3), 2/3 dev-max(m1)+TRIPLE switch(m0,m2)(m0,m3)(m2,m3)*,
    4/5 dev-zero(m2), 6/7 dev-max(m3)
  w = 3 (A_m = 3/4, 1/4, 3/4, 1/4):
    1/7 dev-max(m3), 1/5 dev-zero(m2), 1/3 dev-max(m1)+TRIPLE
    switch(m0,m2)(m0,m3)(m2,m3)*, 3/7 dev-zero(m3),
    1/2 switch(m0,m3)*, 3/5 dev-max(m2), 5/7 dev-max(m3)

(*) marks coincidence with a vertex-side phase boundary. Structure:

- The event SET depends only on w mod 2: {2/7, 2/5, 1/2, 4/7, 2/3,
  4/5, 6/7} for w even, {1/7, 1/5, 1/3, 3/7, 1/2, 3/5, 2/3, 5/7} for
  w odd; the dev-zero/dev-max labels swap between the two classes
  (A_m shifts by 1/2, swapping Z and Z+1/2).
- All denominators are in {2, 3, 5, 7}: dev events occur where
  (2m+1) s*/4 hits the half-integer lattice, i.e. at s* = 2j/(2m+1),
  and 2m+1 <= 7 because m <= 3 (periodicity of A_m).
- dev-zero points (mu = 0, W_diag = sqrt(2) sin(phi), the maximal
  diag envelope) are where the diagonal is STRONGEST, i.e. least
  likely to win; dev-max points (mu = 1/2) give the weakest diag.
- w = 2 at s* = 2/3 and w = 3 at s* = 1/3 are genuine triple points
  (three candidates tie for the argmin simultaneously).
- Correction of the pre-publication draft: for w = 0, s* = 2/5 is a
  dev-zero point of m = 2 but NOT a mu-argmin switch (m = 2 is the
  unique argmin on both sides; the scan confirms no switch). The
  machine-checked table above is authoritative.

## 4. Theorem 3: tie impossibility [PROVED]

For every integer t >= 2 and every integer k, s* = frac(k/2 - rho),
rho = pi/(2 phi), is irrational. In particular s* never equals any
rational event point of Theorems 1-2, never hits a family existence
boundary (all rational), and never hits a dev-zero/dev-max/switch
point, so the predictor's strict inequalities are justified on every
ray.

Proof: suppose s* in Q. Since k/2 in Q, rho = k/2 - n - s* in Q,
so phi/pi = 1/(2 rho) in Q. Write phi = (p/q) pi. Then
e^{2 i phi} = (t+i)/(t-i) is a q-th root of unity (a Gaussian
rational of modulus 1, hence, being a root of unity in Q(i), one of
+-1, +-i). Solving (t+i)/(t-i) = 1 forces i = -i; = -1 forces t = 0;
= i forces t = 1; = -i forces t = -1. All contradict t >= 2. Hence
rho is irrational and so is s*. QED.

The degenerate case t = 1 (phi = pi/4, rho = 2 in Q) is the unique
ray family where s* = frac(k/2) in {0, 1/2} is rational: s* = 1/2
lands exactly on a vertex boundary. The predictor domain therefore
excludes t = 1; no published corpus record has t = 1.

## 5. Corollary: well-definedness and the residual tie

By Theorems 1-3, on every ray (k, t) with t >= 2 the candidate sets
are well defined by strict inequalities. The remaining logical
possibility is an exact analytic coincidence W_cand = minTT between
two coexisting candidates (e.g. a diag-vs-family crossover at finite
phi; the first-order crossovers c_1..c_7 are irrational constants,
and their O(phi) shifts are not covered by Theorem 3). The predictor
does not silently resolve such cases: it returns the sentinel verdict
TIE-AMBIGUOUS when the argmin is not ZS and |W_best - minTT| < 1e-40.
No corpus record triggers it (the 78 FAIL-cand records all have
W_best = minTT with argmin ZS, and every NOFAIL record has a
candidate beating minTT by a clear margin).

## 6. The predictor and the capstone verification [COMPUTED]

scripts/unified_predictor.py implements the map (k, t) -> (s*, n, w,
phase, mu, per-candidate W, winner, verdict) in O(1) using 60-digit
decimal arithmetic (Machin pi, Taylor atan/sin/cos, absolute
tolerance 1e-70 breaks). Odd k: verdict = NOFAIL (K3031 T6; the odd
corpus is entirely s* in (0.12, 0.24) subset (0, 1/4)) with the odd
minTT model 2 sin(max(4s*, 1-2s*) phi) as a numerical cross-check.

Verification (outputs/unified-predictor-verification.txt) against the
full published slim corpus, 1283 records from the 0421z, 0520z, 0920z
and 0952z kits (not re-published):

- verdict: 1283/1283 exact (1100 even incl. 78 FAIL-cand, 183 odd);
- winner: 1100/1100 even records, the predicted family matched
  against the recorded shadow rung set (the corpus shadow windows are
  true-center sweep bests, so this is an independent check of the
  candidate-set completeness, not only of the argmin);
- minTT relative deviation <= 2.1e-13, W_diag <= 1.6e-15,
  W_best <= 2.1e-13 over all records;
- coverage: k in [16, 203906], t in [5, 64902] (441 distinct t),
  bands n in {0..5} plus band -1 and sweep records, s* across (0,1).
  All 40 records with t < 18 (t in {5, 10, 12, 15}, outside the
  K3045 clean-domain threshold for their band) also match: the
  predictor is empirically exact beyond the proved clean domain,
  which suggests (but does not prove) that the dictionary bounds are
  conservative.

Theorem 4 (capstone, epistemic status: PROVED-on-clean-domain +
COMPUTED-on-corpus): on the clean domain the candidate set of Sec. 1
is complete (K3045 lattice + caps, K3039 band-0, K3046 Theorem A'),
the winner is the argmin of exact closed forms, and the verdict is
FAIL-cand iff the argmin is ZS; the corpus check above found zero
counterexamples in 1283 records including out-of-domain rays.

## 7. Connection memo for the 11x11 lane (not consumed there)

The O(1) predictor removes the need for any per-ray window search in
downstream consumers: an 11x11 board evaluator that would previously
scan candidate windows per resonance ray can now call predict(k, t)
directly. The 11x11 empty-board status remains UNKNOWN and no
verdicts are consumed by this session; the adoption-pending scratch
of the long lane is unchanged. If the long lane adopts the predictor,
the TIE-AMBIGUOUS sentinel and the t = 1 exclusion are the only
contract points to honor.

## 8. Limitations

- The candidate-set completeness proof covers the clean domain
  (t >= 18 at n = 0, t >= 25 at n = 2, t >= 45 at n = 6, monotone in
  n). Corpus agreement beyond it (t in {5,10,12,15}) is evidence,
  not proof.
- Theorem 3 covers rational event points only; an exact finite-phi
  crossover tie is flagged, not excluded (Sec. 5).
- Odd-k verdicts are NOFAIL by K3031 T6 for s* < 1/4; odd k with
  s* >= 1/4 is outside both the theorem and the corpus and remains
  open (the odd minTT cross-check model is verified numerically).
- The winner map at finite phi shifts the first-order crossovers
  c_1..c_7 by O(phi); the predictor is exact per ray, but the
  analytic crossover-shift law of K3046 (1st-5th order) remains the
  reference for interval-level statements.
