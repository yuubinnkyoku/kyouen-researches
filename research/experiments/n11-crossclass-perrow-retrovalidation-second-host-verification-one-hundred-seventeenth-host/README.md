# n11 117th host (audit-only), kit 5: second-host verification of the 116th kit 5 (cross-class per-row transfer second-host verification)

Experiment date: 2026-12-04. Long-term lane, 117th host execution,
fifth kit of the session. Profile identical to hosts 104-116:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 116th host's kit 5 verified the 115th cross-class per-row
transfer publication (four fits, 20-cell estimator-by-row matrix,
minimum-slack audit). This kit gives that publication the same
second-host treatment:

1. re-verifies the 16 input git blob sha1s (16 unique) at current
   HEAD, the 116th kit-5 script/output/audit-log blobs (19 checks,
   19 unique), and the 116th script/output md5 and 46-line output
   claims;
2. re-executes the 116th kit-5 script UNCHANGED twice - both runs
   byte-identical to the published output;
3. rebuilds all four fits with a FIFTEENTH structural variant,
   exact-rational fractions.Fraction core (state-machine CSV
   splitter, raw-moment elimination OLS/WLS, statistics.median,
   Decimal.ln() prec-60 ingress), and regex-parses the 116th's
   published text under print-convention string equality (fit
   lines, cross-class line, 20-cell matrix count, boundary line);
4. adds three NEW layers and re-fires the negative control plus
   four new published-text controls.

## New robustness layers (not in the 112th-116th chain)

- **Exact hat-matrix + PRESS identities for BOTH the anchored refit
  (26 rows) and the 1/third-weighted WLS refit (23 rows)**: over the
  rationals each diagonal sum equals 2 EXACTLY (dev 0) and the
  leave-one-out refit residual equals resid_i/(1-h_ii) EXACTLY for
  every row (max dev 0). The WLS identities are new to the chain.
- **24-cell estimator-by-row verdict matrix**: adding the FULL
  36-pair OLS as a SIXTH estimator keeps all four cross-class rows
  INSIDE (24/24), with an extended minimum-slack of 0.3590.
- **Exact minimum-slack re-derivation**: the 116th's 20-cell
  minimum-slack value 0.3913 reproduced exactly over the rationals.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 116th kit 5 is now two-host verified.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only; the transfer validation verified here is a cross-class
TRANSFER validation of the per-row rule on published bytes, not
evidence about any verdict. No measurement was made. The 11x11
empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-seventeenth-host/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-seventeenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `2c6357584293ce08e824568bd4f6e2f1`), deterministic across
runs (one run takes about 5 seconds). Session verifications are
recorded in `output/audit-logs.txt`.
