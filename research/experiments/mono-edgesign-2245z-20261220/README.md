# mono-edgesign — F_j ladder 窓の θ 単調性 (MONO) と edge-sign 判定の全称化

Session: 2245z 2026-12-20 (fast lane s11). Follows K2748/K2749 (fjladder
2125z kit) conventions exactly: F_j = { +g_{2r} + f_{2k-4-2j} }, r = 1..k-1,
2r != fi; g(x) = cos x + sin x, f(x) = sin x - cos x (f' = g, g' = -f);
fi = 2k-4-2j; member = g(2r*th) + f(fi*th); ep- window
th in (pi/(4k-3), pi/(4k-4)), box = g(2*th) + g(2k*th); ep+ window
th in (pi/(4k-4), pi/(4k-5)), box = f(2k*th) + g(2k*th); h = member - box;
"conditional" iff h has a root inside the OPEN window.

## Results

### (A) Lemma M- [PROVED, universal]

h_r is strictly increasing in theta on the ep- window for ALL j >= 0,
k >= j+3, 1 <= r <= k-1 (2r != fi):

    h'(th) = -2r*f(2r*th) + fi*g(fi*th) + 2*f(2*th) + 2k*f(2k*th)
           >= -2r + fi - 2 + 2k = 2k - 2r - 2j - 6 >= 2k - 2j - 4 >= 2 > 0.

