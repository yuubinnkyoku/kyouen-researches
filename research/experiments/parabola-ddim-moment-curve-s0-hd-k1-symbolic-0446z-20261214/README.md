# Theorem HD-k1: the HD shape's k=1 line is census-reachable for
EVERY a >= 0 (the K2310 part-F conjecture, proved symbolically)
(s0, 0446z); the universal-a reachability CONJECTURE of the 0430z
family-visibility kit (K2310 part F) is closed by a K2307-style
symbolic grammar proof: the published grammar
(0,1) [a=0] / (0,0),(0,1)^(a-1),(0,2) [a>=1] is run VERBATIM
(the byte-exact published sym_apply algorithm, mirrored on affine
endpoints) over the symbolic (a,t), every intermediate state is
the affine form S(t) = ((-t,-t), (1, m-t-1), (m-t+1, 4m)),
m = a+2, every comparison the algorithm makes resolves DEFINITELY
on the integer boxes (a >= 1; a >= 2, 1 <= t <= a-1) by affine
sign analysis, the collision conditions are proved never to hold,
every step inc >= 4 (monotone, all a), and the total inc is the
K2307 closed form extended verbatim to k=1 (2m^2+6m-2, exact
polynomial identity + Faulhaber norm identity); hence HD(a,1)(a+2)
is census-reachable for all a >= 0 and, by Theorem VIS (K2310),
r = inc on the whole line (an eleventh proved family line), so
the cap-20m visible members are exactly a = 0..5 -- now UNIVERSAL,
not window-limited

Kit date: 2026-12-14 (fast lane, s0 parabola moment curve),
continuation of the 0430z session (K2310 Theorem VIS, part F:
the k=1 line FINDING with the universal-a claim as a declared
conjecture).  This kit closes that conjecture.

## The theorem

For every a >= 0 (m = a+2), the state

    HD(a,1)(m) = {-(a+1)} u {1} u [3,4m-1] u {4m+1}

is census-reachable: the published grammar

    a = 0:  (0,1)
    a >= 1: (0,0), (0,1)^(a-1), (0,2)

leads from W(m) to HD(a,1)(m) with every step inc >= 4 (a MONOTONE
grammar), so the whole path is admitted at any cap >= inc, and
the total inc is

    inc_HD(a,1,m) = m^2+8m+(a+1)^2-3 = 2m^2+6m-2

(the K2307 closed form, which extends VERBATIM to k=1).

## Method (symbolic, all a at once -- no per-a enumeration)

Every state along the grammar is AFFINE in (a,t).  After the
(0,0) step and after t middle (0,1) steps (1 <= t <= a):

    S(t) = ((-t,-t), (1, m-t-1), (m-t+1, 4m)),  m = a+2.

The published sym_apply algorithm (q20_extract.py, byte-exact pin
of the K2306 XR kit MANIFEST) is mirrored VERBATIM on affine
endpoints: every comparison the algorithm makes (collision
conditions x == y and x == y+2, block emptiness, sort order, merge
adjacency) must resolve to a DEFINITE truth value on the integer
box

    B_mid = {(a,t) : a >= 2, 1 <= t <= a-1}   (middle steps)
    B_a1  = {a >= 1}                          (first/last steps)

