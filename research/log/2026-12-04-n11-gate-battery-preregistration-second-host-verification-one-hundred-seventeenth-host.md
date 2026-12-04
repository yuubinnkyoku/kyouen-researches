# 2026-12-04 n11 117th host kit 1: gate-battery second-host verification of the 116th kit 1

Long-term lane, 117th host execution, first kit of the session.
Audit-only profile identical to hosts 104-116 (no compiler, no git
binary, direct network 403, python3 only, GitHub via the connector
API). **No measurements were made. Standard 11x11 empty board:
UNKNOWN.** 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed; all rows are
adoption-pending scratch; WIN/LOSS adjudication belongs to the
chain owner; nodes/wall_s are df-pn bookkeeping.

## What was done

Second-host verification of the 116th host's kit 1
(gate-battery pre-registration second-host verification):

1. 27/27 input git blob sha1 checks exact (26 unique; r580/r628
   byte-identical), the 116th script/output md5 self-claims and
   the 37-line output claim machine-checked.
2. The 116th kit-1 script was re-executed UNCHANGED twice in-kit
   (and twice more out-of-kit): all runs byte-identical to the
   published output (md5 75ab747facd2000dacc1eda063f7f65d); each
   run re-fires the 115th/114th/113th/112th chains once more.
3. Fifteenth structural variant rebuild: exact-rational
   fractions.Fraction core (state-machine CSV splitter,
   raw-moment normal equations by one-step Gaussian elimination,
   statistics.median, Decimal.ln() prec-60 ingress). The 116th
   published model line reproduced under print-convention string
   equality (OLS 1.1229 -0.01657, exact TS 1.1195 -0.01634, LOO
   env 0.0191, exact Siegel RM 1.1286 -0.01696), the three PCG32
   CI lines, the dev-matrix line and the boundary-distance line
   all match. Domain anchors: 50/11/40 row sets, 4-artifact
   keys/legals/basis 0 mismatch, notes 51/51, ledger pred_gate
   101/101.
4. New layers: SplitMix64 ninth generator (fit-CI [249.50M,
   250.81M], [115.41M, 116.52M], [241.34M, 242.93M]; devs vs
   published MT 0.022M/0.016M/0.009M, all inside the bands);
   five-generator CI-midpoint dispersion (15 midpoints, max
   spread 0.024M); rounding-boundary audit (min 6.91e-07, above
   the 1e-7 threshold, matching the published value).
5. Negative controls A/B/C re-fired; new published-text controls
   D/E/F/G (PCG32 CI endpoint, dev-matrix max, model-line
   intercept, boundary-distance min tampers) all detected by the
   kit's own reverifier.

FAILURES: 0. The kit is deterministic (two consecutive runs
byte-identical; one run takes about 3.5 minutes). The 116th kit 1
is now a two-host-verified publication.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only. The pre-registrations verified here are falsifiable planning
predictions and are not evidence about any verdict. The 11x11
empty board remains UNKNOWN.

## Artifacts

- `research/experiments/n11-gate-battery-preregistration-second-host-verification-one-hundred-seventeenth-host/`
  (README, script, output, audit log)
- This log entry.
