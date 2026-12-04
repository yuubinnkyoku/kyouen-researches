# n11 112th host (audit-only), kit 4: retrospective out-of-sample validation of kit 3's exchangeability method

Experiment date: 2026-12-04. Long-term lane, 112th host execution,
fourth kit of the session. Profile identical to hosts 104-111:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

Kit 3 pre-registered a distributional band for the 529-544
model-expected total by treating the 15 unknown thirds as
exchangeable draws from the 37-row 12643 class history. That
assumption is falsifiable by the future measurement - but it can
also be tested TODAY on published data, because the class history
was itself measured in two waves: the 95th host measured rows
492-519 (28 rows) first, and the 97th host then measured rows
520-528 (9 rows) as fresh, never-measured rows. This kit replays
kit 3's method with history = 492-519 and "fresh" = 520-528: the
band is computed from 95th-wave data only, and the 97th-wave
actuals play the role the 529-544 actuals will play later. The
97th-wave measurement predates this analysis, so this is a
legitimate retrospective out-of-sample test of the METHOD.

## Result (FAILURES: 0, deterministic)

- Retro-prediction (9 draws with replacement from the 28-row
  history, 2000 trials, three RNG algorithms) for the 9-row
  model-expected total: P5-P95 [38.2M, 78.7M] (MT; LCG64
  [36.9M, 78.7M], SplitMix64 [37.8M, 80.4M]); P0.5-P99.5
  [29.0M, 90.6M] (MT).
- **Actual (97th wave): 47.00M - INSIDE the P5-P95 band under
  all three RNG algorithms**, at percentile 21 of the MT
  retro-prediction distribution (below the median: the 97th wave
  was slightly easier than the history median, well within the
  band).
- Retro cap-count: history p(>15M) = 0.1786; X ~ Binomial(9, p),
  P(X>=4) = 0.0600; actual capped rows among 520-528 = 0 - the
  [0, 3] band holds.
- Negative controls: A (a x10 tampered fresh third moves the
  total beyond the retro P99.5 - the band has detection power),
  B (dropping the history max moves the P5 endpoint - the
  bootstrap reads the history bytes) both fire.
- Input integrity: 8/8 git blob sha1 checks; model rebuilt from
  raws (OLS 1.1229/-0.01657); the 97th-wave thirds are
  cross-anchored against the recovered premeasure on all 9 rows.

## What this does and does not mean

This validates the METHOD (the exchangeability bootstrap), not
the 529-544 prediction itself: it shows the band has out-of-sample
credibility on the one published wave-to-wave test the 12643
class affords. It does not measure anything new, does not consume
any verdict, and does not make the 529-544 pre-registration more
likely to hold. The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-exchangeability-retrovalidation-one-hundred-twelfth-host/scripts/exchangeability-retrovalidation-one-hundred-twelfth-host.py <repo_root>
```

Output: `output/exchangeability-retrovalidation.txt` (md5
`af3eb63793262a5078f44ad7b99a4d09`), deterministic across runs.
Session verifications are recorded in `output/audit-logs.txt`.
