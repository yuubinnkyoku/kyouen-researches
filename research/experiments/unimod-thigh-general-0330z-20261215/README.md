# K2371 kit: UNIMOD-THIGH, the lattice-wide band upper edge for ALL oriented-basis pairs (fast lane 0330z, 2026-12-15; renumbered K2370->K2371 after a parallel-lane number collision, see below)

Settles K2369 next-task (a): the MIR-THIGH proof used only the two-term
recurrence and det = +-1, so it generalises verbatim from metallic
convergent pairs to ARBITRARY oriented-basis pairs. The resulting
theorem subsumes K2366 BAND-FWD (upper edge), K2369 MIR-THIGH (all c,
golden c = 1 now DIRECT, no relabel), and the det = -1 subclass of
K2368 UNIT-BAND, and removes K2369's rho <= 1/2 restriction: one
identity covers every rho in [0,1).

## Theorem UNIMOD-THIGH (hand proof; identities and finite instances machine-checked here)

Setup: pair {q1, q2} in Z^2 with d := q2 - q1 and det(q1, d) = -1
(equivalently det(q1, q2) = -1; the pair is an oriented Z^2-basis).
In the (q1, d) basis every lattice point is p = a*q1 + b*d uniquely,
B_p = a - 1 =: x, and

    A(x, b) = x^2*T2 + x*(2b-1)*tau + b*(b-1)*d2,
    T2 = |q1|^2, tau = q1.d, d2 = |d|^2, T2*d2 - tau^2 = 1.

With c := floor(tau/d2), rho := tau/d2 - c in [0,1), w := q1 - c*d,
S := |w|^2, P := w.d = rho*d2 (so S*d2 - P^2 = 1 and
A* := S - P = 1/d2 - d2*rho*(1-rho)):

  * **the lattice-wide minimum of f_p = A_p/(2B_p) over B_p > 0 is
    T_plus_lat = (S - P)/2**, attained at p* = q1 + w = 2*q1 - c*d
    (unique if rho > 0; two-way tie {p*, p*+d} if rho = 0);
  * **domain-independence**: for EVERY domain D (any subset of Z^2),
    T_plus(D) = (S - P)/2 iff the binder lies in D, and
    T_plus(D) > (S - P)/2 otherwise. An O(1) certificate that needs
    no feasibility analysis, no half-plane H, nothing but the pair;
  * by the m-reflection p -> q1 + q2 - p (A fixed, B negated),
    T_minus_lat = (P - S)/2 at the reflected binder q1 + q2 - p*.

Hand proof skeleton (each fact machine-checked):

  * (P1) basis identities: coords, B_p = a - 1, the A-form, the
    decomposition A(x,b) = x^2/d2 - d2/4 + d2*(x*tau/d2 + b - 1/2)^2,
    Lagrange S*d2 - P^2 = 1, binder identities, reflection identity.
  * (P2) row x = 1: b-differences 2*tau + 2*b*d2 give the integer
    argmin b = -c (unique if rho > 0, tie {-c, -c+1} if rho = 0),
    and A(1, -c) = S - P.
  * (P3) rows x >= 2, ALL rho in [0,1): with u = x*rho = m + f
    (m = floor(u) in [0, x-1], f = frac(u)) the row minimum satisfies
    the EXACT identity

      rowmin(x) - x*A* = x*(x-1)/d2 + d2*Diff/x,

      Diff = x*(x*rho*(1-rho) - f*(1-f))
           = (x-1)*(f - m/(x-1))^2 + m*x*(x-1-m)/(x-1)  >= 0,

    with Diff = 0 iff rho = 0. Both completing-the-square terms are
    non-negative for 0 <= m <= x-1, so rowmin(x) > x*A* strictly for
    every x >= 2 and every rho in [0,1). This single identity
    REPLACES K2369's case A/B split and its rho <= 1/2 lemma: the
    general theorem needs no case analysis at all.

