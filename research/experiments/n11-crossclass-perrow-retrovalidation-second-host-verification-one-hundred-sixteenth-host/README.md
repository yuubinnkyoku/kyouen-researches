# n11 116th host (audit-only), kit 5: second-host verification of the 115th kit 5 (cross-class per-row transfer second-host verification)

Experiment date: 2026-12-04. Long-term lane, 116th host execution,
fifth kit of the session. Profile identical to hosts 104-115:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 115th host's kit 5 gave the cross-class per-row transfer
publication (three estimators, transfer-anchored r574 re-score,
12-cell estimator-by-row matrix) its second-host treatment. This
kit gives the 115th publication the same treatment:

1. re-verifies the 16 input git blob sha1s at current HEAD and the
   115th kit-5 script/output/audit-log md5 and line-count claims;
2. re-executes the 115th kit-5 script UNCHANGED twice - both runs
   byte-identical to the published output;
3. rebuilds all three estimators with a FOURTEENTH structural
   variant: decimal.Decimal at prec 60 (regex CSV splitting,
   centered-moment OLS, bisect-insort medians, Decimal.ln()
   ingress), then regex-parses the 115th's published fit lines,
   cross-class line, 12-cell matrix line and boundary-distance
   line under print-convention string equality;
4. re-fires the domain anchors: transfer-anchored r574 re-score
   (pred 15617269, band [15260568, 15973971], gate 15412011 ->
   INSIDE, |rel| 0.0111 = 58%), cross-class 4/4 INSIDE, worst
   |rel| 0.0109 = 57%, per-row margins 0.57x/0.09x/0.07x/0.00x;
5. adds three NEW layers and re-fires negative control A plus
   three new published-text controls.

## New robustness layers (not in the 112th-115th chain)

- **20-cell estimator-by-row verdict matrix**: all four
  cross-class rows under FIVE estimators (history, anchored,
  weighted, Theil-Sen, Siegel repeated median), decimal interval
  containment: 20/20 INSIDE - the transfer verdicts do not depend
  on the estimator (the 115th checked three estimators, 12 cells).
- **Minimum-slack audit**: the normalized distance from every
  cell's gate value to the nearer band edge; the closest cell to a
  verdict flip still retains 0.3913 of its half-width as slack.
- **Rounding-boundary distance audit** under the decimal core:
  min 1.05e-06 over the 11 print-convention anchors (threshold
  1e-7), matching the 115th's published value.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 115th kit 5 is now two-host verified.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only; the transfer validation verified here is a cross-class
TRANSFER validation of the per-row rule on published bytes, not
evidence about any verdict. Four rows is a small sample; r574 is a
single above-cap-third test point; the rules' misfire probability
on the battery is not bounded by this kit. No measurement was
made. The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-sixteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `6212f0e35ff502da3b47329d7bdd9db8`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
