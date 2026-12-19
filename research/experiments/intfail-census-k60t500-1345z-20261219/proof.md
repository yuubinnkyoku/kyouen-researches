# Mechanism notes: the antipodal window, the (11,7) resonance, and the R-label flip

All statements below are about the k-ladder model (Tka, K2649):
z_r = (t-i)^(k+r)(t+i)^(k-r), rung r has points (+-x_r, +-H_r) with
H_r + i x_r = z_r, H_0 = m = (t^2+1)^k, |x_r| = m sin eps_r,
|H_r| = m cos eps_r, eps_r = dist(2 r phi, pi Z), phi = arctan(1/t).
Theorem TT (K2669): the same-side structure
S = {one rung-0 point, horizontal pair at rung r', horizontal pair at rung R}
satisfies W(S) = D(S) = 2|x_R| iff (T1) x_R + h_R >= x_{r'} + h_{r'} and
(T2) 2 x_R + min(h_R, h_{r'}) >= H_0, where x = |x|, h = |H| and R is the
larger-|x| rung. A failure (W = D) at which some tie structure is a winner
is called a TT-winning failure; all 518 census failures and all 44
verified ray members are TT-winning.

## 1. The antipodal window proposition [PROVED, hand proof]

**Proposition W.** Let k >= 2, t >= 2, phi = arctan(1/t), and suppose the
top two rungs sit in the antipodal window

    pi < 2 k phi < pi + 2 phi.                                   (W)

Then the TT tie structure on rungs {k-1, k} exists, with value rung

    R = k-1  if (2k-1) phi < pi,      R = k  if (2k-1) phi > pi.   (F)

In particular the value is 2|x_R| = 2 m sin(2 phi - eps_k) for R = k-1
and 2 m sin(eps_k - ... ) resp., where eps_k = 2 k phi - pi in (0, 2 phi)
and eps_{k-1} = 2 phi - eps_k.

*Proof.* In the window, eps_k = 2k phi - pi in (0, 2 phi) and
eps_{k-1} = |2(k-1)phi - pi| = 2 phi - eps_k in (0, 2 phi). Both are
<= 2 arctan(1/2) < 0.93 < pi/2 + something; in particular both are in
[0, 0.93].

(T2): 2 x_R + min(h_R, h_{r'}) >= H_0 reads
2 sin eps_R + cos(max(eps_R, eps_{r'})) >= 1. On [0, 0.93] the left side
is minimized at eps = 0 where it equals 1, and it is strictly increasing
there (derivative 2 cos - sin > 0 on [0, 0.93] since 2 cos(0.93) = 1.19 >
sin(0.93) = 0.80). Since eps_R > 0 for integer t >= 2 (2 r phi is never a
multiple of pi: (t+i)^(2r) is never real for a proper Gaussian prime
t+i), (T2) holds strictly.

(T1): sin eps_R + cos eps_R >= sin eps_{r'} + cos eps_{r'}.
Since eps_R + eps_{r'} = 2 phi <= 0.93, at most one of them exceeds
pi/4. If both are <= pi/4, sin + cos is increasing and eps_R >= eps_{r'}
holds by definition of R (larger |x| = larger eps in the window, because
|x_r| = m sin eps_r with both eps in [0, pi/2] where sin is increasing).
If eps_R > pi/4 then eps_{r'} = 2 phi - eps_R < 0.93 - 0.785 = 0.145, so
sin eps_R + cos eps_R >= sin(pi/4) + cos(0.93) = 0.707 + 0.599 = 1.306 >
sin(0.145) + cos(0) = 1.144 >= sin eps_{r'} + cos eps_{r'}. Either way
(T1) holds. (The case eps_R = eps_{r'} gives h_R = h_{r'} and (T1) with
equality; label-free per K2669.) QED.

Note the window (W) is a *tie-existence* statement only. Failure
additionally requires the tie to WIN (no other 5-subset beats 2|x_R| on
either frame), which is not implied by (W): at (12,7) and (14,8) the
window holds and top-rung ties exist, but the spots are not failures
([COMPUTED], controls). This sharpens the K2670 cot-hit picture: the
cot-hit condition tracks the window; winning is the rare part.

**Corollary (exact flip certificate).** In the window, the value-rung
label is decided by the sign of the Gaussian integer Im((t+i)^(2k-1)):
Im > 0 <=> (2k-1) phi in (0, pi) (mod 2 pi) <=> R = k-1; Im < 0 <=> R = k.
(The window pins (2k-1)phi = 2k phi - phi into (pi - phi, pi + phi),
so the mod-2 pi comparison is unambiguous.) This certificate is exact
integer arithmetic and is recorded for all 44 ray members in
outputs/predictions.json: 44/44 correct, including both flips below.

## 2. The (11,7) rays and the 22/7 resonance [COMPUTED + asymptotics]

Along (k, t) = (13+11m, 8+7m) and (10+11m, 6+7m):

    2k/t = 22/7 + c/t   with c = 6/7 (family A) resp. 8/7 (family B),

because (26+22m)/(8+7m) - 22/7 = 6/(7t) and (20+22m)/(6+7m) - 22/7 =
8/(7t). Since arctan(1/t) = 1/t - 1/(3t^3) + O(t^-5),

    2 k phi = 22/7 + c/t - 2k/(3 t^3) + O(t^-5)  ->  22/7  as m -> inf,

and 22/7 - pi = 0.00126... > 0. So rung k stays just past the antipode
forever along each ray: eps_k -> 22/7 - pi > 0, eps_{k-1} = 2 phi - eps_k
(or eps_k - 2 phi) -> 0. The window (W) holds for all sufficiently large
m, and the flip condition (2k-1)phi vs pi tends to the constant
(2k-1)phi -> 22/7 > pi, i.e. both rays are eventually R = k (B-type).

**Family A flip [COMPUTED exactly].** (2k-1)/t along family A is
(25+22m)/(8+7m), increasing to 22/7; it crosses pi at m = 15.0 where
(2k-1, t) = (355, 113): 355/113 is the 4th convergent of pi and exceeds
pi by only 2.67e-7. The exact certificates (signs of Im((t+i)^(2k-1))):

    m <= 15: Im > 0  (R = k-1),  m = 0..15 all A-type, failures;
    m = 15:  (178,113), (2k-1)/t = 355/113, last A-type member;
    m >= 16: Im < 0  (R = k),    m = 16..20 all B-type, failures.

The arctan correction decides the side near m = 15: at m = 15,
(2k-1)phi = 355 arctan(1/113) = 355/113 - 355/(3*113^3) + ... < pi
(correction 8.2e-5 > excess 2.7e-7); at m = 16, 377 arctan(1/120) =
377/120 - 377/(3*120^3) = pi + 1e-6 > pi. For m >= 16 the excess
(25+22m)/(8+7m) - pi grows monotonically to 22/7 - pi while the
correction (2k-1)/(3t^3) = O(m^-2) shrinks, so the sign is stable for all
m >= 16 (elementary with the alternating arctan series; not formalized
further here — the finite certificates cover m <= 20).

**Family B flip [COMPUTED exactly].** (2k-1)/t = (19+22m)/(6+7m):
m = 0: 19 arctan(1/6) < pi (R = 9 = k-1, matching the published
(10,6) -> 2|x9|), m >= 1: Im((t+i)^(2k-1)) < 0 (R = k), stable forever
by the same asymptotics.

## 3. The k/t ~ pi family [COMPUTED]

If k phi = pi + e' with |e'| small, then rung k/2 (for even k) has
eps_{k/2} = |e'| and rung k has eps_k = dist(2k phi, 2 pi) = 2|e'|, so
|x_k| = m sin 2|e'| > m sin |e'| = |x_{k/2}|: the tie on {k/2, k} has
value rung R = k, and (T1) (sin+cos increasing) and (T2) hold for small
|e'|. Verified: 19 members (8 census + 11 predictions), all failures
with win_ties = [[k/2, k]]. The (22,7)-step sub-rays preserve k/t -> 22/7
~ pi; the exact multiples j*(22,7), j = 1..6, all fail. Counterexample to
sufficiency of the resonance alone: (10,3) + (22,7) = (32,10) is NOT a
failure ([COMPUTED], control), so the family is not a full lattice coset.

## 4. What remains conjectural [CONJECTURE]

- Infinite family A: (13+11m, 8+7m) fails for all m >= 0 (verified m <= 20).
- Infinite family B: (10+11m, 6+7m) fails for all m >= 0 (verified m <= 11).
- Infinite k/t ~ pi family: (22,7) j and the (38,12), (50,16), (16,5)
  sub-rays fail forever (verified to (138,44)).

Tie existence along the rays is proved (Section 1-2 asymptotics + finite
certificates); the open part is tie WINNING (that no staircase or other
structure beats 2|x_R| in either frame). The 518/518 + 44/44
TT-winning observation suggests winning is tied to the same resonance,
but no proof is attempted here.

## 5. Relation to the 11x11 lane

The window proposition and the flip certificate are pure k-ladder
structure facts; they do not touch the 11x11 empty-board UNKNOWN. If the
long-term lane ever needs candidate generators for integer-failure-type
phenomena, the (11,7)/(22,7) rays give an explicit infinite candidate
list with exact labels, and the negative controls show any candidate
filter must test winning, not just tie existence.
