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


## Addendum (same session, 2130z): resurrection verified + general-s formulas

1. **j=7..12 resurrection predictions VERIFIED by direct full-member scan**:
   at k = 382, 487, 605, 735, 878, 1034 exactly, the carrier r = j+1 appears
   (and only it), k = k_on-1 is empty, the whole gap 301..k_on-1 contains NO
   conditional member for any of the six families, and the carrier persists
   after (checked k_on+1, +10, +50). The onsets are now VERIFIED facts, not
   predictions.
2. **General-r theta_lo identity** (machine check 4.44e-16):
   h_r(theta_lo) = cos(rw) + sin(rw) + cos((j+1)w) - sin((j+1)w) - 2*cos(w),
   w = pi/(2k-2). The K2748 identity is the r = j+1 collapse
   (cos+sin and cos-sin merge to 2cos).
3. **General-s transit onset** (same criterion shape as s=1):
   k_on(j,s) = 1 + max{k: h_{j+s}(theta_hi) <= 0}, two-term asymptotic
   k_on(j,s) ~ [pi*((4j+4s)^2 + (4j+3)^2 - 50)/(4*(4s-3)) + 5]/4.
   Against observed onsets: s=2 (j=3..12) offset +0.9..+1.8, s=3 (j=4..12)
   offset +1.5..+2.4 — systematic (higher-order terms), shape correct.
   The exact criterion remains a single point evaluation per (k,j,s).

Files: fjresurrect.js, outputs/fjresurrect-results.txt.


## Addendum 2 (same session): onset verification extended to j=13..20 (20/20)

For j >= 13 the s >= 2 ladder episodes extend well past k = 300 (their onsets
follow the general-s formula), so the meaningful verification of the eternal
linger is: the LAST pre-onset episode (carrier r = j+2, i.e. s=2, plus a
right-arm member near r = k-j-3) ends at some k_last < k_on(j,1), the gap
(k_last, k_on) is completely empty, and at k = k_on exactly the carrier
r = j+1 appears (and only it).

Direct full-member scan results (fjextend.js):

- k_on(j,1) for j = 13..20: **1202, 1382, 1576, 1781, 2000, 2231, 2474, 2730**
  (asymptotic pi*(32j^2+56j-25)/16 + 5/4 within +0.2..+1.0 — the offset
  shrinks as j grows).
- Last pre-onset episode ends at k = 330, 377, 428, 481, 538, 597, 660, 726;
  gaps (331..1201 etc., up to ~2000 values of k) are CLEAN for all 8
  families; at k_on the carrier is exactly [j+1] and only it. 8/8 OK.
- With j=1..12 verified earlier, the eternal-linger onset is now a VERIFIED
  fact for **j = 1..20 (20/20)**. j >= 21 remains prediction-only (the
  asymptotic formula) until the universal single-crossing proof.
- Bonus observation: at the end of the s=2 episode, TWO members are
  simultaneously conditional — the left-arm member r = j+2 and a right-arm
  member near r = k-j-3 (the m-side boundary of the wave). The window climbs
  the left arm while the right arm simultaneously exits.

Files: fjextend.js, outputs/fjextend-results.txt.


## PROOF (addendum 3, same session): theta_hi single crossing is UNIVERSAL

This closes K2748's open problem 1. The theta_hi half of "F_j never dies"
is now PROVED for ALL j >= 1 (previously COMPUTED for j <= 20).

**Theorem.** For every j >= 1 and every valid k (k >= j+3, k != 2j+3 where
the member coincides with the f-index), the boundary member r = j+1 of F_j
is ep+-conditional iff k >= k_on(j,1). F_j never dies.

**Lemma 1 (exact product identity).** With a = pi/(4k-5),

    h_{j+1}(theta_hi) = 2*[C(a)*cos((8j+7)a/4) - cos(5a/2)],
    C(a) = cos(a/4) + sin(a/4).

Proof: at theta_hi = a, fi*a = pi/2 - (4j+3)a/2 and box = 2sin(pi/2+5a/2)
= 2cos(5a/2), so h = [cos+sin]((2j+2)a) + [cos-sin]((4j+3)a/2) - 2cos(5a/2);
writing cos X + sin X = sqrt2 cos(X - pi/4), cos Y - sin Y = sqrt2 cos(Y+pi/4)
and collapsing the cosine sum gives 2cos((8j+7)a/4)cos(a/4-pi/4) with
cos(a/4-pi/4) = C(a)/sqrt2. Machine check 1.1e-15 (j=1..25, k<=600).

