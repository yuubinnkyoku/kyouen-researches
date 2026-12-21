# 2026-12-04 n11 117th host kit 5: cross-class per-row transfer second-host verification of the 116th kit 5

Long-term lane, 117th host execution, fifth kit of the session.
Audit-only profile identical to hosts 104-116 (no compiler, no git
binary, direct network 403, python3 only, GitHub via the connector
API). **No measurements were made. Standard 11x11 empty board:
UNKNOWN.** 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed; all rows are
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner; nodes/wall_s are df-pn bookkeeping.

## What was done

Second-host verification of the 116th host's kit 5 (cross-class
per-row transfer second-host verification):

1. 19/19 input git blob sha1 checks exact (19 unique), the 116th
   script/output md5 self-claims and the 46-line output claim
   machine-checked.
2. The 116th kit-5 script was re-executed UNCHANGED twice in-kit
   (and twice more out-of-kit during development): all runs
   byte-identical to the published output (md5
   6212f0e35ff502da3b47329d7bdd9db8). Two missing chain inputs
   (the 114th crossclass script/output/audit-log) had to be
   re-fetched from the repo before the cascade would run; their
   blob sha1s match the 115th kit-5's claims.
3. Fifteenth structural variant rebuild: exact-rational
   fractions.Fraction core (state-machine CSV splitter, raw-moment
   normal equations by one-step Gaussian elimination for both OLS
   and WLS, statistics.median, Decimal.ln() prec-60 ingress). The
   116th published fit lines (full 1.1229 -0.01657 env 0.0191;
   history refit 1.1385 -0.01759 env_h 0.0192; anchored refit
   1.1375 -0.01751 env 0.0193; weighted refit 1.1452 -0.01802),
   cross-class line (worst |rel| 0.0109 = 57% of envelope_h;
   margins r574 0.57x / r582 0.09x / r585 0.07x / r580 0.00x),
   20-cell matrix count (20/20 INSIDE) and boundary-distance line
   (min 1.05e-06) all match under print-convention string equality.
   Domain anchors: transfer-anchored r574 re-score (pred 15617269,
   band [15260568, 15973971], gate 15412011 INSIDE, |rel| 0.0111 =
   58%), cross-class 4/4 INSIDE under the history refit.
4. New layers: exact hat-matrix + PRESS identities for BOTH the
   anchored refit (26 rows) and the 1/third-weighted WLS refit (23
   rows) - trace == 2 EXACTLY and PRESS dev 0 over the rationals
   (the WLS identities are new to the chain); a 24-cell
   estimator-by-row matrix adding the FULL 36-pair OLS as a sixth
   estimator (24/24 INSIDE, extended min-slack 0.3590); the 116th
   20-cell minimum-slack value 0.3913 re-derived exactly.
5. Negative control A re-fired; new published-text controls B/C/D/E
   (r574 margin, weighted slope, 20/20 matrix count, minimum-slack
   tampers) all detected by the kit's own reverifier.

FAILURES: 0. The kit is deterministic (two consecutive runs
byte-identical; one run takes about 5 seconds). The 116th kit 5 is
now a two-host-verified publication.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only. The transfer validation verified here is a cross-class
TRANSFER validation of the per-row rule on published bytes, not
evidence about any verdict. The 11x11 empty board remains UNKNOWN.

## Artifacts

- `research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-seventeenth-host/`
  (README, script, output, audit log)
- This log entry.
