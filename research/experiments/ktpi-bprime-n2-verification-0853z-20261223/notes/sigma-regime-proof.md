# The sigma-regime theorem for minTT: proof and verification (0853z, part 2)

Fast-lane session 0853z, second work package. Part 1 of this kit measured that
the minTT closed form minTT = 2N^k sin(4 sigma phi) holds for all corpus
records with sigma = dist(s, Z) <= 1/4 (583/604) and fails for sigma in
(1/4, 1/2] (21/604), and recorded the sigma-symmetric lemma as [CONJECTURE].
This note PROVES the full piecewise statement on an explicit clean domain,
which upgrades that conjecture to [PROVED] (clean domain) and closes the
sigma in (1/4, 1/2] regime (0652z resume item (b)) with an unexpected
sub-transition at sigma = 1/3.

## 0. Statement

**Theorem (minTT sigma-regimes).** Let (k, t) be a ray, k even, and

  N = t^2+1,  phi = atan(1/t),  rho = pi/(2 phi) = k/2 - s,  s = k/2 - rho,
  n* = round(s) in [0, 6],  delta = s - n*,  sigma = |delta| in (0, 1/2),
  sign = sign(delta),  half = k/2.

If t >= 11 and k >= 230, then over the sweep dictionary D (below), the two
smallest values of |x| are attained at:

  sigma in (0, 1/4):    r1 = half - n*     (a_x = 2 sigma phi)
                        r2 = k - 2n*       (a_x = 4 sigma phi)
                        minTT = 2 N^k sin(4 sigma phi)
  sigma in (1/4, 1/3):  r1 = half - n*     (a_x = 2 sigma phi)
                        r2 = k - 2n* - sign (a_x = 2(1-2 sigma) phi)
                        minTT = 2 N^k sin(2 (1 - 2 sigma) phi)
  sigma in (1/3, 1/2):  r1 = k - 2n* - sign (a_x = 2(1-2 sigma) phi)
                        r2 = half - n*    (a_x = 2 sigma phi)
                        minTT = 2 N^k sin(2 sigma phi)

(At sigma = 1/4 and sigma = 1/3 the two relevant values tie; the minTT
FORMULA is continuous there, so the statement of minTT is unambiguous.)

**Corollary (sigma symmetry).** minTT depends on s only through
sigma = dist(s, Z). The 0652z Lemma B (n in [0,6], s* in (0,1/4), minTT =
2N^k sin(4 s* phi)) is the special case n* = n, delta = s*, regime 1; the
0853z part-1 records with s < 0 (sigma = |s|) and s* >= 3/4 (sigma = 1-s*)
are regime 1 as well. The part-1 [CONJECTURE] is hereby [PROVED] on the
clean domain t >= 11, k >= 230, n* in [0, 6].

## 1. Setup; the a_x folded angle (rigorization of the 0652z (I2)/(I3) step)

Per (I2): x(r) = |Im((t-i)^{2r})| N^{k-r} = N^k |sin 2r phi|,
h(r) = N^k |cos 2r phi|, since (t-i)^{2r} = N^r e^{-2 r i phi}. Also
rho phi = pi/2 exactly, so for any integer m:

  2 r phi - m pi = phi (2 r - m rho)   exactly.                     (1)

Define the **x-folded angle**

  a_x(r) := dist(2 r phi, pi Z) = phi * min_{m in Z} |2r - m rho| in [0, pi/2].

Writing 2 r phi = m pi + e with |e| = a_x(r): |sin 2r phi| = |sin e| =
sin a_x and |cos 2 r phi| = |cos e| = cos a_x (sin, cos >= 0 on [0, pi/2]),
so

  |x(r)| = N^k sin(a_x(r)),   |h(r)| = N^k cos(a_x(r))   universally.  (2)

**Remark (write-up erratum in 0652z Lemma B, conclusion unaffected).**
The 0652z note's (I3) folded angle a(r) = dist(2 r phi, (pi/2) Z) satisfies
{|sin 2r phi|, |cos 2r phi|} = {sin a(r), cos a(r)}, but the step
"|x(r)| = N^k sin(a(r))" fails at rungs with 2 r phi near an ODD multiple
of pi/2, where |x| = N^k cos(a(r)) is large while a(r) is small. The correct
folded angle for |x| is a_x = dist(2 r phi, pi Z) (then (2) holds for both
coordinates). The numerical bounds listed in the 0652z case check
("2(1-s*)phi, (2-4s*)phi, ..., the c_m families have a >= pi/4 - 7 phi")
are a_x-bounds, so the lemma's conclusion stands; the (I3) citation is the
imprecise step. No corpus conclusion changes (604/604 re-verified in part 1
and again below).