**Lemma 2 (no oscillation on the valid domain).** k >= j+3 means
a <= A_j := pi/(4j+7), so phi(a) = (8j+7)a/4 <= pi/2*(8j+7)/(8j+14) < pi/2:
cos phi > 0, strictly decreasing. Also 5a/2 <= 5pi/22 < pi/2 (cos > 0) and
a/4 <= pi/44 < pi/4 (C > 0, increasing, C <= 57/56).

**Lemma 3 (strict concavity of log R, uniform in j).** With
R(a) = C(a)cos(phi(a))/cos(5a/2), sign h = sign log R (cos(5a/2) > 0), and

    (log R)'' = -1/(8C^2) - (8j+7)^2/16*sec^2(phi) + (25/4)*sec^2(5a/2)
              <= -(8j+7)^2/16 + (25/4)*(98/73)^2
              =  -225/16 + 11.2638 = -2.7987 < 0   for all j >= 1,

using sec^2(phi) >= 1, 5a/2 <= 5pi/22, cos(5pi/22) >= 1-(5/7)^2/2 = 73/98
(pi < 22/7, cos x >= 1 - x^2/2). So log R is strictly concave on (0, A_j],
uniformly in j. (Machine: max of (log R)'' over j=1..30 full-domain grids
is -7.9375, attained at a -> 0, j = 1; finite-difference cross-check OK.)

**Lemma 4 (endpoint negative).** At a = A_j (k = j+3):
cos(phi(A_j)) = sin(7pi/(16j+28)) <= 7pi/44 <= 1/2 and C(A_j) <= 57/56 give
C*cos(phi) <= 57/112, while cos(5A_j/2) >= 73/98, so
h/2 <= 57/112 - 73/98 = -185/784 < 0. (Machine: max over j=1..200 is
-0.2435.) All bounds are exact rationals from pi < 22/7, sin x <= x,
cos x >= 1 - x^2/2.

**Proof of the Theorem.** log R(0+) = 0, (log R)'(0) = 1/4 > 0, so
log R > 0 near a = 0 (conditional at large k). By Lemma 3, (log R)'
strictly decreases, so log R is unimodal; by Lemma 4 it ends negative.
A unimodal function starting at 0 with positive slope and ending negative
crosses zero exactly once, at a*_j in (0, A_j). Since a(k) = pi/(4k-5)
strictly decreases in k, h_{j+1}(theta_hi) > 0 exactly for
k >= k_on(j,1) := floor((pi/a*_j + 5)/4) + 1. With the theta_lo half
(h(theta_lo) = 2cos((j+1)w) - 2cos(w) < 0, PROVED in K2748), the
edge-sign change holds exactly for k >= k_on(j,1). QED.

**Corollary (universal onset bracket, explicit constants).** Taylor with
the uniform second-derivative bounds, G_j = (8j+7)^2/16 - (25/4)(98/73)^2,
Gbar_j = 1/8 + (8j+7)^2/16*sec^2((8j+7)/(8G_j)) + (25/4)*sec^2(5/(4G_j)):

    (2*pi*G_j + 5)/4  <=  k_on(j,1)  <=  (2*pi*Gbar_j + 5)/4 + 1.

The width is O(1) in j (about 30 for every j): k_on(j,1) = pi(8j+7)^2/32
+ O(1) = 2*pi*j^2 + 3.5*pi*j + O(1) with explicit constants. All 30 scanned
onsets lie inside.

**Independent verification on fresh instances (j = 21..30).** Direct scan:
k_on = 2999, 3280, 3574, 3880, 4199, 4530, 4874, 5231, 5600, 5982. For
each, h <= 0 for ALL valid k < k_on and h > 0 for all k_on <= k <= 20000
(full single crossing, 10/10). Full-member scans at j=21..24 confirm the
carrier at onset is exactly [j+1]. This extends the verified range from
j <= 20 to j <= 30 (30/30 total) — and the theorem removes the need for
further case checks.

