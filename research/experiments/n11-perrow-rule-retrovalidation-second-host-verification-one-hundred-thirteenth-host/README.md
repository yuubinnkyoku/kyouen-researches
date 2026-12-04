# n11 113th host (audit-only), kit 4: second-host verification of the 112th kit 5 (per-row rule + total rule retro-validation)

Experiment date: 2026-12-04. Long-term lane, 113th host execution,
fourth kit of the session. Profile identical to hosts 104-112:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 112th host's kit 5 retrospectively validated the two
REGISTERED scoring rules of the 12643 class (the per-row conditional
band `gate in fit(t) +/- env*t` and the decisive-subset total band
with falsification at 2x) on the published 95th-to-97th wave
structure: refit on the 23 clean 95th-wave pairs only, replay both
rules against the 9 fresh 97th-wave rows (9/9 INSIDE, worst |rel|
0.0116 = 61% of envelope_h; actual 47,031,503 inside the envelope
band [45.93M, 48.03M] and not falsified). This kit gives that
retro-validation the second-host treatment:

1. re-verifies the 8 input git blob sha1s at current HEAD;
2. re-executes the 112th kit-5 script UNCHANGED twice - both runs
   byte-identical to the published output (md5
   556e6f6311591b0fcb0c1bf4df4fa329, exit 0);
3. rebuilds the retro-validation with a SIXTH structural variant
   (manual comma parsing; centered-sum OLS; an algebraic-deletion
   leave-one-out envelope computed from running sums instead of
   per-fold refits; a squared-difference form of the band test) and
   regex-parses the PUBLISHED output text with NO numeric
   tolerances: every published number is required to match the
   variant under the SAME print convention (exact string equality
   of the formatted value) - both fit lines, the drift line, all
   9 per-row lines field-by-field (t, gate, pred, band endpoints,
   IN/OUT verdict, |rel|), the 9/9 summary, the total-rule line
   (actual 47,031,503; point_h 46.98M; envelope [45.93M, 48.03M];
   falsification [44.88M, 49.08M]) and the reference band;
4. re-fires the negative controls A/B/C under variant code, again
   matching the published control numbers by string equality.

## New robustness layers (not in the 112th chain)

- **Full-fit replay** (honestly noted in-sample for the fit, since
  the fresh rows sit inside the 36-pair pool): 9/9 INSIDE, worst
  |rel| 0.0110 = 58% of env; total point 47.00M, band
  [45.96M, 48.04M], actual 47.03M INSIDE.
- **Theil-Sen history refit** (median of 253 pairwise slopes; no
  OLS anywhere): fit 1.1272/-0.01686; 9/9 INSIDE, worst |rel|
  0.0113 = 59% of envelope_h; total point 46.99M, actual INSIDE.
  The per-row verdicts do not depend on the least-squares
  estimator.
- **envelope_h jackknife** (23 leave-one-history-out refits, each
  replaying both rules): env_h range [0.0143, 0.0203] around
  env_h 0.0192; row-verdict flips 0/23, total-verdict flips 0/23.
  Both registered rules are stable under every single history
  deletion.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 112th kit 5's retro-validation is now
two-host verified.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only; it validates the RULES' out-of-sample credibility on the one
published wave-to-wave test and is not evidence about any verdict.
9 rows is a small sample. The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-perrow-rule-retrovalidation-second-host-verification-one-hundred-thirteenth-host/scripts/perrow-rule-retrovalidation-second-host-verification-one-hundred-thirteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `a86b4e1bd75d38c6fd3ec5cd5b297114`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
