# FINDING: the residual census contains an infinite ONE-STEP
parametric line -- the first family-ization of the K2310
four-block residual dump (s0, 0452z)

The K2310 residual dump (12,980 four-block census states on
[1,110] matching NO family template) is not amorphous: it contains
an infinite parametric line whose reachability and visibility are
trivially universal,

    X(m) = {-1} u [1, m-1] u [m+1, 4m-1] u {4m+1},   m >= 2,

namely the image of W(m) under the SINGLE published exchange step
(0,1) (x = 0 -> -1, y = 4m -> 4m+1), with

    inc(X(m)) = 8m + 2   <=   20m   for every m >= 1,

so the WHOLE line is cap-20m visible, for every m >= 2 --
universally.  On [1,110] it accounts for 109 of the 12,980
four-block residuals (m = 2..110, every m in range).  This is the
first family-ization instance of the K2310-declared next step
(the 12,980-state dump as the direct input for family-ization
passes), and it shows the residual census contains infinite
parametric lines, not just one-off states.

## Outside all ten published families

Certified by the K2310 part-E solver scan (all 109 members are in
the published residual dump).  Structural incompatibility, family
by family: W's B2 is a singleton (X's B2 = [1, m-1] is an
interval); V/RS/LD/G~ have their last block ENDING at 4m (X's B4 =
{4m+1}); XR's B2 = [-1, r-1] starts at -1 (X's B2 starts at 1);
HD's B2 is a singleton; L/T/G are 3-block or 4m-anchored.  X(m) is
a 12th family line (the "one-step line"), the simplest possible
residual family.

## Machine checks (224 checks, two runs byte-identical, < 1 s)

  Q1  symbolic, all m >= 2 at once: the published sym_apply
      algorithm mirrored verbatim on affine endpoints proves
      sym_apply(W(m), 0, 1) == X(m) for every m >= 2 (no
      collision, blocks non-empty, no merges -- every comparison
      definite on the box; any indefinite comparison aborts);
      step inc 8m+2 >= 4.
  Q2  Faulhaber identity: norm(X(m)) - norm(W(m)) == 8m+2 == the
      step inc (exact polynomial ring).
  Q3  visibility: 8m+2 <= 20m for every m >= 1 (universal).
  Q4  census membership: X(m) is in the published BFS at cap 20m
      for every m in [2,110] (109 independent BFS runs).
  Q5  residual cross-check: all 109 members appear in the
      published K2310 four-block residual dump (dependency: the
      sibling kit's output/family-visibility-log.json; skipped
      with a note if absent).
  Q6  residual survey (same dependency) for the next
      family-ization passes: singleton-block counts
      {0: 2565, 1: 7097, 2: 3274, 3: 41, 4: 1}; 1,645 end with
      {4m+1}; 437 start with {-1}; 109 have both anchors; 9,713
      have the last block ending at 4m; inc/20m in
      [0.250, 1.000] with median 0.822.

## Reproduction

    python3 scripts/one_step_line.py

(prints ONE_STEP_OK checks=224; writes
output/one-step-line-log.json; run twice, byte-identical output
verified -- run1.log/run2.log in output/).  Requires
q20_extract.py (published pin, sha256 de8329e2..., byte-exact
from the K2306 XR kit MANIFEST); Q5/Q6 additionally read the
sibling K2310 kit's log if present.  No repo checkout needed
(fast-lane convention).

## Epistemic status summary

- X(m) census-reachable for every m >= 2: PROVED (Q1, single
  published step, symbolic).
- inc(X(m)) = 8m+2: PROVED (Q2).
- Whole line cap-20m visible, universally: PROVED (Q3; Q4
  confirms on [2,110]).
- X(m) outside all ten published families: certified by the
  published K2310 part-E solver scan (Q5 cross-check); the
  per-family structural incompatibility argument is recorded in
  this README (not machine-formalized).
- Q6 survey: computed (finite, from the published dump).
- Next family-ization targets: the 1,645 {4m+1}-ending and 437
  {-1}-starting residuals (the two anchor classes), and the
  three-/five-block residual lists.
- 11x11 empty board: UNKNOWN, untouched.  Verdicts: not consumed.
- check.py/build.py: not run (no repo checkout; fast-lane
  convention, disclosed).
