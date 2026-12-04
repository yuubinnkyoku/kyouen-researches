# n11 114th host (audit-only), kit 3: second-host verification of the 113th kit 3 (exchangeability retro-validation)

Experiment date: 2026-12-04. Long-term lane, 114th host execution,
third kit of the session. Profile identical to hosts 104-113:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 113th host's kit 3 verified the 112th kit-4 retro-validation of
the exchangeability method (history = 95th-wave rows 492-519,
fresh = 97th-wave rows 520-528; actual 9-row model-expected total
47.00M inside the retro-prediction band under MT/LCG64/SplitMix64,
percentile 21, retro cap-count [0, 3] holds) and added the
xorshift64 / MT-5000 / exact-Fraction layers. This kit gives that
publication the same second-host treatment:

1. re-verifies 13 git blob sha1s at current HEAD and the published
   md5s (113th script ffbe1e1e..., 113th output 7a587b06...,
   112th output af3eb637...);
2. re-executes the 113th kit-3 script UNCHANGED twice - both runs
   byte-identical to the published output;
3. rebuilds the analysis with an EIGHTH structural variant
   (regex-tokenized parsing; Kahan-compensated covariance-form OLS;
   exact-Fraction interpolated quantile; Decimal binomial tail) and
   regex-parses BOTH published texts, comparing every printed
   number;
4. adds four NEW robustness layers and re-fires the negative
   controls A/B plus two new published-text controls C/D.

## New robustness layers (not in the 112th/113th chain)

- **Fifth RNG xoshiro256** (splitmix64-seeded): P5 36.8M / P95
  79.5M / P0.5 28.9M / P99.5 91.6M -> actual 47.00M INSIDE. The
  retro verdict now holds under five independent generator
  families.
- **History leave-one-out retro sensitivity**: 28 refits (each
  dropping one history row); refit P5 range [35.3M, 39.6M], P95
  range [74.7M, 82.0M]; the actual stays inside every refit's core
  band (28/28).
- **Percentile-rank stability**: actual at percentiles 21.6 / 20.9
  / 20.8 / 21.5 for trial counts 1000/2000/5000/10000 (spread 0.8).
- **Decimal cross-check**: P(X>=4) in 60-digit Decimal agrees with
  the published exact Fraction 22663900625/377801998336 to 1e-12.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 113th kit 3 is now two-host verified, and the
112th kit-4 retro-validation is re-confirmed on a third host.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only; it validates the METHOD's out-of-sample credibility and is
not evidence about any verdict. No measurement was made. The 11x11
empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-fourteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `ec673d89fa005876a36798da4f4747eb`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
