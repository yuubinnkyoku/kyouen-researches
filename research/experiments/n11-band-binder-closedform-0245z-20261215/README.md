# K2368 kit: band-endpoint binder closed-form theory (fast lane 0245z, 2026-12-15)

Closes K2367 next-task (a): the full classification of the 220 non-empty
band pairs on the 11x11 board, in CLOSED FORM, via two hand-proved
theorems (BBOX-EMPTY, UNIT-BAND) plus the general binder-structure lemma
f-STRUCT. Independently reimplements the K2367 board census (every
published B1/B2 number reproduced) and adds complete O(1) certificate
coverage of all 7260 pairs.

## Theorems (hand-proved; identities and finite instances machine-checked)

Setup as in K2364/K2366/K2367: pair {q1, q2} in Z^2, d = q2 - q1,
g = gcd(d), v = (-d_y, d_x), m = (q1+q2)/2, A_p = (p-q1).(p-q2),
B_p = v.(p-q1), witness s = m + lambda*v, R^2 = d2/4 + lambda^2*d2,
disk identity |p-s|^2 - R^2 = A_p - 2*lambda*B_p, band = set of lambda
making {q1, q2} an exact 2-tie over the domain, f_p = A_p/(2B_p),
T_low = max{f_p : B_p < 0}, T_high = min{f_p : B_p > 0}.

### BBOX-EMPTY (theorem; hand proof)

For any pair {q1, q2} and any domain D with bbox(q1, q2) ∩ Z^2 ⊆ D:

- g >= 2: every intermediate segment point q1 + k*(d/g), k = 1..g-1,
  lies in D with B = 0 and A = (d2/g^2)*k*(k-g) < 0: a killer in every
  witness disk (K2367 MIDROW, restated with the correct killer points:
  the midpoint itself is a lattice point only when d/2 is integral).
- g = 1, d2 >= 2: explicit blockers p+, p- in bbox ∩ Z^2 with
  B(p+) > 0 > B(p-), A <= 0 for both, hence
  T_high <= f(p+) <= 0 <= f(p-) <= T_low: the band is empty.
  - mixed parity (exactly one of d_x, d_y odd; then d2 >= 5): the two
    lattice points at distance 1/2 from m (stepping the half-integer
    coordinate); A = 1/4 - d2/4 < 0, B = +-(even component)/2 != 0.
  - both odd, d2 = 2 (d = (+-1, +-1)): the two non-pair points among
    m ± (1/2, 1/2): A = 0, B = +-1 (the Thales points).
  - both odd, d2 >= 10: the four points m ± (1/2, 1/2) (none coincides
    with the pair); A = 1/2 - d2/4 < 0, B = +-(d_x +- d_y)/2 != 0 with
    both signs present (d_x = +-d_y would force d = (+-1, +-1)).
  All blockers lie in the axis-aligned bounding box of the pair, so the
  theorem applies to every bbox-closed domain, in particular the 11x11
  board and any empty rectangular region of it.

### UNIT-BAND (theorem; hand proof)

g = 1, d2 = 1: eta = B is an integer and xi = (p-m).d/d2 is a
half-integer for every lattice point p; f = (xi^2 + eta^2 - 1/4)/(2 eta)
takes the value 1/2 exactly at (xi, eta) = (+-1/2, 1) (the perpendicular
unit neighbours q1 + v, q2 + v) and -1/2 at (+-1/2, -1) (q1 - v, q2 - v);
every other same-side lattice point has |f| >= 1. Hence
T_high = 1/2 iff a perpendicular unit neighbour lies in D (the binders
are exactly those neighbours), else T_high >= 1 or the side is empty;
symmetrically for T_low = -1/2. lambda = 0 (the Thales midpoint) lies in
every unit band that contains both sides, and in every half-line unit
band, so it is a witness for every adjacent pair of any domain.

### COROLLARY BOARD-CLOSED-FORM

On {0..10}^2 the non-empty bands are EXACTLY the 220 adjacent pairs
(110 horizontal + 110 vertical); every band is (-1/2, 1/2) (180 interior
pairs, binders 2+2 = the perpendicular neighbours) or a half-line
(40 edge pairs); lambda0 = -17/8 is in the band iff the B < 0 side of
the board is empty (10 bottom-edge horizontal, det = 0; 10 right-edge
vertical, det = 10: the published pos 10 / zero 10 / neg 0 census); the
origin binds a band edge iff it is itself a perpendicular unit neighbour
({(0,1),(1,1)} binds T_low, {(1,0),(1,1)} binds T_high) or an
anti-diagonal Thales blocker ({(0,1),(1,0)}, f = 0, T_low of an empty
band): the published bind_low 2 / bind_high 1; the lambda0-MARGIN law
holds 1364/7260 with the closed-form failure condition "lambda0 in band
iff the B<0 side is empty", which on unit pairs is an edge phenomenon
unrelated to margin.

