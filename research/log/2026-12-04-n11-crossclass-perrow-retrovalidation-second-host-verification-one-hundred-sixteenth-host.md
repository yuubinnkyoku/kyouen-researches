# 2026-12-04 n11 116th host kit 5: cross-class per-row transfer second-host verification (audit-only)

116th long-term-lane execution, fifth kit. Audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements.

## What was done

Second-host verification of the 115th kit 5 (dir:
`research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host/`):

- 16/16 input git blob sha1s exact at current HEAD (16 unique),
  115th script/output md5 self-claims and the 41-line claim
  machine-checked.
- Unchanged re-execution of the 115th kit-5 script x2: both runs
  exit 0, byte-identical to the published output
  (md5 3d1ddee3f4108750a457f096edb5ee76).
- FOURTEENTH structural variant (decimal core prec 60) reproduces
  the 115th's published fit lines under print-convention string
  equality (full 1.1229 -0.01657 env 0.0191; history refit 1.1385
  -0.01759 env_h 0.0192; anchored refit 1.1375 -0.01751 env
  0.0193; weighted refit 1.1452 -0.01802), the cross-class line
  (worst |rel| 0.0109 = 57% of envelope_h; margins r574 0.57x /
  r582 0.09x / r585 0.07x / r580 0.00x), the 12-cell matrix count
  (12/12 INSIDE) and the boundary-distance line (min 1.05e-06
  within 5e-9). Domain anchors: transfer-anchored r574 re-score
  (pred 15617269, band [15260568, 15973971], gate 15412011 ->
  INSIDE, |rel| 0.0111 = 58%), cross-class 4/4 INSIDE under the
  history refit.
- NEW layers: 20-cell estimator-by-row verdict matrix (history /
  anchored / weighted / Theil-Sen / Siegel RM x r574/580/582/585,
  decimal interval containment, 20/20 INSIDE), minimum-slack audit
  (closest cell to a verdict flip retains 0.3913 of its
  half-width), boundary-distance audit under the decimal core (min
  1.05e-06 over 11 anchors, threshold 1e-7).
- Negative control A re-fired; new published-text controls B (r574
  margin 0.57x -> 0.67x), C (weighted slope -0.01802 -> -0.01902)
  and D (matrix 12/12 -> 11/12) all detected by this kit's own
  reverifier; the reverifier accepts the untampered 115th text.

FAILURES: 0; two consecutive runs byte-identical (determinism).
Script md5 91bb407b5cb8e4abaad820b165f001f5, output md5
6212f0e35ff502da3b47329d7bdd9db8 (46 lines).

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed; all rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping. Cross-class TRANSFER validation of the per-row rule
on published bytes only; no measurement was made.
