# n11 115th host (audit-only), kit 2: second-host verification of the 114th kit 2 (12643-completion pre-registration second-host verification)

Experiment date: 2026-12-04. Long-term lane, 115th host execution,
second kit of the session. Profile identical to hosts 104-114:
audit-only (no compiler toolchain, no git binary, direct network
403, python3 only, GitHub via the connector API). No measurements
were made and none are claimed. **Standard 11x11 empty board:
UNKNOWN. 19 roots, two-stone root {60,27}, third move {100,108},
and every closure class (12643, 13758, 14103, 16513 included) are
UNKNOWN at all times. No verdict is consumed, all rows are
adoption-pending scratch, WIN/LOSS adjudication belongs to the
chain owner, nodes/wall_s are df-pn bookkeeping.**

## What this kit does

The 114th host's kit 2 verified the 113th 12643-completion
pre-registration publication (model line, history-LOO band,
half-split, exact binomial tails). This kit gives that
publication the same second-host treatment:

1. re-verifies the 19 input git blob sha1s at current HEAD and
   the 114th kit-2 script/output/audit-log md5 and line-count
   claims;
2. re-executes the 114th kit-2 script UNCHANGED twice - both
   runs byte-identical to the published output;
3. rebuilds the analysis with a TWELFTH structural variant,
   exact rational (Fraction) arithmetic end-to-end, and
   regex-parses the 114th's published text under
   print-convention string equality;
4. adds three NEW layers and re-fires the negative controls
   plus two new published-text controls.

## New robustness layers (not in the 112th/113th/114th chain)

- **Direct-vs-complement route exact identity**: P(X>=5/6/7)
  computed by both routes are exactly equal as rationals - the
  published tail arithmetic is route-independent.
- **xoshiro256++ 10000-trial band** (seventh generator):
  P5 76.9M P50 100.3M P95 126.5M P0.5 64.9M P99.5 141.7M vs the
  published MT band (core dev 0.196M, tail dev 1.584M) - inside
  the pre-registered band.
- **Boundary-distance audit**: min 1.05e-06 over the 3
  print-convention anchors (threshold 1e-7).

## Result

FAILURES: 0. Two consecutive runs of this kit are byte-identical
(deterministic). The 114th kit 2 is now two-host verified.

## Verdict-neutral statement

This kit verifies published arithmetic and adds robustness
layers only; the pre-registration verified here is a falsifiable
planning prediction and is not evidence about any verdict. No
measurement was made. The 11x11 empty board remains UNKNOWN.

## Reproduction

```sh
python3 research/experiments/n11-12643-completion-preregistration-second-host-verification-one-hundred-fifteenth-host/scripts/prereg-12643-completion-second-host-verification-one-hundred-fifteenth-host.py <repo_root>
```

Output: `output/second-host-verification.txt`
(md5 `6c89fc724cfd074bf2ea640e3cce83c2`), deterministic across
runs. Session verifications are recorded in `output/audit-logs.txt`.