**General-s identities (bonus, PROVED, machine 1.3e-15).** For member
r = j+s both window ends are explicit:

    h_{j+s}(theta_hi) = 2*sqrt2*cos((8j+4s+3)a/4)*cos((4s-3)a/4 - pi/4) - 2cos(5a/2)
    h_{j+s}(theta_lo) = cos((j+s)w)+sin((j+s)w)+cos((j+1)w)-sin((j+1)w)-2cos(w)

This explains the episodic-vs-eternal dichotomy: for s = 1 the slow
factor cos(a/4 - pi/4) stays positive on the whole domain (eternal linger),
while for s >= 2 the theta_lo end has leading term (s-1)w > 0 at small w
(large k), so both window ends turn positive and the episode ends — the
transit. Every ladder member's conditional window is now determined by the
sign pattern of two explicit one-variable functions.

Files: fjproof.js, outputs/fjproof-results.txt.


## Addendum 4 (same session): general-s EPISODE INTERVALS (open problem 2, asymptotic level)

The addendum-3 identities make both window ends of every member explicit,
which closes the episode-interval structure at second-order asymptotic
level. Member r = j+s is ep+-conditional iff h_lo < 0 < h_hi, so its
episode is [k_on(j,s), k_off(j,s)] with:

- k_on(j,s) (theta_hi crossing h_hi = 0):
      k_on(j,s) ~ pi*[(8j+4s+3)^2 + (4s-3)^2 - 100] / (32*(4s-3)) + 5/4
  At s = 1 this is ALGEBRAICALLY IDENTICAL to the K2748 onset asymptotic
  pi*(32j^2+56j-25)/16 + 5/4 (diff 0.00e+0) — the two formulas unify.

- k_off(j,s) (theta_lo crossing h_lo = 0, NEW):
      k_off(j,s) ~ pi*[(j+s)^2 + (j+1)^2 - 2] / (4*(s-1)) + 1
  Diverges at s = 1 (eternal linger): the episodic-vs-eternal dichotomy
  is now a one-formula statement.

Accuracy (96 scanned episodes, j = 1..12, s = 2..10, k <= 4000):

- k_off offsets -0.3..+4.7; for s = 2 within +-0.6 over ALL j = 1..20.
- k_on offsets +0.9..+5.8; the previously recorded systematic offsets
  (s=2: +0.9..+1.8, s=3: +1.5..+2.4) are reproduced and grow with s
  (third-order terms).
- Retrodiction: k_off(j,2) predicts the addendum-2 last-episode ends
  k_last = 330, 377, 428, 481, 538, 597, 660, 726 (j = 13..20) to
  within +-0.6 (8/8).

Ladder ordering: both k_on(j,s) and k_off(j,s) decrease in s, so episodes
are ordered s-descending in k, and consecutive episodes are separated by
gaps (k_off(j,s+1) < k_on(j,s) in the asymptotic regime) — the observed
ladder + gap structure is now predicted by two closed forms. The small-k
debut-cluster region (e.g. j = 5: s = 5..8 simultaneously conditional at
k = 27..29) lies outside the asymptotic regime; there the wave-resonance
mechanism governs, not the individual-member picture.

Files: fpepisode.js, outputs/fpepisode-results.txt.


## Addendum 5 (same session): F_j ep- LIFETIME STRUCTURE, DEATH, AND THE TRANSIT (open problem 3)

The ep- window (famdrift convention) is theta in (pi/(4k-3), pi/(4k-4)) with
box = g(2*theta) + g(2k*theta); it sits immediately BELOW the ep+ window, and
the two share the boundary pi/(4k-4) (= ep+ theta_lo = ep- theta_hi).