**Zero structure** (from (1)): |x|-zeros at rungs r ~ m rho (m >= 1)
[2 r phi ~ m pi]; |h|-zeros at r ~ (2j+1) rho/2 [2 r phi ~ (2j+1) pi/2];
|x| = |h| (diagonal) at r ~ (2m+1) rho/4 = c_m [2 r phi ~ (2m+1) pi/4] —
exactly where the dictionary's diagonal families sit.

The dictionary (published sweep semantics):

  D = [1, min(20,k)] U [half-20, half+20] U [k-40, k]
      U U_m [round(c_m)-3, round(c_m)+3]   (clamped to [1, k]),

and minTT = 2 * (second-smallest |x| over D).

## 2. Proof of the Theorem

Bounds in force: t >= 11 gives phi <= atan(1/11) = 0.09066 < pi/32;
k >= 230 with n* in [0,6] and sigma < 1/2 gives s in (-1/2, 13/2), hence
rho = k/2 - s > 115 - 6.5 = 108.5. Throughout, "floor" values are compared
in units of phi, i.e. we rank the coefficients c = a_x/phi = min_m|2r - m rho|.

**Key folds** (exact, from 2(half-n*)phi = pi + 2 delta phi and
2(k-2n*)phi = 2 pi + 4 delta phi):

  a_x(half - n*)        = 2 sigma phi          (c = 2 sigma)
  a_x(half - n* +- 1)   = 2(1 - sigma) phi    (c = 2(1-sigma), both signs)
  a_x(k - 2n*)          = 4 sigma phi         (c = 4 sigma)
  a_x(k - 2n* - sign)   = 2(1 - 2 sigma) phi  (c = 2(1-2sigma))
  a_x(k - 2n* + sign)   = 2(1 + 2 sigma) phi  (c = 2(1+2sigma))

All five rungs lie in D: half - n* in [half-6, half] C [half-20, half+20]
(half >= 115 > 20); k - 2n* in [k-12, k] and k - 2n* - sign in [k-13, k-1]
C [k-40, k].

**Block (a) [1, min(20,k)]**: r <= 20, so 2r <= 40. m = 0 gives c = 2r >= 2;
m >= 1 gives |2r - m rho| >= rho - 40 > 68. So c >= 2, i.e. a_x >= 2 phi.

**Block (b) [half-20, half+20]**: r = half + i, i in [-20, 20], 2r = k + 2i.
  m = 2: |k + 2i - 2 rho| = |2s + 2i| = 2|s + i|: i = -n* gives 2 sigma;
  i = -n* +- 1 gives 2(1 - sigma); |i + n*| >= 2 gives >= 4 - 1 = 3.
  m = 1: |k/2 + 2i + s| >= 115 - 40 - 0.5 = 74.5.
  m = 3: |-k/2 + 2i + 3s| >= 115 - 40 - 19.5 = 55.5.
  m = 0: k + 2i >= k - 40 >= 190;  m >= 4: |2i + 4s - k| >= 230 - 40 - 26 = 164.
So block (b) contributes c in {2 sigma, 2(1-sigma)} U [3, oo).

**Block (c) [k-40, k]**: r = k - j, j in [0, 40], 2r = 2k - 2j.
  m = 4: |2k - 2j - 4 rho| = |4s - 2j| = 2|2s - j|: j = 2n* gives 4 sigma;
  j = 2n* +- 1 gives 2|2 delta -+ 1| = 2(1-2 sigma) resp. 2(1+2 sigma);
  j = 2n* +- 2 gives 4(1 - sigma) >= 2; beyond, >= 6 - 2 = 4.
  m = 2: |k - 2j + 2s| >= 230 - 80 - 1 = 149.
  m = 3: |k/2 - 2j + 3s| >= 115 - 80 - 1.5 = 33.5.
  m = 5: |-k/2 - 2j + 5s| >= 115 + 0 - 32.5 = 82.5.
  m = 1, 6, 0: >= 264.5, 191, 380 (resp.).
So block (c) contributes c in {4 sigma, 2(1-2 sigma), 2(1+2 sigma)}
                                U [4(1-sigma), oo).

**Block (d) diagonal families**: r = c_m + j', |j'| <= 3:
2 r phi = (2m+1) pi/4 + 2 j' phi, whose distance to pi Z is
>= pi/4 - 6 phi; in units of phi: pi/(4 phi) - 6 >= pi/(4 * 0.09066) - 6
= 2.66. So c >= 2.66 > 2.

**Ranking.** Combining: the dictionary's c = a_x/phi values are

  {2 sigma, 4 sigma, 2(1-2 sigma), 2(1+2 sigma), 2(1-sigma)}  U  [2, oo).

