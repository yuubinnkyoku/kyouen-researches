# n11 113th host (audit-only), kit 5: second-host verification of the 112th kit 6 (cross-class per-row transfer retro-validation)

Experiment date: 2026-12-04. Long-term lane, 113th host execution,
fifth kit of the session. Profile identical to hosts 104-112:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 112th host's kit 6 scored the four published 13758-class gate
rows (r580 contemporaneous cross-class; r574/r582/r585 later-wave
winrows, r574 an above-cap-third 30M-budget row) against the same
history-only instrument as kit 5 (23 clean 95th-wave 12643 pairs,
OLS 1.1385/-0.01759, envelope_h 0.0192): 4/4 INSIDE, worst |rel|
0.0109 = 57% of envelope_h; the registered full-fit reference bands
also hold; the r580 checkpoint cross-reference reproduces. This kit
gives that transfer retro-validation the second-host treatment:

1. re-verifies the 8 input git blob sha1s at current HEAD;
2. re-executes the 112th kit-6 script UNCHANGED twice - both runs
   byte-identical to the published output (md5
   a4f78ae72c7fd3ff28b471372c7d0755, exit 0);
3. rebuilds the retro-validation with a SIXTH structural variant
   (manual comma parsing; centered-sum OLS; an algebraic-deletion
   leave-one-out envelope computed from running sums instead of
   per-fold refits; a squared-difference form of the band test) and
   regex-parses the PUBLISHED output text with NO numeric
   tolerances: every published number must match the variant under
   the SAME print convention (exact string equality of the
   formatted value) - both fit lines, all four cross-class per-row
   lines field-by-field, the 4/4 summary, the r574 above-cap note,
   the four full-fit reference bands, the r580 checkpoint line
   (predicts 2208151 vs measured 2208019, +132 = +0.006%) and the
   control-B refit numbers;
4. re-fires the negative controls A/B/C under variant code.

## New robustness layers (not in the 112th chain)

- **Pool-membership and extrapolation map**: r574 is the only pure
  out-of-pool prediction target (third 18,493,080 > 15M cap) and
  extrapolates to log-position 1.139, i.e. 13.9% beyond the clean
  history log-range; r580/r582/r585 sit inside the history
  log-range (positions 0.146/0.717/0.329) and are in-sample only
  for the full 36-pair fit. The transfer evidence structure is now
  explicit rather than implicit.
- **Theil-Sen history refit** (median of 253 pairwise slopes; no
  OLS anywhere): 1.1272/-0.01686; 4/4 INSIDE, worst |rel| 0.0117 =
  61% of envelope_h. The cross-class verdicts do not depend on the
  least-squares estimator.
- **envelope_h jackknife** (23 leave-one-history-out refits, each
  replaying the 4-row test): env_h range [0.0143, 0.0203] around
  env_h 0.0192; cross-class verdict flips 0/23.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 112th kit 6's transfer retro-validation is
now two-host verified.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only; it validates the per-row rule's TRANSFER credibility on four
published rows and is not evidence about any verdict. Four rows is
a small sample; r574 is a single above-cap-third test point; the
rules' misfire probability on the battery is not bounded by this
kit. The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-crossclass-perrow-retrovalidation-second-host-verification-one-hundred-thirteenth-host/scripts/crossclass-perrow-retrovalidation-second-host-verification-one-hundred-thirteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `7c84886774b0b72a1042b63c6971cd2b`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
