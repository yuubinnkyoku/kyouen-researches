# 2026-12-04 n11 117th host kit 4: per-row rule second-host verification of the 116th kit 4

Long-term lane, 117th host execution, fourth kit of the session.
Audit-only profile identical to hosts 104-116 (no compiler, no git
binary, direct network 403, python3 only, GitHub via the connector
API). **No measurements were made. Standard 11x11 empty board:
UNKNOWN.** 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed; all rows are
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner; nodes/wall_s are df-pn bookkeeping.

## What was done

Second-host verification of the 116th host's kit 4 (per-row rule
retro-validation second-host verification):

1. 19/19 input git blob sha1 checks exact (19 unique), the 116th
   script/output md5 self-claims and the 44-line output claim
   machine-checked.
2. The 116th kit-4 script was re-executed UNCHANGED twice in-kit
   (and twice more out-of-kit during development): all runs
   byte-identical to the published output (md5
   29da21395302b41159ed12e28d39b23d).
3. Fifteenth structural variant rebuild: exact-rational
   fractions.Fraction core (state-machine CSV splitter, raw-moment
   normal equations by one-step Gaussian elimination,
   statistics.median, Decimal.ln() prec-60 ingress). The 116th
   published fit lines (full 1.1229 -0.01657 env 0.0191; history
   refit 1.1385 -0.01759 env_h 0.0192), hat-matrix line (max 0.1973,
   min 0.0435, trace re-derived EXACTLY), three-estimator line
   (Theil-Sen 1.1272 -0.01686, Siegel RM 1.1357 -0.01742) and
   total-rule line (actual 47031503, point_h 46.98M, envelope
   [45.93M, 48.03M], falsification [44.88M, 49.08M]) all match
   under print-convention string equality. Domain anchors: 36
   clean pairs, 23 clean history rows, per-row 9/9 INSIDE, total
   INSIDE.
4. New layers: exact hat-matrix + PRESS identities (dev 0 exactly,
   closing the decimal core's 1.66e-57 / 6.80e-60 tolerances);
   exact ANOVA decomposition (SST == SSR + SSE identically, R^2
   0.7126) plus a 36/36 in-sample containment identity under the
   full fit; three-estimator total-rule containment (OLS 46.98M,
   TS 46.99M, RM 46.97M all inside the falsification band
   [44.88M, 49.08M]; per-row 9/9 under all three).
5. Negative controls A/B re-fired; new published-text controls
   C/D/E/F (history-refit slope, total-rule point_h, hat-matrix
   max, full-fit slope tampers) all detected by the kit's own
   reverifier.

FAILURES: 0. The kit is deterministic (two consecutive runs
byte-identical; one run takes about 5 seconds). The 116th kit 4 is
now a two-host-verified publication.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only. The retro-validation verified here is a method check and is
not evidence about any verdict. The 11x11 empty board remains
UNKNOWN.

## Artifacts

- `research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-seventeenth-host/`
  (README, script, output, audit log)
- This log entry.