-- proved by affine sign analysis: for fixed a the t-extremes are
t = 1 and t = a-1, and an affine function of a is sign-definite on
a >= L iff its value at L and its leading coefficient agree.  If
ANY comparison were indefinite the proof ABORTS (ProofFail; no
silent gaps).  The three step lemmas:

  P2: sym_apply(W, 0, 0) == S(1) on a >= 1 (no collision, blocks
      valid, step inc 2m >= 4).
  P3: sym_apply(S(t), 0, 1) == S(t+1) on B_mid (no collision,
      blocks valid, step inc 2m >= 4, INDEPENDENT of t).  By
      induction on t the grammar reaches S(a) = ((-a,-a), (1,1),
      (3,4m)) after the (0,0) step and a-1 middle steps, for
      every a >= 1 (a = 1: no middle steps).
  P4: sym_apply(S(a), 0, 2) == st_HD1(a,m) on a >= 1 (no
      collision, step inc 10m-2 >= 4).

  P5: total inc = a*(2m) + (10m-2) = 2a^2+14a+18 ==
      inc_HD(a,1,a+2) == 2m^2+6m-2 (exact polynomial ring).
  P6: Faulhaber identity: norm(st_HD1(a,a+2)) - norm(W(a+2)) ==
      the total grammar inc (path independence / L1, now
      symbolically at the inc level).
  P7: monotonicity for all a >= 0 (2m >= 4 for m >= 2; 10m-2 >=
      18; the a = 0 single step 18 >= 4).

Concrete anchors (published byte-exact sym_apply / bfs):

  P8: the a = 0 case replayed concretely (grammar [(0,1)] on
      W(2), total inc 18 = the closed form at a = 0).
  P9: for a in [1,40], EVERY intermediate state of the published
      replay equals S(t) evaluated at (a,t) (860 states checked
      stepwise -- all intermediate states, not just the final
      one), every step inc >= 4, cumulative == 2a^2+14a+18 ==
      inc_HD == norm at every a.
  P12: beyond-the-window sharpness: for a = 6,7,8 (m = 8,9,10,
      inc = 174/214/258, all > 20m) the published BFS contains
      HD(a,1)(m) at cap == inc and NOT at cap == inc-1 -- the
      per-state admission threshold is exactly inc(X) beyond the
      cap-20m window too.

## Corollaries

  C1 (Theorem VIS applied): with the grammar now PROVED valid and
  monotone for all a >= 0, Theorem VIS (K2310) gives r = inc on
  HD(a,1)(a+2) for every a >= 0 and every cap (r >= inc by the
  last-prefix argument, r <= inc by this monotone grammar).  The
  k=1 line is an ELEVENTH PROVED FAMILY LINE with a closed-form
  visibility region.
  C2 (cap-20m visibility, universal): the visible members are
  exactly {a >= 0 : 2m^2+6m-2 <= 20m, m = a+2} = {m in [2,7]} =
  {a in [0,5]} -- 6 states, now UNIVERSAL (the quadratic
  2m^2-14m-2 <= 0 holds for m = 2..7, fails at m = 8, and is
  strictly increasing beyond: q(m+1)-q(m) = 4m-12 > 0).  The
  [1,110] machine check of the 0430z kit (part F) is superseded
  by this closed-form argument.
  C3 (general cap c*m): visible <=> 2m^2+(6-c)m-2 <= 0 on m >= 2.

## Reproduction

    python3 scripts/hd_k1_symbolic.py

(sub-second; prints HD_K1_OK checks=2692; writes
output/hd-k1-symbolic-log.json; run twice, byte-identical output
verified -- run1.log/run2.log in output/).  Requires only
q20_extract.py (published pin, sha256 de8329e2..., byte-exact
from the K2306 XR kit MANIFEST).  No repo checkout needed
(fast-lane convention).

## Epistemic status summary

- Theorem HD-k1 (universal-a census-reachability + monotone
  grammar + verbatim closed form): PROVED (symbolic, P2-P7; the
  a = 0 case concrete, P8).
- r = inc on the k=1 line for all a, all caps: PROVED (Theorem
  VIS + this grammar; K2306/K2310 lineage).
- Cap-20m visible members exactly a = 0..5: PROVED (C2,
  closed-form quadratic argument, universal).
- P9/P12: computed (concrete cross-checks; P12 is a spot check,
  the universal threshold claim rests on C1, not on P12).
- 11x11 empty board: UNKNOWN, untouched.  Verdicts: not consumed.
- check.py/build.py: not run (no repo checkout; fast-lane
  convention, disclosed).
