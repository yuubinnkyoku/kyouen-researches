# n11 113th host (audit-only), kit 6: second-host verification of the 112th kit 1 (111th-kit reverification + RNG-algorithm robustness)

Experiment date: 2026-12-04. Long-term lane, 113th host execution,
sixth kit of the session. Profile identical to hosts 104-112:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 112th host's kit 1 verified the 111th kit (estimator/RNG
robustness of the 36-pair ratio model and every planning number
derived from it) and added RNG-ALGORITHM robustness (LCG64,
SplitMix64, LCG@5000). This kit gives that publication the
second-host treatment:

1. re-verifies the 111th kit identity md5s (against both the 111th
   audit-log claims and the 112th's published [0] line) and all 29
   fetch-back input git blob sha1s (26 unique blobs as published);
2. re-executes the 112th kit-1 script UNCHANGED twice - both runs
   byte-identical to the published output (md5
   ea02dc338d39e577b0e733eab4a21aed, exit 0);
3. rebuilds the whole analysis with a SIXTH structural variant
   (manual comma parsing; centered-sum OLS; algebraic-deletion
   leave-one-out AND leave-two-out envelopes from running sums; a
   step-form i/j/w quantile; statistics.median for the Theil-Sen
   slopes) and re-derives every number the 112th published,
   regex-parsed from the 112th's output text: k18 closure, the
   36-pair OLS 1.1229/-0.01657 and LOO envelope 0.0191, the
   606-cell ledger anchor, Theil-Sen 1.1195/-0.01634, the
   leave-two-out envelope 0.0197, the seed-110 bootstrap CIs
   (a in [1.0831, 1.1649], b in [-0.01938, -0.01390]), all five
   seed/method sweep lines, the LCG64/SplitMix64/LCG@5000 lines,
   decision stability (r608/611/617 STABLE, r616/644 borderline
   RETAINED, battery max 12.83M, 16513 total 323.1M, fit-CI
   [321.9M, 324.1M]), pool-LOO worst move 6.68M (2.068%), the
   legal-conditioned model (OLS 10.1246/0.06146, lc80 0.849, TS
   10.3868/0.05734, shifts 0.129/0.082) and the negative controls;
4. re-fires the negative controls A-F under variant code.

Comparison discipline: the published RNG-derived numbers are order
statistics of 2000-trial streams whose per-trial fits differ in
the last ulps across OLS implementations, so this kit uses the SAME
tolerance convention the 112th itself published; no tolerance was
adjusted after seeing a comparison.

## New robustness layers (not in the 112th chain)

- **xorshift64** (third non-MT generator, 2000 trials): TS-in-CI
  True, q05 23.57/16.89/15.64M, q95 14.91/14.86M, battery q95
  12.891M, total CI [321.9M, 324.1M] - every conclusion unchanged.
- **SplitMix64 at 5000 trials** (the 112th checked trial-count
  only under LCG64): conclusions unchanged.
- **seed-110 half-split stability**: the first 1000 and the last
  1000 trials of the seed-110 stream each independently keep every
  decision conclusion (TS-in-CI, q05 > 15M, q95 < 15M, battery q95
  < 15M, total CI inside [264M, 414M]).

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 112th kit 1 is now two-host verified, and with
it every n11 kit the 112th host published (kits 1-6) is
two-host verified by this session (kits 1-6).

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness layers
only; the results qualify the published planning predictions and
are not evidence about any verdict. The 11x11 empty board remains
UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host/scripts/rng-algorithm-robustness-second-host-verification-one-hundred-thirteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `a2c023c7da67acad117793788bfad341`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