**Structure (scan j = 0..20, k <= 300).** F_j ep- has the same episode-ladder
shape as ep+ (debut cluster -> s-ladder -> linger), but the linger member is
r = j+2 (one step up from ep+'s r = j+1), and the linger is FINITE: it dies.

**Identities (PROVED, elementary trig, machine-checked).** With
u = pi/(4k-3):

    h_r(theta_lo) = cos(2ru)+sin(2ru) + cos((4j+5)u/2)-sin((4j+5)u/2)
                    - cos(2u)-sin(2u) + sin(3u/2)-cos(3u/2)     (1.44e-15)

and at the shared boundary the ep- theta_hi value EQUALS the ep+ theta_lo
value (same evaluation point pi/(4k-4), 4.44e-16) — the two windows are two
sides of one point.

**Death closed form (ASYMPTOTIC, verified 12/12).** For r = j+2 the
theta_lo end expands as h ~ u - (4j^2+13j+8)u^2, so the linger dies at

    k_death(j) ~ pi*(4j^2+13j+8)/4 + 3/4

Observed deaths (last k with r = j+2 ep- conditional, scan to k = 700):
j = 1..12 -> 20, 40, 66, 98, 137, 181, 232, 290, 353, 423, 500, 582, all
within +-0.5 of the formula (j = 9..12 were predicted first, then hit by
the scan). After death the whole family is ep-EMPTY (whole-family scans:
j = 3, k = 67..300 and j = 5, k = 138..300: 0 conditional hits) — F_j ep-
DIES, in contrast to the PROVED eternal ep+ linger of r = j+1 (K2748).

**The transit mechanism (12/12 CONTIGUOUS).** The ep+ s=2 episode end plus
one equals the ep- linger start (j = 1..12: 10->11, 19->20, 32->33, 47->48,
66->67, 88->89, 113->114, 142->143, 173->174, 208->209, 245->246, 286->287).
The root crosses the SHARED boundary pi/(4k-4) out of the ep+ window into
the ep- window: the addendum-4 k_off(j,2) formula and the k_death formula
are the two window-end crossings of the same member's root.

**Epistemic status.** Identities PROVED (machine-checked); deaths, transit
contiguity, and post-death emptiness are finite-scan verified (12/12 +
whole-family spot checks), NOT universally proved; k_death is a 2nd-order
asymptotic; the frequent right-arm members (r ~ k - c, c slowly growing)
that appear alongside the linger in ep- episodes are observed but
uncharacterized; j = 0 is anomalous (scattered r = 1 hits, different
structure, open).

Files: fjepminus.js, fjepminus2.js, outputs/fjepminus-results.txt,
outputs/fjepminus2-results.txt.


## Addendum 6 (same session): general-s ep- episodes, PROVED single-crossing lemmas, and the j=0 anomaly explained

**General-r product forms (PROVED, elementary trig, machine 1.6e-15 /
1.6e-15 / 8.9e-16).** Both ep- window ends collapse to products:

    h_r(theta_lo)/sqrt2 = cos((4r+4j+5)u/4)*cos((4r-4j-5)u/4 - pi/4)
                          - cos(7u/4)*cos(u/4 - pi/4)        (u = pi/(4k-3))
    h_r(theta_hi) = 2*sqrt2*cos((r+j+1)w/2)*cos((r-j-1)w/2 - pi/4) - 2cos(w)
                                                            (w = pi/(2k-2))

The theta_hi form is the same function as the ep+ theta_lo end (shared
boundary); for r = j+s it is 2*sqrt2*cos((2j+s+1)w/2)*cos((s-1)w/2-pi/4)
- 2cos(w), which at s = 1 collapses to the K2748 permanence identity
2cos((j+1)w) - 2cos(w).

**Single-crossing lemmas (PROVED for all j >= 1, s = 2 member r = j+2).**
Write each end value as 2*sqrt2*(P - Q) with P, Q > 0 on the valid domain;
the sign is the sign of R = P/Q - 1.

- theta_lo end: R1 = cos(Au)cos(Cu-pi/4)/[cos(Bu)cos(Du-pi/4)],
  A = (8j+13)/4, B = 7/4, C = 3/4, D = 1/4. (log R1)'' =
  -A^2 sec^2(Au) + B^2 sec^2(Bu) - C^2 sec^2(Cu-pi/4) + D^2 sec^2(Du-pi/4)
  <= [-(8j+13)^2 + 49(1352/1231)^2]/16 - 7/16 < 0 (j-uniform, rational
  bounds with pi < 22/7, sin x <= x, cos x >= 1-x^2/2). R1(0) = 1,
  (log R1)'(0) = C - D = 1/2 > 0, and the domain endpoint k = j+3 has
  P <= sin(5pi/52) = 0.2975 < 0.6438 = (1231/1352)(sqrt2/2) <= Q
  (at k = j+3 the fast factor is cos(pi/2 - 5pi/(16j+36)) = sin(...)).
  Hence h_lo has EXACTLY ONE zero: h_lo < 0 iff k < k_death(j).

- theta_hi (shared-boundary) end: R2 =
  sqrt2*cos((2j+3)w/2)*cos(w/2-pi/4)/cos(w). (log R2)'' <=
  -(2j+3)^2/4 - 1/4 + sec^2(pi/6) <= -8/3 < 0 (w <= pi/(2j+4) <= pi/6).
  R2(0) = 1, (log R2)'(0) = 1/2 > 0, endpoint k = j+3:
  h_hi = 1 + sin(w) - 3cos(w) <= -2 + pi/6 + 1.5(pi/6)^2 = -1.065 < 0.
  Hence h_hi has EXACTLY ONE zero: h_hi > 0 iff k > k_off(j,2).

Consequences (edge-sign level, universal): the ep- linger of r = j+2 is
exactly {k : k_off(j,2) < k <= k_death(j)} — both interval ends are unique
crossings of explicit one-variable functions. Together with K2748's PROVED
theta_hi (onset) side, the s=2 member's whole lifetime
[k_on, k_off] + [k_off+1, k_death] is universal at the edge-sign level;
the observed transit contiguity (now verified j = 1..20, 20/20) is its
empirical manifestation.

**The dichotomy in one lemma.** For general s, (log R2_s)'(0) = (s-1)/2:
s = 1 gives slope 0, and strict concavity forces R2 < 1 on the whole
domain — the K2748 permanence (h^{ep+}_lo(j+1) < 0 always) is RE-DERIVED
as the slope-0 case of the same lemma. s >= 2 gives slope > 0: at most
one crossing back below 1 (concavity bound
-(2j+s+1)^2/4 - (s-1)^2/4 + 4/3 < 0 holds in the clean regime
k > j + s/2 + 3/2 where the fast factor stays positive; finite-checked
j <= 30, s <= 6). Eternal-vs-episodic is now literally the sign of the
slope at 0.

**General-s ep- episode closed form (ASYMPTOTIC, 58/60).** Member r = j+s
(s >= 2) has ep- episode [k_off(j,s)+1, k_death(j,s)] with k_off from
K2748 addendum-4 and the NEW death formula

    k_death(j,s) ~ pi*[16(j+s)^2 + (4j+5)^2 - 25] / (32*(2s-3)) + 3/4

which at s = 2 is algebraically identical to pi(4j^2+13j+8)/4+3/4.
Verified: 58/60 (j=1..12, s=2..6) episodes land within +-3 of k_death AND
are contiguous with their ep+ episode (ep- start = ep+ end + 1); the 2
misses are tiny small-k episodes (j <= 2, s >= 5) outside the asymptotic
regime. Deaths j = 13..20 were PREDICTED then hit by scan 8/8 (670.7,
765.7, 867.0, 974.6, 1088.5, 1208.7, 1335.1, 1467.9 vs observed 671, 766,
867, 975, 1089, 1209, 1335, 1468 — all +-0.5, linger intervals fully
contiguous, starts = addendum-2 k_last + 1).

**j = 0 anomaly EXPLAINED.** The scattered r = 1 hits are the s = 1
member: its shared-boundary value is 2cos(w) - 2cos(w) = 0 IDENTICALLY
(machine max 8.9e-16 over k = 4..2000). With one window end pinned at
exactly 0, conditionality flickers with the interior sign of h — a
degenerate boundary case, not a new structure.

**Epistemic status.** Product forms and both s = 2 single-crossing lemmas
PROVED (elementary inequalities only); general-s concavity proved in the
clean regime with finite endpoint checks; deaths/transit verified
j = 1..20 (s=2) and 58/60 (s = 2..6); post-death whole-family emptiness
finite-verified (j = 3, 5); interior-root absence after death is verified,
not proved. k_death/k_off formulas are 2nd-order asymptotics.

Files: fjepminus3.js, outputs/fjepminus3-results.txt.


## Addendum 7 (same session): the THREE-RATIO theory — the whole ladder from one concavity lemma

Every window end of every member r = j+s is 2*sqrt2*(P - Q) with an
explicit product form, and its sign is governed by a ratio R with
log R strictly concave and R(0) = 1. The slope at the origin alone
determines the member's fate:

    end                    ratio R                                        (log R)'(0)
    ep+ theta_hi           sqrt2*cos((8j+4s+3)a/4)cos((4s-3)a/4-pi/4)/cos(5a/2)   (4s-3)/4
    shared boundary        sqrt2*cos((2j+s+1)w/2)cos((s-1)w/2-pi/4)/cos(w)        (s-1)/2
    ep- theta_lo           cos((8j+4s+5)u/4)cos((4s-5)u/4-pi/4)/                  (2s-3)/2
                          [cos(7u/4)cos(u/4-pi/4)]

Concavity (PROVED, rational bounds, clean regimes k > j + s/2 + O(1)):

    (log R3)'' <= -(8j+4s+3)^2/16 - (4s-3)^2/16 + (25/4)(98/73)^2   < 0
    (log R2)'' <= -(2j+s+1)^2/4  - (s-1)^2/4  + sec^2(pi/6)          < 0
    (log R1)'' <= -(8j+4s+5)^2/16 - (4s-5)^2/16 + 49(1352/1231)^2/16 + 1/8 < 0

(the R3 bound at s=1 is K2748's own bound -225/16 + (25/4)(98/73)^2,
strengthened by the extra -(4s-3)^2/16 term; finite-difference minima
-1.6e7 / -4.0e6 / -4.1e6 over j=1..30, s=1..6 — no near-zero danger.)

**The s = 1 trichotomy is the slope column**: 1/4 (K2748's PROVED onset
slope), 0 (permanence: concavity + zero slope forces R2 < 1 — the
2cos((j+1)w)-2cos(w) identity re-derived), -1/2 (R1 < 1 always, so the
s=1 member is NEVER ep- conditional at edge-sign level for j >= 1 —
proved here; the j=0 flicker of addendum 6 is the degenerate boundary
case where the shared end is identically 0). For s >= 2 all three
slopes are positive: each end value crosses zero AT MOST once (PROVED,
clean regime), so every member's lifetime is a union of at most
[few] intervals cut by three single crossings — existence of the
crossings is by endpoint checks (finite-verified; K2748 proved the
s=1 theta_hi existence universally).

**Edge-sign criterion: 100.00%.** Conditional (grid scan, 256 points)
agrees EXACTLY with the window-end sign test h_lo < 0 < h_hi on
j = 1..12, s = 2..6, k <= 600, BOTH windows: 70716/70716. There are no
interior-only roots in this universe — the ladder is FULLY determined
by the sign pattern of three explicit one-variable functions.

**Net effect on K2748's open problem** ("s >= 2 crossing uniqueness,
universal"): advanced to at-most-one-crossing at every window end for
every member (PROVED in the clean regime via the three concavity
bounds), with existence reduced to per-(j,s) endpoint checks.

Files: fjepminus4.js, outputs/fjepminus4-results.txt.


## Addendum 8 (same session): the RIGHT-ARM member characterized

The previously-uncharacterized "right arm" (r ~ k - c, "c slowly growing")
is now exact:

- **The right arm is r = k - (j+3), c = j+3 CONSTANT** (not slowly
  growing — that was an artifact of mixing families). Within a family
  the member index is fixed relative to k.

- **Identity (PROVED, machine 8.9e-16): the right arm's shared-boundary
  value EQUALS the linger member's.** r = k-j-3 gives
  rw = pi/2 - (j+2)w, and the cos/sin swap makes
  h_shared(k-j-3) = h_shared(j+2) exactly. This is WHY both members
  transit the shared boundary together (verified 12/12: the ep+ right
  arm is a suffix of the s=2 ep+ episode ending exactly at k_off, and
  the ep- right arm is a prefix of the linger).

- **Episode structure (verified j = 1..12):** ep- conditional set on the
  linger is exactly {j+2, k-j-3} on [k_off+1, k_ra_end] (contiguous,
  0 extra members for j >= 2; j=1 has 3 extras from the debut-cluster
  tail overlapping the linger start). Right arm then leaves; the linger
  member continues alone to k_death.

- **The right-arm death is a delicate O(1/k) balance:** its ep- theta_lo
  end value tends to 0+ (limit 2*sqrt2*[cos(pi/4)cos(0)-cos(-pi/4)] = 0;
  measured 1.18e-6 at k = 10^6), crossing from negative at k_ra_end.
  Empirically k_ra_end/k_death -> 0.68 (j=1..12: 0.800, 0.725, 0.712,
  0.704, 0.693, 0.696, 0.690, 0.686, 0.686, 0.683, 0.680, 0.680).
  No closed form for k_ra_end yet (two-variable limit — next item).

Files: fjepminus5.js, outputs/fjepminus5-results.txt.
