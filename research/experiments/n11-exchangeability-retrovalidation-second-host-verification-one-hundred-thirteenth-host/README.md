# n11 113th host (audit-only), kit 3: second-host verification of the 112th kit 4 (exchangeability retro-validation)

Experiment date: 2026-12-04. Long-term lane, 113th host execution,
third kit of the session. Profile identical to hosts 104-112:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 112th host's kit 4 validated the exchangeability-band METHOD
retrospectively on the published 95th-to-97th wave structure of
class 12643 (history 492-519 predicts the 9 fresh rows 520-528;
actual 47.00M inside P5-P95 [38.2M, 78.7M] under all three RNGs;
retro cap-count [0,3] holds). This kit gives that retro-validation
the second-host treatment:

1. re-verifies the 8 input git blob sha1s at current HEAD;
2. re-executes the 112th kit-4 script UNCHANGED twice - both runs
   byte-identical to the published output (md5
   af3eb63793262a5078f44ad7b99a4d09, exit 0);
3. rebuilds the retro-validation with a SIXTH structural variant
   (manual comma parsing; centered-sum OLS; a differently-expressed
   quantile; an exact-Fraction binomial tail) and regex-parses the
   PUBLISHED output text (no hardcoding): history stats, the
   actual 47.00M total, the fresh-thirds sum 54,514,975, the nine
   quantile positions, all three RNG band lines with their INSIDE
   verdicts, the percentile-21 note, and the retro cap-count
   (p=0.1786, P(X>=4)=0.0600, actual 0);
4. re-fires the negative controls A/B under variant code.

## New robustness layers (not in the 112th chain)

- **Fourth RNG (xorshift64)**: retro band P5 36.8M / P95 79.2M /
  P0.5 28.4M / P99.5 92.2M - the actual 47.00M is INSIDE here too;
  the retro verdict is not an artifact of the three published
  generators.
- **MT trial-count sensitivity (5000 vs 2000 trials)**: P5/P95
  endpoints shift 0.81M, tail 0.24M; the actual stays inside.
- **Exact-Fraction binomial tail**: P(X>=4) =
  22663900625/377801998336 ~= 0.059989, reproducing the published
  float 0.0600 to print precision.

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 112th kit 4's retro-validation is now
two-host verified.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only; it validates a METHOD's out-of-sample credibility and is
not evidence about any verdict. The 11x11 empty board remains
UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-thirteenth-host/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-thirteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `7a587b061213c20840f554c55f54ee90`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
