# n11 114th host (audit-only), kit 5: second-host verification of the 113th kit 5 (cross-class per-row transfer retro-validation)

Experiment date: 2026-12-04. Long-term lane, 114th host execution,
fifth kit of the session. Profile identical to hosts 104-113:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 113th host's kit 5 verified the 112th kit-6 cross-class
transfer retro-validation (the 12643-fit per-row instrument scored
against the four published 13758-class gate rows r580/r574/r582/
r585; 4/4 INSIDE with worst |rel| 0.0109 = 57% of envelope_h; r574
the only pure out-of-pool prediction target) and added the
pool/extrapolation map, Theil-Sen, and envelope_h-jackknife
layers. This kit gives that publication the same second-host
treatment:

1. re-verifies 13 git blob sha1s at current HEAD and the
   published md5s;
2. re-executes the 113th kit-5 script UNCHANGED twice - both runs
   byte-identical to the published output;
3. rebuilds the analysis with a TENTH structural variant
   (regex-tokenized parsing; raw-moment normal-equation OLS;
   adjugate-inverse leverage LOO; midpoint-margin band test) and
   regex-parses BOTH published texts under exact print-convention
   string equality (no numeric tolerances);
4. adds three NEW robustness layers and re-fires the negative
   controls A/B/C plus two new published-text controls D/E.

## New robustness layers (not in the 112th/113th chain)

- **Transfer-anchored refit**: the three in-pool cross-class rows
  join the 23-pair history (26 pairs); the anchored instrument
  (1.1375/-0.01751, env 0.0193) still scores r574 INSIDE
  (|rel| 0.0111 = 58% of the anchored envelope). The
  extrapolation verdict does not depend on excluding same-class
  rows from the fit.
- **Critical-envelope-scale margin**: the per-row rule holds down
  to 0.57x envelope_h on r574, 0.09x on r582, 0.07x on r585,
  0.003x on r580; at 0.5x envelope_h the rule already catches 1/4
  rows. The cross-class band is not vacuous.
- **Weighted-OLS history refit** (weights 1/third,
  variance-stabilizing): 1.1452/-0.01802; 4/4 INSIDE, worst
  0.0102 = 53% of envelope_h.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 113th kit 5 is now two-host verified, and the
112th kit-6 cross-class transfer retro-validation is re-confirmed
on a third host.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only; it validates the per-row rule's cross-class TRANSFER
credibility and is not evidence about any verdict. No measurement
was made. The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `1932675b29bb643604a64d97fb74d986`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
