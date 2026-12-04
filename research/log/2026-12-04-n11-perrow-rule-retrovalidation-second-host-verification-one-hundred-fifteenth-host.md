# 2026-12-04 n11 115th host kit 4: per-row rule retrovalidation second-host verification (audit-only)

115th long-term-lane execution, fourth kit. Audit-only (no compiler
toolchain, no git binary, direct network 403, python3 only, GitHub
via the connector API). No measurements.

## What was done

Second-host verification of the 114th kit 4 (dir:
`research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-fifteenth-host/`):

- 16/16 input git blob sha1s exact at current HEAD (16 unique),
  114th script/output md5 self-claims and the 41-line claim
  machine-checked.
- Unchanged re-execution of the 114th kit-4 script x2: both runs
  exit 0, byte-identical to the published output
  (md5 8adbc3dff56863d12b8ea438e466d788).
- TWELFTH structural variant (exact rational, Fraction core)
  reproduces the 114th's published fit lines (full 1.1229 -0.01657
  env 0.0191; history 1.1385 -0.01759 env_h 0.0192), full-fit
  replay, Theil-Sen, envelope_h jackknife, leverage,
  critical-envelope and fresh-row LOO lines; domain anchors:
  total-rule line (actual 47031503, point_h 46.98M, envelope
  [45.93M, 48.03M], falsification [44.88M, 49.08M]), per-row 9/9
  INSIDE, total INSIDE.
- NEW layers: (a) exact-rational hat matrix - trace(H) == 2
  EXACTLY as a rational identity, every h_ii in (0,1) (max
  0.1973, min 0.0435), closing the last float-route gap in the
  deletion-envelope machinery; (b) boundary-distance audit (min
  1.05e-06 over 6 anchors, threshold 1e-7).
- Negative controls A/B re-fired; new published-text controls C
  (worst 0.0110 -> 0.0120) and D (jackknife 0.0203 -> 0.0303)
  both detected by this kit's own reverifiers.

FAILURES: 0; two consecutive runs byte-identical (determinism).
Script md5 d59294ea5e4a38fdbcc7d1461568dae4, output md5
09a6fa1e918a16b7515dc16cfb551872 (39 lines).

**Standard 11x11 empty board: UNKNOWN.** 19 roots, two-stone root
{60,27}, third move {100,108}, and every closure class (12643,
13758, 14103, 16513 included) are UNKNOWN at all times. No verdict
is consumed; all rows are adoption-pending scratch; WIN/LOSS
adjudication belongs to the chain owner; nodes/wall_s are df-pn
bookkeeping. Retrospective validation of the RULES only; 9 rows is
a small sample; no measurement was made.
