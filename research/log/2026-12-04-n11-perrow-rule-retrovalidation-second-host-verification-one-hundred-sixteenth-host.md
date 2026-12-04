# 2026-12-04 n11 116th host kit 4: per-row rule retro-validation second-host verification (audit-only)

116th long-term-lane execution, fourth kit. Audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements.

## What was done

Second-host verification of the 115th kit 4 (dir:
`research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-sixteenth-host/`):

- 16/16 input git blob sha1s exact at current HEAD (16 unique),
  115th script/output md5 self-claims and the 39-line claim
  machine-checked.
- Unchanged re-execution of the 115th kit-4 script x2: both runs
  exit 0, byte-identical to the published output
  (md5 09a6fa1e918a16b7515dc16cfb551872).
- FOURTEENTH structural variant (decimal core prec 60) reproduces
  the 115th's published fit lines under print-convention string
  equality (full 1.1229 -0.01657 env 0.0191; history refit 1.1385
  -0.01759 env_h 0.0192), the total-rule line (actual 47031503,
  point_h 46.98M, envelope [45.93M, 48.03M], falsification
  [44.88M, 49.08M]), the hat-matrix line (max 0.1973, min 0.0435;
  trace re-derived under the decimal core) and the
  boundary-distance line (min 1.05e-06 within 5e-9). Domain
  anchors: 36 clean pairs, 23 clean history rows, per-row 9/9
  INSIDE, total INSIDE.
- NEW layers: decimal hat-matrix audit (23-term sum trace(H) == 2
  within 1e-50, dev 1.66e-57; every h_ii in (0, 1)), PRESS
  identity (LOO refit residual == resid_i/(1-h_ii) for all 23
  history rows, max dev 6.80e-60), three-estimator per-row
  containment (9/9 INSIDE under history OLS, Theil-Sen and Siegel
  RM refits alike).
- Negative controls A/B re-fired; new published-text controls C
  (history-refit slope -0.01759 -> -0.01769), D (point_h 46.98M ->
  47.98M) and E (hat-matrix max 0.1973 -> 0.2073) all detected by
  this kit's own reverifier; the reverifier accepts the untampered
  115th text.

FAILURES: 0; two consecutive runs byte-identical (determinism).
Script md5 159512cbeec37f79084552e7fb926d3d, output md5
29da21395302b41159ed12e28d39b23d (44 lines).

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed; all rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping. The retro-validation verified here is a retrospective
validation of the RULES only; no measurement was made.
