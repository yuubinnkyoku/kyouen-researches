# n11 115th host (audit-only), kit 6: second-host verification of the 114th kit 6 (RNG-algorithm robustness second-host verification)

Experiment date: 2026-12-04. Long-term lane, 115th host execution,
sixth kit of the session. Profile identical to hosts 104-114:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 114th host's kit 6 verified the 113th RNG-algorithm
robustness publication (seed/method sweep, LCG64/SplitMix64/
xorshift64/xoroshiro128** generators, trial-count and
index-subset stability, decision stability, pool-LOO,
legal-conditioned model). This kit gives that publication the
same second-host treatment:

1. re-verifies the 40-entry input git blob tree at current HEAD
   and the 114th kit-6 script/output md5 and line-count claims;
2. re-executes the 114th kit-6 script UNCHANGED twice - both
   runs byte-identical to the published output (the 113th kit-6
   and 112th kit-1 scripts thereby re-executed again, all
   byte-identical);
3. re-derives every published line with a THIRTEENTH structural
   variant (csv.reader parsing, Householder-QR OLS, quickselect
   median, exact-Fraction weighted quantiles, math.fsum);
4. adds four new robustness layers and re-fires the negative
   controls plus two new published-text controls.

## New robustness layers (not in the 112th/113th/114th chain)

- **xoshiro256++** as a fifth non-Mersenne-Twister generator:
  TS-in-CI True, battery q95 12.892M, total CI [321.9M, 324.1M].
- **Exact-rational envelopes**: LOO 0.0191147529 and
  leave-two-out 0.0197344434 via 36 + 630 exact Fraction refits
  (float ingress ln() only), matching the published 0.0191/0.0197.
- **Ten-stream cross-generator battery-q95 dispersion**: range
  [12.888M, 12.893M], spread 0.0047M, every stream >= 2.107M
  below the 15M cap - generator choice moves the battery
  statistic 447x less than the decision margin.
- **Boundary-distance audit**: min 4.82e-07 over 17 anchors,
  3.95e-04 over the 606 ledger cells (both > 1e-7).

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 114th kit 6 is now two-host verified.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness
layers only; the robustness results qualify the published
planning predictions (battery q95, total CI, decision stability),
not any verdict. No measurement was made. The 11x11 empty board
remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-fifteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `85f52e9830a392806cbb39b3e49e65f5`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
