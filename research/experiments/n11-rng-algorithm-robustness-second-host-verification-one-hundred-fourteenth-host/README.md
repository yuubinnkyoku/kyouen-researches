# n11 114th host (audit-only), kit 6: second-host verification of the 113th kit 6 (RNG-algorithm robustness second-host verification)

Experiment date: 2026-12-04. Long-term lane, 114th host execution,
sixth kit of the session. Profile identical to hosts 104-113:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 113th host's kit 6 verified the 112th kit-1 RNG-algorithm
robustness publication (LCG64/SplitMix64 non-MT generators,
LCG@5000 trial-count stability) and added the xorshift64 third
generator, SplitMix64@5000, and seed-110 half-split layers. This
kit gives that publication the same second-host treatment:

1. re-verifies 29 fetch-back git blob sha1s plus 8 kit-chain blobs
   at current HEAD, and the published md5s of the whole 111th ->
   112th -> 113th chain;
2. re-executes the 113th kit-6 script UNCHANGED twice - both runs
   byte-identical to the published output (the 112th kit-1 script
   thereby re-executed 4 more times, all byte-identical: the 112th
   kit 1 is now re-confirmed on a third host);
3. rebuilds the analysis with an ELEVENTH structural variant
   (bytes-level comma splitting; Givens-rotation OLS; per-fold
   refit LOO/leave-two-out envelopes; statistics.quantiles
   inclusive-method quantiles; two-heap streaming medians) and
   regex-parses the 113th's published text under the chain's own
   tolerance convention;
4. adds four NEW robustness layers and re-fires the negative
   controls A-F plus a new published-text control G.

## New robustness layers (not in the 112th/113th chain)

- **xoroshiro128\*\*** as a fourth non-MT generator (2000 trials):
  every decision-relevant conclusion holds (TS-in-CI True, q05
  23.57/16.89/15.64M, q95 14.91/14.86M, battery q95 12.889M, total
  CI [321.9M, 324.1M]).
- **xorshift64 at 5000 trials**: trial-count stability now checked
  for all three non-MT generators of the 113th kit; conclusions
  unchanged (battery q95 12.892M).
- **seed-110 odd/even interleave split**: a different partition
  than the 113th's first/last half-split; each 1000-trial half
  independently keeps every decision conclusion (battery q95
  12.893M / 12.887M).
- **Nine-stream cross-generator battery-q95 dispersion**: MT
  110/111/202/303c/111c, LCG64, SplitMix64, xorshift64,
  xoroshiro128\*\* span [12.888M, 12.893M] (spread 0.0047M) while
  every stream sits at least 2.107M below the 15M cap - generator
  choice moves the battery statistic 447x less than the decision
  margin. The battery conclusion is not a generator artifact.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 113th kit 6 is now two-host verified, and the
112th kit-1 RNG-algorithm robustness publication is re-confirmed
on a third host.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only; the results qualify the published planning predictions and
are not evidence about any verdict. No measurement was made. The
11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fourteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `509e95902f5a476f60cf222a6bdea3ec`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
