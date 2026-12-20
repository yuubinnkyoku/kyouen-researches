# PROOF.md — mono-edgesign 2245z

Conventions (K2748/K2749, fjepminus2.js): g(x) = cos x + sin x,
f(x) = sin x - cos x (so f' = g, g' = -f, g(x) = sqrt(2) sin(x + pi/4),
f(x) = sqrt(2) sin(x - pi/4)); fi = 2k - 4 - 2j;
member_r(th) = g(2r*th) + f(fi*th);
ep- window th in (th_lo, th_hi) = (pi/(4k-3), pi/(4k-4)),
ep- box = g(2*th) + g(2k*th);
ep+ window th in (pi/(4k-4), pi/(4k-5)),
ep+ box = f(2k*th) + g(2k*th);
h = member - box; conditional = h has a root in the OPEN window.
Throughout k >= j+3 >= 3, 1 <= r <= k-1, 2r != fi.

Useful window facts (direct computation):

- ep-: 2k*th in (pi/2 + 3u/2, pi/2 + w) with u = pi/(4k-3),
  w = pi/(2k-2); i.e. x' := 2k*th - pi/2 in (0, w], w <= pi/4 (k >= 3).
- ep+: 2k*th in (pi/2 + w, pi/2 + 5pi/(2(4k-5))); x' in (w, pi/2) for
  k >= 3.
- Both windows: 2*th in (0, pi/2); 2r*th in (0, pi/2) for r <= k-1
  (2(k-1)*th_hi = pi/2 on the ep- side; on the ep+ side
  2(k-1)*th_hi = pi/2 + pi/(2(4k-5)) may slightly exceed pi/2 —
  relevant only for r = k-1, handled below).
- fi*th in (0, pi/2) on both windows:
  fi*th_hi(ep-) = pi/2 - pi(j+1)/(2(k-1)) < pi/2 and
  fi*th_hi(ep+) = pi(2k-4-2j)/(2(4k-5)) < pi/2.

Basic bounds used repeatedly (all from monotonicity of sin/cos on the
indicated intervals):

- g(x) >= 1 for x in [0, pi/2] (g(0) = 1, g' = -f > 0 on (0, pi/4),
  g(pi/2) = 1).
