# 2026-12-04 n11 113th host kit 4: second-host verification of the 112th kit 5 (per-row rule + total rule retro-validation)

Long-term lane, 113th host execution, audit-only profile (no
compiler toolchain, no git binary, direct network 403, python3
only, GitHub via the connector API). No measurements. Standard
11x11 empty board: UNKNOWN; 19 roots, two-stone root {60,27},
third move {100,108}, and every closure class (12643, 13758,
14103, 16513 included) UNKNOWN at all times; no verdict consumed;
all rows adoption-pending scratch; WIN/LOSS adjudication belongs
to the chain owner; nodes/wall_s are df-pn bookkeeping.

## What was done

The 112th host's kit 5 retrospectively validated the two
REGISTERED scoring rules of class 12643 (per-row conditional band
gate in fit(t) +/- env*t; decisive-subset total band with
falsification at 2x) on the published 95th-to-97th wave structure.
Second-host treatment:

- 8/8 input blob sha1s re-verified at current HEAD.
- The 112th kit-5 script re-executed UNCHANGED twice: byte-
  identical to the published output (md5
  556e6f6311591b0fcb0c1bf4df4fa329). Two-host-verified.
- Sixth structural variant (manual parsing, centered-sum OLS,
  algebraic-deletion LOO envelope from running sums,
  squared-difference band test) reproduces every published number
  with NO numeric tolerances: each value is regex-parsed from the
  published text and must equal the variant under the SAME format
  string (string equality). Reproduced: both fit lines (full
  1.1229/-0.01657 env 0.0191; history 1.1385/-0.01759 env_h
  0.0192), the drift line, all 9 per-row lines field-by-field
  (t, gate, pred, band endpoints, IN, |rel|), the 9/9 summary
  (worst 0.0116 = 61% of envelope_h), the total-rule line (actual
  47,031,503 = 47.03M; point_h 46.98M; envelope [45.93M, 48.03M]
  INSIDE; falsification [44.88M, 49.08M] INSIDE) and the reference
  band [45.94M, 48.02M].
- New layers: (a) full-fit replay (in-sample for the fit, noted
  honestly): 9/9 INSIDE, worst 0.0110 = 58% of env, total point
  47.00M band [45.96M, 48.04M], actual INSIDE; (b) Theil-Sen
  history refit (median of 253 pairwise slopes, OLS-free):
  1.1272/-0.01686, 9/9 INSIDE, worst 0.0113 = 59% of env_h, total
  46.99M INSIDE - the per-row verdicts do not depend on the
  least-squares estimator; (c) envelope_h jackknife over the 23
  history pairs: env_h range [0.0143, 0.0203], row-verdict flips
  0/23, total-verdict flips 0/23 - both rules stable under every
  single history deletion.
- Negative controls A/B/C re-fired, each published control number
  matched by string equality (48.84M; 1.1883/-0.02070 env 0.0472;
  49.06M).

FAILURES: 0; deterministic (two runs byte-identical).

## Draft bug caught by the kit's own checks

The first draft compared the "61% of envelope_h" figure with a
numeric tolerance (abs(x-61) <= 1) - threshold-shopping by another
name; replaced with exact print-convention string equality, the
same discipline as every other number in the kit.

## Next candidates (unchanged, measurement host required)

1. 529-544 measurement. 2. 13758 gate battery. 3. 14103 WIN.
4. 14103 LOSS + fresh 648/650. 5. 16513 651-703.

Remaining audit target for this session: the 112th host's kit 6
(cross-class per-row transfer retro-validation).
