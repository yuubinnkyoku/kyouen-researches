# 2026-12-04 n11 115th host kit 5: cross-class per-row retrovalidation second-host verification (audit-only)

115th long-term-lane execution, fifth kit. Audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements.

## What was done

Second-host verification of the 114th kit 5 (dir:
`research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fifteenth-host/`):

- 16/16 input git blob sha1s exact at current HEAD (16 unique),
  114th script/output md5 self-claims and the 43-line claim
  machine-checked.
- Unchanged re-execution of the 114th kit-5 script x2: both runs
  exit 0, byte-identical to the published output
  (md5 1932675b29bb643604a64d97fb74d986).
- TWELFTH structural variant (exact rational, Fraction core)
  reproduces the 114th's published fit lines (full 1.1229 -0.01657
  env 0.0191; history 1.1385 -0.01759 env_h 0.0192; anchored
  1.1375 -0.01751 env 0.0193; weighted 1.1452 -0.01802),
  transfer-anchored r574 line, critical-envelope and weighted-OLS
  lines; domain anchors: cross-class 4/4 INSIDE under the history
  refit, worst |rel| 0.0109 = 57% of envelope_h, per-row margins
  r574 0.57x / r582 0.09x / r585 0.07x / r580 0.00x.
- NEW layers: (a) exact 12-cell estimator-by-row verdict matrix
  (history/anchored/weighted x r574/580/582/585, exact rational
  interval containment): 12/12 INSIDE - the transfer verdicts do
  not depend on the estimator; (b) boundary-distance audit (min
  1.05e-06 over 11 anchors, threshold 1e-7).
- Negative control A re-fired; new published-text controls B
  (r574 INSIDE -> OUTSIDE) and C (weighted slope -0.01802 ->
  -0.01902) both detected by this kit's own reverifiers.

FAILURES: 0; two consecutive runs byte-identical (determinism).
Script md5 f8193e0045410a1286235ec2f20f4641, output md5
3d1ddee3f4108750a457f096edb5ee76 (41 lines).

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed; all rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping. Cross-class TRANSFER validation of the RULES only;
four rows is a small sample; no measurement was made.
