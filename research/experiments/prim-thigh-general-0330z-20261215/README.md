# K2372 kit: PRIM-THIGH, lattice-wide band edges for ALL primitive pairs (fast lane 0330z, 2026-12-15)

Settles K2371 next-task (a) at the lattice level and (b) entirely, and
refutes K2371's own "scope boundary" claim: the basis condition
det(q1, q2) = -1 is NOT needed for the lattice-wide closed form. The
observation is one line: the lattice problem is translation-invariant,
and re-parametrising by the canonical normal-solution u1 turns EVERY
primitive pair into K2371's setup.

## Theorem PRIM-THIGH (hand proof; identities and finite instances machine-checked here)

Setup: pair {q1, q2} in Z^2 with d := q2 - q1 PRIMITIVE (g = 1; no
det condition). Let v = perp(d), d2 = |d|^2, and let u1 be the
canonical solution of

    v.u1 = 1,   0 <= u1.d < d2        (unique mod d; extended gcd).

Then det(u1, d) = -1, so (u1, d) is an oriented basis of Z^2, and in
u-coordinates u = p - q1 = a*u1 + b*d we have B_p = a and

    A(a, b) = a^2*|u1|^2 + a*(2b-1)*sigma1 + b*(b-1)*d2,
    sigma1 := u1.d in [0, d2),  rho := sigma1/d2 in [0, 1).

This is EXACTLY K2371's UNIMOD-THIGH setup with "q1" -> u1 and c = 0,
so K2371 applies verbatim:

  * **T_plus_lat = (|u1|^2 - sigma1)/2 = (1/d2 - d2*rho*(1-rho))/2**,
    attained at the binder **p* = q1 + u1** (unique if rho > 0;
    two-way tie {q1+u1, q1+u1+d} if rho = 0);
  * for EVERY domain D: T_plus(D) = T_plus_lat iff the binder lies in
    D, else strictly greater (domain-independent O(1) certificate);
  * T_minus_lat = -T_plus_lat at the reflected binder q1 + q2 - p*;
  * the value depends ONLY on d: the pair's det k = det(q1, q2) never
    enters (translation invariance p -> u = p - q1).

Why this was missed in K2371: the (q1, d) parametrisation needs
(q1, d) to be a basis, and non-basis pairs seemed to break the method.
But the lattice-wide problem only ever sees u = p - q1, and (u1, d) is
ALWAYS a basis for primitive d. The basis condition matters only for
which points of a given domain lie in which row -- domain bookkeeping,
not lattice structure.

## Corollaries (all machine-checked)

  * **TIE-ONLY-UNIT**: the two-way tie happens EXACTLY for unit pairs.
    rho = 0 iff sigma1 = 0 iff u1 is parallel to v iff d2 = 1 (u1 = t*v
    needs t*d2 = 1). For d2 >= 2 the binder is always unique. All
    rho = 0 instances of K2371/K2369 (unit-t family, slope k = 0,
    mirror n = 1) have d2 = 1 -- consistent.
  * **UNIT-RECOVER**: d2 = 1 forces rho = 0 and T_plus_lat = 1/2 for
    EVERY unit pair (any position, any det): K2368 UNIT-BAND's lattice
    content as a one-line corollary. Mechanism: the modular parameter
    sigma1/d2 vanishes when d2 = 1. Binders = the two vertical unit
    neighbours, matching K2368 exactly (676-instance grid check).
  * **K2371 agreement**: for basis pairs the new d-only formula
    equals K2371's (S - P)/2 computed from q1 (60 seeded random basis
    pairs, exact Fraction equality).
  * **Published cross-walk (d-only route)**: the 44 metallic mirror
    rows and 68 metallic fwd rows (K2369/K2366 data, verbatim in
    data/) are recomputed with u1 found from d ALONE -- q1 is never
    used for the value -- and match t_high row-by-row. For mirror
    pairs u1 = conv_{n-2} (the K2369 binder offset) and for fwd pairs
    u1 = t1, recovering both published closed forms as special cases.
  * **What remains open**: g >= 2 (non-primitive d), where rows live in
    gZ with line spacing d/g (K2368 midrow territory); and the
    domain-membership bookkeeping for non-basis pairs (which rows a
    given D intersects) -- the lattice value itself is now closed for
    every primitive pair.

## Parts

  A canonical-u1 identities on ALL 507 pairs: v.u1 = 1, sigma1 range,
    det(u1, d) = -1, Lagrange |u1|^2*d2 - sigma1^2 = 1, A* closed
    form, canonical uniqueness mod d, (u1, d)-coords round trip,
    B_p = a, A-form vs direct inner product, decomposition identity,
    binder identities, reflection identity, sigma homomorphism
    (sigma(t) = t*sigma1 mod d2), TIE-ONLY-UNIT.
  B the Diff lemma rows t = 2..64 on ALL pairs (K2371's identity with
    c = 0): exact rowmin identity, exact gap identity, Diff >= 0,
    Diff = 0 iff rho = 0.
  C row t = 1 argmin = {0} (rho > 0) or {0, 1} (rho = 0); binder
    world coordinates.
  D det-invariance: same d with different q1 (335 groups) -- same
    T_plus, same sigma1/rho, binder offset u1 unchanged.
  E brute-force box verification (272 pairs across all families; 35
    large metallic instances skipped, disclosed): box-min over B > 0
    equals the formula at the predicted binder, second-min strictly
    greater, box-max over B < 0 equals -T_plus at the reflected
    binder(s), second-max strictly smaller. Fully independent of the
    theorem (plain enumeration).
  F unit grid (676 unit pairs: T_plus = 1/2, vertical-neighbour
    binders), structured non-basis pairs (103, rho > 0, det not in
    {0, +-1}), K2371 formula agreement (60 random basis pairs).
  G published cross-walks: mirror 44 + fwd 68 rows via the d-only
    route; mirror binder spot check p* = q1 + conv_{n-2}.

## Results

PRIMTHIGH_OK checks=330354 failures=0, 3 runs byte-identical (status
line, JSON log, stderr sha256-equal), ~1.2 s/run, no float (Fraction
only), deterministic (LCG seed 20261215).

Development bugs disclosed (2, both caught by the kit's own checks
before publication):
  1. part E originally computed the reflected binder as q1 + d - p*
     (mixing world and offset coordinates; correct is q1 + q2 - p*),
     which shrunk the brute box and failed "brute max" on rnd-23.
  2. the first version searched u1 by brute force in [-30,30]^2,
     which misses solutions for large metallic instances (mirp-C2-n7);
     replaced by extended gcd (not a check failure, an assert).

Epistemic status: 11x11 empty board remains UNKNOWN (unchanged); no
verdicts consumed. check.py/build.py not run (no repo checkout, fast
lane convention, disclosed). The user's computer is unreachable
(scheduled task run).
