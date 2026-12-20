# fjladder — F_j ladder ep+ 生涯構造: debut 閉形式・エピソード梯子・永久 linger

Session: 2125z 2026-12-20 (fast lane s11). Follows K2743 (famdrift) conventions
exactly: F_j = { +g_{2r} + f_{2k-4-2j} }, r = 1..k, 2r != fi; ep+ window
theta in (pi/(4k-4), pi/(4k-5)); box = f(2k th) + g(2k th) = 2 sin(2k th).

## Results

### (A) Debut closed form [COMPUTED, necessary side PROVED]

The conditional-member root wave forms at the resonance band 2r*theta ~ pi/4
(g ~ sqrt2, f(beta0) = 2 - sqrt2, beta0 = pi/4 + arcsin(sqrt2-1) = 1.2124767).
Debut = the wave's lower edge crossing the window's upper edge theta_hi:

    k_debut(j) = min{ k : W_j(k) >= 0 },
    W_j(k) = sqrt2 + f((2k-4-2j) * pi/(4k-5)) - 2*cos(5*pi/(2*(4k-5))).

Necessity is proved (W is strictly increasing in theta on the window:
W' = fi*g(fi th) - 4k*cos(2k th) > 0 since fi*th in (0, pi/2) and
2k*th in (pi/2, pi/2 + eps); W(thHi) < 0 excludes roots). Sufficiency
(lattice always supplies a root once the envelope reaches) matches all 15
observed debuts j = 0..14: 3, 8, 13, 18, 22, 27, 31, 35, 40, 44, 49, 53, 57,
62, 66 (j = 0..5 from the K2743 atlas, j = 6..14 new this session).
Asymptotic: k0(j) = [pi*(4j+3)/(pi - 2*beta0) + 5]/4 = 4.3838j + 4.5379
(slope pi/(pi-2*beta0) = 4.38379 explains the "~4-5k spacing" of the ladder).

### (B) Lifetime = episode ladder [COMPUTED, k <= 300, j = 0..12]

Full scan (edge-sign check, validated against 400-point fine grids and
against the K2743 atlas k <= 30 — all rows reproduced). F_j's ep+ conditional
set decomposes into episodes, each carried by ONE fixed member r = j+s:

- debut cluster: resonance members r ~ k/2 transit together;
- then transits of r = j+s with s descending by 1 per episode
  (the window climbs the wave's left arm);
- finally the s = 1 linger of the boundary member r = j+1 (see (C)).

Observed "deaths" (F_7 last seen at 113, ..., F_12 at 286 within k <= 300)
are gaps before the s = 1 resurrection, not terminations.

### (C) Eternal s = 1 linger [theta_lo side PROVED; onset COMPUTED j<=12]

Exact identity at the window's lower edge (w = pi/(2k-2)):

    h_{j+1}(theta_lo) = 2*cos((j+1)w) - 2*cos(w)

(from 2(j+1)*theta_lo = (j+1)w, fi*theta_lo = pi/2 - (j+1)w,
g(x) + f(pi/2 - x) = 2*cos(x), box(theta_lo) = 2*cos(w)).
This is < 0 for ALL k >= (j+3)/2 (cos strictly decreasing on (0, pi),
(j+1)w > w) — the cross of member r = j+1 stays strictly above theta_lo
forever. Machine check of the identity: max err 2.22e-16.

At the upper edge h_{j+1}(theta_hi) has a single upward crossing
k_on(j,1) (computed exactly, scan to 4000), and

    h_{j+1}(theta_hi) = pi/(2t) - pi^2*(32j^2+56j-25)/(8t^2) + O(j^3/t^3),
    t = 4k-5  =>  k_on(j,1) ~ pi*(32j^2+56j-25)/16 + 5/4 = 2*pi*j^2 + 3.5*pi*j - 3.66.

Exact onsets j=1..12: 14, 44, 87, 142, 209, 289, 382, 487, 605, 735, 878, 1034
(asymptotic within +1 for all 12; j <= 6 confirmed by the k <= 300 scan;
j = 7..12 are predictions beyond the scan). Verified conditional at
k = 10^4, 10^5, 10^6 for j = 1, 6, 12 (h(thLo) < 0, h(thHi) > 0).

**Consequence: member r = j+1 is ep+-conditional for ALL k >= k_on(j,1);
F_j NEVER dies.** The cross approaches theta_lo from INSIDE (pin-to-edge from
inside, same mechanism family as K2746's famD/famC permanence). This refines
K2728's boundary-member reading: the r-side boundary member (r = j+1) is
conditional for every finite k past its onset; the m-side boundary member
(r = k-j-2) has its cross OUTSIDE (above theta_hi) — the boundary approach is
one-sided. "No conditionals at large k" holds only in the strict k -> inf
limit convention, not for finite k.

## Files

- fjladder.js — all of the above (debut criterion, lifetime scan, carriers,
  identity, eternal samples, onsets). ~2-3 min, deterministic.
- outputs/fjladder-results.txt — full output of the final run.

## Epistemic status

- Debut criterion necessity: PROVED (monotonicity of W). Sufficiency: observed
  15/15 (float; lattice deficit O(1/k^2) could in principle flip borderline
  cases — none seen for j <= 14).
- Episode tables: COMPUTED (float, edge-sign validated against fine grids and
  against K2743's independent 4000-grid + bisection atlas at k <= 30).
- theta_lo side of the eternal linger: PROVED (exact identity + cos
  monotonicity). theta_hi side: single crossing COMPUTED (float scan to 4000)
  + two-term asymptotic; eternal positivity for all k >= k_on(j,1) is
  COMPUTED/ASYMPTOTIC for j <= 12, conjectural for j >= 13 with the explicit
  onset formula as prediction.
- No BigInt interval certification in this kit (unlike K2746's permd.js);
  upgrade path: certify the identity sign 2cos((j+1)w) - 2cos(w) < 0 and the
  onset crossing with interval arithmetic. All margins at the crossings are
  >= 1e-6 (float-safe).
