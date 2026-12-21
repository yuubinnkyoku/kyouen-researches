# 2026-12-04 n11 112th host kit 4 (audit-only): retrospective out-of-sample validation of kit 3's exchangeability method on the 95th-to-97th wave data

Host: 112th long-term-lane execution, fourth kit of the session.
Audit-only profile (no compiler toolchain, no git binary, direct
network 403, python3 only, GitHub via the connector API).
Session-start HEAD `cc205fd2`; kit 1 at `c50cb407`; kit 2 at
`d89bd1df`; kit 3 at `8a84804f`.

**Epistemic state (unchanged): standard 11x11 empty board UNKNOWN. 19
roots, two-stone root {60,27}, third move {100,108}, and every closure
class (12643, 13758, 14103, 16513 included) are UNKNOWN at all times.
No verdict consumed, all rows adoption-pending scratch, WIN/LOSS
adjudication belongs to the chain owner, nodes/wall_s are df-pn
bookkeeping.**

## What was done

Kit 3 pre-registered a distributional band for the 529-544
model-expected total by treating the 15 unknown thirds as
exchangeable draws from the 37-row 12643 class history. That
assumption is falsifiable by the future measurement - and it can
also be tested TODAY on published data, because the class history
was itself measured in two waves: the 95th host measured rows
492-519 (28 rows) first, and the 97th host then measured rows
520-528 (9 rows) as fresh, never-measured rows. Kit 4 replays kit
3's method with history = 492-519 and "fresh" = 520-528, published
as
`research/experiments/n11-exchangeability-retrovalidation-one-hundred-twelfth-host/`
(script md5 `8bc2cc65`, output md5 `af3eb637`, deterministic,
FAILURES: 0):

1. **Input integrity**: 8/8 git blob sha1 checks (subset of the
   111th fetch-back list; recovered premeasure connector-corroborated
   by kit 3). Model rebuilt from raws (OLS 1.1229/-0.01657); k18
   closure re-verified.
2. **Waves cross-anchored**: history = 95th rows 492-519 (28 thirds,
   capped rows at 30M A/B node-identical); fresh = 97th rows 520-528
   (9 thirds, all clean, pair-verified, node-identical to the
   recovered premeasure on all 9 rows).
3. **Retro-prediction vs actual**: 9 draws with replacement from the
   28-row history, 2000 trials, three RNG algorithms. P5-P95
   [38.2M, 78.7M] (MT; LCG64 [36.9M, 78.7M], SplitMix64
   [37.8M, 80.4M]); P0.5-P99.5 [29.0M, 90.6M] (MT). **Actual (97th
   wave) 47.00M: INSIDE the P5-P95 band under all three RNG
   algorithms**, at percentile 21 of the MT retro-prediction
   distribution (the 97th wave was slightly easier than the history
   median; fresh quantile positions 0.14-0.75).
4. **Retro cap-count**: history p(>15M) = 0.1786; X ~ Binomial(9, p),
   P(X>=4) = 0.0600; actual capped rows among 520-528 = 0 - the
   [0, 3] band holds.
5. **Negative controls**: A (x10 tampered fresh third moves the total
   beyond the retro P99.5 - detection power at digit-error scale), B
   (dropping the history max moves the P5 endpoint - the bootstrap
   reads the history bytes) both fire.

## What this does and does not mean

This validates the METHOD (the exchangeability bootstrap), not the
529-544 prediction itself: the band has out-of-sample credibility on
the one published wave-to-wave test the 12643 class affords. It does
not measure anything new and does not consume any verdict. The 11x11
empty board remains UNKNOWN.

## Next candidates (measurement host pending, run order unchanged)

1. 529-544 measurement (12643 completion; r529 checkpoint 10,897,398;
   exchangeability band [67.5M, 143.3M] - method now retro-validated;
   cap-count band [0, 5]).
2. 13758 gate battery 50 rows (r580 checkpoint; total band
   [244.6M, 255.7M], falsification [239.1M, 261.3M]).
3. 14103 WIN 11 rows (total band [113.4M, 118.6M], falsification
   [110.8M, 121.2M]).
4. 14103 LOSS + fresh 648/650 (40-row total band [236.8M, 247.6M],
   falsification [231.4M, 253.0M]).
5. 16513 651-703 (108th total [264M, 414M]; >414M falsifies the
   transcription).

**Standard 11x11 empty board: UNKNOWN. No verdict is consumed; all
rows are adoption-pending scratch; WIN/LOSS adjudication belongs to
the chain owner; nodes/wall_s are df-pn bookkeeping.**