Subsumption (part D recomputes everything through the general theorem):

  * metallic fwd pairs (K2366 BAND-FWD, even n): c = 0, w = q1,
    T_plus = (T2 - tau)/2, binder (2, 0). All 68 published fwd rows
    reproduced (t_high AND the K2366 origin lower edge t_low).
  * metallic mirror pairs (K2369 MIR-THIGH, odd n): c = C - 1,
    w = conv_{n-2}, T_plus = (S - P)/2, binder (2, -(C+1)) in mirror
    coords. All 44 published mirror rows reproduced (t_high, t_low,
    amax_hi). C = 1 golden is now DIRECT (K2369 needed the relabel).
  * unit basis pairs (det = -1 subclass of K2368 UNIT-BAND):
    T_plus = 1/2, binders the two vertical unit neighbours.
  * metallic bwd pairs are also oriented-basis pairs (even n):
    generic checks only (their H-domain bands are empty, K2366
    BAND-BWD-EMPTY; the theorem constrains the lattice level).

Scope boundary (why K2366 next-task (b) is genuinely harder): for
non-basis pairs (det(q1, q2) not in {+-1}, e.g. non-consecutive
convergent pairs or unit pairs at height |y| != 1) the (q1, d)
coordinates no longer parametrise Z^2: B_p still ranges over all of
Z but (A_p, B_p) ranges over an index-|det| sublattice, and the
two-parameter quadratic minimisation breaks. UNIT-BAND remains the
right tool for general unit pairs; the theorem covers only its
det = +-1 subclass.

## Parts

  A conventions + core identities on ALL instances (81-point (a,b)
    grid each): coords, B_p = a-1, A-form vs direct inner product,
    decomposition, Lagrange (both), A* closed form, binder
    identities (p* = 2*q1 - c*d, A_{p*} = S - P, B = 1, coords
    (2, -c)), reflection identity, row-1 difference law.
  B the Diff lemma, x = 2..64 on ALL instances: m in [0, x-1],
    the completing-the-square identity (EXACT), Diff >= 0,
    Diff = 0 iff rho = 0, the EXACT rowmin identity
    rowmin(x) = x^2/d2 - d2/4 + d2*(f - 1/2)^2 and the EXACT gap
    identity rowmin - x*A* = x(x-1)/d2 + d2*Diff/x > 0.
  C row x = 1 wide-window argmin = binder prediction (unique or
    rho = 0 tie) on ALL instances; A(1,-c) = A*; binder set world
    coordinates.
  D subsumption + cross-walks: metallic mirror c in 1..12 x odd
    n in 1..11 (w = conv_{n-2}, c = C-1, mirror-coords binder
    (2, -(C+1))), metallic fwd c in 1..12 x even n in 2..10
    (c = 0, T_plus = (T2-tau)/2, binder (2,0)), metallic bwd
    c in 1..8 x even n in 2..6, unit basis pairs t in -5..5
    (T_plus = 1/2, vertical binders), the 44 published mirror
    rows and 68 published fwd rows (data/ verbatim) reproduced
    through the general theorem, C = 1 golden direct.
  E domain-independence demo on 5 selected instances: box-min
    over B > 0 equals (S-P)/2 (binder inside), strictly greater
    without the binder and on rows x >= 3; box-max over B < 0
    equals (P-S)/2 (reflected binder), strictly smaller without
    it. Demonstrates the iff-certificate on concrete domains.

Instance families (618 total): metallic mirror 72, metallic fwd 60,
metallic bwd 24, unit basis 11, slope q1=(1,0)/d=(k,-1) 11 (negative
c and rho = 1/2 coverage), high-rho 40 (rho > 1/2, systematic scan),
seeded random basis pairs 400 (LCG seed 20261215).

## Results

UNIMODTHIGH_OK checks=563418 failures=0, 3 runs byte-identical
(status line, JSON log and stderr sha256-equal), ~1.4 s/run, no float
(Fraction only), deterministic.

Development bugs disclosed: one test-side selection bug caught
before first successful run (part E originally excluded only one of
the two reflected binders in the rho = 0 tie case; the strict
inequality would have been checked against the wrong point set).
The theorem itself never failed a check.

Renumbering disclosure: published first as K2370 (commit a446f227);
a parallel long-lane session had simultaneously published K2370
(ingame-blocker-pruning, commit 9aead402), so this kit's item was
renumbered K2371. Only the number references changed (item id/title,
this README, the script docstring); the computation, all outputs and
the run logs are byte-identical (re-verified after the rename).
Lesson: a path-filtered commit probe only checks the exact filename;
number availability must be checked against recent commits touching
knowledge/items (filenames differ across lanes).

Epistemic status: 11x11 empty board remains UNKNOWN (unchanged); no
verdicts consumed. check.py/build.py not run (no repo checkout, fast
lane convention, disclosed). The user's computer is unreachable
(scheduled task run).