(the floor c = 2 is attained at rung r = 1 in block (a); every other
non-listed value is >= 3 or >= 2.66). Now 2(1+2 sigma) > 2 and
2(1-sigma) > 2 sigma, 2(1-2 sigma), 4 sigma in the regimes where those are
candidates (2(1-sigma) vs 4 sigma: sigma < 1/3; vs 2 sigma: sigma < 1/2;
vs 2(1-2 sigma): always). So the two smallest are the two smallest of
{2 sigma, 4 sigma, 2(1-2 sigma)} — provided the second-smallest is < 2:

  - sigma in (0, 1/4): 2 sigma < 4 sigma < 2(1-2 sigma)  [4 sigma < 2-4 sigma].
    Second value 4 sigma < 1 < 2. r1 = half-n*, r2 = k-2n*,
    minTT = 2 N^k sin(4 sigma phi).
  - sigma in (1/4, 1/3): 2 sigma < 2(1-2 sigma) < 4 sigma  [sigma < 1/3 <.]
    Second value 2(1-2 sigma) < 1 < 2. r1 = half-n*, r2 = k-2n*-sign,
    minTT = 2 N^k sin(2(1-2 sigma) phi).
  - sigma in (1/3, 1/2): 2(1-2 sigma) < 2 sigma < min(4 sigma, 2(1-sigma), 2)
    [2 sigma < 2(1-sigma) iff sigma < 1/2; 2 sigma < 1 < 2].
    Second value 2 sigma < 1 < 2. r1 = k-2n*-sign, r2 = half-n*,
    minTT = 2 N^k sin(2 sigma phi).

At sigma = 1/4: 4 sigma = 2(1-2 sigma) = 1 (tie between k-2n* and
k-2n*-sign); at sigma = 1/3: 2 sigma = 2(1-2 sigma) = 2/3 (tie between
half-n* and k-2n*-sign). In both cases minTT = 2 N^k sin(the tied value) is
unambiguous. □

The proof used only: rho phi = pi/2 (exact), the fold computations, and the
four block bounds — no heuristics. The conditions t >= 11, k >= 230,
n* in [0,6] are used exactly in the block bounds (rho > 108.5, phi < pi/32);
the corpus records outside the clean domain (the small-k 16x5/38x12 family
members, 20 of 604) are covered by the direct verification below instead.

## 3. Verification [COMPUTED]

- `sigma_regime_verify.py` (60-digit precise s, fixed-point model):
  piecewise minTT formula 604/604 records pass (regime 1: 583 records at
  the rf floor, max dev 2.052e-13 — the tiny-s* 710x226 rays; regimes 2/3:
  21 records bit-exact, dev 0.0); predicted tt_pair matches the recorded
  tt_pair on 604/604 (order and content).
- `regime_direct_check.py` (independent bigint binary exponentiation,
  regimes 2+3 only): 21/21 — the two smallest |x| over the probe set
  {1, 20, half-n*+-2..+2, k-2n*-2..+2} are exactly the predicted
  (r1, r2), 2*x(r2)/N^k reproduces the published minTT_over_m
  bit-for-bit, and the regime-1 rung k-2n* is correctly excluded from the
  top 2 in regimes 2/3.
- Clean domain (t >= 11, k >= 230, 0 <= n* <= 6): 584/604 records —
  covered by the proof; the remaining 20 (small-k) are covered by the
  computations.

## 4. Epistemic state

- [PROVED] The Theorem above (clean domain). This upgrades the part-1
  [CONJECTURE] "minTT = 2N^k sin(4 sigma phi) for sigma <= 1/4" to
  [PROVED] on the clean domain and adds the full sigma in (1/4, 1/2]
  structure with the sub-transition at sigma = 1/3 (0652z resume (b)).
- [COMPUTED] 604/604 + 21/21 direct — extends the theorem's evidence to the
  whole corpus including the 20 non-clean records.
- 0652z Lemma B is the regime-1 special case; its conclusion is unchanged,
  its (I3)-citation step is corrected by (2) above (write-up erratum,
  flagged, no conclusion affected).
- 11x11: the theorem is per-ray O(1) structure; the 11x11 pruning structure
  (three exact windows) is unchanged, verdicts not consumed, 11x11
  empty-board UNKNOWN unchanged, adoption-pending scratch unchanged.

## 5. Reproduction

    python3 sigma_regime_verify.py DATA_DIR OUT  -> outputs/sigma-regime-verify.txt
    python3 regime_direct_check.py  DATA_DIR OUT -> outputs/regime-direct-check.txt

(pure Python 3, standard library only; DATA_DIR as in part 1.)