- f(x) >= -1 for x in [0, pi/2] (f(0) = -1, f' = g >= 1 there).
- f(x) <= 1 for x in (0, pi/2] (f increasing, f(pi/2) = 1).
- f(x) < 0 for x in (0, pi/4).

## Lemma M- [PROVED]

Claim. For all j >= 0, k >= j+3, 1 <= r <= k-1 (2r != fi), h_r is strictly
increasing in th on the ep- window, and

    h'(th) >= 2k - 2j - 4 >= 2 > 0.

Proof. Differentiate h = g(2r*th) + f(fi*th) - g(2*th) - g(2k*th):

    h'(th) = -2r*f(2r*th) + fi*g(fi*th) + 2*f(2*th) + 2k*f(2k*th).

Bound each term on the window:

1. 2k*th = pi/2 + x', x' in (0, w] with w <= pi/4, so
   f(2k*th) = sin(pi/2+x') - cos(pi/2+x') = cos x' + sin x' = g(x') >= 1.
   Hence 2k*f(2k*th) >= 2k.
2. fi*th in (0, pi/2) so g(fi*th) >= 1, hence fi*g(fi*th) >= fi.
3. 2*th in (0, pi/2) so f(2*th) >= -1, hence 2*f(2*th) >= -2.
4. 2r*th in (0, pi/2] (r <= k-1, 2(k-1)*th_hi = pi/2 exactly) so
   f(2r*th) <= 1, hence -2r*f(2r*th) >= -2r.

Summing, with fi = 2k-4-2j:

    h' >= 2k + fi - 2 - 2r = 2k + (2k-4-2j) - 2 - 2r = 4k - 2j - 6 - 2r,

and r <= k-1 gives h' >= 4k - 2j - 6 - 2(k-1) = 2k - 2j - 4 >= 2(j+3) - 2j - 4 = 2. QED.

Machine: mono.js [1] min h' = 5.5971 over the census grid (bound slack
3.5971), [2] component-inequality violations 0.

## Lemma M+ [PROVED, covered class]

Claim. On the ep+ window, h^+_r is strictly increasing in th in each of:

- caseA: r <= k - j - 3 (in particular the right arm r = k-(j+3));
- caseB: 2r*th_hi <= pi/4.

Proof. h^+ = g(2r*th) + f(fi*th) - f(2k*th) - g(2k*th), so

    h^+'(th) = -2r*f(2r*th) + fi*g(fi*th) - 2k*(g'(2k*th) + f'(2k*th))
             = -2r*f(2r*th) + fi*g(fi*th) + 2k*(f(2k*th) - g(2k*th)).

Key identity: f - g = -2cos, and 2k*th = pi/2 + x' with x' in (w, pi/2),
so

    2k*(f(2k*th) - g(2k*th)) = -4k*cos(2k*th) = 4k*sin x'.

By Jordan's inequality sin x' >= 2x'/pi > 2w/pi = 1/(k-1) on (0, pi/2),
so 4k*sin x' > 4k/(k-1). Also fi*g(fi*th) >= fi as before (fi*th < pi/2).

caseA: 2r*th <= 2(k-j-3)*th_hi < pi/2 (4(k-j-3) < 4k-5), and 2r*th > 0,
so f(2r*th) < 1, giving -2r*f(2r*th) > -2r. Hence

    h^+' > 4k/(k-1) + fi - 2r >= 4k/(k-1) + (2k-4-2j) - 2(k-j-3)
         = 4k/(k-1) + 2 > 0.

caseB: 2r*th < pi/4 so f(2r*th) < 0 and -2r*f(2r*th) > 0. Hence

    h^+' > 4k/(k-1) + fi >= 4k/(k-1) + 2 > 0

(fi = 2k-4-2j >= 2 because k >= j+3). QED.

Machine: mono.js [3] min caseA = 13.2140, min caseB = 10.8215.

Band (r = k-c, 1 <= c <= j+2, outside caseB): h^+' is NOT of one sign
(min -19.07 at j=12, k=15, r=14). No monotonicity claim. Census
(j=0..8, k <= 600): the only conditional instance in the band is the
degenerate (j=0, r=2, k=3) — mono.js [9]. Open.

## Corollary E- [PROVED, universal]

Claim. For all j >= 0, k >= j+3, 1 <= r <= k-1 (2r != fi): h_r has a
root in the OPEN ep- window iff h(th_lo) < 0 < h(th_hi).

Proof. h is continuous and, by M-, strictly increasing on the window;
extend to the closed window by continuity. If h(th_lo) < 0 < h(th_hi),
the intermediate value theorem gives a root in the open window.
Conversely, if th* in the open window has h(th*) = 0, strict increase
gives h(th_lo) < h(th*) = 0 < h(th_hi). QED.

Remarks.

- The census (mono.js [4], j=0..6, k <= 120, all r, both windows,
  48-point root scan) shows 82 mismatches, ALL at j=0, r=1: that member
  is the s=1 member of F_0, whose shared-boundary value is identically
  0 (K2749 addendum 6). The scan grid touches the boundary zero and
  reports "conditional", but the root is ON the boundary, not interior;
  edge-sign correctly reports no interior root (h < 0 on the open
  window). j >= 1 mismatches: 0. So the promotion is clean.
- ep+ side: the same equivalence holds within caseA + caseB (proved
  class). K2749's 70716/70716 observation (j=1..12, s=2..6, k <= 600,
  both windows) is thereby fully explained on the ep- side and on the
  covered ep+ class; the ep+ band has no observed non-degenerate
  conditionals.

## Corollary O [PROVED, s = 2 linger, j >= 1]

Claim. Fix j >= 1 and the linger member r = j+2. Let k*_off be the unique
upward zero crossing of h_hi(k) = h_{j+2}(th_hi(k)) and k*_death that of
h_lo(k) = h_{j+2}(th_lo(k)) (uniqueness and existence: K2749 addendum 6
single-crossing lemmas, PROVED). Then k*_off < k*_death. Consequently
the linger interval {k : k_off(j,2) < k <= k_death(j)} is nonempty for
every j >= 1 and the ordering k_off < k_death holds universally.

Proof. For each fixed k, th_lo(k) < th_hi(k) and, by M-, h is strictly
increasing in th at fixed (k, j, r); hence

    h_lo(k) < h_hi(k)   for every k.   (*)

Both curves are continuous in k. Suppose k*_death <= k*_off.

- If k*_death < k*_off, pick k with k*_death < k < k*_off. Past its
  upward crossing, h_lo(k) > 0; before its crossing, h_hi(k) < 0. So
  h_lo(k) > 0 > h_hi(k), contradicting (*).
- If k*_death = k*_off = k*, continuity at the crossings gives
  h_lo(k*) = 0 = h_hi(k*), contradicting the strict inequality (*).

Hence k*_off < k*_death. QED.

Machine: mono.js [5] bisection 30/30 (j = 1..30); measured integer
lifetimes equal floor(k*) exactly — k_off 12/12, k_death 12/12 —
identifying the integer staircase as the floor of the real crossing.