### f-STRUCT (general binder structure; hand proof, part A identities)

f even and strictly increasing in xi^2; the AM-GM square identity
f^2 - (xi^2 - 1/4) = (eta^2 - xi^2 + 1/4)^2/(4 eta^2) gives
f >= sqrt(xi^2 - 1/4) for |xi| >= 1/2, eta > 0 (equality iff
eta^2 = xi^2 - 1/4); f(xi, e2) - f(xi, e1) =
(e2-e1)(e1 e2 - xi^2 + 1/4)/(2 e1 e2), so for |xi| < 1/2 f is strictly
increasing in eta > 0; reflection about m: A(q1+q2-p) = A(p),
B(q1+q2-p) = -B(p). Consequence (binder dichotomy): a T_high-binder is
either an over-segment point (|xi| < 1/2) with minimal eta among
same-side points of no larger |xi|, or a beyond-segment point
(|xi| >= 1/2) with f >= sqrt(xi^2 - 1/4) >= 0. On the 11x11 board the
census shows the boundary case (|xi|, |eta|) = (1/2, 1) throughout.

## Verification (this kit)

- part A: disk identity over 646800 rational instances; f-structure
  identities (f formula vs A/(2B), AM-GM square, eta-monotonicity with
  sign corollaries, evenness, reflection) over exact rational grids.
- part B: all 1680 difference vectors with 0 < |d|_inf <= 20 at three
  offsets: band over bbox ∩ Z^2 empty for every d2 >= 2 (3060 primitive
  cases: near2 2064 + near4 996; 1968 composite cases via intermediate
  segment points); blocker formulas verified (lattice points, bbox
  membership, A <= 0, opposite B signs); d2 = 1 bbox bands are the full
  line.
- part C: independent reimplementation of the 11x11 census reproducing
  every published K2367 B1/B2 number (7260 / 4492 / 2768 / 220 / 20 with
  det split 10+10+0 / margin_pos 5912 / law 1364 / t_low_none 110 /
  t_high_none 110 / origin table with bind_low 2, bind_high 1 / by_g
  table g = 1..10); certificate coverage of all 7260 pairs
  (midrow 2768 / blocker 4272 (near2 2776 + near4 1496) / unit 220);
  binder classification of the 220 (interior 180 with binders 2+2,
  edge 40; binder signature (|xi|, |eta|) = (1/2, 1) throughout);
  closed-form lambda0 and origin-edge predictions verified against
  brute force; lambda = 0 in every unit band.
- part D: UNIT-BAND over 5800 sub-rectangle domains of the board
  (18 representative adjacent-pair positions): T_high = 1/2 with the
  perpendicular neighbours as binders whenever the side is present,
  else the side is empty (rectangles cannot skip the neighbours).

BINDERCF_OK checks=884177 failures=0; three runs byte-identical
(run logs and JSON sha256 equal, stderr empty); ~9.5 s/run; exact
arithmetic only (int + Fraction), no floats, no randomness, no
timestamps.

## Files

- scripts/binder_closedform.py: self-contained verifier (stdlib only).
- output/binder-log.json: deterministic full log (census, certificates,
  220 unit records, part statistics).
- output/run{1,2,3}.{log,err}: three byte-identical runs.

## Epistemic status

BBOX-EMPTY, UNIT-BAND, f-STRUCT are hand proofs (algebraic identities
and sign facts machine-checked; finite instances verified). The board
census is computed (complete enumeration, independent reimplementation
of the published K2367 numbers). The 11x11 empty board remains UNKNOWN
(unchanged); verdicts not consumed; check.py/build.py not run (no repo
checkout, fast-lane convention, disclosed); user's computer unreachable
(scheduled task).

## Long-lane connection (K2367 (b)/(c))

O(1) 2-tie candidate pruning for any domain D: g >= 2 -> test the g-1
intermediate segment points; g = 1, d2 >= 2 -> test the <= 4 bbox
blockers (both signs present in D -> reject the pair); d2 = 1 -> the
band is always available ((-1/2, 1/2) or a half-line, lambda = 0
witness). On the full board this rejects 7040/7260 pairs with at most
five point-membership tests each. The lambda0-MARGIN law of K2366 is a
metallic-domain phenomenon: on bbox-closed domains the band edges are
bound by the pair's own local geometry (perpendicular neighbours or
bbox blockers), and lambda0 membership is an edge phenomenon, not a
margin phenomenon (K2367 (c) partial).
