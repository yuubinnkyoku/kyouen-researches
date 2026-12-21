# n11 115th host (audit-only), kit 3: second-host verification of the 114th kit 3 (exchangeability retrovalidation second-host verification)

Experiment date: 2026-12-04. Long-term lane, 115th host execution,
third kit of the session. Profile identical to hosts 104-114:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 114th host's kit 3 verified the 113th exchangeability
retrovalidation publication (waves 28+9, RNG bands, history-LOO,
percentile rank, exact tail). This kit gives that publication the
same second-host treatment:

1. re-verifies the 16 input git blob sha1s at current HEAD and
   the 114th kit-3 script/output/audit-log md5 and line-count
   claims;
2. re-executes the 114th kit-3 script UNCHANGED twice - both
   runs byte-identical to the published output;
3. rebuilds the analysis with a TWELFTH structural variant,
   exact rational (Fraction) arithmetic end-to-end, and
   regex-parses the 114th's published text;
4. adds a generator label audit and a boundary-distance audit,
   and re-fires the negative controls plus two new
   published-text controls.

## New robustness layers (not in the 112th/113th/114th chain)

- **Generator label audit (finding)**: the 114th kit-3 class
  named "xoshiro256\*\*" actually implements the ++ scrambler
  rotl(s0+s3, 23)+s0 - the label is a misnomer. The verbatim
  class reproduces its published band exactly, so no published
  number and no verdict is affected.
- **TRUE xoshiro256\*\* band** (rotl(s1\*5, 7)\*9, seventh
  generator): P5 37.6M P95 79.5M P0.5 29.5M P99.5 95.5M ->
  actual 47.00M INSIDE - the retro verdict holds under the true
  ** scrambler as well.
- **Boundary-distance audit**: min 1.05e-06 over the 2
  print-convention anchors (threshold 1e-7).

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 114th kit 3 is now two-host verified.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness
layers only; the retro validation qualifies the METHOD, not any
verdict. No measurement was made. The 11x11 empty board remains
UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host/scripts/exchangeability-retrovalidation-second-host-verification-one-hundred-fifteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `ce4b6e949a00d079e0a7ceec5025713e`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