Component bounds (all elementary, see PROOF.md):
- 2k*th in (pi/2, pi/2 + w], w = pi/(2k-2) <= pi/6 (k >= 4), so
  f(2k*th) = g(x') >= 1 with x' = 2k*th - pi/2 in (0, pi/6];
- fi*th in (0, pi/2) so g(fi*th) >= 1;
- 2*th in (0, pi/2) so f(2*th) >= -1;
- 2r*th in (0, pi/2) so f(2r*th) <= 1.
Numeric: min h' over the census grid = 5.5971 (bound slack >= 3.5971),
component violations 0. Machine: mono.js mode [1]/[2].

### (B) Lemma M+ [PROVED, covered class]

h^+_r is strictly increasing on the ep+ window in two covering cases:

- caseA (r <= k-j-3, includes the right arm r = k-(j+3)):
  2r*th < pi/2 gives f(2r*th) < 1, and
  2k*(f(2k*th) - g(2k*th)) = 4k*sin(x') > 4k/(k-1) (Jordan, x' > w), so
  h^+' > fi - 2r + 4k/(k-1) >= 2 + 4k/(k-1) > 0.
- caseB (2r*th_hi <= pi/4): f(2r*th) < 0 so the -2r term is positive, and
  h^+' > fi + 4k/(k-1) > 0.
Numeric: min caseA = 13.2140, min caseB = 10.8215 (mono.js mode [3]).
The remaining band (r = k-c, 1 <= c <= j+2, outside caseB) is NOT
monotone (min h^+' = -19.07 at j=12, k=15, r=14) — no claim is made there;
an extended census (j=0..8, k <= 600) finds NO conditional instance in the
band except the degenerate (j=0, r=2, k=3) (mono.js mode [9]).

### (C) Corollary E- [PROVED, universal] — edge-sign criterion

For every j >= 0, k >= j+3, 1 <= r <= k-1 (2r != fi): h has a root in the
OPEN ep- window iff h(th_lo) < 0 < h(th_hi). (Strictly increasing +
continuous.) The 82 mismatches vs the 48-point root scan in the census
(j=0..6, k <= 120, all r, both windows) are ALL at j=0, r=1 — the s=1
member whose SHARED-BOUNDARY value is identically 0 (K2749 addendum 6
degenerate case): the grid touches the boundary zero, which is not an
interior root. j >= 1 mismatches: 0. This promotes K2749's 70716/70716
edge-sign observation to a universal theorem on the ep- side, and to a
proved covered class (caseA + caseB) on the ep+ side.

### (D) Corollary O [PROVED, s=2 linger] — ordering k*_off < k*_death

With h_lo(k) = h_{j+2}(th_lo), h_hi(k) = h_{j+2}(th_hi) as one-variable
functions of k: M- gives h_lo(k) < h_hi(k) pointwise (th_lo < th_hi,
h increasing in th); addendum-6 single-crossing (PROVED) gives each curve
exactly one upward zero crossing; pointwise order forces the lower curve
to cross later: k*_off < k*_death. If k*_death <= k*_off, pick k between
(continuity handles equality): then h_lo(k) > 0 > h_hi(k), contradicting
h_lo < h_hi. Bisection confirmation 30/30 (j = 1..30), and the measured
integer lifetimes equal floor(k*) exactly: k_off 12/12, k_death 12/12
(mono.js mode [5]).

### (E) Lemma MIRROR [PROVED] — shared-boundary reflection

At the shared boundary th = pi/(4k-4), for all c:

    h_shared(k-c) = h_shared(c-1),

because 2(k-c)*th = pi/2 - (c-1)*w exchanges cos/sin:
g(2(k-c)*th) = g((c-1)*w) = g(2(c-1)*th), while the f(fi*th) part and the
box are identical. Machine: max diff 8.88e-16 (mono.js mode [10]).
Generalizes K2749 addendum 8 (c = j+3: h_shared(k-j-3) = h_shared(j+2)).

### (F) k_ra_end closed form [ASYMPTOTIC + machine-verified Taylor]

Right arm r = k-(j+3) at th_lo (u = pi/(4k-3)):

    h_ra(u) = 1.5u - (4j^2+14j+81/8)u^2 - (4j^2+14j+189/16)u^3 + O(u^4)
    =>  k_ra_end(j) ~ pi*(4j^2+14j+81/8)/6 + 3/4.

The endpoint-sign determination (proved exact by E-) reproduces all 12
measured values (16, 29, 47, 69, 95, 126, 160, 199, 242, 289, 340, 396)
and predicts+verifies j = 13..20: 455, 519, 587, 660, 736, 817, 902, 991.
The "0.68 constant" of K2749 addendum 8 is the pre-asymptotic value of
k_ra_end/k_death -> 2/3 (asymptotic ratio at j=12 is 0.6798 = the
observed 0.680). (mono.js modes [6]/[7].)

### (G) k_death third order [COMPUTED] — residual anatomy

h_{j+2}(th_lo) = u - A u^2 - D u^3 + O(u^4), A = 4j^2+13j+8,
D = 3j^2+39j/4+175/24. The u^3 term shifts k* by pi*D/(4A^2) <= 0.026
(max at j=1, decreasing as O(1/j^2)) — so the +-0.5 residuals of the
k_death asymptotic are NOT the u^3 term; they are u^4-and-higher terms
plus the floor effect (measured integer = floor(k*)). This corrects the
previous session's "third-order term" hypothesis. (mono.js mode [8].)

## Files

- mono.js — all modes [0]..[10] above; deterministic (no randomness, no
  Date); under Node writes outputs/mono-results.txt (fs write guarded by
  `typeof require === 'function'`).
- outputs/mono-results.txt — output of the final run (byte-identical
  across two consecutive runs; only Node's own stderr PID warning differs).
- PROOF.md — hand proofs of M-, M+ caseA/caseB, E-, O, MIRROR, and the
  Taylor derivations for (F)/(G), with the epistemic status of each step.

## Epistemic status

- M-, M+ caseA/caseB, E-, O, MIRROR: PROVED (universal over the stated
  quantifications; elementary bounds only, machine-checked numerically).
- Band (ep+, r = k-c, c <= j+2 outside caseB): no monotonicity claim;
  census evidence only (0 non-degenerate conditionals, j=0..8, k<=600).
- k_ra_end / k_death formulas: ASYMPTOTIC (Taylor through u^3, machine
  coefficient check); determinations are exact per E- but the cap
  (asym + 30) is heuristic with observed margin >= 29.
- 11x11 empty board UNKNOWN unchanged; verdicts not consumed;
  check.py/build.py not run (no repo checkout — customary disclosure).