## Lemma MIRROR [PROVED]

Claim. At the shared boundary th = pi/(4k-4), for all integers c with
1 <= c <= k-1:

    h_shared(k-c) = h_shared(c-1)

(h_shared(r) := member_r(th) - box(th) evaluated at th = pi/(4k-4);
both sides are pure function evaluations; r = 0 is allowed as such).

Proof. Write w = pi/(2k-2). Then

    2(k-c)*th = pi(k-c)/(2(k-1)) = pi/2 - (c-1)*w,

and g(pi/2 - x) = cos(pi/2-x) + sin(pi/2-x) = sin x + cos x = g(x), so

    g(2(k-c)*th) = g((c-1)*w) = g(2(c-1)*th).

The f(fi*th) part of the member and the box do not involve r. Hence the
two evaluations coincide. QED.

Machine: mono.js [10] max diff 8.88e-16 (j=0..10, k <= 200, c <= j+4).
Special case c = j+3 recovers K2749 addendum 8's identity
h_shared(k-j-3) = h_shared(j+2). The reflection also shows the right arm
r = k-(j+3) and the linger r = j+2 cross the shared boundary together.

## (F) k_ra_end closed form [ASYMPTOTIC]

Right arm r = k-(j+3), ep- lower edge, u = pi/(4k-3). Using
2k*u = pi/2 + 3u/2:

    2(k-j-3)u = pi/2 - (2j+9/2)u,
    fi*u      = pi/2 - (2j+5/2)u,

and g(pi/2 - x) = g(x), f(pi/2 - x) = -f(x) (so f(fi*u) = -f((2j+5/2)u))
and g(2k*u) = g(pi/2 + 3u/2) = cos(3u/2) - sin(3u/2):

    h_ra(u) = g((2j+9/2)u) - f((2j+5/2)u) - g(2u) - [cos(3u/2) - sin(3u/2)].

Expanding each factor to O(u^3) (hand computation; coefficients
machine-checked in mono.js [6], residual O(u^4)):

    h_ra(u) = 1.5u - (4j^2+14j+81/8)u^2 - (4j^2+14j+189/16)u^3 + O(u^4).

The zero of 1.5u - C2 u^2 sits at u* ~ 3/(2*C2), so

    k_ra_end(j) ~ pi*(4j^2+14j+81/8)/6 + 3/4.

Determinations: the endpoint-sign criterion (exact by E-) reproduces the
12 measured values and gives j = 13..20: 455, 519, 587, 660, 736, 817,
902, 991 (mono.js [7]; scan cap = asymptote + 30, observed margin >= 29).

The 0.68 constant: with k_death ~ pi*A/4 + 3/4, A = 4j^2+13j+8,

    k_ra_end/k_death -> (2/3) * (4j^2+14j+81/8)/(4j^2+13j+8) -> 2/3,

and at j = 12 the asymptotic ratio is 0.6798 — the observed 0.680 is a
pre-asymptotic value of a ratio converging to 2/3, not a new constant.

## (G) k_death third order [COMPUTED]

Same expansion for the linger r = j+2:

    h_{j+2}(u) = u - A u^2 - D u^3 + O(u^4),
    A = 4j^2+13j+8,  D = 3j^2+39j/4+175/24

(coefficients machine-checked, mono.js [8]). The u^3 term shifts the
real crossing by +pi*D/(4A^2) (solve u = Au^2 + Du^3 perturbatively:
u* = 1/A - D/A^3, k* = (pi/u*+3)/4), which is at most 0.026 (max at
j=1, decreasing as O(1/j^2)). So the +-0.5 residuals of the k_death
asymptotic against measured integers are NOT explained by the u^3 term;
they come from u^4-and-higher terms plus the floor effect (measured
integer = floor(k*)). This corrects the previous session's hypothesis
that a third-order term was the residual driver.

## Epistemic summary

- PROVED (universal over stated quantification): M-, M+ caseA, M+ caseB,
  E-, O, MIRROR.
- COMPUTED (finite, exact per E- but bounded scan): k_ra_end
  determinations j = 1..20; floor structure 12/12; band census.
- ASYMPTOTIC (Taylor through u^3, machine-checked coefficients):
  k_ra_end ~ pi*(4j^2+14j+81/8)/6 + 3/4; k_death u^3 coefficient D and
  its O(1/j^2) shift.
- OPEN: ep+ band monotonicity / absence of conditionals (r = k-c,
  c <= j+2 outside caseB); j=0 flicker pattern (unchanged, K2749).
